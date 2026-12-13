/* consent.js — cookie banner (CookieYes-style) + Google Consent Mode v2 + loads GA4 / AdSense / Clarity only after consent. */
(function () {
  'use strict';
  var cfg = window.SITE_CONFIG || {};
  var KEY = 'cc_consent';
  var base = document.documentElement.dataset.base || './';
  var T = Object.assign({
    title: 'Rispettiamo la tua privacy',
    text: 'Usiamo cookie tecnici necessari al funzionamento del sito e, solo con il tuo consenso, cookie di analisi e pubblicitari. Puoi accettare, rifiutare o scegliere le categorie.',
    accept: 'Accetta tutti', reject: 'Rifiuta tutti', customise: 'Personalizza', save: 'Salva le preferenze'
  }, cfg.consentText || {});

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', functionality_storage: 'granted', security_storage: 'granted', wait_for_update: 500 });

  function read() { try { var s = JSON.parse(localStorage.getItem(KEY)); if (s && s.v === (cfg.consentVersion || 1)) return s; } catch (e) { } return null; }
  function write(s) { s.v = cfg.consentVersion || 1; s.t = Date.now(); try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { } }

  function addScript(src, attrs) { var s = document.createElement('script'); s.async = true; s.src = src; Object.keys(attrs || {}).forEach(function (k) { s.setAttribute(k, attrs[k]); }); document.head.appendChild(s); }
  var loaded = {};
  function apply(s) {
    gtag('consent', 'update', {
      analytics_storage: s.analytics ? 'granted' : 'denied',
      ad_storage: s.ads ? 'granted' : 'denied', ad_user_data: s.ads ? 'granted' : 'denied', ad_personalization: s.ads ? 'granted' : 'denied'
    });
    if (s.analytics && cfg.ga4 && !loaded.ga) { loaded.ga = 1; addScript('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(cfg.ga4)); gtag('js', new Date()); gtag('config', cfg.ga4, { anonymize_ip: true }); }
    if (s.analytics && cfg.clarity && !loaded.cl) { loaded.cl = 1; (function (c, l, a, r, i) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; addScript('https://www.clarity.ms/tag/' + i); })(window, document, 'clarity', 'script', cfg.clarity); }
    if (cfg.adsense && !loaded.ads) {
      /* AdSense loads in both cases: personalised with consent, non-personalised (limited ads) without it. */
      loaded.ads = 1;
      window.adsbygoogle = window.adsbygoogle || [];
      if (!s.ads) window.adsbygoogle.requestNonPersonalizedAds = 1;
      addScript('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + encodeURIComponent(cfg.adsense), { crossorigin: 'anonymous' });
      document.querySelectorAll('.ad-slot[data-ad-slot]').forEach(function (el) {
        var ins = document.createElement('ins'); ins.className = 'adsbygoogle'; ins.style.display = 'block';
        ins.setAttribute('data-ad-client', cfg.adsense); ins.setAttribute('data-ad-slot', el.dataset.adSlot); ins.setAttribute('data-ad-format', 'auto'); ins.setAttribute('data-full-width-responsive', 'true');
        el.appendChild(ins); try { window.adsbygoogle.push({}); } catch (e) { }
      });
    }
  }

  var banner, modal, revisit;
  function el(html) { var d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstChild; }
  function close() { if (banner) { banner.remove(); banner = null; } if (modal) { modal.remove(); modal = null; } showRevisit(); }
  function decide(s) { write(s); apply(s); close(); }

  function showBanner() {
    banner = el('<div id="cc-banner" role="region" aria-label="Consenso cookie"><h2>' + T.title + '</h2><p>' + T.text + ' <a href="' + base + 'cookie-policy/">Cookie policy</a></p><div class="cc-btns"><button type="button" class="btn outline" data-a="custom">' + T.customise + '</button><button type="button" class="btn outline" data-a="reject">' + T.reject + '</button><button type="button" class="btn" data-a="accept">' + T.accept + '</button></div></div>');
    banner.addEventListener('click', function (e) {
      var a = e.target.dataset && e.target.dataset.a;
      if (a === 'accept') decide({ analytics: true, ads: true });
      if (a === 'reject') decide({ analytics: false, ads: false });
      if (a === 'custom') showModal();
    });
    document.body.appendChild(banner);
  }
  function cat(id, title, desc, cookies, checked, always) {
    var tbl = cookies.length ? '<details class="more"><summary>Cookie usati</summary><table><thead><tr><th>Cookie</th><th>Durata</th><th>Scopo</th></tr></thead><tbody>' + cookies.map(function (c) { return '<tr><td>' + c[0] + '</td><td>' + c[1] + '</td><td>' + c[2] + '</td></tr>'; }).join('') + '</tbody></table></details>' : '';
    var ctl = always ? '<span class="always">Sempre attivi</span>' : '<input type="checkbox" class="switch" id="cc-' + id + '" aria-label="' + title + '"' + (checked ? ' checked' : '') + '>';
    return '<div class="cc-cat"><div class="row"><h3>' + title + '</h3>' + ctl + '</div><p class="more">' + desc + '</p>' + tbl + '</div>';
  }
  function showModal() {
    var s = read() || { analytics: false, ads: false };
    if (modal) modal.remove();
    modal = el('<div id="cc-modal" role="dialog" aria-modal="true" aria-labelledby="cc-mt"><div class="panel"><button type="button" class="cc-close" aria-label="Chiudi">×</button><h2 id="cc-mt">Preferenze cookie</h2><p class="more">Scegli quali categorie di cookie consentire. I cookie necessari non possono essere disattivati perché servono al funzionamento del sito.</p>' +
      cat('nec', 'Necessari', 'Ricordano le tue scelte sui cookie. Non raccolgono dati per altri scopi.', [['cc_consent (localStorage)', '12 mesi', 'Memorizza il consenso']], true, true) +
      cat('analytics', 'Analitici', 'Ci aiutano a capire quali pagine vengono usate, in forma aggregata (Google Analytics 4' + (cfg.clarity ? ', Microsoft Clarity' : '') + ').', [['_ga', '2 anni', 'Distingue i visitatori'], ['_ga_*', '2 anni', 'Mantiene lo stato della sessione']], s.analytics) +
      cat('ads', 'Pubblicitari', 'Permettono a Google AdSense di mostrare annunci personalizzati. Senza consenso vengono mostrati solo annunci non personalizzati.', [['__gads, __gpi', '13 mesi', 'Frequenza e misurazione annunci'], ['IDE (doubleclick.net)', '13 mesi', 'Annunci personalizzati']], s.ads) +
      '<div class="cc-btns" style="margin-top:12px"><button type="button" class="btn outline" data-a="reject">' + T.reject + '</button><button type="button" class="btn outline" data-a="save">' + T.save + '</button><button type="button" class="btn" data-a="accept">' + T.accept + '</button></div></div></div>');
    modal.addEventListener('click', function (e) {
      var a = e.target.dataset && e.target.dataset.a;
      if (e.target === modal || e.target.classList.contains('cc-close')) { modal.remove(); modal = null; if (!read() && !banner) showBanner(); return; }
      if (a === 'accept') decide({ analytics: true, ads: true });
      if (a === 'reject') decide({ analytics: false, ads: false });
      if (a === 'save') decide({ analytics: modal.querySelector('#cc-analytics').checked, ads: modal.querySelector('#cc-ads').checked });
    });
    modal.addEventListener('keydown', function (e) { if (e.key === 'Escape') { modal.remove(); modal = null; } });
    document.body.appendChild(modal);
    modal.querySelector('.cc-close').focus();
  }
  function showRevisit() {
    if (revisit || cfg.consentRequired === false) return;
    revisit = el('<button type="button" id="cc-revisit" aria-label="Preferenze cookie" title="Preferenze cookie">🍪</button>');
    revisit.addEventListener('click', showModal);
    document.body.appendChild(revisit);
  }
  window.openCookiePreferences = showModal;

  function start() {
    (cfg.customHead || []).forEach(function (h) { document.head.insertAdjacentHTML('beforeend', h); });
    (cfg.customBody || []).forEach(function (h) { document.body.insertAdjacentHTML('beforeend', h); });
    document.querySelectorAll('[data-open-cookies]').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); showModal(); }); });
    document.querySelectorAll('[data-dns]').forEach(function (b) { b.hidden = !cfg.showDoNotSell; });
    if (cfg.consentRequired === false) { apply({ analytics: true, ads: true }); return; }
    var s = read();
    if (s) { apply(s); showRevisit(); } else showBanner();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
