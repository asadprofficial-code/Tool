/* calc-core.js — pure calculation functions (no DOM). Used by every tool page and by the tests. */
(function (root) {
  'use strict';
  var C = {};

  /* ---------- helpers ---------- */
  function r2(x) { return Math.round((x + Number.EPSILON) * 100) / 100; }
  C.r2 = r2;
  function toUTC(d) { return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()); }
  C.parseDate = function (s) { // "YYYY-MM-DD" -> local Date (no TZ shift)
    if (!s) return null;
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
    if (!m) return null;
    var d = new Date(+m[1], +m[2] - 1, +m[3]);
    return (d.getMonth() === +m[2] - 1) ? d : null;
  };
  C.fmtISO = function (d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  };
  C.daysBetween = function (a, b) { return Math.round((toUTC(b) - toUTC(a)) / 86400000); };
  C.addDays = function (d, n) { var x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() + n); return x; };

  /* ---------- Italian public holidays ---------- */
  function easter(y) { // Anonymous Gregorian algorithm
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4,
      f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30,
      i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451),
      month = Math.floor((h + l - 7 * m + 114) / 31), day = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, month - 1, day);
  }
  C.easter = easter;
  C.isHoliday = function (d) {
    var y = d.getFullYear(), md = (d.getMonth() + 1) * 100 + d.getDate();
    var fixed = [101, 106, 425, 501, 602, 815, 1101, 1208, 1225, 1226];
    if (y >= 2026) fixed.push(1004); // L. 151/2025: San Francesco d'Assisi
    if (fixed.indexOf(md) >= 0) return true;
    var em = C.addDays(easter(y), 1); // Lunedì dell'Angelo
    return toUTC(em) === toUTC(d);
  };
  C.isWorkingDay = function (d) { var w = d.getDay(); return w !== 0 && w !== 6 && !C.isHoliday(d); };

  /* ---------- Giorni tra due date ---------- */
  C.giorniTraDate = function (a, b, includiFine) {
    var sign = 1;
    if (toUTC(b) < toUTC(a)) { var t = a; a = b; b = t; sign = -1; }
    var giorni = C.daysBetween(a, b) + (includiFine ? 1 : 0);
    var lav = 0, x = new Date(a.getFullYear(), a.getMonth(), a.getDate());
    var end = includiFine ? b : C.addDays(b, -1);
    while (toUTC(x) <= toUTC(end)) { if (C.isWorkingDay(x)) lav++; x = C.addDays(x, 1); }
    // anni / mesi / giorni
    var y = b.getFullYear() - a.getFullYear(), m = b.getMonth() - a.getMonth(), dd = b.getDate() - a.getDate();
    if (dd < 0) { m--; dd += new Date(b.getFullYear(), b.getMonth(), 0).getDate(); }
    if (m < 0) { y--; m += 12; }
    return { giorni: giorni * sign, settimane: Math.floor(giorni / 7), giorniResto: giorni % 7, anni: y, mesi: m, giorniAMG: dd, lavorativi: lav };
  };

  /* ---------- Percentuale & sconto ---------- */
  C.percentDi = function (p, n) { return n * p / 100; };
  C.qualePercentuale = function (x, n) { return n === 0 ? NaN : x / n * 100; };
  C.variazione = function (da, a) { return da === 0 ? NaN : (a - da) / Math.abs(da) * 100; };
  C.sconto = function (prezzo, perc) { var s = prezzo * perc / 100; return { risparmio: r2(s), finale: r2(prezzo - s) }; };
  C.scontoInverso = function (prezzo, finale) { return prezzo === 0 ? NaN : (prezzo - finale) / prezzo * 100; };

  /* ---------- IVA ---------- */
  // Proporzione a : b = c : d, con un termine incognito (null).
  C.proporzione = function (a, b, c, d) {
    var n = [a, b, c, d].filter(function (x) { return x === null || isNaN(x); }).length;
    if (n !== 1) return { errore: 'uno' };
    if (a === null || isNaN(a)) return d === 0 ? { errore: 'zero' } : { incognita: 'a', valore: b * c / d };
    if (b === null || isNaN(b)) return c === 0 ? { errore: 'zero' } : { incognita: 'b', valore: a * d / c };
    if (c === null || isNaN(c)) return b === 0 ? { errore: 'zero' } : { incognita: 'c', valore: a * d / b };
    return a === 0 ? { errore: 'zero' } : { incognita: 'd', valore: b * c / a };
  };
  // Ore: "hh:mm" in minuti e ritorno; differenza tra due orari anche oltre la mezzanotte.
  C.minuti = function (s) {
    var m = String(s || '').trim().match(/^(-)?(\d{1,4})(?:[:.,h](\d{1,2}))?$/);
    if (!m) return NaN; var mm = m[3] ? +m[3] : 0; if (mm > 59) return NaN;
    var t = +m[2] * 60 + mm; return m[1] ? -t : t;
  };
  C.hhmm = function (min) { var neg = min < 0; min = Math.abs(Math.round(min)); return (neg ? '-' : '') + Math.floor(min / 60) + ':' + String(min % 60).padStart(2, '0'); };
  C.oreTraOrari = function (inizio, fine, pausa) {
    var a = C.minuti(inizio), b = C.minuti(fine), p = +pausa || 0;
    if (isNaN(a) || isNaN(b)) return { errore: 'orario' };
    var diff = b - a; if (diff < 0) diff += 1440;
    var netto = diff - p; if (netto < 0) return { errore: 'pausa' };
    return { minuti: netto, ore: C.hhmm(netto), decimali: r2(netto / 60), oltreMezzanotte: b < a };
  };
  C.sommaOre = function (righe) {
    var tot = 0, n = 0;
    for (var i = 0; i < righe.length; i++) { var r = String(righe[i]).trim(); if (!r) continue; var m = C.minuti(r); if (isNaN(m)) return { errore: 'riga', riga: i + 1 }; tot += m; n++; }
    return { minuti: tot, ore: C.hhmm(tot), decimali: r2(tot / 60), righe: n };
  };
  // Interesse composto: capitale C, tasso annuo r, anni t, n capitalizzazioni l'anno, versamento a fine anno A.
  C.interesseComposto = function (o) {
    var C0 = +o.capitale || 0, r = (+o.tasso || 0) / 100, t = Math.max(0, Math.floor(+o.anni || 0)), n = +o.periodi || 1, A = +o.versamento || 0;
    var f = Math.pow(1 + r / n, n), saldo = C0, versato = C0, piano = [];
    for (var y = 1; y <= t; y++) { saldo = saldo * f + A; versato += A; piano.push({ anno: y, saldo: r2(saldo), versato: r2(versato), interessi: r2(saldo - versato) }); }
    return { montante: r2(saldo), versato: r2(versato), interessi: r2(saldo - versato), tassoEffettivo: r2((f - 1) * 10000) / 100, piano: piano };
  };
  C.iva = function (imponibile, aliquota) { var i = imponibile * aliquota / 100; return { imponibile: r2(imponibile), iva: r2(i), totale: r2(imponibile + i) }; };
  C.scorporoIva = function (totale, aliquota) { var imp = totale / (1 + aliquota / 100); return { imponibile: r2(imp), iva: r2(totale - imp), totale: r2(totale) }; };
  // Fattura avvocato: compenso + spese generali (di norma 15%, art. 2 DM 55/2014) + CPA 4% (Cassa Forense)
  // + IVA 22% su compenso, spese generali e CPA; ritenuta 20% su compenso + spese generali (art. 25 DPR 600/1973).
  // Regime forfettario: niente IVA e niente ritenuta; marca da bollo 2 euro se l'importo supera 77,47 euro.
  C.fatturaAvvocato = function (o) {
    var comp = +o.compenso || 0, sgp = o.speseGenerali === false ? 0 : (o.percSpese == null ? 15 : +o.percSpese);
    var forf = !!o.forfettario, esenti = +o.speseEsenti || 0;
    var sg = comp * sgp / 100, base = comp + sg, cpa = base * 0.04, impIva = base + cpa;
    var iva = forf ? 0 : impIva * 0.22;
    var bollo = forf && o.bollo !== false && impIva > 77.47 ? 2 : 0;
    var totale = impIva + iva + esenti + bollo;
    var ritenuta = !forf && o.ritenuta ? base * 0.20 : 0;
    return { compenso: r2(comp), speseGenerali: r2(sg), cpa: r2(cpa), imponibileIva: r2(impIva), iva: r2(iva), speseEsenti: r2(esenti),
      bollo: bollo, totale: r2(totale), ritenuta: r2(ritenuta), netto: r2(totale - ritenuta) };
  };
  // Parametri forensi: valori medi del D.M. 55/2014 aggiornati dal D.M. 147/2022 (in vigore dal 23 ottobre 2022).
  // Minimi e massimi: valore medio meno o più il 50% (art. 4, comma 1, come modificato dal D.M. 147/2022).
  C.PARAMETRI = {
    tribunale: { limiti: [1100, 5200, 26000, 52000, 260000, 520000], fasi: {
      studio: [131, 425, 919, 1701, 2552, 3544], introduttiva: [131, 425, 777, 1204, 1628, 2338],
      istruttoria: [200, 851, 1680, 1806, 5670, 10411], decisionale: [200, 851, 1701, 2905, 4253, 6164] } },
    gdp: { limiti: [1100, 5200, 26000], fasi: {
      studio: [68, 236, 425], introduttiva: [68, 252, 352], istruttoria: [68, 352, 567], decisionale: [142, 425, 746] } },
    stragiudiziale: { limiti: [1100, 5200, 26000, 52000, 260000, 520000], unico: [284, 1276, 1985, 2410, 4536, 6164] }
  };
  C.FASI = ['studio', 'introduttiva', 'istruttoria', 'decisionale'];
  C.scaglione = function (tipo, valore) {
    var lim = C.PARAMETRI[tipo].limiti;
    for (var i = 0; i < lim.length; i++) if (valore <= lim[i]) return i;
    return -1;
  };
  C.parcellaAvvocato = function (o) {
    var t = C.PARAMETRI[o.tipo], v = +o.valore, i = C.scaglione(o.tipo, v);
    if (!t || !(v > 0)) return { errore: 'valore' };
    if (i < 0) return { errore: 'oltre', limite: t.limiti[t.limiti.length - 1] };
    var k = o.livello === 'minimo' ? 0.5 : o.livello === 'massimo' ? 1.5 : 1;
    var righe = [];
    if (t.unico) righe.push({ fase: 'compenso', medio: t.unico[i], importo: r2(t.unico[i] * k) });
    else C.FASI.forEach(function (f) { if (!o.fasi || o.fasi[f] !== false) righe.push({ fase: f, medio: t.fasi[f][i], importo: r2(t.fasi[f][i] * k) }); });
    var tot = 0; righe.forEach(function (r) { tot += r.importo; });
    return { scaglione: i, da: i === 0 ? 0.01 : t.limiti[i - 1] + 0.01, a: t.limiti[i], righe: righe, compenso: r2(tot) };
  };
  // Calcolo inverso: dal totale fattura o dal netto a pagare ricava il compenso.
  C.fatturaAvvocatoInversa = function (o) {
    var target = +o.importo || 0, sgp = o.speseGenerali === false ? 0 : (o.percSpese == null ? 15 : +o.percSpese);
    var forf = !!o.forfettario, esenti = +o.speseEsenti || 0;
    var k = (1 + sgp / 100) * 1.04 * (forf ? 1 : 1.22);
    var rit = !forf && o.ritenuta && o.da === 'netto' ? 0.20 * (1 + sgp / 100) : 0;
    var calc = function (bollo) { return (target - esenti - bollo) / (k - rit); };
    var comp = calc(0);
    if (forf && o.bollo !== false && comp * (1 + sgp / 100) * 1.04 > 77.47) comp = calc(2);
    return C.fatturaAvvocato({ compenso: comp, speseGenerali: o.speseGenerali, percSpese: o.percSpese, forfettario: forf, ritenuta: o.ritenuta, speseEsenti: esenti, bollo: o.bollo });
  };

  /* ---------- IRPEF per anno d'imposta ---------- */
  C.IRPEF_2026 = [[28000, 0.23], [50000, 0.33], [Infinity, 0.43]]; // L. 199/2025 art.1 c.3
  // 2027: aggiungere qui gli scaglioni solo quando la Legge di Bilancio 2027 è pubblicata in Gazzetta Ufficiale,
  // poi cambiare C.ANNO_FISCALE in 2027. Fino ad allora il calcolatore resta sulle regole 2026.
  C.IRPEF_PER_ANNO = { 2026: C.IRPEF_2026 };
  C.ANNO_FISCALE = 2026;
  C.irpefLorda = function (r, anno) {
    var tab = C.IRPEF_PER_ANNO[anno || C.ANNO_FISCALE] || C.IRPEF_2026;
    var tax = 0, prev = 0;
    for (var i = 0; i < tab.length; i++) {
      var lim = tab[i][0], rate = tab[i][1];
      if (r > prev) tax += (Math.min(r, lim) - prev) * rate;
      prev = lim;
    }
    return tax;
  };
  // art. 13 c.1 TUIR (lavoro dipendente), anno intero
  C.detrazioneLavoro = function (r, indeterminato) {
    var d;
    if (r <= 15000) { d = 1955; var min = indeterminato === false ? 690 : 1380; if (d < min) d = min; }
    else if (r <= 28000) d = 1910 + 1190 * (28000 - r) / 13000;
    else if (r <= 50000) d = 1910 * (50000 - r) / 22000;
    else d = 0;
    if (r > 25000 && r <= 35000) d += 65;
    return d;
  };
  // art. 13 c.3 TUIR (pensione), anno intero
  C.detrazionePensione = function (r) {
    if (r <= 8500) return 1955;
    if (r <= 28000) return 700 + 1255 * (28000 - r) / 19500;
    if (r <= 50000) return 700 * (50000 - r) / 22000;
    return 0;
  };
  // L. 207/2024 art.1 c.4 (somma non imponibile) e c.6 (ulteriore detrazione)
  C.sommaEsente = function (redditoComplessivo, redditoLavoro) {
    if (redditoComplessivo > 20000) return 0;
    var p = redditoLavoro <= 8500 ? 0.071 : (redditoLavoro <= 15000 ? 0.053 : 0.048);
    return redditoLavoro * p;
  };
  C.ulterioreDetrazione = function (r) {
    if (r <= 20000 || r >= 40000) return 0;
    if (r <= 32000) return 1000;
    return 1000 * (40000 - r) / 8000;
  };

  /* Stipendio netto (stima annua) */
  C.SOGLIA_IVS_AGG = 56224;
  C.stipendioNetto = function (o) {
    var ral = +o.ral, mens = +o.mensilita || 13, inps = (o.inps == null ? 9.19 : +o.inps) / 100;
    var addReg = (o.addReg == null ? 1.73 : +o.addReg) / 100, addCom = (o.addCom == null ? 0.8 : +o.addCom) / 100;
    var aggiuntivo = Math.max(0, ral - C.SOGLIA_IVS_AGG) * 0.01; // +1% oltre 56.224 € (circ. INPS 6/2026)
    var contributi = ral * inps + aggiuntivo;
    var imponibile = ral - contributi;
    var lorda = C.irpefLorda(imponibile);
    var detr = C.detrazioneLavoro(imponibile, o.indeterminato !== false);
    var ult = C.ulterioreDetrazione(imponibile);
    var netta = Math.max(0, lorda - detr - ult);
    var trattIntegr = (imponibile <= 15000 && lorda > detr - 75) ? 1200 : 0;
    var somma = C.sommaEsente(imponibile, imponibile);
    var addiz = imponibile * (addReg + addCom);
    var nettoAnnuo = imponibile - netta - addiz + somma + trattIntegr;
    return {
      contributi: r2(contributi), contributoAggiuntivo: r2(aggiuntivo), imponibile: r2(imponibile), irpefLorda: r2(lorda), detrazioni: r2(detr),
      ulterioreDetrazione: r2(ult), irpefNetta: r2(netta), addizionali: r2(addiz), sommaEsente: r2(somma),
      trattamentoIntegrativo: trattIntegr, nettoAnnuo: r2(nettoAnnuo), nettoMensile: r2(nettoAnnuo / mens)
    };
  };

  /* Pensione netta (stima annua, 13 mensilità) */
  C.pensioneNetta = function (o) {
    var lordo = +o.lordoAnnuo;
    var addReg = (o.addReg == null ? 1.73 : +o.addReg) / 100, addCom = (o.addCom == null ? 0.8 : +o.addCom) / 100;
    var lorda = C.irpefLorda(lordo), detr = C.detrazionePensione(lordo);
    var netta = Math.max(0, lorda - detr);
    var addiz = lordo <= 8500 ? 0 : lordo * (addReg + addCom);
    var netto = lordo - netta - addiz;
    return { irpefLorda: r2(lorda), detrazioni: r2(detr), irpefNetta: r2(netta), addizionali: r2(addiz), nettoAnnuo: r2(netto), nettoMensile: r2(netto / 13) };
  };

  /* ---------- TFR (art. 2120 c.c.) ---------- */
  C.tfr = function (o) {
    var ral = +o.ral, anni = Math.max(0, Math.floor(+o.anni)), riv = (+o.rivalutazione || 0) / 100;
    var quota = ral / 13.5 - ral * 0.005; // quota annua al netto dello 0,50% (L. 297/1982)
    var fondo = 0, quote = 0, rivTot = 0;
    for (var i = 0; i < anni; i++) {
      var rv = fondo * riv; rivTot += rv; fondo += rv + quota; quote += quota;
    }
    return { quotaAnnua: r2(quota), quoteAccantonate: r2(quote), rivalutazione: r2(rivTot), tfrLordo: r2(fondo) };
  };

  /* ---------- Tredicesima ---------- */
  C.tredicesima = function (lordoMensile, mesi) { mesi = Math.min(12, Math.max(0, +mesi)); return r2(lordoMensile * mesi / 12); };

  /* ---------- NASpI 2026 (circ. INPS 4/2026) ---------- */
  C.NASPI = { soglia: 1456.72, massimo: 1584.70 };
  C.naspi = function (o) {
    var rm = +o.retribuzioneMedia, sett = Math.max(0, Math.floor(+o.settimane || 0));
    var base = rm <= C.NASPI.soglia ? rm * 0.75 : C.NASPI.soglia * 0.75 + (rm - C.NASPI.soglia) * 0.25;
    base = Math.min(base, C.NASPI.massimo);
    var durataSett = Math.min(104, Math.floor(sett / 2));
    var mesi = Math.ceil(durataSett * 7 / 30.4375 - 0.1); // mesi di calendario coperti
    var inizio = o.over55 ? 8 : 6, piano = [], imp = base, tot = 0;
    for (var m = 1; m <= mesi; m++) {
      if (m >= inizio) imp = imp * 0.97;
      piano.push(r2(imp)); tot += imp;
    }
    return { importoIniziale: r2(base), durataSettimane: durataSett, mesi: mesi, piano: piano, totale: r2(tot) };
  };

  /* ---------- Interessi legali ---------- */
  C.TASSI_LEGALI = [ // [data inizio, tasso %]
    ['1990-12-16', 10], ['1997-01-01', 5], ['1999-01-01', 2.5], ['2001-01-01', 3.5], ['2002-01-01', 3], ['2004-01-01', 2.5],
    ['2008-01-01', 3], ['2010-01-01', 1], ['2011-01-01', 1.5], ['2012-01-01', 2.5], ['2014-01-01', 1], ['2015-01-01', 0.5],
    ['2016-01-01', 0.2], ['2017-01-01', 0.1], ['2018-01-01', 0.3], ['2019-01-01', 0.8], ['2020-01-01', 0.05], ['2021-01-01', 0.01],
    ['2022-01-01', 1.25], ['2023-01-01', 5], ['2024-01-01', 2.5], ['2025-01-01', 2], ['2026-01-01', 1.6], ['2027-01-01', 3.4] // D.M. MEF 14/12/2026, G.U. 291/2026
  ];
  C.interessiLegali = function (capitale, da, a) {
    var periodi = [], tot = 0;
    if (toUTC(a) <= toUTC(da)) return { periodi: periodi, totale: 0 };
    var T = C.TASSI_LEGALI;
    for (var i = 0; i < T.length; i++) {
      var s = C.parseDate(T[i][0]), e = i + 1 < T.length ? C.parseDate(T[i + 1][0]) : null;
      var ps = toUTC(da) > toUTC(s) ? da : s, pe = e && toUTC(e) < toUTC(a) ? e : a;
      if (toUTC(pe) <= toUTC(ps)) continue;
      var gg = C.daysBetween(ps, pe), int = capitale * T[i][1] / 100 * gg / 365;
      tot += int;
      periodi.push({ dal: C.fmtISO(ps), al: C.fmtISO(C.addDays(pe, -1)), giorni: gg, tasso: T[i][1], interessi: r2(int) });
    }
    return { periodi: periodi, totale: r2(tot), montante: r2(capitale + tot) };
  };

  /* ---------- Termini processuali ---------- */
  // sospensione feriale 1-31 agosto (L. 742/1969); scadenza festiva o di sabato prorogata (art. 155 c.p.c.)
  function inAgosto(d) { return d.getMonth() === 7; }
  C.terminiProcessuali = function (o) {
    var start = o.data, n = Math.max(0, Math.floor(+o.giorni)), dir = o.aRitroso ? -1 : 1, sosp = !!o.sospensione;
    var d = new Date(start.getFullYear(), start.getMonth(), start.getDate()), contati = 0, saltati = 0;
    while (contati < n) {
      d = C.addDays(d, dir);
      if (sosp && inAgosto(d)) { saltati++; continue; }
      contati++;
    }
    var calcolata = d, spost = 0;
    var festivo = function (x) { return x.getDay() === 0 || x.getDay() === 6 || C.isHoliday(x); };
    while (festivo(d)) { d = C.addDays(d, dir); spost++; }
    return { calcolata: calcolata, scadenza: d, giorniSospensione: saltati, giorniSpostamento: spost };
  };

  /* ---------- Contributo unificato (art. 13 c.1 DPR 115/2002) ---------- */
  C.CU_SCAGLIONI = [[1100, 43], [5200, 98], [26000, 237], [52000, 518], [260000, 759], [520000, 1214], [Infinity, 1686]];
  C.contributoUnificato = function (o) {
    var base;
    if (o.indeterminabile) base = o.giudiceDiPace ? 237 : 518;
    else { var v = +o.valore; for (var i = 0; i < C.CU_SCAGLIONI.length; i++) { if (v <= C.CU_SCAGLIONI[i][0]) { base = C.CU_SCAGLIONI[i][1]; break; } } }
    var molt = o.grado === 'appello' ? 1.5 : (o.grado === 'cassazione' ? 2 : 1);
    return { base: base, importo: r2(base * molt) };
  };

  /* ---------- Codice fiscale ---------- */
  var MESI = 'ABCDEHLMPRST';
  var ODD = { 0: 1, 1: 0, 2: 5, 3: 7, 4: 9, 5: 13, 6: 15, 7: 17, 8: 19, 9: 21, A: 1, B: 0, C: 5, D: 7, E: 9, F: 13, G: 15, H: 17, I: 19, J: 21, K: 2, L: 4, M: 18, N: 20, O: 11, P: 3, Q: 6, R: 8, S: 12, T: 14, U: 16, V: 10, W: 22, X: 25, Y: 24, Z: 23 };
  var OMOCODIA = 'LMNPQRSTUV', OMO_POS = [6, 7, 9, 10, 12, 13, 14];
  function norm(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toUpperCase().replace(/[^A-Z]/g, ''); }
  C.normName = norm;
  function cons(s) { return s.replace(/[AEIOU]/g, ''); }
  function voc(s) { return s.replace(/[^AEIOU]/g, ''); }
  C.cfCognome = function (s) { s = norm(s); return (cons(s) + voc(s) + 'XXX').slice(0, 3); };
  C.cfNome = function (s) { s = norm(s); var c = cons(s); if (c.length >= 4) return c[0] + c[2] + c[3]; return (c + voc(s) + 'XXX').slice(0, 3); };
  C.cfCheck = function (s15) {
    var sum = 0;
    for (var i = 0; i < 15; i++) { var ch = s15[i]; sum += (i % 2 === 0) ? ODD[ch] : (/[0-9]/.test(ch) ? +ch : ch.charCodeAt(0) - 65); }
    return String.fromCharCode(65 + sum % 26);
  };
  C.calcolaCF = function (o) { // {cognome,nome,sesso:'M'|'F',data:Date,belfiore}
    var d = o.data, yy = String(d.getFullYear()).slice(-2), mm = MESI[d.getMonth()];
    var gg = d.getDate() + (o.sesso === 'F' ? 40 : 0);
    var s = C.cfCognome(o.cognome) + C.cfNome(o.nome) + yy + mm + String(gg).padStart(2, '0') + String(o.belfiore).toUpperCase();
    return s + C.cfCheck(s);
  };
  C.deomocodia = function (cf) {
    var a = cf.split('');
    OMO_POS.forEach(function (p) { var k = OMOCODIA.indexOf(a[p]); if (k >= 0) a[p] = String(k); });
    // il carattere di controllo va ricalcolato sul codice base (D.M. 23/12/1976)
    if (a.length === 16) { var s15 = a.slice(0, 15).join(''); return s15 + C.cfCheck(s15); }
    return a.join('');
  };
  C.validaCF = function (cf) {
    cf = String(cf || '').toUpperCase().replace(/\s/g, '');
    if (!/^[A-Z]{6}[0-9LMNPQRSTUV]{2}[ABCDEHLMPRST][0-9LMNPQRSTUV]{2}[A-Z][0-9LMNPQRSTUV]{3}[A-Z]$/.test(cf)) return { valido: false, errore: 'formato' };
    if (C.cfCheck(cf.slice(0, 15)) !== cf[15]) return { valido: false, errore: 'carattere di controllo', atteso: C.cfCheck(cf.slice(0, 15)) };
    var base = C.deomocodia(cf);
    var gg = +base.slice(9, 11);
    if (!((gg >= 1 && gg <= 31) || (gg >= 41 && gg <= 71))) return { valido: false, errore: 'giorno' };
    return { valido: true, omocodico: base !== cf, base: base };
  };
  C.decodificaCF = function (cf, oggi) {
    var v = C.validaCF(cf);
    if (!v.valido) return v;
    var b = v.base, yy = +b.slice(6, 8), mese = MESI.indexOf(b[8]), gg = +b.slice(9, 11), sesso = gg > 40 ? 'F' : 'M';
    if (gg > 40) gg -= 40;
    oggi = oggi || new Date();
    var curYY = oggi.getFullYear() % 100, secolo = yy <= curYY ? 2000 : 1900;
    return { valido: true, omocodico: v.omocodico, sesso: sesso, anno: secolo + yy, annoAlternativo: (secolo === 2000 ? 1900 : 2000) + yy, mese: mese + 1, giorno: gg, belfiore: b.slice(11, 15) };
  };

  /* ---------- Calcolatrice: parser sicuro (no eval) ---------- */
  C.valuta = function (expr) {
    var s = String(expr).replace(/×/g, '*').replace(/÷/g, '/').replace(/,/g, '.').replace(/−/g, '-').replace(/\s+/g, '');
    var pos = 0;
    function peek() { return s[pos]; }
    function num() {
      var st = pos; while (pos < s.length && /[0-9.]/.test(s[pos])) pos++;
      if (st === pos) throw new Error('Espressione non valida');
      var n = parseFloat(s.slice(st, pos)); if (isNaN(n)) throw new Error('Numero non valido'); return n;
    }
    function factor() {
      var c = peek(), v;
      if (c === '-') { pos++; return -factor(); }
      if (c === '+') { pos++; return factor(); }
      if (c === '√') { pos++; v = factor(); if (v < 0) throw new Error('Radice di numero negativo'); return Math.sqrt(v); }
      if (c === '(') { pos++; v = expr0(); if (peek() !== ')') throw new Error('Parentesi mancante'); pos++; }
      else v = num();
      while (peek() === '%' || peek() === '²' || peek() === '^') {
        if (peek() === '%') { pos++; v = v / 100; }
        else if (peek() === '²') { pos++; v = v * v; }
        else { pos++; v = Math.pow(v, factor()); }
      }
      return v;
    }
    function term() {
      var v = factor();
      while (peek() === '*' || peek() === '/') {
        var op = s[pos++], r = factor();
        if (op === '/' && r === 0) throw new Error('Divisione per zero');
        v = op === '*' ? v * r : v / r;
      }
      return v;
    }
    /* like pocket calculators: 50+10% = 55, 50−10% = 45 */
    function expr0() { var v = term(); while (peek() === '+' || peek() === '-') { var op = s[pos++], st = pos, r = term(); if (/^[\d.]+%$/.test(s.slice(st, pos))) r = v * r; v = op === '+' ? v + r : v - r; } return v; }
    if (!s) return 0;
    var out = expr0();
    if (pos !== s.length) throw new Error('Espressione non valida');
    return Math.round(out * 1e12) / 1e12;
  };


  /* ---------- Batch 6 (25 Dec 2026): età, media ponderata, voto di laurea, aree, ritenuta d'acconto ---------- */
  // Età esatta alla data di riferimento, e giorni al prossimo compleanno.
  C.eta = function (nascita, rif) {
    if (toUTC(rif) < toUTC(nascita)) return { errore: 'futuro' };
    var g = C.giorniTraDate(nascita, rif);
    var y = rif.getFullYear(), m = nascita.getMonth(), d = nascita.getDate();
    var next = new Date(y, m, d);
    if (m === 1 && d === 29 && next.getMonth() !== 1) next = new Date(y, 1, 28); // nati il 29 febbraio
    if (toUTC(next) < toUTC(rif)) { next = new Date(y + 1, m, d); if (m === 1 && d === 29 && next.getMonth() !== 1) next = new Date(y + 1, 1, 28); }
    return { anni: g.anni, mesi: g.mesi, giorni: g.giorniAMG, totaleGiorni: g.giorni, totaleSettimane: Math.floor(g.giorni / 7), totaleMesi: g.anni * 12 + g.mesi, prossimo: next, giorniAlCompleanno: C.daysBetween(rif, next) };
  };
  // Media ponderata: somma(valore × peso) / somma(pesi).
  C.mediaPonderata = function (list) {
    var sp = 0, sw = 0, ok = 0;
    list.forEach(function (x) { if (isFinite(x.v) && isFinite(x.w) && x.w > 0) { sp += x.v * x.w; sw += x.w; ok++; } });
    if (!sw) return { errore: 'vuoto' };
    var sa = 0; list.forEach(function (x) { if (isFinite(x.v) && isFinite(x.w) && x.w > 0) sa += x.v; });
    return { media: sp / sw, sommaPesi: sw, sommaProdotti: sp, mediaAritmetica: sa / ok, n: ok };
  };
  // Voto di laurea di partenza: media ponderata in trentesimi × 110 / 30, più i punti della commissione, massimo 110.
  C.votoLaurea = function (media, punti) {
    var base = media * 110 / 30, tot = base + (punti || 0);
    return { base: Math.round(base * 100) / 100, baseArrotondata: Math.round(base), finale: Math.min(110, Math.round(tot)), oltre110: tot > 110 };
  };
  // Area delle figure piane più comuni, in metri quadrati se le misure sono in metri.
  C.area = function (forma, a, b, c) {
    switch (forma) {
      case 'rettangolo': return a * b;
      case 'quadrato': return a * a;
      case 'triangolo': return a * b / 2;
      case 'cerchio': return Math.PI * a * a;
      case 'trapezio': return (a + b) * c / 2;
      default: return NaN;
    }
  };
  C.mqInEttari = function (mq) { return mq / 10000; };
  // Ritenuta d'acconto 20% (art. 25 D.P.R. 600/1973). Professionista: rivalsa INPS 4% facoltativa (gestione separata)
  // inclusa nella base della ritenuta e dell'IVA 22%. Prestazione occasionale: niente IVA, marca da bollo 2 € oltre 77,47 €.
  C.ritenutaAcconto = function (o) {
    var comp = o.compenso;
    if (o.tipo === 'occasionale') {
      if (o.daNetto) comp = r2(o.compenso / 0.8);
      var rit = r2(comp * 0.2);
      return { tipo: 'occasionale', compenso: comp, ritenuta: rit, netto: r2(comp - rit), bollo: comp > 77.47 ? 2 : 0, iva: 0, rivalsa: 0, imponibile: comp, totale: comp };
    }
    var rivalsa = o.rivalsa ? r2(comp * 0.04) : 0, imp = r2(comp + rivalsa);
    var iva = o.iva === false ? 0 : r2(imp * 0.22), tot = r2(imp + iva), ritp = r2(imp * 0.2);
    return { tipo: 'professionista', compenso: comp, rivalsa: rivalsa, imponibile: imp, iva: iva, totale: tot, ritenuta: ritp, netto: r2(tot - ritp), bollo: (!iva && tot > 77.47) ? 2 : 0 };
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = C; else root.Calc = C;
})(this);
