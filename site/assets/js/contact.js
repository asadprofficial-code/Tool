/* contact.js — sends the contact form to Web3Forms or Formspree (set in site-config.js), else falls back to email. */
(function () {
  var cfg = window.SITE_CONFIG || {};
  var form = document.getElementById('contact-form'), status = document.getElementById('contact-status');
  var mail = document.getElementById('contact-email');
  if (mail && cfg.contactEmail) { var a = document.createElement('a'); a.href = 'mailto:' + cfg.contactEmail; a.textContent = cfg.contactEmail; mail.appendChild(a); }
  if (!form) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.checkValidity()) { status.textContent = 'Compila tutti i campi e accetta la privacy policy.'; return; }
    var data = new FormData(form);
    if (data.get('botcheck')) return;
    var endpoint = cfg.formEndpoint || (cfg.contactFormKey ? 'https://api.web3forms.com/submit' : '');
    if (!endpoint) {
      location.href = 'mailto:' + (cfg.contactEmail || '') + '?subject=' + encodeURIComponent('Messaggio dal sito') + '&body=' + encodeURIComponent(data.get('message') + '\n\n' + data.get('name') + ' – ' + data.get('email'));
      return;
    }
    if (cfg.contactFormKey && !cfg.formEndpoint) { data.append('access_key', cfg.contactFormKey); data.append('subject', 'Nuovo messaggio dal sito'); }
    data.delete('privacy');
    status.textContent = 'Invio in corso…';
    fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error(); form.reset(); status.textContent = 'Grazie! Il messaggio è stato inviato.'; })
      .catch(function () { status.textContent = 'Invio non riuscito. Riprova o scrivici via email.'; });
  });
})();
