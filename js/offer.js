/*
 * Offer form on /domain-for-sale/.
 * The form stays hidden, and the Google Form button stays in its place, until
 * the form has a Turnstile site key (data-sitekey) and an endpoint (action).
 * Turnstile loads only when the form comes on screen or is used.
 */
(function () {
  'use strict';

  var form = document.getElementById('offer-form');
  var fallback = document.querySelector('.offer-fallback');
  var backupLink = document.getElementById('offer');

  // The Google Form button: count clicks if analytics is on.
  if (backupLink) {
    backupLink.addEventListener('click', function () {
      if (typeof window.gtag === 'function') window.gtag('event', 'generate_lead', { lead_source: 'offer_button' });
    });
  }

  if (!form || !window.fetch || !window.JSON) return;
  var sitekey = form.getAttribute('data-sitekey');
  var endpoint = form.getAttribute('action');
  if (!sitekey || !endpoint) return;

  var status = form.querySelector('.form-status');
  var button = form.querySelector('button[type="submit"]');
  var done = document.querySelector('.offer-done');
  var backup = document.querySelector('.offer-backup');
  var token = '';
  var widget = null;
  var requested = false;
  var waiting = null;

  form.hidden = false;
  if (fallback) fallback.hidden = true;
  if (backup) backup.hidden = false;

  function loadTurnstile() {
    if (requested) return;
    requested = true;
    window.cevTurnstileReady = function () {
      widget = window.turnstile.render('#offer-turnstile', {
        sitekey: sitekey,
        action: 'offer',
        theme: 'auto',
        size: 'flexible',
        callback: function (t) {
          token = t;
          clearInvalid('token');
          if (waiting) { var go = waiting; waiting = null; go(); }
        },
        'expired-callback': function () { token = ''; },
        'error-callback': function () { token = ''; }
      });
    };
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=cevTurnstileReady';
    s.async = true;
    s.onerror = function () {
      document.getElementById('offer-turnstile').hidden = true;
      say("The robot check couldn't load. Please use the backup form below.", true);
    };
    document.head.appendChild(s);
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) { io.disconnect(); loadTurnstile(); }
    }, { rootMargin: '200px' });
    io.observe(form);
  }
  form.addEventListener('focusin', loadTurnstile);

  function say(text, isError) {
    status.textContent = text;
    status.classList.toggle('is-error', !!isError);
  }

  function field(name) { return form.elements[name]; }

  function clearInvalid(name) {
    var el = field(name);
    if (el && el.removeAttribute) el.removeAttribute('aria-invalid');
  }

  function markInvalid(name) {
    var el = field(name);
    if (el && el.focus) { el.setAttribute('aria-invalid', 'true'); el.focus(); }
  }

  form.addEventListener('input', function (e) {
    if (e.target.name) clearInvalid(e.target.name);
  });

  function localCheck() {
    var checks = [
      ['name', function (v) { return v.trim(); }, 'Please enter your name.'],
      ['email', function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); }, 'Please enter a valid email address.'],
      ['offer', function (v) { return /^\s*£?\s*[0-9][0-9,]*(\.[0-9]{1,2})?\s*$/.test(v) && /[1-9]/.test(v); }, 'Please enter your offer in pounds, for example 5,000.']
    ];
    for (var i = 0; i < checks.length; i++) {
      if (!checks[i][1](field(checks[i][0]).value)) {
        say(checks[i][2], true);
        markInvalid(checks[i][0]);
        return false;
      }
    }
    return true;
  }

  function send() {
    var data = {
      name: field('name').value,
      email: field('email').value,
      company: field('company').value,
      offer: field('offer').value,
      message: field('message').value,
      website: field('website').value,
      token: token
    };
    button.disabled = true;
    say('Sending your offer…', false);
    fetch(endpoint, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify(data),
      credentials: 'same-origin'
    }).then(function (res) {
      return res.json().catch(function () { return { ok: false }; });
    }).then(function (res) {
      if (res && res.ok) {
        form.hidden = true;
        if (backup) backup.hidden = true;
        done.hidden = false;
        done.focus();
        if (typeof window.gtag === 'function') window.gtag('event', 'generate_lead', { lead_source: 'offer_form' });
        return;
      }
      fail(res && res.error, res && res.field);
    }).catch(function () {
      fail("Your offer couldn't be sent. Check your connection and try again, or use the backup form.");
    });
  }

  function fail(message, name) {
    button.disabled = false;
    say(message || "Your offer couldn't be sent. Please try again, or use the backup form.", true);
    if (name && name !== 'token') markInvalid(name);
    // A Turnstile token works once, so get a fresh one for the next try.
    token = '';
    if (widget !== null && window.turnstile) window.turnstile.reset(widget);
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (button.disabled || !localCheck()) return;
    if (token) { send(); return; }
    loadTurnstile();
    say('One moment: checking you’re not a robot…', false);
    waiting = send;
  });
})();
