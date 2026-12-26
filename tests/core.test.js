const C = require('../site/assets/js/calc-core.js');
let fail = 0, pass = 0;
function eq(name, got, exp, tol) {
  const ok = (typeof exp === 'number') ? Math.abs(got - exp) <= (tol == null ? 0.01 : tol) : got === exp;
  if (ok) pass++; else { fail++; console.log('FAIL', name, 'got', got, 'expected', exp); }
}
const D = C.parseDate;
// Codice fiscale
eq('cf mario rossi', C.calcolaCF({ cognome: 'Rossi', nome: 'Mario', sesso: 'M', data: D('1980-01-01'), belfiore: 'H501' }), 'RSSMRA80A01H501U');
eq('nome 4 consonanti', C.cfNome('Gianfranco'), 'GFR');
eq('cognome corto', C.cfCognome('Fo'), 'FOX');
eq('accenti', C.cfCognome("D'Amìco"), 'DMC');
const f = C.calcolaCF({ cognome: 'Bianchi', nome: 'Laura', sesso: 'F', data: D('1995-07-15'), belfiore: 'F205' });
eq('cf femmina valido', C.validaCF(f).valido, true);
const dec = C.decodificaCF(f, D('2026-12-12'));
eq('decod giorno', dec.giorno, 15); eq('decod sesso', dec.sesso, 'F'); eq('decod anno', dec.anno, 1995); eq('decod belfiore', dec.belfiore, 'F205');
eq('cf check errato', C.validaCF('RSSMRA80A01H501A').valido, false);
eq('cf formato errato', C.validaCF('ABC').errore, 'formato');
// omocodia: replace last digit of belfiore 1 -> M, recompute check
const omo15 = 'RSSMRA80A01H50M'; const omo = omo15 + C.cfCheck(omo15);
eq('omocodico valido', C.validaCF(omo).omocodico, true);
eq('omocodico base', C.decodificaCF(omo).belfiore, 'H501');
// IRPEF & detrazioni
eq('irpef 30000', C.irpefLorda(30000), 7100);
eq('irpef 60000', C.irpefLorda(60000), 6440 + 7260 + 4300);
eq('detr lav 25000', C.detrazioneLavoro(25000), 2184.62);
eq('detr lav 30000', C.detrazioneLavoro(30000), 1801.36);
eq('detr lav 60000', C.detrazioneLavoro(60000), 0);
eq('ult detr 36000', C.ulterioreDetrazione(36000), 500);
eq('ult detr 25000', C.ulterioreDetrazione(25000), 1000);
eq('somma esente 12000', C.sommaEsente(12000, 12000), 636);
eq('detr pens 12000', C.detrazionePensione(12000), 1729.74);
eq('detr pens 8000', C.detrazionePensione(8000), 1955);
const st = C.stipendioNetto({ ral: 30000, mensilita: 13 });
eq('stip contributi', st.contributi, 2757);
eq('stip netto positivo', st.nettoAnnuo > 20000 && st.nettoAnnuo < 25000, true);
const pn = C.pensioneNetta({ lordoAnnuo: 8000 });
eq('pensione no tax area', pn.irpefNetta, 0);
// NASpI
eq('naspi 1000', C.naspi({ retribuzioneMedia: 1000, settimane: 104 }).importoIniziale, 750);
eq('naspi 2000', C.naspi({ retribuzioneMedia: 2000, settimane: 104 }).importoIniziale, 1228.36);
eq('naspi cap', C.naspi({ retribuzioneMedia: 4000, settimane: 104 }).importoIniziale, 1584.70);
eq('naspi durata max', C.naspi({ retribuzioneMedia: 1000, settimane: 300 }).durataSettimane, 104);
const nz = C.naspi({ retribuzioneMedia: 1000, settimane: 104 });
eq('naspi mese5 pieno', nz.piano[4], 750); eq('naspi mese6 -3%', nz.piano[5], 727.5);
eq('naspi over55 mese7 pieno', C.naspi({ retribuzioneMedia: 1000, settimane: 104, over55: true }).piano[6], 750);
// IVA
eq('iva 22', C.iva(100, 22).totale, 122); eq('scorporo', C.scorporoIva(122, 22).imponibile, 100);
// Fattura avvocato
const fa = C.fatturaAvvocato({ compenso: 1000, ritenuta: true });
eq('fatt avv spese gen', fa.speseGenerali, 150); eq('fatt avv cpa', fa.cpa, 46); eq('fatt avv iva', fa.iva, 263.12);
eq('fatt avv totale', fa.totale, 1459.12); eq('fatt avv ritenuta', fa.ritenuta, 230); eq('fatt avv netto', fa.netto, 1229.12);
const ff = C.fatturaAvvocato({ compenso: 1000, forfettario: true, ritenuta: true });
eq('fatt avv forf iva', ff.iva, 0); eq('fatt avv forf ritenuta', ff.ritenuta, 0); eq('fatt avv forf bollo', ff.bollo, 2); eq('fatt avv forf totale', ff.totale, 1198);
eq('fatt avv inversa netto', C.fatturaAvvocatoInversa({ importo: 1229.12, da: 'netto', ritenuta: true }).compenso, 1000);
eq('fatt avv inversa totale', C.fatturaAvvocatoInversa({ importo: 1459.12, da: 'totale', ritenuta: true }).compenso, 1000);
eq('fatt avv inversa forf', C.fatturaAvvocatoInversa({ importo: 1198, da: 'totale', forfettario: true }).compenso, 1000);
eq('fatt avv senza spese', C.fatturaAvvocato({ compenso: 1000, speseGenerali: false }).totale, 1268.8);
// Parcella avvocato (D.M. 147/2022)
eq('parcella trib 20000 medio', C.parcellaAvvocato({ tipo: 'tribunale', valore: 20000 }).compenso, 5077);
eq('parcella trib 20000 min', C.parcellaAvvocato({ tipo: 'tribunale', valore: 20000, livello: 'minimo' }).compenso, 2538.5);
eq('parcella trib 20000 max', C.parcellaAvvocato({ tipo: 'tribunale', valore: 20000, livello: 'massimo' }).compenso, 7615.5);
eq('parcella trib 100000 senza istr', C.parcellaAvvocato({ tipo: 'tribunale', valore: 100000, fasi: { istruttoria: false } }).compenso, 8433);
eq('parcella trib 1100 limite', C.parcellaAvvocato({ tipo: 'tribunale', valore: 1100 }).compenso, 662);
eq('parcella trib 1100.01', C.parcellaAvvocato({ tipo: 'tribunale', valore: 1100.01 }).compenso, 2552);
eq('parcella trib 500000', C.parcellaAvvocato({ tipo: 'tribunale', valore: 500000 }).compenso, 22457);
eq('parcella gdp 3000', C.parcellaAvvocato({ tipo: 'gdp', valore: 3000 }).compenso, 1265);
eq('parcella gdp 20000', C.parcellaAvvocato({ tipo: 'gdp', valore: 20000 }).compenso, 2090);
eq('parcella stragiud 10000', C.parcellaAvvocato({ tipo: 'stragiudiziale', valore: 10000 }).compenso, 1985);
eq('parcella oltre', C.parcellaAvvocato({ tipo: 'gdp', valore: 30000 }).errore, 'oltre');
// Proporzione, ore, interesse composto
eq('prop d', C.proporzione(3, 6, 5, null).valore, 10); eq('prop a', C.proporzione(null, 6, 5, 10).valore, 3);
eq('prop b', C.proporzione(3, null, 5, 10).valore, 6); eq('prop c', C.proporzione(3, 6, null, 10).valore, 5);
eq('prop due incognite', C.proporzione(3, null, null, 10).errore, 'uno');
eq('ore 9-18 pausa 60', C.oreTraOrari('9:00', '18:00', 60).ore, '8:00'); eq('ore decimali', C.oreTraOrari('8:30', '17:15', 45).decimali, 8);
eq('ore notte', C.oreTraOrari('22:00', '6:00', 0).ore, '8:00');
eq('somma ore', C.sommaOre(['7:30', '8:15', '6:45', '']).ore, '22:30'); eq('somma ore dec', C.sommaOre(['1:30', '2:45']).decimali, 4.25);
eq('minuti 1,5 invalid', isNaN(C.minuti('1:75')), true);
eq('composto annuo', C.interesseComposto({ capitale: 10000, tasso: 5, anni: 10, periodi: 1 }).montante, 16288.95);
eq('composto mensile', C.interesseComposto({ capitale: 10000, tasso: 5, anni: 10, periodi: 12 }).montante, 16470.09);
eq('composto versamenti', C.interesseComposto({ capitale: 0, tasso: 5, anni: 3, periodi: 1, versamento: 1000 }).montante, 3152.5);
eq('tasso effettivo', C.interesseComposto({ capitale: 1, tasso: 5, anni: 1, periodi: 12 }).tassoEffettivo, 5.12);
// Scorporo IVA
eq('scorporo 22', C.scorporoIva(122, 22).imponibile, 100); eq('scorporo 10', C.scorporoIva(55, 10).iva, 5); eq('scorporo 4', C.scorporoIva(1040, 4).imponibile, 1000);
// Percentuale / sconto
eq('20% di 150', C.percentDi(20, 150), 30); eq('30 su 150', C.qualePercentuale(30, 150), 20);
eq('variazione', C.variazione(80, 100), 25); eq('sconto', C.sconto(80, 25).finale, 60); eq('sconto inverso', C.scontoInverso(80, 60), 25);
// Contributo unificato
eq('cu 1100', C.contributoUnificato({ valore: 1100 }).importo, 43);
eq('cu 5200', C.contributoUnificato({ valore: 5200 }).importo, 98);
eq('cu 5200.01', C.contributoUnificato({ valore: 5200.01 }).importo, 237);
eq('cu appello 26000', C.contributoUnificato({ valore: 26000, grado: 'appello' }).importo, 355.5);
eq('cu indet', C.contributoUnificato({ indeterminabile: true }).importo, 518);
eq('cu oltre', C.contributoUnificato({ valore: 1e6 }).importo, 1686);
// Interessi legali
eq('int legali 2025', C.interessiLegali(10000, D('2025-01-01'), D('2026-01-01')).totale, 200);
eq('int legali cross', C.interessiLegali(10000, D('2025-07-01'), D('2026-07-01')).periodi.length, 2);
// Termini
const t1 = C.terminiProcessuali({ data: D('2026-07-20'), giorni: 30, sospensione: true });
eq('termine sosp calcolata', C.fmtISO(t1.calcolata), '2026-09-19'); eq('termine sosp scadenza (sabato->lunedi)', C.fmtISO(t1.scadenza), '2026-09-21');
const t2 = C.terminiProcessuali({ data: D('2026-07-20'), giorni: 30, sospensione: false });
eq('termine no sosp', C.fmtISO(t2.scadenza), '2026-08-19');
const t3 = C.terminiProcessuali({ data: D('2026-12-28'), giorni: 2, aRitroso: true });
eq('ritroso domenica->venerdi', C.fmtISO(t3.scadenza), '2026-12-24');
// Date & holidays
eq('pasqua 2026', C.fmtISO(C.easter(2026)), '2026-04-05');
eq('pasquetta festiva', C.isHoliday(D('2026-04-06')), true);
eq('4 ottobre 2027 festivo', C.isHoliday(D('2027-10-04')), true);
eq('4 ottobre 2025 non festivo', C.isHoliday(D('2025-10-04')), false);
eq('giorni anno', C.giorniTraDate(D('2026-01-01'), D('2026-12-31')).giorni, 364);
eq('giorni inclusivo', C.giorniTraDate(D('2026-01-01'), D('2026-12-31'), true).giorni, 365);
eq('lavorativi gennaio 2026', C.giorniTraDate(D('2026-01-01'), D('2026-01-31'), true).lavorativi, 20);
// TFR & tredicesima
eq('tfr 1 anno', C.tfr({ ral: 30000, anni: 1, rivalutazione: 0 }).tfrLordo, 2072.22);
eq('tredicesima 6 mesi', C.tredicesima(2000, 6), 1000);
// Calcolatrice
eq('calc prec', C.valuta('2+3*4'), 14); eq('calc par', C.valuta('(2+3)×4'), 20);
eq('calc perc', C.valuta('50%*200'), 100); eq('calc sqrt sq', C.valuta('√16+2²'), 8); eq('calc dec', C.valuta('0,1+0,2'), 0.3);
let err = ''; try { C.valuta('1/0'); } catch (e) { err = e.message; } eq('calc div0', err, 'Divisione per zero');
err = ''; try { C.valuta('alert(1)'); } catch (e) { err = 'x'; } eq('calc inject', err, 'x');
eq('interessi 2027 al 3,4%', C.interessiLegali(10000, D('2027-01-01'), D('2027-12-31')).totale, 339.07);
eq('interessi a cavallo 2025-2027', C.interessiLegali(5000, D('2025-06-01'), D('2027-06-01')).totale, 208.96);
// Batch 6
const e1 = C.eta(D('1990-05-15'), D('2026-12-25'));
eq('eta anni', e1.anni, 36); eq('eta mesi', e1.mesi, 7); eq('eta giorni', e1.giorni, 10); eq('eta prossimo', C.fmtISO(e1.prossimo), '2027-05-15'); eq('eta giorni al compleanno', e1.giorniAlCompleanno, 141);
eq('eta 29 febbraio', C.fmtISO(C.eta(D('2000-02-29'), D('2027-01-10')).prossimo), '2027-02-28');
eq('eta futuro', C.eta(D('2030-01-01'), D('2026-01-01')).errore, 'futuro');
const mp = C.mediaPonderata([{ v: 28, w: 6 }, { v: 30, w: 9 }, { v: 24, w: 12 }]);
eq('media ponderata', Math.round(mp.media * 100) / 100, 26.89); eq('media aritmetica', Math.round(mp.mediaAritmetica * 100) / 100, 27.33); eq('somma cfu', mp.sommaPesi, 27);
eq('media vuota', C.mediaPonderata([]).errore, 'vuoto');
eq('voto laurea base 27', C.votoLaurea(27, 0).base, 99); eq('voto laurea 27 + 5', C.votoLaurea(27, 5).finale, 104);
eq('voto laurea max', C.votoLaurea(29.5, 8).finale, 110); eq('voto laurea 26,89', C.votoLaurea(26.89, 0).baseArrotondata, 99);
eq('area rettangolo', C.area('rettangolo', 5, 4), 20); eq('area triangolo', C.area('triangolo', 6, 4), 12);
eq('area cerchio r2', Math.round(C.area('cerchio', 2) * 100) / 100, 12.57); eq('area trapezio', C.area('trapezio', 8, 4, 3), 18); eq('ettari', C.mqInEttari(25000), 2.5);
const ra = C.ritenutaAcconto({ tipo: 'professionista', compenso: 1000, rivalsa: true });
eq('rit prof imponibile', ra.imponibile, 1040); eq('rit prof iva', ra.iva, 228.8); eq('rit prof totale', ra.totale, 1268.8); eq('rit prof ritenuta', ra.ritenuta, 208); eq('rit prof netto', ra.netto, 1060.8);
const rb = C.ritenutaAcconto({ tipo: 'occasionale', compenso: 1000 });
eq('rit occ ritenuta', rb.ritenuta, 200); eq('rit occ netto', rb.netto, 800); eq('rit occ bollo', rb.bollo, 2);
eq('rit occ da netto', C.ritenutaAcconto({ tipo: 'occasionale', compenso: 800, daNetto: true }).compenso, 1000);
// omocodia: il codice base ha il carattere di controllo ricalcolato
eq('omocodia base 1', C.validaCF('RSSGLI27C55F20RF').base, 'RSSGLI27C55F205K');
eq('omocodia base 2', C.validaCF('RSSGLI27C55F2LRQ').base, 'RSSGLI27C55F205K');
eq('non omocodico', C.validaCF('RSSGLI27C55F205K').omocodico, false);
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
