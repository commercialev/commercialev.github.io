import { test } from 'node:test';
import assert from 'node:assert/strict';
import { handle, validate, parseOffer, buildEmail, clean } from '../src/handler.js';

const ENV = {
  OFFER_FROM: 'offers@commercialevs.co.uk',
  OFFER_TO: 'owner@example.com',
  ALLOWED_ORIGINS: 'https://commercialevs.co.uk',
  ALLOWED_HOSTNAMES: 'commercialevs.co.uk',
  TURNSTILE_SECRET: 'test-secret',
};

const GOOD = { name: 'Alex Buyer', email: 'alex@example.com', company: 'Vans Ltd', offer: '£12,500', message: 'Interested.\nCall me.', token: 'tok', website: '' };

function setup({ turnstile = { success: true, hostname: 'commercialevs.co.uk', action: 'offer' }, sendFails = false, limited = false } = {}) {
  const sent = [];
  const verifyCalls = [];
  class EmailMessage { constructor(from, to, raw) { Object.assign(this, { from, to, raw }); } }
  const env = {
    ...ENV,
    MAILER: { send: async (m) => { if (sendFails) throw new Error('boom'); sent.push(m); } },
    OFFER_LIMITER: { limit: async () => ({ success: !limited }) },
  };
  const deps = {
    EmailMessage,
    fetch: async (url, init) => { verifyCalls.push({ url, body: init.body }); return new Response(JSON.stringify(turnstile)); },
  };
  return { env, deps, sent, verifyCalls };
}

function req(body, { origin = 'https://commercialevs.co.uk', method = 'POST', path = '/api/offer', type = 'application/json' } = {}) {
  const headers = { 'content-type': type, 'cf-connecting-ip': '203.0.113.9' };
  if (origin) headers.origin = origin;
  return new Request('https://commercialevs.co.uk' + path, { method, headers, body: method === 'POST' ? (typeof body === 'string' ? body : JSON.stringify(body)) : undefined });
}

test('a valid offer is verified and emailed', async () => {
  const s = setup();
  const res = await handle(req(GOOD), s.env, s.deps);
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true });
  assert.equal(s.sent.length, 1);
  assert.equal(s.sent[0].from, 'offers@commercialevs.co.uk');
  assert.equal(s.sent[0].to, 'owner@example.com');
  assert.match(s.sent[0].raw, /^Reply-To: <alex@example\.com>$/m);
  assert.match(s.sent[0].raw, /^From: "CommercialEVs\.co\.uk offers" <offers@commercialevs\.co\.uk>$/m);
  const body = Buffer.from(s.sent[0].raw.split('\r\n\r\n')[1].replace(/\r\n/g, ''), 'base64').toString('utf8');
  assert.match(body, /Offer: +£12,500/);
  assert.match(body, /Interested\.\r?\nCall me\./);
  assert.equal(s.verifyCalls[0].url, 'https://challenges.cloudflare.com/turnstile/v0/siteverify');
  assert.equal(s.verifyCalls[0].body.get('secret'), 'test-secret');
  assert.equal(s.verifyCalls[0].body.get('remoteip'), '203.0.113.9');
});

test('wrong origin, method, path or content type is refused', async () => {
  const s = setup();
  assert.equal((await handle(req(GOOD, { origin: 'https://evil.example' }), s.env, s.deps)).status, 403);
  assert.equal((await handle(req(GOOD, { origin: null }), s.env, s.deps)).status, 403);
  assert.equal((await handle(req(GOOD, { method: 'GET' }), s.env, s.deps)).status, 405);
  assert.equal((await handle(req(GOOD, { path: '/api/other' }), s.env, s.deps)).status, 404);
  assert.equal((await handle(req('name=x', { type: 'application/x-www-form-urlencoded' }), s.env, s.deps)).status, 415);
  assert.equal(s.sent.length, 0);
});

test('a failed or foreign Turnstile check sends nothing', async () => {
  for (const turnstile of [{ success: false }, { success: true, hostname: 'other.example', action: 'offer' }, { success: true, hostname: 'commercialevs.co.uk', action: 'login' }]) {
    const s = setup({ turnstile });
    const res = await handle(req(GOOD), s.env, s.deps);
    assert.equal(res.status, 400);
    assert.equal((await res.json()).field, 'token');
    assert.equal(s.sent.length, 0);
  }
});

test('the honeypot looks successful but sends nothing', async () => {
  const s = setup();
  const res = await handle(req({ ...GOOD, website: 'http://spam.example' }), s.env, s.deps);
  assert.equal(res.status, 200);
  assert.equal(s.sent.length, 0);
  assert.equal(s.verifyCalls.length, 0);
});

test('rate limit and email failure give clear errors', async () => {
  let s = setup({ limited: true });
  assert.equal((await handle(req(GOOD), s.env, s.deps)).status, 429);
  s = setup({ sendFails: true });
  const res = await handle(req(GOOD), s.env, s.deps);
  assert.equal(res.status, 502);
  assert.match((await res.json()).error, /backup form/);
});

test('field validation', () => {
  assert.equal(validate({ ...GOOD, name: '  ' }).field, 'name');
  assert.equal(validate({ ...GOOD, email: 'not-an-email' }).field, 'email');
  assert.equal(validate({ ...GOOD, email: 'a@b.co\r\nBcc: x@y.z' }).field, 'email');
  assert.equal(validate({ ...GOOD, offer: 'lots' }).field, 'offer');
  assert.equal(validate({ ...GOOD, offer: '0' }).field, 'offer');
  assert.equal(validate({ ...GOOD, token: '' }).field, 'token');
  assert.equal(parseOffer('£1,000'), 1000);
  assert.equal(parseOffer('2500.00'), 2500);
  assert.equal(parseOffer('1e9'), null);
  assert.equal(parseOffer('-5'), null);
  assert.equal(parseOffer('999999999'), null);
});

test('header injection is impossible through name or company', () => {
  const v = validate({ ...GOOD, name: 'Eve\r\nBcc: victim@example.com', company: 'X\nY' });
  assert.equal(v.name, 'Eve Bcc: victim@example.com');
  const raw = buildEmail(v, ENV, { date: 'Mon, 21 Dec 2026 10:00:00 GMT' });
  const headers = raw.split('\r\n\r\n')[0].split('\r\n');
  assert.ok(headers.every((h) => /^[A-Za-z-]+: /.test(h)), 'every header line is a real header');
  assert.ok(!headers.some((h) => h.startsWith('Bcc:')));
  assert.equal(clean('a\u0000b\u202ec', 10), 'a b\u202ec');
});

test('non-ASCII subjects are encoded', () => {
  const v = validate({ ...GOOD, name: 'Zoë Ünal' });
  const raw = buildEmail(v, ENV);
  assert.match(raw, /^Subject: =\?UTF-8\?B\?[A-Za-z0-9+/=]+\?=$/m);
});
