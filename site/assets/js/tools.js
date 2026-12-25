/* tools.js — binds each calculator UI to calc-core.js. Every tool lives in <div data-tool="name">. */
(function () {
  'use strict';
  var C = window.Calc;
  var nf = new Intl.NumberFormat('it-IT', { minimumFractionDigits: 2, maximumFractionDigits: 2, useGrouping: 'always' });
  var nf0 = new Intl.NumberFormat('it-IT', { maximumFractionDigits: 0, useGrouping: 'always' });
  var nfp = new Intl.NumberFormat('it-IT', { maximumFractionDigits: 4, useGrouping: 'always' });
  var df = new Intl.DateTimeFormat('it-IT', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  function eur(x) { return nf.format(x) + ' €'; }
  function $(root, sel) { return root.querySelector(sel); }
  function val(root, name) { var el = root.querySelector('[name="' + name + '"]'); if (!el) return null; if (el.type === 'checkbox') return el.checked; if (el.type === 'radio') { var c = root.querySelector('[name="' + name + '"]:checked'); return c ? c.value : null; } return el.value; }
  /* accepts 1.234,56 · 1234,56 · 1234.56 · 30.000 */
  function num(root, name) {
    var v = val(root, name); if (v === null || v === '') return NaN;
    v = String(v).replace(/[\s€%]/g, '');
    if (v.indexOf(',') >= 0) v = v.replace(/\./g, '').replace(',', '.');
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(v)) v = v.replace(/\./g, '');
    return parseFloat(v);
  }
  function numRaw(root, name) { var v = val(root, name); if (v === null || v === '') return NaN; return parseFloat(String(v).replace(',', '.')); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function show(root, html) { var out = $(root, '.result'); out.innerHTML = html; out.hidden = false; }
  function err(root, msg) { show(root, '<p class="res-error" role="alert">' + esc(msg) + '</p>'); }
  function rows(list) { return '<table class="res-table"><tbody>' + list.map(function (r) { return '<tr' + (r[2] ? ' class="strong"' : '') + '><th scope="row">' + esc(r[0]) + '</th><td>' + r[1] + '</td></tr>'; }).join('') + '</tbody></table>'; }
  function big(label, value) { return '<p class="res-big"><span>' + esc(label) + '</span><strong>' + value + '</strong></p>'; }

  /* share state in URL query (for visitors only) */
  function saveState(root) {
    try {
      var p = new URLSearchParams();
      root.querySelectorAll('input,select').forEach(function (el) {
        if (!el.name || el.dataset.noshare) return;
        if (el.type === 'checkbox') { if (el.checked) p.set(el.name, '1'); }
        else if (el.type === 'radio') { if (el.checked) p.set(el.name, el.value); }
        else if (el.value !== '') p.set(el.name, el.value);
      });
      history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p.toString() : ''));
    } catch (e) { }
  }
  function loadState(root) {
    try {
      var p = new URLSearchParams(location.search), any = false;
      p.forEach(function (v, k) {
        var els = root.querySelectorAll('[name="' + k + '"]');
        els.forEach(function (el) {
          if (el.type === 'checkbox') el.checked = v === '1';
          else if (el.type === 'radio') el.checked = el.value === v;
          else el.value = v;
          any = true;
        });
      });
      return any;
    } catch (e) { return false; }
  }

  var T = {};

  /* ---- Calcolatrice ---- */
  T.calcolatrice = function (root) {
    var disp = $(root, '.calc-display'), hist = $(root, '.calc-history');
    function set(v) { disp.value = v; }
    function press(k) {
      if (k === 'C') { set(''); hist.textContent = ''; return; }
      if (k === '⌫') { set(disp.value.slice(0, -1)); return; }
      if (k === '=') {
        try { var r = C.valuta(disp.value); hist.textContent = disp.value + ' ='; set(String(r).replace('.', ',')); }
        catch (e) { hist.textContent = e.message; }
        return;
      }
      set(disp.value + k);
    }
    root.querySelectorAll('.calc-keys button').forEach(function (b) { b.addEventListener('click', function () { press(b.dataset.k); disp.focus(); }); });
    disp.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === '=') { e.preventDefault(); press('='); }
      if (e.key === 'Escape') { e.preventDefault(); press('C'); }
    });
    return function () { };
  };

  /* ---- Comune autocomplete (shared) ---- */
  var comuniPromise = null;
  function loadComuni(base) {
    if (!comuniPromise) comuniPromise = fetch(base + 'assets/comuni.json').then(function (r) { return r.json(); });
    return comuniPromise;
  }
  function comuneLabel(c) { return c[2] + (c[1] === 'EE' ? ' (Stato estero)' : ' (' + c[1] + ')') + (c[3] ? '' : ' – soppresso'); }
  function attachComune(root, input, hidden, base) {
    var list = document.createElement('ul'); list.className = 'ac-list'; list.setAttribute('role', 'listbox'); list.hidden = true;
    input.parentNode.appendChild(list);
    var items = [], active = -1;
    function render() {
      list.innerHTML = items.map(function (c, i) { return '<li role="option" id="ac-' + i + '"' + (i === active ? ' aria-selected="true" class="active"' : '') + ' data-i="' + i + '">' + esc(comuneLabel(c)) + '</li>'; }).join('');
      list.hidden = !items.length;
      input.setAttribute('aria-expanded', items.length ? 'true' : 'false');
    }
    function pick(i) { var c = items[i]; if (!c) return; input.value = comuneLabel(c); hidden.value = c[0]; items = []; render(); input.dispatchEvent(new Event('comune')); }
    input.addEventListener('input', function () {
      hidden.value = '';
      var q = C.normName(input.value);
      if (q.length < 2) { items = []; render(); return; }
      loadComuni(base).then(function (all) {
        var starts = [], contains = [];
        for (var i = 0; i < all.length; i++) { var n = all[i][2].replace(/[^A-Z]/g, ''); if (n.indexOf(q) === 0) starts.push(all[i]); else if (n.indexOf(q) > 0) contains.push(all[i]); }
        starts.sort(function (a, b) { return b[3] - a[3] || a[2].length - b[2].length; });
        items = starts.concat(contains).slice(0, 10); active = -1; render();
      });
    });
    input.addEventListener('keydown', function (e) {
      if (list.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); active = Math.min(items.length - 1, active + 1); render(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); active = Math.max(0, active - 1); render(); }
      else if (e.key === 'Enter' && active >= 0) { e.preventDefault(); pick(active); }
      else if (e.key === 'Escape') { items = []; render(); }
    });
    list.addEventListener('mousedown', function (e) { var li = e.target.closest('li'); if (li) { e.preventDefault(); pick(+li.dataset.i); } });
    input.addEventListener('blur', function () { setTimeout(function () { items = []; render(); }, 150); });
  }

  /* ---- Codice fiscale ---- */
  T.codicefiscale = function (root, base) {
    attachComune(root, $(root, '[name="luogo"]'), $(root, '[name="belfiore"]'), base);
    $(root, '[name="luogo"]').addEventListener('comune', function () { root.querySelector('form').requestSubmit(); });
    return function () {
      var cog = val(root, 'cognome'), nom = val(root, 'nome'), d = C.parseDate(val(root, 'data')), b = val(root, 'belfiore');
      if (!C.normName(cog)) return err(root, 'Inserisci il cognome.');
      if (!C.normName(nom)) return err(root, 'Inserisci il nome.');
      if (!d) return err(root, 'Inserisci una data di nascita valida.');
      if (!b) return err(root, 'Scegli il comune (o lo Stato estero) di nascita dall\'elenco.');
      var cf = C.calcolaCF({ cognome: cog, nome: nom, sesso: val(root, 'sesso'), data: d, belfiore: b });
      show(root, big('Codice fiscale calcolato', '<span class="mono">' + cf + '</span>') +
        rows([['Cognome', cf.slice(0, 3)], ['Nome', cf.slice(3, 6)], ['Anno, mese, giorno e sesso', cf.slice(6, 11)], ['Codice catastale del luogo', cf.slice(11, 15)], ['Carattere di controllo', cf[15]]]) +
        '<p class="res-note">Il codice ufficiale è solo quello attribuito dall\'Agenzia delle Entrate: in caso di omocodia può differire.</p>');
      return cf;
    };
  };
  T.cfinverso = function (root, base) {
    return function () {
      var cf = String(val(root, 'cf') || '').toUpperCase().replace(/\s/g, '');
      var r = C.decodificaCF(cf);
      if (!r.valido) return err(root, r.errore === 'formato' ? 'Il codice deve avere 16 caratteri nel formato corretto.' : (r.errore === 'giorno' ? 'Il giorno di nascita nel codice non è valido.' : 'Il carattere di controllo non corrisponde (atteso: ' + r.atteso + ').'));
      loadComuni(base).then(function (all) {
        var matches = all.filter(function (c) { return c[0] === r.belfiore; }).sort(function (a, b) { return b[3] - a[3]; });
        var luogo = matches.length ? matches.map(comuneLabel).slice(0, 3).join(' / ') : 'Codice ' + r.belfiore + ' non trovato';
        var data = new Date(r.anno, r.mese - 1, r.giorno);
        show(root, big('Data di nascita', esc(df.format(data))) + rows([
          ['Sesso', r.sesso === 'F' ? 'Femmina' : 'Maschio'], ['Anno (alternativo)', r.anno + ' (oppure ' + r.annoAlternativo + ')'],
          ['Luogo di nascita', esc(luogo)], ['Codice catastale', r.belfiore], ['Omocodia', r.omocodico ? 'Sì: il codice contiene lettere al posto di cifre' : 'No']]) +
          '<p class="res-note">Il codice fiscale non contiene nome e cognome completi: solo 3 lettere ciascuno.</p>');
      });
      return true;
    };
  };
  T.cfverifica = function (root) {
    return function () {
      var cf = String(val(root, 'cf') || '').toUpperCase().replace(/\s/g, '');
      var r = C.validaCF(cf);
      if (r.valido) show(root, '<p class="res-ok">✔ Il codice fiscale <span class="mono">' + esc(cf) + '</span> è formalmente corretto.</p>' + (r.omocodico ? '<p class="res-note">Si tratta di un codice omocodico (versione base: <span class="mono">' + r.base + '</span>).</p>' : '') + '<p class="res-note">La verifica controlla struttura e carattere di controllo; non conferma che il codice sia stato attribuito a una persona.</p>');
      else show(root, '<p class="res-error" role="alert">✘ Codice non valido: ' + esc(r.errore === 'formato' ? 'struttura errata (servono 16 caratteri nel formato corretto)' : r.errore === 'giorno' ? 'giorno di nascita non valido' : 'il carattere di controllo dovrebbe essere ' + r.atteso) + '.</p>');
      return r.valido;
    };
  };

  /* ---- Lavoro ---- */
  T.stipendio = function (root) {
    return function () {
      var ral = num(root, 'ral');
      if (!(ral > 0)) return err(root, 'Inserisci la RAL (retribuzione annua lorda).');
      var r = C.stipendioNetto({ ral: ral, mensilita: +val(root, 'mensilita'), addReg: numRaw(root, 'addreg'), addCom: numRaw(root, 'addcom'), indeterminato: val(root, 'contratto') !== 'det' });
      show(root, big('Stipendio netto mensile stimato', eur(r.nettoMensile)) + rows([
        ['RAL', eur(ral)], ['Contributi INPS (9,19%' + (r.contributoAggiuntivo ? ' + 1% oltre 56.224 €' : '') + ')', '− ' + eur(r.contributi)], ['Reddito imponibile IRPEF', eur(r.imponibile)],
        ['IRPEF lorda (23% / 33% / 43%)', eur(r.irpefLorda)], ['Detrazioni lavoro dipendente', '− ' + eur(r.detrazioni)],
        ['Ulteriore detrazione (cuneo fiscale)', '− ' + eur(r.ulterioreDetrazione)], ['IRPEF netta', eur(r.irpefNetta)],
        ['Addizionali regionale + comunale', '− ' + eur(r.addizionali)], ['Somma esente (cuneo fiscale)', '+ ' + eur(r.sommaEsente)],
        ['Trattamento integrativo', '+ ' + eur(r.trattamentoIntegrativo)], ['Netto annuo', eur(r.nettoAnnuo), true]]) +
        '<p class="res-note">Stima per lavoratore dipendente senza familiari a carico, anno intero. La busta paga reale può differire.</p>');
      return true;
    };
  };
  T.pensione = function (root) {
    return function () {
      var l = num(root, 'lordo'), tipo = val(root, 'tipo');
      if (!(l > 0)) return err(root, 'Inserisci l\'importo lordo della pensione.');
      var annuo = tipo === 'mensile' ? l * 13 : l;
      var r = C.pensioneNetta({ lordoAnnuo: annuo, addReg: numRaw(root, 'addreg'), addCom: numRaw(root, 'addcom') });
      show(root, big('Pensione netta mensile stimata', eur(r.nettoMensile)) + rows([
        ['Lordo annuo (13 mensilità)', eur(annuo)], ['IRPEF lorda', eur(r.irpefLorda)], ['Detrazione per redditi di pensione', '− ' + eur(r.detrazioni)],
        ['IRPEF netta', eur(r.irpefNetta)], ['Addizionali', '− ' + eur(r.addizionali)], ['Netto annuo', eur(r.nettoAnnuo), true]]) +
        '<p class="res-note">Stima per pensionato con solo reddito di pensione e nessun familiare a carico.</p>');
      return true;
    };
  };
  T.tfr = function (root) {
    return function () {
      var ral = num(root, 'ral'), anni = numRaw(root, 'anni'), riv = numRaw(root, 'riv');
      if (!(ral > 0)) return err(root, 'Inserisci la retribuzione annua lorda.');
      if (!(anni >= 1)) return err(root, 'Inserisci almeno 1 anno di servizio.');
      var r = C.tfr({ ral: ral, anni: anni, rivalutazione: isNaN(riv) ? 0 : riv });
      show(root, big('TFR lordo maturato', eur(r.tfrLordo)) + rows([['Quota annua (RAL ÷ 13,5 − 0,50%)', eur(r.quotaAnnua)], ['Quote accantonate', eur(r.quoteAccantonate)], ['Rivalutazione stimata', eur(r.rivalutazione)], ['TFR lordo', eur(r.tfrLordo), true]]) +
        '<p class="res-note">Il TFR viene poi tassato con tassazione separata: l\'importo netto sarà più basso.</p>');
      return true;
    };
  };
  T.tredicesima = function (root) {
    return function () {
      var m = num(root, 'mensile'), mesi = numRaw(root, 'mesi');
      if (!(m > 0)) return err(root, 'Inserisci la retribuzione mensile lorda.');
      if (!(mesi >= 0 && mesi <= 12)) return err(root, 'I mesi lavorati vanno da 0 a 12.');
      var t = C.tredicesima(m, mesi);
      show(root, big('Tredicesima lorda', eur(t)) + rows([['Retribuzione mensile lorda', eur(m)], ['Mesi lavorati nell\'anno', nf0.format(mesi)], ['Formula', eur(m) + ' × ' + mesi + ' ÷ 12']]) +
        '<p class="res-note">Importo lordo: sulla tredicesima si applicano contributi e IRPEF, ma non le detrazioni mensili.</p>');
      return true;
    };
  };
  T.naspi = function (root) {
    return function () {
      var rm = num(root, 'retribuzione'), sett = numRaw(root, 'settimane');
      if (!(rm > 0)) return err(root, 'Inserisci la retribuzione media mensile lorda.');
      if (!(sett >= 13)) return err(root, 'Servono almeno 13 settimane di contribuzione negli ultimi 4 anni.');
      var r = C.naspi({ retribuzioneMedia: rm, settimane: sett, over55: val(root, 'over55') });
      var tab = '<details class="res-details"><summary>Importo mese per mese</summary><table class="res-table"><thead><tr><th>Mese</th><th>Importo lordo</th></tr></thead><tbody>' + r.piano.map(function (v, i) { return '<tr><td>' + (i + 1) + '°</td><td>' + eur(v) + '</td></tr>'; }).join('') + '</tbody></table></details>';
      show(root, big('NASpI lorda iniziale', eur(r.importoIniziale) + ' / mese') + rows([['Durata', r.durataSettimane + ' settimane (circa ' + r.mesi + ' mesi)'], ['Riduzione 3% al mese da', val(root, 'over55') ? '8° mese' : '6° mese'], ['Totale lordo stimato', eur(r.totale), true]]) + tab +
        '<p class="res-note">Valori 2026: soglia 1.456,72 € e massimale 1.584,70 € (circolare INPS n. 4/2026).</p>');
      return true;
    };
  };

  /* ---- Fisco e diritto ---- */
  T.iva = function (root) {
    return function () {
      var v = num(root, 'importo'), al = +val(root, 'aliquota'), modo = val(root, 'modo');
      if (!(v >= 0) || isNaN(v)) return err(root, 'Inserisci un importo.');
      var r = modo === 'scorporo' ? C.scorporoIva(v, al) : C.iva(v, al);
      show(root, big(modo === 'scorporo' ? 'Imponibile (senza IVA)' : 'Totale IVA inclusa', eur(modo === 'scorporo' ? r.imponibile : r.totale)) + rows([['Imponibile', eur(r.imponibile)], ['IVA al ' + al + '%', eur(r.iva)], ['Totale', eur(r.totale), true]]));
      return true;
    };
  };
  T.scorporo = function (root) {
    return function () {
      var v = num(root, 'importo'), al = +val(root, 'aliquota');
      if (!(v > 0)) return err(root, "Inserisci l'importo IVA inclusa.");
      var r = C.scorporoIva(v, al);
      var tab = '<table class="res-table"><thead><tr><th>Aliquota</th><th>Divisore</th><th>Imponibile</th><th>IVA</th></tr></thead><tbody>' + [22, 10, 5, 4].map(function (a) { var x = C.scorporoIva(v, a); return '<tr' + (a === al ? ' class="strong"' : '') + '><td>' + a + '%</td><td>' + nfp.format(1 + a / 100) + '</td><td>' + eur(x.imponibile) + '</td><td>' + eur(x.iva) + '</td></tr>'; }).join('') + '</tbody></table>';
      show(root, big('Imponibile (senza IVA)', eur(r.imponibile)) + rows([['Importo IVA inclusa', eur(r.totale)], ['Divisore', esc(nfp.format(1 + al / 100))], ['IVA scorporata al ' + al + '%', eur(r.iva)], ['Imponibile', eur(r.imponibile), true]]) +
        '<p class="res-note">Lo stesso importo con le altre aliquote:</p>' + tab);
      return true;
    };
  };
  T.fattavv = function (root) {
    return function () {
      var v = num(root, 'importo'), da = val(root, 'da'), regime = val(root, 'regime');
      if (!(v > 0)) return err(root, "Inserisci l'importo.");
      var esenti = num(root, 'esenti'); if (isNaN(esenti) || esenti < 0) esenti = 0;
      var o = { forfettario: regime === 'forfettario', ritenuta: !!val(root, 'ritenuta'), speseGenerali: !!val(root, 'spese'), speseEsenti: esenti };
      var r = da === 'compenso' ? C.fatturaAvvocato(Object.assign({ compenso: v }, o)) : C.fatturaAvvocatoInversa(Object.assign({ importo: v, da: da }, o));
      var list = [['Compenso', eur(r.compenso)]];
      if (o.speseGenerali) list.push(['Spese generali 15%', eur(r.speseGenerali)]);
      list.push(['Cassa avvocati (CPA) 4%', eur(r.cpa)], ['Imponibile IVA', eur(r.imponibileIva)]);
      if (!o.forfettario) list.push(['IVA 22%', eur(r.iva)]);
      if (r.speseEsenti) list.push(['Spese esenti art. 15', eur(r.speseEsenti)]);
      if (r.bollo) list.push(['Marca da bollo', eur(r.bollo)]);
      list.push(['Totale fattura', eur(r.totale), true]);
      if (r.ritenuta) list.push(["Ritenuta d'acconto 20%", '− ' + eur(r.ritenuta)], ['Netto a pagare', eur(r.netto), true]);
      var head = da === 'compenso' ? big(r.ritenuta ? 'Netto a pagare' : 'Totale fattura', eur(r.ritenuta ? r.netto : r.totale)) : big('Compenso', eur(r.compenso));
      show(root, head + rows(list) + (o.forfettario ? '<p class="res-note">Regime forfettario: operazione senza IVA e senza ritenuta d\'acconto (L. 190/2014). La marca da bollo da 2 € si applica sopra 77,47 €.</p>' : '') +
        '<p class="res-note">Verifica sempre la fattura con il tuo commercialista: il calcolo usa le percentuali standard e non sostituisce una consulenza.</p>');
      return true;
    };
  };
  T.parcella = function (root) {
    var NOMI = { studio: 'Fase di studio', introduttiva: 'Fase introduttiva', istruttoria: 'Fase istruttoria e/o di trattazione', decisionale: 'Fase decisionale', compenso: 'Compenso stragiudiziale' };
    return function () {
      var tipo = val(root, 'tipo'), v = num(root, 'valore'), liv = val(root, 'livello');
      if (!(v > 0)) return err(root, 'Inserisci il valore della causa o della pratica.');
      var fasi = {}; C.FASI.forEach(function (f) { fasi[f] = !!val(root, 'f_' + f); });
      var r = C.parcellaAvvocato({ tipo: tipo, valore: v, livello: liv, fasi: fasi });
      if (r.errore === 'oltre') return err(root, 'Il calcolatore copre valori fino a ' + eur(r.limite) + ' per questa tabella. Oltre si applicano gli aumenti percentuali previsti dal D.M. 55/2014.');
      if (!r.righe.length) return err(root, 'Seleziona almeno una fase.');
      var list = r.righe.map(function (x) { return [NOMI[x.fase], eur(x.importo)]; });
      list.push(['Compenso ' + (liv || 'medio'), eur(r.compenso), true]);
      var html = big('Compenso (' + (liv || 'medio') + ')', eur(r.compenso)) + '<p class="res-note">Scaglione da ' + eur(r.da) + ' a ' + eur(r.a) + '.</p>' + rows(list);
      if (val(root, 'fattura')) {
        var fa = C.fatturaAvvocato({ compenso: r.compenso, ritenuta: !!val(root, 'ritenuta') });
        var fl = [['Spese generali 15%', eur(fa.speseGenerali)], ['Cassa avvocati (CPA) 4%', eur(fa.cpa)], ['IVA 22%', eur(fa.iva)], ['Totale fattura', eur(fa.totale), true]];
        if (fa.ritenuta) fl.push(["Ritenuta d'acconto 20%", '− ' + eur(fa.ritenuta)], ['Netto a pagare', eur(fa.netto), true]);
        html += '<p class="res-note">Fattura in regime ordinario:</p>' + rows(fl);
      }
      show(root, html + '<p class="res-note">Valori del D.M. 55/2014 aggiornati dal D.M. 147/2022. Il compenso concordato per iscritto con il cliente prevale sui parametri: verifica sempre il caso concreto.</p>');
      return true;
    };
  };
  T.proporzione = function (root) {
    return function () {
      var a = numRaw(root, 'a'), b = numRaw(root, 'b'), c = numRaw(root, 'c'), d = numRaw(root, 'd');
      var r = C.proporzione(isNaN(a) ? null : a, isNaN(b) ? null : b, isNaN(c) ? null : c, isNaN(d) ? null : d);
      if (r.errore === 'uno') return err(root, 'Compila tre termini e lascia vuoto quello da trovare.');
      if (r.errore === 'zero') return err(root, 'Con questi valori la proporzione richiede una divisione per zero.');
      var v = { a: a, b: b, c: c, d: d }; v[r.incognita] = r.valore;
      var f = function (x) { return nfp.format(x); };
      show(root, big('Termine incognito (' + r.incognita + ')', esc(f(r.valore))) + '<p class="res-note">' + esc(f(v.a) + ' : ' + f(v.b) + ' = ' + f(v.c) + ' : ' + f(v.d)) + '</p>' +
        rows([['Prodotto dei medi (b × c)', esc(f(v.b * v.c))], ['Prodotto degli estremi (a × d)', esc(f(v.a * v.d))]]));
      return true;
    };
  };
  T.ore = function (root) {
    return function () {
      if (val(root, 'modo') === 'somma') {
        var s = C.sommaOre(String(val(root, 'elenco') || '').split(/\n/));
        if (s.errore) return err(root, 'Controlla la riga ' + s.riga + ': scrivi le durate come 7:30 oppure 7.');
        if (!s.righe) return err(root, 'Scrivi almeno una durata, una per riga.');
        show(root, big('Totale ore', esc(s.ore)) + rows([['Righe sommate', nf0.format(s.righe)], ['Totale in minuti', nf0.format(s.minuti)], ['Totale in ore decimali', esc(nfp.format(s.decimali))]]));
        return true;
      }
      var r = C.oreTraOrari(val(root, 'inizio'), val(root, 'fine'), num(root, 'pausa') || 0);
      if (r.errore === 'orario') return err(root, 'Inserisci orario di inizio e di fine, per esempio 9:00 e 18:00.');
      if (r.errore === 'pausa') return err(root, 'La pausa è più lunga del tempo tra i due orari.');
      show(root, big('Ore lavorate', esc(r.ore)) + rows([['Totale in minuti', nf0.format(r.minuti)], ['Totale in ore decimali', esc(nfp.format(r.decimali))]]) +
        (r.oltreMezzanotte ? '<p class="res-note">Il turno supera la mezzanotte: la fine è stata contata il giorno dopo.</p>' : ''));
      return true;
    };
  };
  T.composto = function (root) {
    return function () {
      var cap = num(root, 'capitale'), tasso = numRaw(root, 'tasso'), anni = numRaw(root, 'anni'), per = +val(root, 'periodi'), vers = num(root, 'versamento');
      if (!(cap >= 0) || isNaN(cap)) cap = 0; if (!(vers >= 0) || isNaN(vers)) vers = 0;
      if (!(cap > 0) && !(vers > 0)) return err(root, 'Inserisci il capitale iniziale o un versamento annuo.');
      if (isNaN(tasso)) return err(root, 'Inserisci il tasso di interesse annuo.');
      if (!(anni >= 1) || anni > 100) return err(root, 'Inserisci un numero di anni tra 1 e 100.');
      var r = C.interesseComposto({ capitale: cap, tasso: tasso, anni: anni, periodi: per, versamento: vers });
      var tab = '<details class="res-details"><summary>Anno per anno</summary><table class="res-table"><thead><tr><th>Anno</th><th>Versato</th><th>Interessi</th><th>Montante</th></tr></thead><tbody>' + r.piano.map(function (p) { return '<tr><td>' + p.anno + '</td><td>' + eur(p.versato) + '</td><td>' + eur(p.interessi) + '</td><td>' + eur(p.montante || p.saldo) + '</td></tr>'; }).join('') + '</tbody></table></details>';
      show(root, big('Montante finale', eur(r.montante)) + rows([['Totale versato', eur(r.versato)], ['Interessi maturati', eur(r.interessi), true], ['Tasso effettivo annuo', esc(nfp.format(r.tassoEffettivo)) + '%']]) + tab +
        '<p class="res-note">Importi lordi, prima delle tasse sui rendimenti e dei costi. Non è una consulenza finanziaria.</p>');
      return true;
    };
  };
  T.interessi = function (root) {
    return function () {
      var cap = num(root, 'capitale'), da = C.parseDate(val(root, 'dal')), a = C.parseDate(val(root, 'al'));
      if (!(cap > 0)) return err(root, 'Inserisci il capitale.');
      if (!da || !a) return err(root, 'Inserisci entrambe le date.');
      if (a <= da) return err(root, 'La data finale deve essere successiva a quella iniziale.');
      if (da < C.parseDate('1990-12-16')) return err(root, 'Il calcolo parte dal 16/12/1990.');
      var r = C.interessiLegali(cap, da, a);
      var tab = '<table class="res-table"><thead><tr><th>Periodo</th><th>Giorni</th><th>Tasso</th><th>Interessi</th></tr></thead><tbody>' + r.periodi.map(function (p) { return '<tr><td>' + p.dal.split('-').reverse().join('/') + ' – ' + p.al.split('-').reverse().join('/') + '</td><td>' + p.giorni + '</td><td>' + nfp.format(p.tasso) + '%</td><td>' + eur(p.interessi) + '</td></tr>'; }).join('') + '</tbody></table>';
      show(root, big('Interessi legali', eur(r.totale)) + rows([['Capitale', eur(cap)], ['Capitale + interessi', eur(r.montante), true]]) + tab);
      return true;
    };
  };
  T.termini = function (root) {
    return function () {
      var d = C.parseDate(val(root, 'data')), g = numRaw(root, 'giorni');
      if (!d) return err(root, 'Inserisci la data di partenza.');
      if (!(g >= 1)) return err(root, 'Inserisci il numero di giorni del termine.');
      var r = C.terminiProcessuali({ data: d, giorni: g, aRitroso: val(root, 'verso') === 'indietro', sospensione: val(root, 'sospensione') });
      show(root, big('Scadenza del termine', esc(df.format(r.scadenza))) + rows([
        ['Data di partenza', esc(df.format(d))], ['Giorni del termine', nf0.format(g) + (val(root, 'verso') === 'indietro' ? ' (a ritroso)' : '')],
        ['Giorni di sospensione feriale saltati', nf0.format(r.giorniSospensione)], ['Data calcolata', esc(df.format(r.calcolata))],
        ['Spostamento per sabato/festivo', r.giorniSpostamento ? nf0.format(r.giorniSpostamento) + ' giorni' : 'Nessuno']]) +
        '<p class="res-note">Verifica sempre il termine sul codice di rito e sulla giurisprudenza aggiornata: lo strumento non sostituisce il parere di un avvocato.</p>');
      return true;
    };
  };
  T.contributo = function (root) {
    function sync() { var ind = val(root, 'indeterminabile'); root.querySelector('[name="valore"]').disabled = ind; root.querySelector('.gdp-wrap').hidden = !ind; }
    root.querySelector('[name="indeterminabile"]').addEventListener('change', sync); sync();
    return function () {
      var ind = val(root, 'indeterminabile'), v = num(root, 'valore');
      if (!ind && !(v > 0)) return err(root, 'Inserisci il valore della causa oppure seleziona "valore indeterminabile".');
      var r = C.contributoUnificato({ valore: v, indeterminabile: ind, giudiceDiPace: val(root, 'gdp'), grado: val(root, 'grado') });
      show(root, big('Contributo unificato', eur(r.importo)) + rows([['Importo base (primo grado)', eur(r.base)], ['Grado di giudizio', { primo: 'Primo grado', appello: 'Appello (+50%)', cassazione: 'Cassazione (×2)' }[val(root, 'grado')]]]) +
        '<p class="res-note">Scaglioni dell\'art. 13, comma 1, DPR 115/2002 per il processo civile. Procedimenti speciali, lavoro, famiglia, tributario e amministrativo hanno regole proprie.</p>');
      return true;
    };
  };

  /* ---- Date e matematica ---- */
  T.giorni = function (root) {
    return function () {
      var a = C.parseDate(val(root, 'da')), b = C.parseDate(val(root, 'a'));
      if (!a || !b) return err(root, 'Inserisci entrambe le date.');
      var r = C.giorniTraDate(a, b, val(root, 'inclusivo'));
      show(root, big('Giorni tra le due date', nf0.format(Math.abs(r.giorni)) + ' giorni') + rows([
        ['In settimane', nf0.format(r.settimane) + ' settimane e ' + r.giorniResto + ' giorni'], ['In anni, mesi e giorni', r.anni + ' anni, ' + r.mesi + ' mesi, ' + r.giorniAMG + ' giorni'],
        ['Giorni lavorativi (lun–ven, festivi esclusi)', nf0.format(r.lavorativi)]]));
      return true;
    };
  };
  T.percentuale = function (root) {
    return function () {
      var modo = val(root, 'modo'), a = num(root, 'a'), b = num(root, 'b'), r, label, f, A, B;
      if (isNaN(a) || isNaN(b)) return err(root, 'Inserisci entrambi i valori.');
      A = nfp.format(a); B = nfp.format(b);
      if (modo === 'di') { r = C.percentDi(a, b); label = 'Il ' + A + '% di ' + B; f = nfp.format(r); }
      else if (modo === 'quale') { r = C.qualePercentuale(a, b); label = A + ' rispetto a ' + B; f = nfp.format(r) + '%'; }
      else if (modo === 'tot') { r = b * 100 / a; label = B + ' è il ' + A + '% di'; f = nfp.format(r); }
      else if (modo === 'var') { r = C.variazione(a, b); label = 'Variazione da ' + A + ' a ' + B; f = (r > 0 ? '+' : '') + nfp.format(r) + '%'; }
      else if (modo === 'piu') { r = b * (1 + a / 100); label = B + ' + ' + A + '%'; f = nfp.format(r); }
      else { r = b * (1 - a / 100); label = B + ' − ' + A + '%'; f = nfp.format(r); }
      if (!isFinite(r)) return err(root, 'Il calcolo non è possibile con un valore pari a zero.');
      show(root, big(label, f));
      return true;
    };
  };
  T.sconto = function (root) {
    return function () {
      var p = num(root, 'prezzo'), s = num(root, 'sconto'), s2 = num(root, 'sconto2');
      if (!(p > 0)) return err(root, 'Inserisci il prezzo di partenza.');
      if (!(s >= 0 && s <= 100)) return err(root, 'Lo sconto va da 0 a 100%.');
      if (!isNaN(s2) && !(s2 >= 0 && s2 <= 100)) return err(root, 'Il secondo sconto va da 0 a 100%.');
      var r = C.sconto(p, s), list = [['Prezzo iniziale', eur(p)], ['Sconto ' + nfp.format(s) + '%', '− ' + eur(r.risparmio)]];
      var fin = r.finale;
      if (s2 > 0) { var r2x = C.sconto(fin, s2); list.push(['Prezzo dopo il primo sconto', eur(fin)], ['Ulteriore sconto ' + nfp.format(s2) + '%', '− ' + eur(r2x.risparmio)]); fin = r2x.finale; }
      list.push(['Prezzo finale', eur(fin), true], ['Risparmio totale', eur(p - fin) + ' (' + nfp.format((p - fin) / p * 100) + '%)']);
      show(root, big('Prezzo scontato', eur(fin)) + rows(list));
      return true;
    };
  };

  /* ---- Batch 6 ---- */
  T.eta = function (root) {
    return function () {
      var n = C.parseDate(val(root, 'nascita')); if (!n) return err(root, 'Inserisci la data di nascita.');
      var rs = val(root, 'rif'), now = new Date(), r = rs ? C.parseDate(rs) : new Date(now.getFullYear(), now.getMonth(), now.getDate());
      var e = C.eta(n, r); if (e.errore) return err(root, 'La data di nascita è successiva alla data di riferimento.');
      show(root, big('Età', e.anni + ' anni') + rows([['Età esatta', e.anni + ' anni, ' + e.mesi + ' mesi e ' + e.giorni + ' giorni', true],
        ['In mesi', nf0.format(e.totaleMesi) + ' mesi'], ['In settimane', nf0.format(e.totaleSettimane) + ' settimane'], ['In giorni', nf0.format(e.totaleGiorni) + ' giorni'],
        ['Prossimo compleanno', esc(df.format(e.prossimo))], ['Giorni al compleanno', nf0.format(e.giorniAlCompleanno)]]));
      return true;
    };
  };
  function righeVP(root) {
    var txt = val(root, 'elenco') || '', out = [];
    txt.split(/\n/).forEach(function (l) {
      var m = l.trim().replace(/\s+/g, ' ').split(/[ ;\t]+/); if (m.length < 2) return;
      var v = parseFloat(m[0].replace(',', '.')), w = parseFloat(m[1].replace(',', '.'));
      if (isFinite(v) && isFinite(w)) out.push({ v: v, w: w });
    });
    return out;
  }
  T.mediapond = function (root) {
    return function () {
      var list = righeVP(root); var r = C.mediaPonderata(list);
      if (r.errore) return err(root, 'Scrivi una riga per ogni valore: valore e peso separati da uno spazio, es. 28 6.');
      show(root, big('Media ponderata', esc(nfp.format(Math.round(r.media * 100) / 100))) + rows([['Valori inseriti', nf0.format(r.n)], ['Somma dei pesi', esc(nfp.format(r.sommaPesi))],
        ['Somma valore × peso', esc(nfp.format(r.sommaProdotti))], ['Media aritmetica semplice', esc(nfp.format(Math.round(r.mediaAritmetica * 100) / 100))]]));
      return true;
    };
  };
  T.laurea = function (root) {
    return function () {
      var media = num(root, 'media'), list = righeVP(root), punti = num(root, 'punti'), from = 'media inserita';
      if (list.length) { var mp = C.mediaPonderata(list); if (!mp.errore) { media = mp.media; from = 'media ponderata di ' + mp.n + ' esami, ' + nfp.format(mp.sommaPesi) + ' CFU'; } }
      if (!(media >= 18 && media <= 30)) return err(root, 'Inserisci una media tra 18 e 30, oppure l\u2019elenco degli esami con voto e CFU.');
      var r = C.votoLaurea(media, isNaN(punti) ? 0 : punti);
      show(root, big('Voto di laurea stimato', r.finale + '/110') + rows([['Media usata', esc(nfp.format(Math.round(media * 100) / 100)) + ' (' + esc(from) + ')'],
        ['Base di partenza (media × 110 ÷ 30)', esc(nfp.format(r.base))], ['Punti della commissione', esc(nfp.format(isNaN(punti) ? 0 : punti))], ['Voto finale stimato', r.finale + '/110', true]]) +
        (r.oltre110 ? '<p class="res-note">Il totale supera 110: la lode la decide la commissione, di solito all\u2019unanimità.</p>' : '') +
        '<p class="res-note">Ogni ateneo ha il suo regolamento per i punti e gli arrotondamenti: verifica quello del tuo corso.</p>');
      return true;
    };
  };
  T.area = function (root) {
    return function () {
      var f = val(root, 'forma'), a = num(root, 'a'), b = num(root, 'b'), c = num(root, 'c');
      var need = { rettangolo: [a, b], quadrato: [a], triangolo: [a, b], cerchio: [a], trapezio: [a, b, c] }[f] || [];
      if (!need.length || need.some(function (x) { return !(x > 0); })) return err(root, 'Inserisci tutte le misure richieste per la figura, in metri.');
      var mq = C.area(f, a, b, c);
      show(root, big('Superficie', esc(nfp.format(Math.round(mq * 100) / 100)) + ' m²') + rows([['In ettari', esc(nfp.format(C.mqInEttari(mq)))], ['In centimetri quadrati', esc(nf0.format(Math.round(mq * 10000)))]]));
      return true;
    };
  };
  T.ritenuta = function (root) {
    return function () {
      var tipo = val(root, 'tipo'), c = num(root, 'compenso');
      if (!(c > 0)) return err(root, 'Inserisci il compenso.');
      var r = C.ritenutaAcconto({ tipo: tipo, compenso: c, rivalsa: !!val(root, 'rivalsa'), iva: !val(root, 'noiva'), daNetto: !!val(root, 'danetto') });
      var list = tipo === 'occasionale'
        ? [['Compenso lordo', eur(r.compenso)], ["Ritenuta d'acconto 20%", '− ' + eur(r.ritenuta)], ['Netto da pagare', eur(r.netto), true]]
        : [['Compenso', eur(r.compenso)], ['Rivalsa INPS 4%', eur(r.rivalsa)], ['Imponibile', eur(r.imponibile)], ['IVA 22%', eur(r.iva)], ['Totale fattura', eur(r.totale)], ["Ritenuta d'acconto 20% sull'imponibile", '− ' + eur(r.ritenuta)], ['Netto da pagare', eur(r.netto), true]];
      show(root, big('Ritenuta d\u2019acconto', eur(r.ritenuta)) + rows(list) + (r.bollo ? '<p class="res-note">Senza IVA e oltre 77,47 € serve la marca da bollo da 2 €.</p>' : '') +
        '<p class="res-note">Chi paga versa la ritenuta con F24 (codice tributo 1040) entro il 16 del mese successivo. I forfettari non subiscono ritenuta.</p>');
      return true;
    };
  };

  /* ---- generic wiring ---- */
  function init() {
    var base = document.documentElement.dataset.base || './';
    document.querySelectorAll('[data-tool]').forEach(function (root) {
      var name = root.dataset.tool; if (!T[name]) return;
      var run = T[name](root, base);
      var form = root.querySelector('form');
      if (!form) return;
      form.addEventListener('submit', function (e) { e.preventDefault(); var ok = run(); if (ok) saveState(root); });
      var reset = root.querySelector('.btn-reset');
      if (reset) reset.addEventListener('click', function () { form.reset(); var out = $(root, '.result'); out.hidden = true; out.innerHTML = ''; history.replaceState(null, '', location.pathname); form.dispatchEvent(new Event('reset-done')); });
      var copy = root.querySelector('.btn-copy');
      if (copy) copy.addEventListener('click', function () {
        var out = $(root, '.result'); if (out.hidden) return;
        navigator.clipboard && navigator.clipboard.writeText(out.innerText.trim()).then(function () { copy.textContent = 'Copiato!'; setTimeout(function () { copy.textContent = 'Copia risultato'; }, 1500); });
      });
      var share = root.querySelector('.btn-share');
      if (share) share.addEventListener('click', function () {
        navigator.clipboard && navigator.clipboard.writeText(location.href).then(function () { share.textContent = 'Link copiato!'; setTimeout(function () { share.textContent = 'Condividi'; }, 1500); });
      });
      if (loadState(root)) setTimeout(function () { run() && 0; }, 0);
      root.querySelectorAll('.example-btn').forEach(function (b) {
        b.addEventListener('click', function () {
          var data = JSON.parse(b.dataset.example);
          Object.keys(data).forEach(function (k) { var el = root.querySelector('[name="' + k + '"]'); if (!el) return; if (el.type === 'checkbox') el.checked = !!data[k]; else if (el.type === 'radio') { var rr = root.querySelector('[name="' + k + '"][value="' + data[k] + '"]'); if (rr) rr.checked = true; } else el.value = data[k]; });
          form.requestSubmit();
        });
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
