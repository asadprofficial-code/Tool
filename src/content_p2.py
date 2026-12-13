# -*- coding: utf-8 -*-
"""Upgraded content (Mega Prompt method) for the remaining 10 tool pages.
Outlines merged from top Semrush IT competitors (Dec 2026); numbers produced by calc-core.js."""

UPDATES2 = {}

# =====================================================================================
UPDATES2["codice-fiscale-inverso"] = dict(
    title="Codice Fiscale Inverso: calcolo e decodifica online",
    desc="Calcolo inverso del codice fiscale: inserisci i 16 caratteri e ricava data di nascita, sesso e comune o Stato estero. Decodifica gratuita e immediata.",
    h1="Codice fiscale inverso: decodifica online",
    lead="Incolla un codice fiscale di 16 caratteri: il calcolo inverso ricava data di nascita, sesso e luogo di nascita e controlla che il carattere di controllo sia corretto.",
    sections=[
        ("Come funziona il calcolo inverso del codice fiscale?",
         "<p>Il calcolo inverso del codice fiscale legge i 16 caratteri al contrario rispetto alla generazione: invece di partire dai dati anagrafici, parte dal codice e ricostruisce le informazioni che contiene. È detto anche decodifica del codice fiscale o codice fiscale «al contrario».</p>"
         "<table><thead><tr><th>Caratteri</th><th>Cosa si ricava</th><th>Esempio RSSMRA80A01H501U</th></tr></thead><tbody>"
         "<tr><td>7–8</td><td>Anno di nascita (ultime due cifre)</td><td>80 → 1980</td></tr>"
         "<tr><td>9</td><td>Mese di nascita</td><td>A → gennaio</td></tr>"
         "<tr><td>10–11</td><td>Giorno e sesso (oltre 40 = donna)</td><td>01 → giorno 1, maschio</td></tr>"
         "<tr><td>12–15</td><td>Comune o Stato estero di nascita</td><td>H501 → Roma</td></tr>"
         "<tr><td>16</td><td>Carattere di controllo</td><td>U → corretto</td></tr></tbody></table>"
         "<p>Prima di decodificare, lo strumento verifica la struttura del codice e ricalcola il carattere di controllo: se non coincide, il codice contiene quasi certamente un errore di battitura e il risultato non sarebbe affidabile.</p>"),
        ("Quali dati si possono ricavare e quali no?",
         "<p>Dal codice fiscale si ricavano con certezza la data di nascita, il sesso e il luogo di nascita. Nome e cognome invece non si possono ricostruire: il codice ne conserva solo tre lettere ciascuno, scelte tra consonanti e vocali, e migliaia di persone condividono le stesse combinazioni. Lo strumento mostra comunque le sei lettere, utili per un confronto con un documento.</p>"
         "<p>Anche il secolo non è scritto nel codice: «05» può indicare il 1905 o il 2005. Il calcolatore propone l'anno più plausibile rispetto alla data di oggi e indica l'alternativa. Per i nati all'estero, i caratteri 12–15 iniziano con Z e identificano lo Stato, per esempio Z112 per la Germania.</p>"),
        ("Come si riconosce il sesso dal codice fiscale?",
         "<p>Il sesso si riconosce dai caratteri 10 e 11: per gli uomini corrispondono al giorno di nascita (da 01 a 31), per le donne al giorno di nascita aumentato di 40 (da 41 a 71). Un codice con «55» in quelle posizioni appartiene quindi a una donna nata il 15 del mese.</p>"),
        ("Cosa succede con un codice omocodico?",
         "<p>Un codice omocodico contiene lettere al posto di alcune cifre: l'Agenzia delle Entrate lo assegna quando due persone avrebbero lo stesso codice. Le lettere usate sono L, M, N, P, Q, R, S, T, U, V, che corrispondono alle cifre da 0 a 9. Il calcolatore riconosce l'omocodia, riconverte le lettere in numeri e decodifica normalmente, segnalando nel risultato che il codice è omocodico.</p>"),
        ("Perché il comune può risultare diverso da quello atteso?",
         "<p>Il codice catastale nel codice fiscale è quello del comune alla data di nascita. Se il comune è stato poi soppresso, fuso con altri o ha cambiato provincia, il nome attuale può essere diverso. Quando lo stesso codice corrisponde a più denominazioni storiche, il calcolatore le mostra tutte, a partire da quella in vigore.</p>"
         "<p>Per generare un codice a partire dai dati anagrafici usa il <a href=\"../calcolo-codice-fiscale/\">calcolo del codice fiscale</a>; per controllare solo la correttezza formale di un codice c'è la <a href=\"../verifica-codice-fiscale/\">verifica del codice fiscale</a>.</p>"),
    ],
    faqs=[
        ("Si può risalire al nome dal codice fiscale?", "No, dal codice fiscale non si può risalire al nome e al cognome completi: i primi sei caratteri contengono solo tre lettere del cognome e tre del nome."),
        ("Come capisco se un codice fiscale è di una donna?", "Un codice fiscale appartiene a una donna quando il numero formato dal 10° e dall'11° carattere è compreso tra 41 e 71, perché al giorno di nascita viene sommato 40."),
        ("Come si ricava la data di nascita dal codice fiscale?", "La data di nascita si ricava dai caratteri 7–11 del codice fiscale: due cifre per l'anno, una lettera per il mese e due cifre per il giorno (meno 40 per le donne)."),
        ("Il calcolo inverso funziona per i nati all'estero?", "Sì, il calcolo inverso funziona anche per i nati all'estero: il codice che inizia con Z nei caratteri 12–15 indica lo Stato estero di nascita."),
        ("Cosa significa se il codice contiene lettere al posto dei numeri?", "Se un codice fiscale contiene lettere nelle posizioni delle cifre è omocodico: l'Agenzia delle Entrate ha sostituito alcune cifre per distinguere due persone con lo stesso codice."),
    ],
)

# =====================================================================================
UPDATES2["verifica-codice-fiscale"] = dict(
    title="Verifica Codice Fiscale Online: controllo validità",
    desc="Verifica se un codice fiscale è formalmente corretto: struttura, giorno, mese e carattere di controllo controllati in un secondo. Gratis, senza inviare dati.",
    h1="Verifica del codice fiscale online",
    lead="Inserisci un codice fiscale per controllare subito se struttura e carattere di controllo sono corretti: utile prima di compilare un modulo, una fattura o un'anagrafica clienti.",
    sections=[
        ("Quali controlli esegue la verifica del codice fiscale?",
         "<p>La verifica del codice fiscale controlla in pochi millisecondi che il codice sia costruito secondo le regole ufficiali. I controlli sono quattro:</p>"
         "<ol><li><strong>Lunghezza e caratteri</strong>: 16 caratteri, solo lettere e cifre.</li>"
         "<li><strong>Struttura</strong>: sei lettere iniziali, poi anno, mese, giorno, luogo e lettera finale nelle posizioni previste (anche in forma omocodica).</li>"
         "<li><strong>Data</strong>: il mese deve essere una lettera valida e il giorno compreso tra 1 e 31 per gli uomini o tra 41 e 71 per le donne.</li>"
         "<li><strong>Carattere di controllo</strong>: la sedicesima lettera viene ricalcolata dai primi quindici caratteri e confrontata con quella inserita.</li></ol>"
         "<p>Se il carattere di controllo non coincide, lo strumento indica quale lettera ci si aspetterebbe: spesso l'errore è un semplice scambio di due caratteri o una O digitata al posto dello zero.</p>"),
        ("Formalmente corretto non vuol dire attribuito",
         "<p>Un codice fiscale può superare tutti i controlli formali senza appartenere ad alcuna persona reale: basta inventare dati coerenti. Per sapere se un codice è stato davvero rilasciato e se corrisponde a una persona esistente serve il servizio gratuito di verifica dell'Agenzia delle Entrate, che consulta l'Anagrafe Tributaria.</p>"
         "<p>I due controlli sono complementari. La verifica formale, come questa, è immediata e non richiede di inviare i dati a nessuno: è ideale per intercettare gli errori di battitura mentre si compila un documento. La verifica dell'Agenzia serve quando occorre la certezza che il codice esista, per esempio prima di un contratto.</p>"),
        ("Perché verificare il codice fiscale in fattura e nei moduli",
         "<p>Un codice fiscale sbagliato può far scartare una fattura elettronica, bloccare una pratica o creare problemi nelle comunicazioni al fisco. Nelle fatture verso privati il codice fiscale del cliente è obbligatorio, e il Sistema di Interscambio rifiuta i codici formalmente errati.</p>"
         "<p>Società ed enti hanno invece un codice fiscale numerico di 11 cifre, spesso uguale alla partita IVA: questo strumento controlla i codici delle persone fisiche a 16 caratteri.</p>"),
        ("Come si corregge un codice fiscale sbagliato?",
         "<p>Se la verifica segnala un errore, confronta il codice con la tessera sanitaria o con il certificato di attribuzione. Per ricostruirlo dai dati anagrafici puoi usare il <a href=\"../calcolo-codice-fiscale/\">calcolo del codice fiscale</a>; per leggere i dati contenuti in un codice c'è il <a href=\"../codice-fiscale-inverso/\">codice fiscale inverso</a>. Se l'errore è nei dati registrati presso l'Agenzia delle Entrate, la correzione va chiesta a un suo ufficio.</p>"),
    ],
    faqs=[
        ("Come faccio a sapere se un codice fiscale esiste davvero?", "Per sapere se un codice fiscale esiste davvero occorre il servizio di verifica dell'Agenzia delle Entrate; il controllo formale verifica solo che il codice sia costruito correttamente."),
        ("Perché il mio codice fiscale risulta errato?", "Un codice fiscale risulta errato quando un carattere è stato digitato male, manca un carattere o il carattere di controllo non corrisponde agli altri quindici."),
        ("La verifica funziona con i codici omocodici?", "Sì, la verifica riconosce i codici omocodici, in cui alcune cifre sono sostituite dalle lettere L, M, N, P, Q, R, S, T, U, V, e ne controlla correttamente il carattere di controllo."),
        ("Posso verificare una partita IVA con questo strumento?", "No, questo strumento verifica il codice fiscale delle persone fisiche di 16 caratteri; la partita IVA di 11 cifre ha un algoritmo di controllo diverso."),
    ],
)

# =====================================================================================
TAB_PENS = ("<table><thead><tr><th>Pensione lorda mensile</th><th>Lordo annuo (13 mensilità)</th><th>Pensione netta mensile stimata</th></tr></thead><tbody>"
            "<tr><td>1.000 €</td><td>13.000 €</td><td>873 €</td></tr><tr><td>1.500 €</td><td>19.500 €</td><td>1.213 €</td></tr>"
            "<tr><td>2.000 €</td><td>26.000 €</td><td>1.553 €</td></tr><tr><td>2.500 €</td><td>32.500 €</td><td>1.870 €</td></tr>"
            "<tr><td>3.000 €</td><td>39.000 €</td><td>2.176 €</td></tr></tbody></table>")

UPDATES2["calcolo-pensione-netta"] = dict(
    title="Calcolo Pensione Netta 2026: dal lordo al netto",
    desc="Calcola la pensione netta mensile dal lordo con IRPEF 2026, no tax area 8.500 €, detrazione pensionati e addizionali. Tabella lordo-netto ed esempi.",
    h1="Calcolo della pensione netta dal lordo",
    lead="Inserisci la pensione lorda mensile o annua: il calcolatore applica gli scaglioni IRPEF 2026, la detrazione per i pensionati e le addizionali e restituisce la pensione netta su 13 mensilità.",
    sections=[
        ("Come si calcola la pensione netta dal lordo?",
         "<p>La pensione netta si calcola togliendo dalla pensione lorda l'IRPEF, al netto della detrazione per redditi di pensione, e le addizionali regionale e comunale. Sulle pensioni non si pagano contributi previdenziali, quindi il passaggio dal lordo al netto è più semplice che per lo stipendio.</p>"
         "<ol><li><strong>Lordo annuo</strong>: pensione lorda mensile × 13 mensilità (la tredicesima è pagata a dicembre).</li>"
         "<li><strong>IRPEF lorda</strong> per scaglioni: 23% fino a 28.000 €, 33% da 28.000 a 50.000 €, 43% oltre.</li>"
         "<li><strong>Detrazione per redditi di pensione</strong> (art. 13, comma 3, TUIR).</li>"
         "<li><strong>Addizionali</strong> regionale e comunale, diverse in ogni territorio.</li></ol>"
         "<p>Il netto annuo diviso per 13 dà la pensione netta mensile media.</p>"),
        ("Detrazione per i pensionati e no tax area di 8.500 euro",
         "<p>La detrazione per redditi di pensione riduce l'IRPEF in base al reddito complessivo:</p>"
         "<table><thead><tr><th>Reddito annuo</th><th>Detrazione</th></tr></thead><tbody>"
         "<tr><td>fino a 8.500 €</td><td>1.955 €</td></tr>"
         "<tr><td>da 8.500 a 28.000 €</td><td>700 + 1.255 × (28.000 − reddito) ÷ 19.500</td></tr>"
         "<tr><td>da 28.000 a 50.000 €</td><td>700 × (50.000 − reddito) ÷ 22.000</td></tr>"
         "<tr><td>oltre 50.000 €</td><td>nessuna</td></tr></tbody></table>"
         "<p>Fino a 8.500 € l'anno la detrazione annulla completamente l'imposta: è la cosiddetta <strong>no tax area</strong> dei pensionati. Sopra questa soglia la detrazione scende gradualmente, e per questo l'aliquota effettiva cresce più lentamente degli scaglioni.</p>"),
        ("Esempio con 1.500 euro lordi al mese",
         "<p>Con 1.500 € lordi al mese la pensione netta è di circa 1.213 € al mese. Il lordo annuo è 19.500 € e l'IRPEF lorda al 23% vale 4.485 €. La detrazione è 700 + 1.255 × 8.500 ÷ 19.500, cioè 1.247,05 €, quindi l'IRPEF netta scende a 3.237,95 €. Con addizionali di default (1,73% regionale e 0,8% comunale, 493,35 € in tutto) il netto annuo è 15.768,70 €.</p>"
         + TAB_PENS +
         "<p>La tabella usa le stesse ipotesi: nessun altro reddito, nessun familiare a carico, addizionali medie.</p>"),
        ("Perché la pensione netta cambia da un mese all'altro",
         "<p>La pensione netta non è identica tutti i mesi. A gennaio e febbraio l'importo può essere diverso perché l'INPS applica i conguagli fiscali dell'anno precedente e la rivalutazione annuale (perequazione). Le addizionali regionale e comunale vengono trattenute in rate nell'anno successivo a quello a cui si riferiscono, di solito da gennaio a novembre.</p>"
         "<p>Anche altri redditi cambiano il calcolo: chi ha due pensioni o una pensione e un affitto paga l'IRPEF sul reddito complessivo, e l'INPS può effettuare un conguaglio a debito. Chi cambia residenza paga le addizionali della regione e del comune in cui risiedeva al 1° gennaio dell'anno.</p>"),
        ("Quali prestazioni non sono tassate",
         "<p>Non tutte le prestazioni pagate dall'INPS sono soggette a IRPEF. Sono esenti, tra le altre, la pensione e l'assegno sociale per la parte assistenziale, l'indennità di accompagnamento, le pensioni di guerra e le rendite INAIL per infortunio sul lavoro. La quattordicesima, che spetta ad alcuni pensionati con almeno 64 anni e redditi bassi, non è tassata.</p>"
         "<p>Per stimare l'importo lordo della pensione futura serve invece il simulatore dell'INPS «La mia pensione futura», disponibile nell'area riservata: questo calcolatore parte da un lordo già noto.</p>"),
    ],
    faqs=[
        ("Fino a quanto la pensione è esente da IRPEF?", "La pensione è esente da IRPEF fino a 8.500 € l'anno, perché fino a quella soglia la detrazione per redditi di pensione (1.955 €) annulla l'imposta."),
        ("Quanto è la pensione netta con 2.000 euro lordi?", "Con 2.000 € lordi al mese la pensione netta è di circa 1.550 € al mese su 13 mensilità, considerando addizionali medie e nessun altro reddito."),
        ("Perché la pensione di gennaio è diversa?", "La pensione di gennaio è spesso diversa perché l'INPS applica la rivalutazione annuale e i conguagli fiscali dell'anno precedente, che possono aumentare o ridurre il netto."),
        ("Il cuneo fiscale vale anche per i pensionati?", "No, la somma esente e l'ulteriore detrazione del cuneo fiscale spettano ai lavoratori dipendenti, non ai titolari di sola pensione."),
        ("Le addizionali sono uguali in tutta Italia?", "No, l'addizionale regionale va da circa 1,23% a 3,33% e quella comunale da 0 a 0,9%: inserisci nel calcolatore le aliquote del tuo comune per un risultato preciso."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-tfr"] = dict(
    title="Calcolo TFR Online 2026: quota annua e rivalutazione",
    desc="Calcola il TFR maturato: quota annua (retribuzione ÷ 13,5), contributo 0,50% e rivalutazione 1,5% + 75% ISTAT. Esempi, tassazione e anticipo.",
    h1="Calcolo del TFR maturato",
    lead="Inserisci la retribuzione annua, gli anni di servizio e la rivalutazione media: il calcolatore stima il trattamento di fine rapporto lordo accumulato, anno per anno.",
    sections=[
        ("Come si calcola il TFR?",
         "<p>Il TFR si calcola accantonando ogni anno una quota pari alla retribuzione annua divisa per 13,5, cioè circa il 7,41%, e togliendo lo 0,50% della retribuzione destinato al Fondo pensioni dei lavoratori dipendenti (L. 297/1982). Il fondo accumulato viene poi rivalutato ogni anno al 31 dicembre. Le regole sono nell'art. 2120 del Codice civile.</p>"
         "<ol><li><strong>Quota annua</strong> = retribuzione utile ÷ 13,5.</li>"
         "<li><strong>Contributo</strong>: − 0,50% della retribuzione.</li>"
         "<li><strong>Rivalutazione</strong> del TFR già accantonato: 1,5% fisso + 75% dell'aumento dei prezzi ISTAT rispetto a dicembre dell'anno prima.</li></ol>"
         "<p>Il TFR matura dal primo giorno di lavoro, con qualunque contratto: tempo indeterminato o determinato, full-time o part-time, senza un periodo minimo.</p>"),
        ("Esempio: TFR con 30.000 euro di retribuzione",
         "<p>Con una retribuzione annua di 30.000 € la quota di TFR è 30.000 ÷ 13,5 = 2.222,22 €, meno 150 € di contributo: restano 2.072,22 € l'anno, poco meno di una mensilità lorda. Con una rivalutazione media del 2,5% il TFR lordo accumulato è:</p>"
         "<table><thead><tr><th>Anni di servizio</th><th>Quote accantonate</th><th>Rivalutazione</th><th>TFR lordo</th></tr></thead><tbody>"
         "<tr><td>1</td><td>2.072,22 €</td><td>—</td><td>2.072,22 €</td></tr>"
         "<tr><td>5</td><td>10.361,11 €</td><td>531,17 €</td><td>10.892,28 €</td></tr>"
         "<tr><td>10</td><td>20.722,22 €</td><td>2.493,67 €</td><td>23.215,90 €</td></tr></tbody></table>"
         "<p>Nella realtà la retribuzione cambia negli anni e il tasso di rivalutazione dipende dall'inflazione di ciascun anno: usa il risultato come stima.</p>"),
        ("Quali voci entrano nella retribuzione utile per il TFR",
         "<p>Nella retribuzione utile per il TFR rientrano tutte le somme pagate in modo non occasionale: stipendio base, scatti di anzianità, superminimi, tredicesima e quattordicesima, indennità continuative. Restano invece fuori i rimborsi spese e le somme occasionali, e il contratto collettivo può escludere altre voci, come gli straordinari non continuativi.</p>"
         "<p>Durante i periodi di malattia, infortunio, maternità e cassa integrazione il TFR continua a maturare sulla retribuzione che il lavoratore avrebbe percepito.</p>"),
        ("Quanto viene tassato il TFR?",
         "<p>Il TFR non si somma agli altri redditi: è soggetto a <strong>tassazione separata</strong> (art. 19 TUIR), con un'aliquota media calcolata sul reddito di riferimento degli anni di lavoro. Il datore di lavoro applica una ritenuta provvisoria e l'Agenzia delle Entrate ricalcola poi l'imposta definitiva, chiedendo un conguaglio o rimborsando la differenza.</p>"
         "<p>La parte di TFR che deriva dalla rivalutazione annua è invece tassata a parte con un'imposta sostitutiva del 17%. Se il TFR viene versato a un fondo pensione, al momento della prestazione si applica un'aliquota agevolata dal 15% al 9% in base agli anni di adesione.</p>"),
        ("Quando si riceve il TFR e quando si può chiedere un anticipo",
         "<p>Il TFR spetta sempre alla fine del rapporto di lavoro, qualunque sia la causa: dimissioni, licenziamento, scadenza del contratto o pensionamento. Viene pagato di solito con l'ultima busta paga o entro i termini previsti dal contratto collettivo; nelle aziende con almeno 50 dipendenti il TFR non destinato ai fondi pensione è versato al Fondo di Tesoreria INPS.</p>"
         "<p>Dopo almeno 8 anni di servizio presso lo stesso datore di lavoro si può chiedere un anticipo fino al 70% del TFR maturato, per spese sanitarie straordinarie o per l'acquisto della prima casa per sé o per i figli.</p>"),
    ],
    faqs=[
        ("Quanto TFR matura in un anno?", "In un anno matura un TFR pari a circa il 7,41% della retribuzione annua (retribuzione ÷ 13,5), meno lo 0,50% di contributo: con 30.000 € sono 2.072,22 €."),
        ("Ogni quanto viene rivalutato il TFR?", "Il TFR viene rivalutato una volta l'anno, al 31 dicembre, con un tasso pari all'1,5% fisso più il 75% dell'inflazione ISTAT."),
        ("Il TFR spetta anche in caso di dimissioni?", "Sì, il TFR spetta sempre alla fine del rapporto di lavoro, anche in caso di dimissioni volontarie o licenziamento."),
        ("Il TFR spetta con il contratto a tempo determinato?", "Sì, il TFR matura anche con il contratto a tempo determinato e con il part-time, dal primo giorno di lavoro."),
        ("Come si calcola il TFR netto?", "Il TFR netto si ottiene togliendo dal TFR lordo l'imposta della tassazione separata, calcolata con l'aliquota media degli anni di lavoro, e l'imposta sostitutiva del 17% sulla rivalutazione."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-tredicesima"] = dict(
    title="Calcolo Tredicesima 2026: come si calcola e quando arriva",
    desc="Calcola la tredicesima in base allo stipendio lordo e ai mesi lavorati: formula, ratei, esempi, part-time, tassazione e date di pagamento 2026.",
    h1="Calcolo della tredicesima mensilità",
    lead="Inserisci la retribuzione mensile lorda e i mesi lavorati nell'anno: il calcolatore restituisce subito la tredicesima lorda maturata, con la formula applicata.",
    sections=[
        ("Come si calcola la tredicesima?",
         "<p>La tredicesima si calcola dividendo la retribuzione mensile lorda per 12 e moltiplicando il risultato per i mesi lavorati nell'anno. Ogni mese di lavoro fa maturare un <strong>rateo</strong>, cioè un dodicesimo dello stipendio; la frazione di mese di almeno 15 giorni conta come mese intero.</p>"
         "<p>Formula: <strong>tredicesima = retribuzione mensile lorda ÷ 12 × mesi lavorati</strong>.</p>"
         "<p>Chi lavora tutto l'anno riceve una tredicesima pari a uno stipendio lordo. La retribuzione da considerare comprende minimo tabellare, contingenza, scatti di anzianità e superminimi; straordinari e rimborsi spese di norma restano fuori, ma ogni contratto collettivo può prevedere voci diverse.</p>"),
        ("Esempi di calcolo della tredicesima",
         "<table><thead><tr><th>Situazione</th><th>Calcolo</th><th>Tredicesima lorda</th></tr></thead><tbody>"
         "<tr><td>2.000 € al mese, anno intero</td><td>2.000 ÷ 12 × 12</td><td>2.000,00 €</td></tr>"
         "<tr><td>2.000 € al mese, assunto a giugno (7 mesi)</td><td>2.000 ÷ 12 × 7</td><td>1.166,67 €</td></tr>"
         "<tr><td>1.200 € al mese, 10 mesi</td><td>1.200 ÷ 12 × 10</td><td>1.000,00 €</td></tr>"
         "<tr><td>Part-time al 50% di 2.400 €, anno intero</td><td>1.200 ÷ 12 × 12</td><td>1.200,00 €</td></tr></tbody></table>"
         "<p>Per il part-time la tredicesima si calcola sulla retribuzione ridotta in proporzione all'orario: il calcolatore funziona allo stesso modo, basta inserire lo stipendio lordo part-time.</p>"),
        ("Quando matura e quando non spetta",
         "<p>La tredicesima matura anche nei periodi in cui non si lavora ma il rapporto è tutelato: ferie, malattia, infortunio, congedo di maternità obbligatorio, congedo matrimoniale e, in parte, cassa integrazione (con l'integrazione INPS). Non matura invece durante l'aspettativa e i permessi non retribuiti.</p>"
         "<p>La tredicesima spetta ai lavoratori dipendenti, a tempo determinato o indeterminato, e ai pensionati. Non spetta a collaboratori coordinati e continuativi e lavoratori autonomi con partita IVA. Chi si dimette o viene licenziato riceve i ratei maturati fino a quel momento nell'ultima busta paga, insieme al TFR.</p>"),
        ("Quanto è la tredicesima netta?",
         "<p>La tredicesima netta è più bassa, in proporzione, di uno stipendio normale. Sull'importo lordo si applicano i contributi INPS (9,19% per la generalità dei dipendenti) e l'IRPEF, ma non le detrazioni per lavoro dipendente, che sono già riconosciute mese per mese negli stipendi ordinari. Il risultato è una trattenuta più alta di quella di un mese ordinario.</p>"
         "<p>Per avere un'idea del netto, calcola i contributi al 9,19% e applica sul resto l'aliquota IRPEF del tuo scaglione (23%, 33% o 43%): con 2.000 € lordi e aliquota del 23% la tredicesima netta è di circa 1.400 €. Il conguaglio di fine anno può poi modificare leggermente l'importo.</p>"),
        ("Quando arriva la tredicesima nel 2026",
         "<p>Nel settore privato la tredicesima si paga con la busta paga di dicembre; molti contratti collettivi indicano come termine la vigilia di Natale. Nel pubblico impiego viene accreditata a metà dicembre, insieme allo stipendio. Per i pensionati l'INPS la paga con la rata di dicembre, all'inizio del mese.</p>"
         "<p>La tredicesima nasce come «gratifica natalizia» dei contratti collettivi ed è stata estesa a tutti i lavoratori dipendenti con il D.P.R. 1070/1960.</p>"),
    ],
    faqs=[
        ("Come si calcola la tredicesima?", "La tredicesima si calcola dividendo la retribuzione mensile lorda per 12 e moltiplicando per i mesi lavorati nell'anno; la frazione di almeno 15 giorni vale come mese intero."),
        ("Quanti mesi bisogna lavorare per avere la tredicesima?", "Non c'è un minimo di mesi: la tredicesima matura in proporzione al periodo lavorato, un dodicesimo per ogni mese, anche per chi lavora poche settimane."),
        ("La tredicesima matura durante la malattia?", "Sì, la tredicesima matura durante malattia, infortunio, ferie e maternità obbligatoria; non matura durante l'aspettativa non retribuita."),
        ("Se mi dimetto mi spetta la tredicesima?", "Sì, in caso di dimissioni spettano i ratei di tredicesima maturati fino all'ultimo giorno di lavoro, pagati nell'ultima busta paga."),
        ("Quando pagano la tredicesima ai pensionati?", "L'INPS paga la tredicesima ai pensionati insieme alla rata di pensione di dicembre, all'inizio del mese."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-naspi"] = dict(
    title="Calcolo NASpI 2026: importo, durata e riduzione",
    desc="Calcola la NASpI 2026: importo mensile (75% + 25%), massimale 1.584,70 €, durata fino a 24 mesi e riduzione del 3% dal 6° o 8° mese. Requisiti ed esempi.",
    h1="Calcolo della NASpI 2026",
    lead="Inserisci la retribuzione media mensile e le settimane di contributi degli ultimi quattro anni: il calcolatore stima importo, durata e riduzione mese per mese della NASpI.",
    sections=[
        ("Come si calcola l'importo della NASpI?",
         "<p>L'importo della NASpI si calcola sulla retribuzione media mensile degli ultimi quattro anni: è il 75% della retribuzione fino a una soglia, più il 25% della parte che la supera, con un tetto massimo. Per il 2026 la circolare INPS n. 4/2026 fissa la soglia a 1.456,72 € e il massimale a 1.584,70 € lordi al mese.</p>"
         "<ol><li><strong>Retribuzione media mensile</strong> = retribuzione imponibile degli ultimi 4 anni ÷ settimane di contribuzione × 4,33.</li>"
         "<li>Se la media è fino a 1.456,72 €: NASpI = 75% della media.</li>"
         "<li>Se è superiore: NASpI = 1.092,54 € + 25% della parte eccedente la soglia.</li>"
         "<li>In ogni caso non oltre 1.584,70 €; il massimale si raggiunge con una retribuzione media di circa 3.425 €.</li></ol>"),
        ("Quanto dura la NASpI?",
         "<p>La NASpI dura per un numero di settimane pari alla metà delle settimane di contribuzione degli ultimi quattro anni, fino a un massimo di 104 settimane, cioè circa 24 mesi. Chi ha lavorato tutti e quattro gli anni ottiene la durata massima; chi ha 52 settimane di contributi riceve la NASpI per 26 settimane, circa 6 mesi.</p>"
         "<p>Le settimane già usate per una precedente NASpI non vengono contate di nuovo. Durante la NASpI si maturano contributi figurativi, utili per la pensione.</p>"),
        ("Come funziona la riduzione del 3% (décalage)",
         "<p>Dal primo giorno del sesto mese di fruizione la NASpI si riduce del 3% ogni mese; per chi ha compiuto 55 anni alla data della domanda la riduzione parte dall'ottavo mese. Ogni riduzione si applica all'importo del mese precedente, quindi il calo è progressivo.</p>"
         "<table><thead><tr><th>Retribuzione media</th><th>Settimane</th><th>NASpI iniziale</th><th>Durata</th><th>Ultimo mese</th><th>Totale lordo</th></tr></thead><tbody>"
         "<tr><td>1.300 €</td><td>208</td><td>975,00 €</td><td>24 mesi</td><td>546,60 €</td><td>18.726,68 €</td></tr>"
         "<tr><td>1.800 €</td><td>104</td><td>1.178,36 €</td><td>12 mesi</td><td>952,09 €</td><td>13.207,71 €</td></tr>"
         "<tr><td>2.500 € (over 55)</td><td>208</td><td>1.353,36 €</td><td>24 mesi</td><td>806,37 €</td><td>27.159,62 €</td></tr></tbody></table>"
         "<p>Gli importi sono lordi e calcolati con le regole 2026; il calcolatore mostra il piano mese per mese.</p>"),
        ("Chi ha diritto alla NASpI: i requisiti",
         "<p>La NASpI spetta ai lavoratori dipendenti che perdono il lavoro in modo involontario e hanno almeno 13 settimane di contributi nei quattro anni precedenti (D.Lgs. 22/2015). Rientrano licenziamento, scadenza del contratto a termine, dimissioni per giusta causa e risoluzione consensuale nell'ambito della procedura di conciliazione.</p>"
         "<p>Le dimissioni volontarie non danno diritto alla NASpI. Inoltre, dal 2025, chi si è dimesso volontariamente nei 12 mesi precedenti deve aver maturato almeno 13 settimane di contributi nel nuovo rapporto per accedere alla NASpI dopo un successivo licenziamento (L. 207/2024).</p>"),
        ("Domanda, pagamento e tassazione",
         "<p>La domanda si presenta all'INPS online, tramite patronato o contact center, entro 68 giorni dalla fine del rapporto di lavoro. La NASpI decorre dall'ottavo giorno dopo la cessazione se la domanda è presentata entro l'ottavo giorno, altrimenti dal giorno dopo la domanda.</p>"
         "<p>La NASpI è soggetta a IRPEF come reddito di lavoro dipendente, ma non subisce trattenute contributive: l'importo netto dipende dalle detrazioni, che si possono chiedere all'INPS nella domanda. Per chi avvia un'attività autonoma è possibile chiedere la liquidazione anticipata in un'unica soluzione.</p>"),
    ],
    faqs=[
        ("Qual è l'importo massimo della NASpI nel 2026?", "L'importo massimo della NASpI nel 2026 è di 1.584,70 € lordi al mese, secondo la circolare INPS n. 4/2026."),
        ("Quanto dura la NASpI?", "La NASpI dura la metà delle settimane di contribuzione degli ultimi quattro anni, fino a un massimo di 104 settimane, cioè circa 24 mesi."),
        ("Quando inizia la riduzione della NASpI?", "La riduzione del 3% al mese inizia dal sesto mese di NASpI, oppure dall'ottavo mese per chi aveva almeno 55 anni alla data della domanda."),
        ("Con le dimissioni volontarie spetta la NASpI?", "No, con le dimissioni volontarie la NASpI non spetta; spetta invece in caso di dimissioni per giusta causa, licenziamento o scadenza del contratto."),
        ("La NASpI è tassata?", "Sì, la NASpI è soggetta a IRPEF: gli importi del calcolatore sono lordi e il netto dipende dalle detrazioni richieste all'INPS."),
        ("Entro quando va fatta la domanda NASpI?", "La domanda di NASpI va presentata all'INPS entro 68 giorni dalla cessazione del rapporto di lavoro."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-interessi-legali"] = dict(
    title="Calcolo Interessi Legali 2026 (tasso 1,6%) online",
    desc="Calcola gli interessi legali su un capitale tra due date con tutti i tassi dal 1990 al 2026 (1,6%). Prospetto per periodi, esempi, cauzione affitto.",
    h1="Calcolo degli interessi legali",
    lead="Inserisci capitale, data iniziale e data finale: il calcolatore applica il tasso di interesse legale in vigore in ogni periodo e mostra gli interessi anno per anno e il montante.",
    sections=[
        ("Come si calcolano gli interessi legali?",
         "<p>Gli interessi legali si calcolano con la formula dell'interesse semplice: <strong>interessi = capitale × tasso × giorni ÷ 365</strong>. Quando il periodo attraversa più anni si divide in tratti, applicando a ciascuno il tasso in vigore in quei giorni, e si sommano i risultati.</p>"
         "<p>Esempio: 10.000 € dal 1° marzo 2024 al 30 giugno 2026.</p>"
         "<table><thead><tr><th>Periodo</th><th>Giorni</th><th>Tasso</th><th>Interessi</th></tr></thead><tbody>"
         "<tr><td>1/3/2024 – 31/12/2024</td><td>306</td><td>2,5%</td><td>209,59 €</td></tr>"
         "<tr><td>1/1/2025 – 31/12/2025</td><td>365</td><td>2%</td><td>200,00 €</td></tr>"
         "<tr><td>1/1/2026 – 30/6/2026</td><td>180</td><td>1,6%</td><td>78,90 €</td></tr>"
         "<tr><td colspan=\"3\"><strong>Totale</strong></td><td><strong>488,49 €</strong></td></tr></tbody></table>"
         "<p>Il montante, cioè capitale più interessi, è 10.488,49 €. Il calcolatore produce lo stesso prospetto per qualunque periodo dal 16 dicembre 1990.</p>"),
        ("Qual è il tasso di interesse legale nel 2026?",
         "<p>Il tasso di interesse legale nel 2026 è l'1,6% annuo, fissato dal decreto del Ministero dell'Economia del 10 dicembre 2025 e in vigore dal 1° gennaio 2026. Il tasso viene aggiornato ogni anno con un decreto pubblicato entro il 15 dicembre, sulla base del rendimento medio dei titoli di Stato e dell'inflazione (art. 1284 c.c.).</p>"
         "<table><thead><tr><th>Dal</th><th>Tasso</th></tr></thead><tbody>"
         "<tr><td>1° gennaio 2020</td><td>0,05%</td></tr><tr><td>1° gennaio 2021</td><td>0,01%</td></tr>"
         "<tr><td>1° gennaio 2022</td><td>1,25%</td></tr><tr><td>1° gennaio 2023</td><td>5%</td></tr>"
         "<tr><td>1° gennaio 2024</td><td>2,5%</td></tr><tr><td>1° gennaio 2025</td><td>2%</td></tr>"
         "<tr><td>1° gennaio 2026</td><td>1,6%</td></tr></tbody></table>"),
        ("Quando si applicano gli interessi legali",
         "<p>Gli interessi legali si applicano ai debiti di denaro quando le parti non hanno pattuito un tasso diverso. Sono <strong>corrispettivi</strong> quando maturano su un credito liquido ed esigibile (art. 1282 c.c.) e <strong>moratori</strong> quando il debitore è in ritardo nel pagamento (art. 1224 c.c.). Si usano anche per la restituzione di somme non dovute, per il ravvedimento operoso sui tributi e per il deposito cauzionale dell'affitto.</p>"
         "<p>Dal momento della domanda giudiziale, se le parti non hanno stabilito altro, il tasso diventa quello più alto previsto per le transazioni commerciali (art. 1284, quarto comma, c.c.), che segue il tasso BCE maggiorato. Per le fatture tra imprese si applicano direttamente gli interessi moratori del D.Lgs. 231/2002.</p>"),
        ("Interessi legali sul deposito cauzionale dell'affitto",
         "<p>Il deposito cauzionale versato per una locazione abitativa, che non può superare tre mensilità, produce interessi legali a favore dell'inquilino, da pagare alla fine di ogni anno di locazione (art. 11 L. 392/1978). Su 1.500 € versati il 1° marzo 2025, gli interessi per il primo anno di contratto sono 29,03 €: 25,15 € al 2% per il 2025 e 3,88 € all'1,6% per i primi due mesi del 2026.</p>"
         "<p>Il calcolatore funziona allo stesso modo: inserisci l'importo della cauzione, la data del versamento e la fine dell'anno di locazione o la data di restituzione.</p>"),
        ("Interessi legali e anatocismo",
         "<p>Gli interessi legali sono semplici: non si sommano al capitale per produrre a loro volta altri interessi. L'anatocismo, cioè il calcolo di interessi sugli interessi, è ammesso solo nei casi dell'art. 1283 c.c.: dal giorno della domanda giudiziale o per accordo successivo alla scadenza, e solo su interessi dovuti per almeno sei mesi. Per la rivalutazione monetaria ISTAT o per gli interessi moratori commerciali servono calcoli diversi.</p>"),
    ],
    faqs=[
        ("Qual è il tasso di interesse legale nel 2026?", "Il tasso di interesse legale nel 2026 è l'1,6% annuo, fissato dal decreto MEF del 10 dicembre 2025 e in vigore dal 1° gennaio 2026."),
        ("Come si calcolano gli interessi legali?", "Gli interessi legali si calcolano moltiplicando il capitale per il tasso e per i giorni, e dividendo per 365; se il periodo attraversa più anni si applica a ogni tratto il tasso in vigore."),
        ("Da quando decorrono gli interessi legali?", "Gli interessi legali decorrono dal giorno in cui il credito è scaduto ed esigibile, oppure dalla messa in mora del debitore se si tratta di interessi moratori."),
        ("Gli interessi legali producono altri interessi?", "No, gli interessi legali non producono altri interessi, salvo i casi di anatocismo ammessi dall'art. 1283 c.c."),
        ("Il deposito cauzionale dell'affitto produce interessi?", "Sì, il deposito cauzionale di una locazione abitativa produce interessi legali a favore dell'inquilino, da corrispondere alla fine di ogni anno di locazione."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-termini-processuali"] = dict(
    title="Calcolo Termini Processuali Civili con Sospensione Feriale",
    desc="Calcola la scadenza dei termini processuali in avanti o a ritroso, con sospensione feriale di agosto, sabato e festivi (art. 155 c.p.c.). Esempi e termini Cartabia.",
    h1="Calcolo dei termini processuali",
    lead="Inserisci la data di partenza e la durata del termine in giorni: il calcolatore conta in avanti o a ritroso, salta la sospensione feriale di agosto e sposta la scadenza se cade di sabato o in un giorno festivo.",
    sections=[
        ("Come si calcolano i termini processuali?",
         "<p>I termini processuali civili si calcolano secondo l'art. 155 del codice di procedura civile: non si conta il giorno iniziale (<em>dies a quo</em>), si conta quello finale (<em>dies ad quem</em>) e si contano tutti i giorni intermedi, festivi compresi. Solo la scadenza viene spostata se cade in un giorno festivo o di sabato.</p>"
         "<ul><li><strong>Termini a giorni</strong>: si contano i giorni di calendario uno per uno.</li>"
         "<li><strong>Termini a mesi o ad anni</strong>: scadono nello stesso giorno del mese o dell'anno di partenza; se quel giorno non esiste (per esempio il 31) scadono l'ultimo giorno del mese.</li>"
         "<li><strong>Sabato e festivi</strong>: la scadenza è prorogata al primo giorno non festivo successivo. Il sabato è equiparato ai festivi dal 1° marzo 2006 (L. 263/2005).</li></ul>"
         "<p>Il calcolatore lavora sui termini a giorni, che sono la maggioranza; per un termine a mesi basta partire dalla stessa data del mese di scadenza.</p>"),
        ("La sospensione feriale dei termini",
         "<p>Dal 1° al 31 agosto di ogni anno il decorso dei termini processuali è sospeso (L. 742/1969). I giorni di agosto non si contano: se il termine inizia prima, riprende a decorrere dal 1° settembre; se inizia durante agosto, parte dal 1° settembre. Fino al 2014 la sospensione durava dal 1° agosto al 15 settembre.</p>"
         "<p><strong>Esempio</strong>: 30 giorni dal 20 luglio 2026. Si contano gli 11 giorni dal 21 al 31 luglio, si salta agosto e si contano 19 giorni a settembre: la data è sabato 19 settembre 2026, che diventa lunedì 21 settembre 2026. Senza sospensione la scadenza sarebbe mercoledì 19 agosto 2026.</p>"
         "<p>La sospensione non si applica alle cause di lavoro e previdenza, ai procedimenti cautelari, alle cause per alimenti e alle altre materie urgenti dell'art. 92 dell'ordinamento giudiziario (R.D. 12/1941): in questi casi togli la spunta dall'opzione.</p>"),
        ("Come si calcolano i termini a ritroso?",
         "<p>I termini a ritroso si contano all'indietro a partire da una data futura, di solito l'udienza: servono, per esempio, per la costituzione del convenuto o per il deposito delle memorie. Anche qui non si conta il giorno dell'udienza e si conta l'ultimo giorno a ritroso.</p>"
         "<p>Se la scadenza a ritroso cade di sabato o in un festivo, secondo l'orientamento prevalente della Cassazione (tra le altre Cass. 21335/2017) non si sposta in avanti ma si anticipa al primo giorno lavorativo precedente, per non ridurre il tempo a disposizione dell'altra parte. Il calcolatore applica questo criterio prudenziale e include la sospensione feriale anche nei termini a ritroso.</p>"),
        ("Termini liberi e principali termini dopo la riforma Cartabia",
         "<p>Nei <strong>termini liberi</strong> non si contano né il giorno iniziale né quello finale: tra i due atti devono intercorrere giorni «interi». Per calcolarli aggiungi un giorno alla durata del termine.</p>"
         "<p>La riforma del processo civile (D.Lgs. 149/2022, in vigore dal 28 febbraio 2023) ha ridefinito molti termini. Tra i più usati:</p>"
         "<table><thead><tr><th>Atto</th><th>Termine</th><th>Norma</th></tr></thead><tbody>"
         "<tr><td>Comparizione dopo la citazione</td><td>almeno 120 giorni liberi (150 se all'estero)</td><td>art. 163-bis c.p.c.</td></tr>"
         "<tr><td>Costituzione del convenuto</td><td>almeno 70 giorni prima dell'udienza</td><td>art. 166 c.p.c.</td></tr>"
         "<tr><td>Memorie integrative</td><td>40, 20 e 10 giorni prima dell'udienza</td><td>art. 171-ter c.p.c.</td></tr>"
         "<tr><td>Opposizione a decreto ingiuntivo</td><td>40 giorni dalla notifica</td><td>art. 641 c.p.c.</td></tr>"
         "<tr><td>Appello (termine breve)</td><td>30 giorni dalla notifica della sentenza</td><td>art. 325 c.p.c.</td></tr>"
         "<tr><td>Impugnazione (termine lungo)</td><td>6 mesi dalla pubblicazione</td><td>art. 327 c.p.c.</td></tr></tbody></table>"),
        ("Avvertenze sull'uso del calcolatore",
         "<p>Il calcolatore applica le regole generali e il calendario delle festività nazionali, compreso il 4 ottobre festivo dal 2026. Non conosce invece la festa del santo patrono del luogo in cui ha sede l'ufficio giudiziario, i termini fissati dal giudice con regole proprie e le eventuali sospensioni straordinarie. Verifica sempre il risultato sulla norma applicabile al tuo caso.</p>"),
    ],
    faqs=[
        ("Il sabato si considera festivo per le scadenze processuali?", "Sì, per le scadenze processuali il sabato è equiparato ai giorni festivi: se il termine cade di sabato è prorogato al lunedì (art. 155 c.p.c.)."),
        ("Come funziona la sospensione feriale dei termini?", "La sospensione feriale blocca il decorso dei termini processuali dal 1° al 31 agosto: i giorni di agosto non si contano e il termine riprende il 1° settembre."),
        ("Il giorno iniziale si conta nei termini processuali?", "No, il giorno iniziale non si conta: il termine inizia a decorrere dal giorno successivo alla notifica o all'evento."),
        ("Come si calcolano i termini a ritroso prima dell'udienza?", "I termini a ritroso si contano all'indietro dall'udienza escludendo il giorno dell'udienza; se la scadenza cade di sabato o in un festivo si anticipa al giorno lavorativo precedente."),
        ("Entro quanto si può impugnare una sentenza civile?", "Una sentenza civile si impugna entro 30 giorni dalla notifica (termine breve) oppure, se non è notificata, entro 6 mesi dalla pubblicazione (termine lungo)."),
        ("Il risultato del calcolatore è vincolante?", "No, il risultato è un ausilio al calcolo: la responsabilità della verifica del termine applicabile resta del professionista."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-contributo-unificato"] = dict(
    title="Calcolo Contributo Unificato 2026: tabella e importi",
    desc="Calcola il contributo unificato per valore della causa e grado di giudizio: tabella 2026, decreto ingiuntivo, appello +50%, Cassazione, esecuzioni ed esenzioni.",
    h1="Calcolo del contributo unificato",
    lead="Inserisci il valore della causa e il grado di giudizio: il calcolatore applica gli scaglioni dell'art. 13 del D.P.R. 115/2002 e restituisce l'importo da versare per l'iscrizione a ruolo.",
    sections=[
        ("Come si calcola il contributo unificato?",
         "<p>Il contributo unificato si calcola in base al valore della causa, al tipo di procedimento e al grado di giudizio. È la somma che chi inizia una causa deve versare per iscriverla a ruolo, e ha sostituito dal 2002 l'imposta di bollo e i diritti di cancelleria (D.P.R. 115/2002, artt. 9 e 13).</p>"
         "<table><thead><tr><th>Valore della causa</th><th>Contributo (primo grado)</th></tr></thead><tbody>"
         "<tr><td>fino a 1.100 €</td><td>43 €</td></tr><tr><td>oltre 1.100 e fino a 5.200 €</td><td>98 €</td></tr>"
         "<tr><td>oltre 5.200 e fino a 26.000 €</td><td>237 €</td></tr><tr><td>oltre 26.000 e fino a 52.000 €</td><td>518 €</td></tr>"
         "<tr><td>oltre 52.000 e fino a 260.000 €</td><td>759 €</td></tr><tr><td>oltre 260.000 e fino a 520.000 €</td><td>1.214 €</td></tr>"
         "<tr><td>oltre 520.000 €</td><td>1.686 €</td></tr><tr><td>valore indeterminabile</td><td>518 € (237 € davanti al giudice di pace)</td></tr></tbody></table>"
         "<p>Gli importi «fino a» sono compresi: una causa da 26.000 € paga 237 €. Il valore si dichiara nelle conclusioni dell'atto introduttivo secondo le regole degli artt. 10 e seguenti c.p.c.</p>"),
        ("Appello, Cassazione e decreto ingiuntivo",
         "<p>Per i giudizi di impugnazione il contributo è aumentato della metà, e per il ricorso in Cassazione è raddoppiato. Una causa da 30.000 € paga quindi 518 € in primo grado, 777 € in appello e 1.036 € in Cassazione. Se l'impugnazione è respinta integralmente o dichiarata inammissibile, il giudice può condannare la parte a versare un ulteriore importo pari al contributo dovuto, il cosiddetto «doppio contributo».</p>"
         "<p>Per il <strong>decreto ingiuntivo</strong> il contributo è ridotto alla metà rispetto alla tabella; nell'opposizione si paga invece l'importo pieno. Lo stesso dimezzamento vale per altri procedimenti speciali, come i procedimenti cautelari e possessori e la convalida di sfratto.</p>"),
        ("Esecuzioni, famiglia e lavoro: gli importi particolari",
         "<p>Alcuni procedimenti hanno importi fissi, indipendenti dal valore:</p>"
         "<table><thead><tr><th>Procedimento</th><th>Contributo</th></tr></thead><tbody>"
         "<tr><td>Espropriazione immobiliare</td><td>278 €</td></tr><tr><td>Esecuzione mobiliare e presso terzi</td><td>139 € (43 € fino a 2.500 €)</td></tr>"
         "<tr><td>Opposizione agli atti esecutivi</td><td>168 €</td></tr><tr><td>Separazione consensuale e divorzio congiunto</td><td>43 €</td></tr>"
         "<tr><td>Separazione giudiziale e divorzio contenzioso</td><td>98 €</td></tr></tbody></table>"
         "<p>Nelle cause di lavoro il contributo è ridotto alla metà, nelle controversie di previdenza è fisso a 43 €, ed è esente chi ha un reddito inferiore al triplo della soglia prevista per il patrocinio a spese dello Stato. Sono esenti anche i procedimenti per il mantenimento dei figli e chi è ammesso al gratuito patrocinio.</p>"),
        ("Quando il contributo aumenta e cosa si paga in più",
         "<p>Il contributo è aumentato della metà se il difensore non indica nell'atto il proprio indirizzo PEC o se la parte non indica il proprio codice fiscale (art. 13, comma 3-bis). All'iscrizione a ruolo si aggiunge di norma l'anticipazione forfettaria di 27 € per le notifiche d'ufficio, non dovuta, tra gli altri, nelle cause di lavoro e davanti al giudice di pace per le cause fino a 1.033 €.</p>"
         "<p>Chi propone una domanda riconvenzionale o una chiamata in causa che aumenta il valore della lite deve integrare il contributo. I processi tributario e amministrativo hanno tabelle proprie: davanti al TAR il ricorso ordinario costa 650 €.</p>"),
        ("Come si paga il contributo unificato",
         "<p>Il contributo unificato si paga con il sistema pagoPA, anche dal Portale dei servizi telematici del Ministero della Giustizia, e la ricevuta va depositata telematicamente con l'atto. Se è stato versato un importo superiore al dovuto si può chiedere il rimborso con apposita istanza alla cancelleria. In caso di dubbio sul valore o sulla tipologia del procedimento conviene verificare con la cancelleria competente.</p>"),
    ],
    faqs=[
        ("Quanto costa il contributo unificato per una causa civile?", "Il contributo unificato per una causa civile va da 43 € per le cause fino a 1.100 € a 1.686 € per quelle oltre 520.000 €; per il valore indeterminabile è 518 €."),
        ("Quanto è il contributo unificato per il decreto ingiuntivo?", "Per il decreto ingiuntivo il contributo unificato è ridotto alla metà dell'importo previsto per il valore del credito: per un credito di 15.000 € sono 118,50 €."),
        ("Quanto costa il contributo unificato in appello?", "In appello il contributo unificato è aumentato della metà rispetto al primo grado; in Cassazione è raddoppiato."),
        ("Le cause di lavoro pagano il contributo unificato?", "Le cause di lavoro pagano il contributo unificato ridotto alla metà; chi ha un reddito sotto il limite previsto dalla legge ne è esente."),
        ("Cos'è il doppio contributo unificato?", "Il doppio contributo unificato è l'importo ulteriore, pari al contributo dovuto, che la parte deve versare quando la sua impugnazione è respinta integralmente o dichiarata inammissibile."),
    ],
)

# =====================================================================================
UPDATES2["calcolo-sconto"] = dict(
    title="Calcolo Sconto Percentuale Online: prezzo scontato",
    desc="Calcola il prezzo scontato e il risparmio da prezzo e percentuale di sconto, anche con sconti successivi. Formule per trovare la percentuale e il prezzo originale.",
    h1="Calcolo dello sconto percentuale",
    lead="Inserisci il prezzo e la percentuale di sconto, e se serve un secondo sconto: scopri subito il prezzo finale e quanto risparmi in euro e in percentuale.",
    sections=[
        ("Come si calcola uno sconto percentuale?",
         "<p>Uno sconto percentuale si calcola moltiplicando il prezzo per la percentuale di sconto e dividendo per 100: il risultato è il risparmio, e il prezzo finale è il prezzo iniziale meno il risparmio. Su 80 € con il 25% di sconto si risparmiano 20 € e si pagano 60 €.</p>"
         "<table><thead><tr><th>Cosa cerchi</th><th>Formula</th><th>Esempio</th></tr></thead><tbody>"
         "<tr><td>Risparmio</td><td>prezzo × sconto ÷ 100</td><td>250 € al 30% → 75 €</td></tr>"
         "<tr><td>Prezzo scontato</td><td>prezzo × (1 − sconto ÷ 100)</td><td>250 € al 30% → 175 €</td></tr>"
         "<tr><td>Percentuale di sconto</td><td>(prezzo iniziale − finale) ÷ iniziale × 100</td><td>da 120 € a 90 € → 25%</td></tr>"
         "<tr><td>Prezzo originale</td><td>prezzo scontato ÷ (1 − sconto ÷ 100)</td><td>90 € dopo il 25% → 120 €</td></tr></tbody></table>"),
        ("Come capire la percentuale di sconto tra due prezzi",
         "<p>Per sapere di quanto è stato scontato un prodotto si sottrae il prezzo finale da quello iniziale, si divide per il prezzo iniziale e si moltiplica per 100. Un giubbotto che passa da 120 € a 90 € è scontato del 25%. Per calcolarlo puoi usare la variazione percentuale del <a href=\"../calcolo-percentuale/\">calcolo percentuale</a>: il risultato negativo corrisponde allo sconto.</p>"),
        ("Sconti successivi: perché 20% + 10% non fa 30%",
         "<p>Quando due sconti si applicano uno dopo l'altro, il secondo si calcola sul prezzo già scontato. Su 100 € uno sconto del 20% porta a 80 €, e un ulteriore 10% porta a 72 €: lo sconto complessivo è il 28%, non il 30%. Il calcolatore accetta un secondo sconto facoltativo e mostra il risparmio totale in euro e in percentuale.</p>"
         "<p>Per trovare lo sconto equivalente a due sconti successivi si usa la formula 1 − (1 − s1) × (1 − s2): con 20% e 10% si ottiene 1 − 0,8 × 0,9 = 0,28, cioè 28%.</p>"),
        ("Sconti a mente: 10%, 20%, 30% e 50%",
         "<p>Gli sconti più comuni si calcolano a mente partendo dal 10%, che si trova spostando la virgola di un posto: il 10% di 79 € è 7,90 €. Il 20% è il doppio (15,80 €), il 30% il triplo (23,70 €), il 5% la metà del 10% (3,95 €) e il 50% la metà del prezzo. Per sapere subito quanto pagherai, moltiplica il prezzo per la parte che resta: con il 30% di sconto paghi il 70%, cioè 79 × 0,7 = 55,30 €.</p>"),
        ("Saldi e prezzo di riferimento: cosa dice la legge",
         "<p>Quando un negozio o un sito annuncia una riduzione di prezzo, deve indicare come prezzo di riferimento il prezzo più basso applicato nei 30 giorni precedenti la riduzione (art. 17-bis del Codice del consumo, introdotto dal D.Lgs. 26/2023). Durante i saldi, regolati dalle regioni, il cartellino deve mostrare il prezzo originale, la percentuale di sconto e il prezzo finale. Calcolare lo sconto da soli è il modo più veloce per verificare che i numeri tornino.</p>"),
    ],
    faqs=[
        ("Come si calcola lo sconto del 30%?", "Lo sconto del 30% si calcola moltiplicando il prezzo per 0,30; il prezzo scontato è il prezzo moltiplicato per 0,70."),
        ("Come capisco la percentuale di sconto applicata?", "La percentuale di sconto si trova sottraendo il prezzo finale da quello iniziale, dividendo per il prezzo iniziale e moltiplicando per 100."),
        ("Come si risale al prezzo originale da quello scontato?", "Il prezzo originale si ottiene dividendo il prezzo scontato per 1 meno la percentuale di sconto in decimale: 90 € dopo il 25% di sconto corrispondono a 90 ÷ 0,75 = 120 €."),
        ("Come si calcolano due sconti successivi?", "Due sconti successivi si calcolano applicando il secondo sul prezzo già scontato: 100 € con il 20% e poi il 10% diventano 72 €, uno sconto totale del 28%."),
    ],
)
