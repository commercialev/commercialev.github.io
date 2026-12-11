/*
 * Cookie consent for CommercialEVs.co.uk.
 * Google Analytics and Google Tag Manager load only after a visitor accepts.
 * The choice is kept in localStorage; "Cookie settings" in the footer reopens it.
 */
(function () {
  'use strict';

  var KEY = 'cev-consent';
  var GA_ID = 'G-9Y22D7RMQH';
  var GTM_ID = 'GTM-M4XK23H';
  var loaded = false;

  function getChoice() {
    try { return window.localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function setChoice(value) {
    try { window.localStorage.setItem(KEY, value); } catch (e) { /* storage blocked: ask again next visit */ }
  }

  function addScript(src) {
    var s = document.createElement('script');
    s.async = true;
    s.src = src;
    document.head.appendChild(s);
  }

  function loadAnalytics() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', {
      analytics_storage: 'granted',
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied'
    });
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    addScript('https://www.googletagmanager.com/gtag/js?id=' + GA_ID);
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    addScript('https://www.googletagmanager.com/gtm.js?id=' + GTM_ID);
  }

  function clearAnalyticsCookies() {
    var parts = window.location.hostname.split('.');
    var domains = [''];
    for (var i = 0; i < parts.length - 1; i++) {
      domains.push('; domain=.' + parts.slice(i).join('.'));
    }
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name === '_ga' || name.indexOf('_ga_') === 0 || name === '_gid' || name === '_gat') {
        domains.forEach(function (d) {
          document.cookie = name + '=; Max-Age=0; path=/' + d;
        });
      }
    });
  }

  var banner = null;

  function closeBanner() {
    if (banner && banner.parentNode) banner.parentNode.removeChild(banner);
    banner = null;
  }

  function choose(value) {
    var before = getChoice();
    setChoice(value);
    closeBanner();
    if (value === 'granted') {
      loadAnalytics();
    } else {
      clearAnalyticsCookies();
      // Scripts already running can't be unloaded, so reload to stop them.
      if (loaded || before === 'granted') window.location.reload();
    }
  }

  function showBanner(fromSettings) {
    if (banner) return;
    banner = document.createElement('section');
    banner.className = 'consent';
    banner.setAttribute('aria-label', 'Cookie choice');
    banner.innerHTML =
      '<p>Can we use Google Analytics cookies to count visits and see which guides are useful? ' +
      'They stay off unless you accept. <a href="/privacy/#analytics">How we use them</a></p>' +
      '<div class="consent-actions">' +
      '<button type="button" class="consent-btn" data-consent="granted">Accept</button>' +
      '<button type="button" class="consent-btn" data-consent="denied">Reject</button>' +
      '</div>';
    banner.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-consent]');
      if (btn) choose(btn.getAttribute('data-consent'));
    });
    document.body.appendChild(banner);
    if (fromSettings) banner.querySelector('.consent-btn').focus();
  }

  function init() {
    var choice = getChoice();
    if (choice === 'granted') loadAnalytics();
    else if (choice !== 'denied') showBanner(false);

    // The footer's "Cookie settings" link is hidden until this script runs.
    var wraps = document.querySelectorAll('.cookie-settings');
    for (var i = 0; i < wraps.length; i++) wraps[i].hidden = false;
    var buttons = document.querySelectorAll('[data-cookie-settings]');
    for (var j = 0; j < buttons.length; j++) {
      buttons[j].addEventListener('click', function () { showBanner(true); });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
