# -*- coding: utf-8 -*-
"""Batch 3 (23 Dec 2026): keyword map fixes for the 7 priority pages.
Keyword targets from seo/calcolofacile/03-competitors-keyword-map (Semrush IT, Dec 2026).
Pattern copied from the low-AS winners: one H2 per rule, worked examples, tables, deeper FAQ, laws by article, sibling links.
All numbers come from calc-core.js. Merge: title/desc/h1/lead replace; add_sections append; replace_sections swap by heading; add_faqs append."""

UPDATES3 = {}

# =====================================================================================
UPDATES3["calcolo-codice-fiscale"] = dict(
    title="Calcolo Codice Fiscale Online: genera il codice gratis",
    desc="Calcola e genera il codice fiscale online da nome, cognome, data e comune di nascita, anche per nati all'estero. Gratis, con ogni carattere spiegato.",
    h1="Calcolo codice fiscale online",
    lead="Inserisci cognome, nome, sesso, data e comune di nascita: il generatore calcola subito il codice fiscale di 16 caratteri con lo stesso algoritmo dell'Agenzia delle Entrate.",
    add_sections=[
        ("Come generare il codice fiscale online gratis?",
         "<p>Per generare il codice fiscale online basta compilare il modulo qui sopra: il generatore applica le regole del D.M. 23 dicembre 1976 e crea il codice in meno di un secondo, senza registrazione e senza costi. Calcolare, generare o creare il codice fiscale sono la stessa operazione: cambia solo la parola usata nella ricerca.</p>"
         "<p>Il generatore è utile per compilare un modulo quando non hai la tessera sanitaria a portata di mano, per ricostruire il codice di un familiare di cui conosci i dati o per controllare un codice ricevuto. Il codice ufficiale resta quello attribuito dall'Agenzia delle Entrate.</p>"),
        ("Esempi di codici fiscali calcolati",
         "<p>Ecco alcuni esempi generati con il calcolatore di questa pagina. Puoi ripeterli inserendo gli stessi dati:</p>"
         "<table><thead><tr><th>Persona</th><th>Nascita</th><th>Codice fiscale</th></tr></thead><tbody>"
         "<tr><td>Mario Rossi, M</td><td>Roma, 1/1/1980</td><td>RSSMRA80A01H501U</td></tr>"
         "<tr><td>Laura Bianchi, F</td><td>Milano, 15/7/1995</td><td>BNCLRA95L55F205E</td></tr>"
         "<tr><td>Giuseppe Esposito, M</td><td>Napoli, 8/3/1972</td><td>SPSGPP72C08F839Y</td></tr>"
         "<tr><td>Anna Russo, F</td><td>Torino, 30/11/2001</td><td>RSSNNA01S70L219B</td></tr>"
         "<tr><td>Marco Romano, M</td><td>Germania, 20/5/1988</td><td>RMNMRC88E20Z112C</td></tr></tbody></table>"
         "<p>Nota come cambia il giorno per le donne: Anna Russo è nata il 30, che diventa 70. Per chi è nato all'estero il luogo è il codice dello Stato, Z112 per la Germania.</p>"),
        ("Dove si trova il proprio codice fiscale?",
         "<p>Il codice fiscale ufficiale si trova sulla tessera sanitaria, che vale anche come tesserino del codice fiscale, e sul certificato di attribuzione rilasciato dall'Agenzia delle Entrate. Lo trovi anche nel cassetto fiscale, nella dichiarazione dei redditi precompilata e nelle buste paga.</p>"
         "<p>Se hai perso la tessera puoi chiedere un duplicato gratuito online dal sito dell'Agenzia delle Entrate o presso un suo ufficio: arriva per posta all'indirizzo di residenza.</p>"),
        ("Come si richiede il codice fiscale per un cittadino straniero?",
         "<p>Un cittadino straniero che non ha ancora un codice fiscale lo chiede a un ufficio dell'Agenzia delle Entrate con il modello AA4/8 e un documento d'identità valido. Chi vive all'estero può rivolgersi al consolato italiano. Per chi entra in Italia per lavoro o ricongiungimento il codice viene spesso attribuito dallo Sportello Unico per l'immigrazione.</p>"
         "<p>Il calcolatore ti mostra in anticipo quale codice verrà generato: scegli lo Stato di nascita al posto del comune.</p>"
         "<table><thead><tr><th>Stato</th><th>Codice</th><th>Stato</th><th>Codice</th></tr></thead><tbody>"
         "<tr><td>Albania</td><td>Z100</td><td>Romania</td><td>Z129</td></tr>"
         "<tr><td>Francia</td><td>Z110</td><td>Spagna</td><td>Z131</td></tr>"
         "<tr><td>Germania</td><td>Z112</td><td>Svizzera</td><td>Z133</td></tr>"
         "<tr><td>Regno Unito</td><td>Z114</td><td>Ucraina</td><td>Z138</td></tr>"
         "<tr><td>Marocco</td><td>Z330</td><td>Stati Uniti</td><td>Z404</td></tr>"
         "<tr><td>Argentina</td><td>Z600</td><td>Brasile</td><td>Z602</td></tr></tbody></table>"),
        ("Si può trovare il codice fiscale di un'altra persona?",
         "<p>Il codice fiscale di un'altra persona si può calcolare solo se conosci tutti i suoi dati anagrafici: cognome, nome, sesso, data e luogo di nascita. Non esiste un elenco pubblico in cui cercarlo per nome. Per avere la certezza che il codice sia quello giusto, chiedilo direttamente all'interessato o verifica la corrispondenza con i dati anagrafici sul sito dell'Agenzia delle Entrate.</p>"
         "<p>Altri strumenti utili: con il <a href=\"../codice-fiscale-inverso/\">codice fiscale inverso</a> leggi i dati contenuti in un codice, con la <a href=\"../verifica-codice-fiscale/\">verifica del codice fiscale</a> controlli che sia scritto correttamente.</p>"),
    ],
    add_faqs=[
        ("Generare il codice fiscale online è gratis?", "Sì, generare il codice fiscale con questo calcolatore è gratis e non richiede registrazione. Anche il codice ufficiale e la tessera sanitaria vengono rilasciati gratuitamente dall'Agenzia delle Entrate."),
        ("Calcolare e generare il codice fiscale sono la stessa cosa?", "Sì: calcolare, generare o creare il codice fiscale indicano la stessa operazione, cioè ottenere i 16 caratteri a partire dai dati anagrafici."),
        ("Dove trovo il mio codice fiscale se ho perso la tessera sanitaria?", "Il codice fiscale si trova anche sul certificato di attribuzione, nel cassetto fiscale e nelle buste paga. Puoi chiedere un duplicato della tessera sanitaria online sul sito dell'Agenzia delle Entrate."),
        ("Il codice fiscale cambia se cambio nome o cognome?", "Sì, se cambiano cognome, nome, sesso o data di nascita, l'Agenzia delle Entrate attribuisce un nuovo codice fiscale. Il cambio di residenza invece non modifica il codice."),
        ("Le donne sposate cambiano codice fiscale?", "No, le donne sposate mantengono il codice fiscale calcolato sul cognome da nubili, perché in Italia il matrimonio non cambia il cognome anagrafico."),
        ("Come si calcola il codice fiscale con un doppio nome?", "Con un doppio nome si usano tutte le lettere dei nomi come se fossero una parola unica: le consonanti vengono prese dall'insieme dei due nomi."),
        ("Il codice fiscale è uguale alla partita IVA?", "No, il codice fiscale di una persona ha 16 caratteri, mentre la partita IVA ha 11 cifre. Per le società il codice fiscale numerico coincide spesso con la partita IVA."),
        ("Quanto è lungo il codice fiscale?", "Il codice fiscale delle persone fisiche è lungo 16 caratteri: 9 lettere e 7 numeri, tranne nei casi di omocodia in cui alcune cifre diventano lettere."),
        ("Posso usare il codice generato per aprire un conto o firmare un contratto?", "Per atti ufficiali usa sempre il codice riportato sulla tessera sanitaria o sul certificato dell'Agenzia delle Entrate. Il codice generato coincide quasi sempre, ma non in caso di omocodia."),
    ],
    related=["codice-fiscale-inverso", "verifica-codice-fiscale", "calcolo-giorni-tra-due-date", "calcolo-stipendio-netto"],
)

# =====================================================================================
UPDATES3["codice-fiscale-inverso"] = dict(
    title="Codice Fiscale Inverso: calcolo inverso online gratis",
    desc="Calcolo del codice fiscale inverso: inserisci i 16 caratteri e scopri data di nascita, sesso e comune o Stato estero di nascita. Gratis e immediato.",
    h1="Codice fiscale inverso: calcolo e decodifica online",
    lead="Incolla un codice fiscale di 16 caratteri: il calcolo codice fiscale inverso ricava data di nascita, sesso e luogo di nascita e controlla che il carattere di controllo sia corretto.",
    add_sections=[
        ("Esempi di calcolo del codice fiscale inverso",
         "<p>Ecco come il calcolo inverso legge due codici fiscali, blocco per blocco:</p>"
         "<table><thead><tr><th>Codice</th><th>Anno</th><th>Mese</th><th>Giorno e sesso</th><th>Luogo</th></tr></thead><tbody>"
         "<tr><td>RSSMRA80A01H501U</td><td>80: 1980</td><td>A: gennaio</td><td>01: giorno 1, maschio</td><td>H501: Roma</td></tr>"
         "<tr><td>BNCLRA95L55F205E</td><td>95: 1995</td><td>L: luglio</td><td>55: giorno 15, femmina</td><td>F205: Milano</td></tr></tbody></table>"
         "<p>Nel secondo codice il giorno 55 supera 40, quindi la persona è una donna nata il 15. Il secolo non è scritto nel codice: il calcolatore propone 1995 e mostra anche l'alternativa 2095, che si scarta da sola.</p>"),
        ("Tabella delle lettere dei mesi",
         "<p>Il nono carattere del codice fiscale indica il mese di nascita con una lettera. Le lettere sono scelte per evitare confusioni con i numeri:</p>"
         "<table><thead><tr><th>Lettera</th><th>Mese</th><th>Lettera</th><th>Mese</th></tr></thead><tbody>"
         "<tr><td>A</td><td>gennaio</td><td>H</td><td>giugno</td></tr>"
         "<tr><td>B</td><td>febbraio</td><td>L</td><td>luglio</td></tr>"
         "<tr><td>C</td><td>marzo</td><td>M</td><td>agosto</td></tr>"
         "<tr><td>D</td><td>aprile</td><td>P</td><td>settembre</td></tr>"
         "<tr><td>E</td><td>maggio</td><td>R</td><td>ottobre</td></tr>"
         "<tr><td>S</td><td>novembre</td><td>T</td><td>dicembre</td></tr></tbody></table>"
         "<p>Una lettera diversa da queste dodici in nona posizione indica che il codice è sbagliato: puoi controllarlo con la <a href=\"../verifica-codice-fiscale/\">verifica del codice fiscale</a>.</p>"),
        ("Come si legge il luogo di nascita: comuni e Stati esteri",
         "<p>I caratteri dal 12° al 15° sono il codice catastale del luogo di nascita. Per i comuni italiani è formato da una lettera e tre cifre, per esempio H501 per Roma, F205 per Milano, F839 per Napoli e L219 per Torino. Per chi è nato all'estero inizia con Z: Z112 Germania, Z110 Francia, Z129 Romania, Z404 Stati Uniti.</p>"
         "<p>Se il comune di nascita è stato soppresso o fuso con un altro, il codice catastale resta quello del comune originario. Il calcolatore mostra il nome attuale e, quando esistono, i nomi storici collegati allo stesso codice.</p>"),
    ],
    add_faqs=[
        ("Il calcolo del codice fiscale inverso è gratis?", "Sì, il calcolo inverso del codice fiscale è gratuito e avviene nel tuo browser, senza inviare il codice a nessun server."),
        ("Dal codice fiscale si può sapere l'età?", "Sì, dal codice fiscale si ricava la data di nascita e quindi l'età. Solo il secolo va dedotto: il calcolatore propone l'anno più plausibile."),
        ("Come capisco se una persona è nata all'estero dal codice fiscale?", "Una persona è nata all'estero quando il 12° carattere del codice fiscale è la lettera Z: le tre cifre successive indicano lo Stato."),
        ("Cosa significa la lettera L, M o N al posto di un numero?", "Le lettere L, M, N, P, Q, R, S, T, U e V al posto di cifre indicano un codice omocodico: ognuna sostituisce un numero da 0 a 9 e il calcolatore la riconverte prima di leggere i dati."),
        ("Il calcolo inverso funziona con il codice fiscale delle società?", "No, il codice fiscale delle società è numerico di 11 cifre e non contiene dati di nascita: il calcolo inverso riguarda solo le persone fisiche."),
    ],
    related=["calcolo-codice-fiscale", "verifica-codice-fiscale", "calcolo-giorni-tra-due-date"],
)

# =====================================================================================
UPDATES3["verifica-codice-fiscale"] = dict(
    title="Verifica Codice Fiscale Online: controllo gratuito",
    desc="Verifica codice fiscale online e controllo codice fiscale gratuito: struttura, data e carattere di controllo in un secondo. Nessun dato inviato.",
    h1="Verifica codice fiscale online",
    lead="Inserisci il codice da verificare: il controllo del codice fiscale esamina struttura, mese, giorno e carattere di controllo e ti dice subito se è scritto correttamente.",
    kw="verifica codice fiscale",
    add_sections=[
        ("Come verificare il codice fiscale sul sito dell'Agenzia delle Entrate?",
         "<p>Per sapere se un codice fiscale esiste davvero nell'Anagrafe Tributaria si usano i servizi gratuiti dell'Agenzia delle Entrate, accessibili senza registrazione dalla sezione dei servizi online. Ce ne sono due:</p>"
         "<ul><li><strong>Verifica del codice fiscale</strong>: dice se il codice è valido e registrato.</li>"
         "<li><strong>Verifica della corrispondenza con i dati anagrafici</strong>: controlla che il codice appartenga proprio alla persona con quel nome, cognome, sesso, data e luogo di nascita.</li></ul>"
         "<p>Questa pagina fa invece il controllo formale, utile mentre compili un modulo: è immediato e non invia i dati a nessuno. I due controlli si completano a vicenda.</p>"),
        ("Quali sono gli errori più comuni nel codice fiscale?",
         "<p>La maggior parte dei codici scartati contiene un errore di battitura. Questi sono i casi che incontriamo più spesso:</p>"
         "<table><thead><tr><th>Errore</th><th>Esempio</th><th>Cosa segnala la verifica</th></tr></thead><tbody>"
         "<tr><td>Lettera O al posto dello zero</td><td>RSSMRA8OA01H501U</td><td>Formato non valido</td></tr>"
         "<tr><td>Ultima lettera sbagliata</td><td>RSSMRA80A01H501A</td><td>Carattere di controllo errato, atteso U</td></tr>"
         "<tr><td>Lettera del mese inesistente</td><td>RSSMRA80Z01H501U</td><td>Formato non valido</td></tr>"
         "<tr><td>Carattere mancante</td><td>RSSMRA80A01H501</td><td>Formato non valido (15 caratteri)</td></tr>"
         "<tr><td>Due caratteri scambiati</td><td>RSSMAR80A01H501U</td><td>Carattere di controllo errato</td></tr></tbody></table>"
         "<p>Quando l'errore riguarda il carattere di controllo, lo strumento mostra la lettera attesa: confrontala con la tessera sanitaria prima di correggere.</p>"),
        ("Come funziona il controllo del codice fiscale nella fattura elettronica?",
         "<p>Nella fattura elettronica verso un privato il codice fiscale del cliente è obbligatorio. Il Sistema di Interscambio controlla che il codice esista in Anagrafe Tributaria e, se non lo trova, scarta la fattura, che va quindi corretta e inviata di nuovo.</p>"
         "<p>Controllare il codice prima dell'invio evita lo scarto. Se il codice risulta formalmente corretto ma la fattura viene scartata lo stesso, verifica la corrispondenza con i dati anagrafici sul sito dell'Agenzia delle Entrate o chiedi al cliente la tessera sanitaria.</p>"),
    ],
    add_faqs=[
        ("La verifica del codice fiscale online è gratuita?", "Sì, la verifica del codice fiscale su questa pagina è gratuita, così come i servizi di verifica dell'Agenzia delle Entrate."),
        ("Che differenza c'è tra verifica e controllo del codice fiscale?", "Nessuna: verifica e controllo del codice fiscale indicano la stessa operazione. Quello che cambia è se il controllo è solo formale, come qui, o anche sull'Anagrafe Tributaria, come sul sito dell'Agenzia."),
        ("Come verifico che un codice fiscale corrisponda a una persona?", "Per verificare che un codice fiscale corrisponda a una persona serve il servizio dell'Agenzia delle Entrate di verifica della corrispondenza con i dati anagrafici."),
        ("Perché la fattura elettronica viene scartata per il codice fiscale?", "La fattura elettronica viene scartata quando il codice fiscale del cliente non risulta in Anagrafe Tributaria: di solito per un errore di battitura o per dati sbagliati."),
        ("Un codice fiscale formalmente corretto è sempre valido?", "No, un codice fiscale formalmente corretto può non essere mai stato attribuito: la verifica formale controlla solo che sia costruito secondo le regole."),
        ("Posso verificare tanti codici fiscali insieme?", "Questo strumento controlla un codice alla volta. Per molti codici, per esempio un'anagrafica clienti, conviene usare le funzioni di controllo del proprio gestionale o i servizi dell'Agenzia delle Entrate."),
    ],
    related=["calcolo-codice-fiscale", "codice-fiscale-inverso", "calcolo-iva"],
)

# =====================================================================================
UPDATES3["calcolo-stipendio-netto"] = dict(
    title="Calcolo Stipendio Netto: da lordo a netto dalla RAL",
    desc="Calcolo stipendio netto dalla RAL: da lordo a netto con contributi INPS, IRPEF, detrazioni, cuneo fiscale e addizionali. Netto mensile e annuo.",
    h1="Calcolo stipendio netto dalla RAL",
    add_sections=[
        ("Da lordo a netto: quanto resta di ogni RAL?",
         "<p>Con un contratto a tempo indeterminato su 13 mensilità, le regole fiscali in vigore nel 2026 e le addizionali medie del calcolatore, la RAL si trasforma così:</p>"
         "<table><thead><tr><th>RAL</th><th>Contributi INPS</th><th>IRPEF netta</th><th>Addizionali</th><th>Netto annuo</th><th>Netto mensile (13)</th></tr></thead><tbody>"
         "<tr><td>20.000 €</td><td>1.838 €</td><td>1.366,70 €</td><td>459,50 €</td><td>17.207,57 €</td><td>1.323,66 €</td></tr>"
         "<tr><td>25.000 €</td><td>2.297,50 €</td><td>1.826,65 €</td><td>574,37 €</td><td>20.301,48 €</td><td>1.561,65 €</td></tr>"
         "<tr><td>30.000 €</td><td>2.757 €</td><td>3.221,60 €</td><td>689,25 €</td><td>23.332,16 €</td><td>1.794,78 €</td></tr>"
         "<tr><td>35.000 €</td><td>3.216,50 €</td><td>5.042,03 €</td><td>804,12 €</td><td>25.937,35 €</td><td>1.995,18 €</td></tr>"
         "<tr><td>40.000 €</td><td>3.676 €</td><td>7.540,09 €</td><td>919 €</td><td>27.864,91 €</td><td>2.143,45 €</td></tr>"
         "<tr><td>50.000 €</td><td>4.595 €</td><td>11.784,72 €</td><td>1.148,75 €</td><td>32.471,53 €</td><td>2.497,81 €</td></tr></tbody></table>"
         "<p>A 20.000 € il netto comprende anche la somma esente del cuneo fiscale (871,78 €), che non è tassata. Per un calcolo sul tuo caso inserisci la tua RAL nel calcolatore e scegli le addizionali del tuo comune.</p>"),
        ("Quanto pesano le addizionali regionali e comunali?",
         "<p>Le addizionali IRPEF si pagano sul reddito imponibile e dipendono da dove vivi. L'addizionale regionale ha un'aliquota base dell'1,23%, che molte regioni aumentano a scaglioni. L'addizionale comunale la decide ogni comune, di norma fino allo 0,8%; Roma applica lo 0,9%.</p>"
         "<p>Le addizionali si trattengono in busta paga a rate nell'anno successivo, mentre l'acconto comunale si paga nello stesso anno. Per questo due persone con la stessa RAL possono avere un netto diverso di qualche decina di euro al mese.</p>"),
        ("Cosa cambia con 12, 13 o 14 mensilità?",
         "<p>Il numero di mensilità non cambia il netto annuo, ma cambia quanto ricevi ogni mese. Con una RAL di 30.000 € e un netto annuo di 23.332,16 €, il netto mensile è circa 1.944 € su 12 mensilità, 1.795 € su 13 e 1.667 € su 14, perché la stessa cifra viene divisa per più buste paga.</p>"
         "<p>La tredicesima e la quattordicesima hanno comunque una tassazione propria, perché su di esse non si applicano le detrazioni mensili: puoi stimarle con il <a href=\"../calcolo-tredicesima/\">calcolo della tredicesima</a>.</p>"),
    ],
    add_faqs=[
        ("Come si passa da lordo a netto?", "Per passare da lordo a netto si tolgono dalla RAL i contributi INPS, poi l'IRPEF calcolata sul reddito imponibile meno le detrazioni, e infine le addizionali regionali e comunali."),
        ("Quanto è il netto con una RAL di 30.000 euro?", "Con una RAL di 30.000 € a tempo indeterminato e 13 mensilità il netto annuo stimato è 23.332,16 €, circa 1.795 € al mese."),
        ("Quanto è il netto con una RAL di 25.000 euro?", "Con una RAL di 25.000 € il netto annuo stimato è 20.301,48 €, cioè circa 1.562 € al mese su 13 mensilità."),
        ("Quanto è il netto con una RAL di 40.000 euro?", "Con una RAL di 40.000 € il netto annuo stimato è 27.864,91 €, circa 2.143 € al mese su 13 mensilità."),
        ("Il calcolatore dello stipendio netto vale per il tempo determinato?", "Sì, puoi scegliere tempo determinato: cambia la detrazione minima per lavoro dipendente, mentre i contributi a carico del lavoratore restano gli stessi."),
        ("Perché il netto in busta paga è diverso dal calcolo?", "Il netto in busta paga può differire per straordinari, assenze, conguagli, fondi pensione, addizionali dell'anno precedente o detrazioni per familiari a carico, che il calcolatore non considera."),
        ("Le detrazioni per figli a carico sono incluse?", "No, il calcolatore non include le detrazioni per familiari a carico. Per i figli fino a 21 anni oggi c'è l'Assegno unico, che si chiede all'INPS ed è pagato a parte."),
    ],
    related=["calcolo-tredicesima", "calcolo-tfr", "calcolo-pensione-netta", "calcolo-naspi", "calcolo-percentuale"],
)

# =====================================================================================
UPDATES3["calcolo-interessi-legali"] = dict(
    title="Calcolo Interessi Legali Online: tassi, formula ed esempi",
    h1="Calcolo interessi legali online",
    desc="Calcola gli interessi legali su un capitale tra due date con tutti i tassi dal 1990, compreso il 3,4% dal 1° gennaio 2027. Prospetto ed esempi.",
    lead="Inserisci capitale, data iniziale e data finale: il calcolatore applica il tasso di interesse legale in vigore in ogni periodo, compreso il 3,4% dal 2027, e mostra gli interessi anno per anno e il montante.",
    replace_sections={
        "Qual è il tasso di interesse legale nel 2026?": (
            "Qual è il tasso di interesse legale nel 2027?",
            "<p>Il tasso di interesse legale dal 1° gennaio 2027 è il 3,4% annuo, fissato dal decreto del Ministero dell'Economia del 14 dicembre 2026 (Gazzetta Ufficiale n. 291 del 15 dicembre 2026). Nel 2026 era l'1,6%. Il tasso viene aggiornato ogni anno con un decreto pubblicato entro il 15 dicembre, sulla base del rendimento medio dei titoli di Stato e dell'inflazione (art. 1284 c.c.).</p>"
            "<table><thead><tr><th>Dal</th><th>Tasso</th></tr></thead><tbody>"
            "<tr><td>1° gennaio 2020</td><td>0,05%</td></tr><tr><td>1° gennaio 2021</td><td>0,01%</td></tr>"
            "<tr><td>1° gennaio 2022</td><td>1,25%</td></tr><tr><td>1° gennaio 2023</td><td>5%</td></tr>"
            "<tr><td>1° gennaio 2024</td><td>2,5%</td></tr><tr><td>1° gennaio 2025</td><td>2%</td></tr>"
            "<tr><td>1° gennaio 2026</td><td>1,6%</td></tr><tr><td>1° gennaio 2027</td><td>3,4%</td></tr></tbody></table>"
            "<p>Per i periodi a cavallo di più anni il calcolatore applica a ogni tratto il tasso in vigore in quei giorni.</p>"),
    },
    add_sections=[
        ("Esempi di calcolo degli interessi legali",
         "<p>Questi esempi sono calcolati con il calcolatore di questa pagina (il giorno finale non è conteggiato):</p>"
         "<table><thead><tr><th>Capitale</th><th>Periodo</th><th>Tassi applicati</th><th>Interessi</th></tr></thead><tbody>"
         "<tr><td>10.000 €</td><td>1/1/2026 a 31/12/2026</td><td>1,6% per 364 giorni</td><td>159,56 €</td></tr>"
         "<tr><td>10.000 €</td><td>1/1/2027 a 31/12/2027</td><td>3,4% per 364 giorni</td><td>339,07 €</td></tr>"
         "<tr><td>1.000 €</td><td>15/3/2026 a 15/9/2026</td><td>1,6% per 184 giorni</td><td>8,07 €</td></tr>"
         "<tr><td>5.000 €</td><td>1/6/2025 a 1/6/2027</td><td>2% per 214 giorni, 1,6% per 365, 3,4% per 151</td><td>208,96 €</td></tr></tbody></table>"
         "<p>L'ultimo esempio mostra perché conviene un calcolatore: lo stesso capitale attraversa tre tassi diversi, e ogni tratto va calcolato a parte.</p>"),
        ("Interessi legali, moratori e commerciali: che differenza c'è?",
         "<p>Gli interessi legali sono quelli fissati ogni anno dal Ministero e si applicano quando le parti non hanno stabilito altro. Gli interessi moratori sono dovuti per il ritardo nel pagamento: tra privati coincidono con quelli legali, salvo un tasso diverso pattuito (art. 1224 c.c.).</p>"
         "<p>Nelle transazioni commerciali tra imprese, o tra imprese e pubblica amministrazione, si applicano invece gli interessi di mora del D.Lgs. 9 ottobre 2002, n. 231: il tasso BCE maggiorato di 8 punti percentuali, molto più alto del tasso legale. Lo stesso tasso si applica anche tra privati dal momento della domanda giudiziale, se le parti non hanno stabilito altro (art. 1284, quarto comma, c.c.).</p>"),
        ("Interessi legali e rivalutazione monetaria nei crediti di lavoro",
         "<p>Per i crediti di lavoro, come stipendi arretrati o TFR non pagato, la legge prevede sia gli interessi legali sia la rivalutazione monetaria secondo l'indice ISTAT (art. 429, terzo comma, c.p.c.). Gli interessi si calcolano sulle somme rivalutate anno per anno.</p>"
         "<p>Il calcolatore di questa pagina calcola solo gli interessi legali sul capitale: per un credito di lavoro somma prima la rivalutazione al capitale. Per stimare il TFR maturato puoi usare il <a href=\"../calcolo-tfr/\">calcolo del TFR</a>.</p>"),
        ("Interessi legali e ravvedimento operoso",
         "<p>Nel ravvedimento operoso, per mettersi in regola con un tributo versato in ritardo, si pagano l'imposta, la sanzione ridotta e gli interessi al tasso legale per i giorni di ritardo. Con l'aumento del tasso dal 1° gennaio 2027 anche il ravvedimento costa di più: sullo stesso debito, per lo stesso numero di giorni, gli interessi sono più del doppio rispetto al 2026.</p>"
         "<p>Per i giorni di ritardo puoi usare il <a href=\"../calcolo-giorni-tra-due-date/\">calcolo dei giorni tra due date</a>, poi inserisci le date qui per gli interessi.</p>"),
    ],
    add_faqs=[
        ("Qual è il tasso di interesse legale nel 2027?", "Il tasso di interesse legale nel 2027 è il 3,4% annuo, in vigore dal 1° gennaio 2027 con il decreto MEF del 14 dicembre 2026."),
        ("Qual era il tasso di interesse legale nel 2026?", "Nel 2026 il tasso di interesse legale era l'1,6% annuo, fissato dal decreto MEF del 10 dicembre 2025."),
        ("Come si calcolano gli interessi legali su più anni?", "Gli interessi legali su più anni si calcolano dividendo il periodo in tratti, applicando a ciascuno il tasso in vigore in quei giorni e sommando i risultati. Il calcolatore lo fa in automatico."),
        ("Gli interessi legali si calcolano su 365 o 360 giorni?", "Gli interessi legali si calcolano su un anno di 365 giorni, contando i giorni effettivi del periodo."),
        ("Che differenza c'è tra interessi legali e moratori?", "Gli interessi legali si applicano quando non è stato pattuito altro; gli interessi moratori sono dovuti per il ritardo nel pagamento e, nelle transazioni commerciali, seguono il tasso del D.Lgs. 231/2002."),
        ("Gli interessi legali sono tassati?", "Per chi li riceve, gli interessi legali sono in genere un reddito da dichiarare; il trattamento dipende dal tipo di credito. Per il tuo caso chiedi a un commercialista."),
        ("Quanto rende un capitale di 10.000 euro al tasso legale nel 2027?", "Un capitale di 10.000 € produce circa 339 € di interessi legali dal 1° gennaio al 31 dicembre 2027, al tasso del 3,4%."),
    ],
    related=["calcolo-termini-processuali", "calcolo-contributo-unificato", "calcolo-giorni-tra-due-date", "calcolo-tfr"],
)

# =====================================================================================
UPDATES3["calcolo-termini-processuali"] = dict(
    title="Calcolo Termini Processuali: scadenze e sospensione feriale",
    desc="Calcola i termini processuali civili in avanti o a ritroso, con sospensione feriale di agosto, sabato e festivi (art. 155 c.p.c.). Esempi e tabelle.",
    h1="Calcolo termini processuali",
    add_sections=[
        ("Esempi di calcolo dei termini processuali",
         "<p>Questi esempi sono calcolati con il calcolatore di questa pagina, con la sospensione feriale attiva:</p>"
         "<table><thead><tr><th>Dal</th><th>Termine</th><th>Data calcolata</th><th>Scadenza effettiva</th><th>Perché</th></tr></thead><tbody>"
         "<tr><td>15/1/2027</td><td>30 giorni</td><td>14/2/2027</td><td>lunedì 15/2/2027</td><td>Il 14 è domenica</td></tr>"
         "<tr><td>1/3/2027</td><td>40 giorni</td><td>10/4/2027</td><td>lunedì 12/4/2027</td><td>Il 10 è sabato</td></tr>"
         "<tr><td>10/7/2027</td><td>30 giorni</td><td>9/9/2027</td><td>giovedì 9/9/2027</td><td>Agosto (31 giorni) non conta</td></tr>"
         "<tr><td>20/6/2027</td><td>60 giorni</td><td>19/9/2027</td><td>lunedì 20/9/2027</td><td>Agosto non conta, il 19 è domenica</td></tr>"
         "<tr><td>30/12/2026</td><td>10 giorni</td><td>9/1/2027</td><td>lunedì 11/1/2027</td><td>Il 9 è sabato</td></tr></tbody></table>"
         "<p>Il secondo esempio corrisponde a un'opposizione a decreto ingiuntivo notificato il 1° marzo 2027 (40 giorni, art. 641 c.p.c.); il quarto a un ricorso per Cassazione con termine breve di 60 giorni (art. 325 c.p.c.).</p>"),
        ("Come si calcolano i termini a mesi e ad anni?",
         "<p>I termini a mesi e ad anni non si contano a giorni: scadono nel giorno del mese o dell'anno corrispondente a quello di partenza (art. 155, secondo comma, c.p.c., e art. 2963 c.c.). Se quel giorno non esiste nel mese di scadenza, il termine scade l'ultimo giorno del mese: un termine di un mese dal 31 gennaio scade il 28 febbraio, o il 29 negli anni bisestili.</p>"
         "<p>Il termine lungo per impugnare una sentenza è di 6 mesi dalla pubblicazione (art. 327 c.p.c.). Se il periodo comprende agosto, alla data ottenuta si aggiungono i 31 giorni della sospensione feriale. Il calcolatore lavora a giorni: per un termine a mesi trova prima la data corrispondente, poi usa il <a href=\"../calcolo-giorni-tra-due-date/\">calcolo dei giorni tra due date</a> per i controlli.</p>"),
        ("Quali procedimenti non hanno la sospensione feriale?",
         "<p>La sospensione feriale dal 1° al 31 agosto non si applica alle materie urgenti indicate dall'art. 3 della L. 742/1969 e dall'art. 92 dell'ordinamento giudiziario. Tra le principali:</p>"
         "<ul><li>controversie di lavoro e di previdenza e assistenza obbligatoria;</li>"
         "<li>procedimenti cautelari;</li>"
         "<li>cause per alimenti;</li>"
         "<li>procedimenti per convalida di sfratto;</li>"
         "<li>opposizione all'esecuzione;</li>"
         "<li>cause che il giudice dichiara urgenti.</li></ul>"
         "<p>Per questi casi togli la spunta della sospensione feriale nel calcolatore. In caso di dubbio conviene considerare il termine senza sospensione, che è sempre il più breve.</p>"),
    ],
    add_faqs=[
        ("Come si calcolano i termini processuali civili?", "I termini processuali civili si calcolano escludendo il giorno iniziale e includendo quello finale; se la scadenza cade di sabato o in un festivo, è prorogata al primo giorno non festivo (art. 155 c.p.c.)."),
        ("Quanto dura la sospensione feriale dei termini?", "La sospensione feriale dei termini processuali va dal 1° al 31 agosto di ogni anno: i 31 giorni di agosto non si contano."),
        ("Entro quanto si fa opposizione a un decreto ingiuntivo?", "L'opposizione a decreto ingiuntivo si propone entro 40 giorni dalla notifica (art. 641 c.p.c.), con la sospensione feriale se il periodo comprende agosto."),
        ("Qual è il termine per il ricorso in Cassazione?", "Il ricorso per Cassazione va proposto entro 60 giorni dalla notifica della sentenza (termine breve, art. 325 c.p.c.) oppure entro 6 mesi dalla pubblicazione se non è notificata (art. 327 c.p.c.)."),
        ("Il 4 ottobre è festivo per i termini processuali?", "Sì, dal 2026 il 4 ottobre, festa di San Francesco d'Assisi, è di nuovo festività nazionale (L. 151/2025): una scadenza che cade quel giorno è prorogata."),
        ("La festa del patrono sposta la scadenza?", "La festa del santo patrono del luogo in cui ha sede l'ufficio giudiziario può spostare la scadenza, ma il calcolatore non la conosce: controlla il calendario locale."),
        ("Il calcolatore vale anche per i termini penali e amministrativi?", "Il calcolatore segue le regole del processo civile. I termini del processo penale, amministrativo e tributario hanno regole in parte diverse: verifica la norma applicabile."),
    ],
    related=["calcolo-giorni-tra-due-date", "calcolo-interessi-legali", "calcolo-contributo-unificato"],
)

# =====================================================================================
UPDATES3["calcolo-giorni-tra-due-date"] = dict(
    title="Calcolo Giorni tra Due Date Online, anche lavorativi",
    desc="Calcolo giorni tra due date online: giorni di calendario, settimane, mesi e giorni lavorativi senza festivi. Gratis, con esempi e tabelle.",
    h1="Calcolo giorni tra due date",
    add_sections=[
        ("Esempi di calcolo dei giorni",
         "<p>Ecco alcuni calcoli fatti con lo strumento di questa pagina, senza contare il giorno finale:</p>"
         "<table><thead><tr><th>Dal</th><th>Al</th><th>Giorni</th><th>Settimane e giorni</th><th>Giorni lavorativi</th></tr></thead><tbody>"
         "<tr><td>1/1/2027</td><td>31/12/2027</td><td>364</td><td>52 settimane</td><td>253</td></tr>"
         "<tr><td>1/1/2027</td><td>1/3/2027</td><td>59</td><td>8 settimane e 3 giorni</td><td>39</td></tr>"
         "<tr><td>1/3/2027</td><td>31/3/2027</td><td>30</td><td>4 settimane e 2 giorni</td><td>21</td></tr>"
         "<tr><td>23/12/2026</td><td>25/12/2027</td><td>367</td><td>52 settimane e 3 giorni</td><td>255</td></tr></tbody></table>"
         "<p>Se vuoi contare anche il giorno finale, per esempio per la durata di un soggiorno o di un contratto, attiva l'opzione nel calcolatore: il risultato aumenta di un giorno.</p>"),
        ("Quanti giorni ha ogni mese?",
         "<p>Per i calcoli a mano serve sapere quanti giorni ha ogni mese:</p>"
         "<table><thead><tr><th>Mese</th><th>Giorni</th><th>Mese</th><th>Giorni</th></tr></thead><tbody>"
         "<tr><td>Gennaio</td><td>31</td><td>Luglio</td><td>31</td></tr>"
         "<tr><td>Febbraio</td><td>28 (29 negli anni bisestili)</td><td>Agosto</td><td>31</td></tr>"
         "<tr><td>Marzo</td><td>31</td><td>Settembre</td><td>30</td></tr>"
         "<tr><td>Aprile</td><td>30</td><td>Ottobre</td><td>31</td></tr>"
         "<tr><td>Maggio</td><td>31</td><td>Novembre</td><td>30</td></tr>"
         "<tr><td>Giugno</td><td>30</td><td>Dicembre</td><td>31</td></tr></tbody></table>"
         "<p>Un anno ha 365 giorni, 366 se è bisestile: lo è quando è divisibile per 4, tranne gli anni secolari non divisibili per 400. Il 2028 sarà bisestile.</p>"),
        ("Quali festività esclude il calcolo dei giorni lavorativi?",
         "<p>Per i giorni lavorativi il calcolatore esclude sabati, domeniche e queste festività nazionali:</p>"
         "<ul><li>1° gennaio, Capodanno, e 6 gennaio, Epifania;</li>"
         "<li>Lunedì dell'Angelo, il giorno dopo Pasqua (29 marzo nel 2027);</li>"
         "<li>25 aprile, Festa della Liberazione, e 1° maggio, Festa del lavoro;</li>"
         "<li>2 giugno, Festa della Repubblica, e 15 agosto, Ferragosto;</li>"
         "<li>4 ottobre, San Francesco d'Assisi, festivo dal 2026;</li>"
         "<li>1° novembre, 8 dicembre, 25 e 26 dicembre.</li></ul>"
         "<p>La festa del santo patrono del tuo comune non è inclusa, perché cambia da città a città. Per una scadenza di legge in tribunale usa il <a href=\"../calcolo-termini-processuali/\">calcolo dei termini processuali</a>, che applica anche la sospensione feriale.</p>"),
    ],
    add_faqs=[
        ("Come si calcolano i giorni tra due date?", "I giorni tra due date si calcolano sottraendo la data iniziale da quella finale: il calcolatore conta i giorni di calendario e, se vuoi, anche il giorno finale."),
        ("Quanti giorni ci sono in un anno?", "Un anno ha 365 giorni, 366 negli anni bisestili come il 2028."),
        ("Quanti giorni lavorativi ci sono nel 2027?", "Dal 1° gennaio al 31 dicembre 2027, senza contare il 31 dicembre, il calcolatore conta 253 giorni lavorativi, escludendo sabati, domeniche e festività nazionali."),
        ("Come si calcolano le settimane tra due date?", "Le settimane tra due date si ottengono dividendo i giorni per 7: il calcolatore mostra le settimane intere e i giorni che avanzano."),
        ("Il calcolo include il giorno finale?", "Per impostazione il calcolo non include il giorno finale; attiva l'opzione per contarlo, utile per durate come soggiorni o contratti."),
        ("Il calcolatore considera la festa del patrono?", "No, la festa del santo patrono non è inclusa perché cambia da comune a comune: se ti interessa, sottrai un giorno lavorativo a mano."),
        ("Come calcolo quanti giorni mancano a una data?", "Per sapere quanti giorni mancano a una data inserisci la data di oggi come data iniziale e la data che ti interessa come finale."),
    ],
    related=["calcolo-termini-processuali", "calcolo-interessi-legali", "calcolo-percentuale", "calcolo-codice-fiscale"],
)

EXTRA_SOURCES = {
    "calcolo-codice-fiscale": ["D.P.R. 29 settembre 1973, n. 605 (istituzione del codice fiscale)", "Agenzia delle Entrate: modello AA4/8 per l'attribuzione del codice fiscale"],
    "verifica-codice-fiscale": ["Agenzia delle Entrate: servizi di verifica del codice fiscale e della corrispondenza con i dati anagrafici"],
    "calcolo-interessi-legali": ["D.M. MEF 14 dicembre 2026, G.U. n. 291 del 15 dicembre 2026 (tasso 3,4% dal 1° gennaio 2027)", "D.Lgs. 9 ottobre 2002, n. 231 (interessi di mora commerciali)", "Art. 429, terzo comma, c.p.c. (crediti di lavoro)"],
    "calcolo-termini-processuali": ["Art. 325, 327 e 641 c.p.c.", "Art. 2963 Codice civile (computo dei termini a mesi)", "Art. 3 Legge 7 ottobre 1969, n. 742 e art. 92 R.D. 30 gennaio 1941, n. 12 (materie urgenti)"],
}
