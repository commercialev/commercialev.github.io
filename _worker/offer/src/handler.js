/*
 * Offer form handler for CommercialEVs.co.uk.
 *
 * POST /api/offer with a JSON body from the form on /domain-for-sale/.
 * Checks the request, verifies the Cloudflare Turnstile token, then emails
 * the offer through Cloudflare Email Routing. Nothing is stored.
 *
 * Everything the handler needs from the platform is passed in as `deps`, so it
 * runs unchanged in Node tests (see test/handler.test.mjs).
 */

export const LIMITS = { name: 100, email: 254, company: 120, message: 2000 };
const MAX_OFFER = 100000000; // £100m: anything bigger is a typo or spam
const SITEVERIFY = 'https://challenges.cloudflare.com/turnstile/v0/siteverify';
const EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[^\s@<>()[\]\\,;:"]{2,}$/;

function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'content-type': 'application/json; charset=utf-8',
      'cache-control': 'no-store',
      'x-content-type-options': 'nosniff',
    },
  });
}

// One JSON line per request for Workers Logs. Only the outcome and technical
// reasons: never names, email addresses, amounts or messages.
function note(outcome, extra) {
  console.log(JSON.stringify({ offer: outcome, ...(extra || {}) }));
}
const redact = (s) => String(s || '').replace(/[^\s@<>"']+@[^\s@<>"']+/g, '[address]').slice(0, 300);

function list(value) {
  return String(value || '').split(',').map((s) => s.trim().toLowerCase()).filter(Boolean);
}

// One line of plain text: no control characters (stops header injection), trimmed, capped.
export function clean(value, max) {
  return String(value ?? '').replace(/[\u0000-\u001f\u007f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
}

// Multi-line text: keep line breaks, drop other control characters.
function cleanText(value, max) {
  return String(value ?? '').replace(/\r\n?/g, '\n').replace(/[\u0000-\u0009\u000b-\u001f\u007f]+/g, ' ').trim().slice(0, max);
}

export function parseOffer(value) {
  const digits = String(value ?? '').replace(/[£,\s]/g, '').replace(/\.\d{1,2}$/, '');
  if (!/^\d{1,9}$/.test(digits)) return null;
  const n = Number(digits);
  return n >= 1 && n <= MAX_OFFER ? n : null;
}

export function validate(body) {
  if (!body || typeof body !== 'object') return { error: 'Please fill in the form.' };
  if (clean(body.website, 200)) return { spam: true }; // honeypot: hidden from people
  const name = clean(body.name, LIMITS.name);
  const email = clean(body.email, LIMITS.email).toLowerCase();
  const company = clean(body.company, LIMITS.company);
  const message = cleanText(body.message, LIMITS.message);
  const offer = parseOffer(body.offer);
  const token = clean(body.token, 2048);
  if (!name) return { error: 'Please enter your name.', field: 'name' };
  if (!EMAIL_RE.test(email)) return { error: 'Please enter a valid email address.', field: 'email' };
  if (!offer) return { error: 'Please enter your offer in pounds, as a whole number.', field: 'offer' };
  if (!token) return { error: 'Please complete the check that you are not a robot.', field: 'token' };
  return { name, email, company, message, offer, token };
}

export async function verifyTurnstile(token, ip, env, fetchImpl, why = () => {}) {
  const form = new FormData();
  form.append('secret', env.TURNSTILE_SECRET);
  form.append('response', token);
  if (ip) form.append('remoteip', ip);
  form.append('idempotency_key', crypto.randomUUID());
  let data;
  try {
    const res = await fetchImpl(SITEVERIFY, { method: 'POST', body: form });
    data = await res.json();
  } catch (e) {
    why({ reason: 'siteverify unreachable', detail: redact(e && e.message) });
    return false;
  }
  if (!data || data.success !== true) {
    why({ reason: 'not verified', codes: (data && data['error-codes']) || [] });
    return false;
  }
  const hosts = list(env.ALLOWED_HOSTNAMES);
  if (hosts.length && !hosts.includes(String(data.hostname || '').toLowerCase())) {
    why({ reason: 'wrong hostname', hostname: String(data.hostname || '') });
    return false;
  }
  if (data.action && data.action !== 'offer') {
    why({ reason: 'wrong action', action: String(data.action) });
    return false;
  }
  return true;
}

function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin);
}

// RFC 2047 encoded-word for a header that may contain non-ASCII text.
function encodeHeader(str) {
  return /^[\x20-\x7e]*$/.test(str) ? str : `=?UTF-8?B?${b64(str)}?=`;
}

export function formatGBP(n) {
  return '£' + n.toLocaleString('en-GB');
}

export function buildEmail(offer, env, meta = {}) {
  const domain = String(env.OFFER_FROM).split('@')[1] || 'commercialevs.co.uk';
  const subject = `Offer for CommercialEV.co.uk & CommercialEVs.co.uk: ${formatGBP(offer.offer)} from ${offer.name}`;
  const lines = [
    'A new offer was sent from the form on the domain for sale page.',
    '',
    `Offer:    ${formatGBP(offer.offer)}`,
    `Name:     ${offer.name}`,
    `Email:    ${offer.email}`,
    `Company:  ${offer.company || '(not given)'}`,
    '',
    'Message:',
    offer.message || '(none)',
    '',
    '---',
    `Sent:     ${meta.date || new Date().toUTCString()}`,
    `Country:  ${meta.country || 'unknown'}`,
    'Reply to this email to answer the buyer directly.',
  ];
  const body = b64(lines.join('\r\n')).replace(/.{1,76}/g, '$&\r\n');
  const headers = [
    `From: "CommercialEVs.co.uk offers" <${env.OFFER_FROM}>`, // quoted: the dots aren't allowed unquoted
    `To: <${env.OFFER_TO}>`,
    `Reply-To: <${offer.email}>`,
    `Subject: ${encodeHeader(subject)}`,
    `Date: ${meta.date || new Date().toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@${domain}>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    'Content-Transfer-Encoding: base64',
  ];
  return headers.join('\r\n') + '\r\n\r\n' + body;
}

export async function handle(request, env, deps) {
  const url = new URL(request.url);
  if (url.pathname !== '/api/offer') return json(404, { ok: false, error: 'Not found.' });
  if (request.method !== 'POST') return json(405, { ok: false, error: 'Use POST.' });

  // Only accept posts from our own pages.
  const origins = list(env.ALLOWED_ORIGINS);
  const origin = String(request.headers.get('origin') || '').toLowerCase();
  if (!origins.includes(origin)) {
    note('rejected origin', { origin: origin.slice(0, 100) });
    return json(403, { ok: false, error: 'Forbidden.' });
  }
  if (!String(request.headers.get('content-type') || '').toLowerCase().startsWith('application/json')) {
    note('rejected content type');
    return json(415, { ok: false, error: 'Send JSON.' });
  }
  if (Number(request.headers.get('content-length') || 0) > 16384) {
    note('rejected size');
    return json(413, { ok: false, error: 'Too much data.' });
  }

  const ip = request.headers.get('cf-connecting-ip') || '';
  if (env.OFFER_LIMITER && ip) {
    const { success } = await env.OFFER_LIMITER.limit({ key: ip });
    if (!success) note('rate limited');
    if (!success) return json(429, { ok: false, error: 'Too many offers from your connection. Please try again later.' });
  }

  let body;
  try {
    body = JSON.parse(await request.text());
  } catch {
    note('bad json');
    return json(400, { ok: false, error: 'Please fill in the form.' });
  }
  const offer = validate(body);
  if (offer.spam) {
    note('honeypot filled'); // look successful to bots, send nothing
    return json(200, { ok: true });
  }
  if (offer.error) {
    note('invalid field', { field: offer.field });
    return json(400, { ok: false, error: offer.error, field: offer.field });
  }

  if (!(await verifyTurnstile(offer.token, ip, env, deps.fetch, (why) => note('robot check failed', why)))) {
    return json(400, { ok: false, error: 'The robot check failed or expired. Please try it again.', field: 'token' });
  }

  const raw = buildEmail(offer, env, { country: request.cf && request.cf.country });
  try {
    await env.MAILER.send(new deps.EmailMessage(env.OFFER_FROM, env.OFFER_TO, raw));
  } catch (e) {
    note('email failed', { detail: redact(e && e.message) });
    return json(502, { ok: false, error: "Your offer couldn't be sent just now. Please try again, or use the backup form." });
  }
  note('sent');
  return json(200, { ok: true });
}
