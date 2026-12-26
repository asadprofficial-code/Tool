# -*- coding: utf-8 -*-
"""Upgraded content (Mega Prompt method) for the 5 highest-volume pages.
Outline = merged headings of the top Semrush IT competitors; facts verified Dec 2026; numbers from calc-core.js."""

UPDATES = {}

# =====================================================================================
UPDATES["calcolo-codice-fiscale"] = dict(
    title="Calcolo Codice Fiscale Online Gratis (anche estero)",
    desc="Calcola il codice fiscale online da nome, cognome, data e comune di nascita, anche per nati all'estero. Gratis, con spiegazione di ogni carattere.",
    h1="Calcolo del codice fiscale online",
    lead="Inserisci cognome, nome, sesso, data e comune di nascita: il calcolatore genera subito il codice fiscale di 16 caratteri con lo stesso algoritmo usato dall'Agenzia delle Entrate.",
    sections=[
        ("Come calcolare il codice fiscale online in 4 passaggi",
         "<p>Per calcolare il codice fiscale online bastano i dati anagrafici che trovi su un documento d'identità. Il calcolatore lavora nel tuo browser e restituisce il risultato appena scegli il comune.</p>"
         "<ol><li><strong>Cognome e nome</strong>: scrivili per intero, compresi secondi nomi e doppi cognomi. Accenti, apostrofi e spazi vengono ignorati.</li>"
         "<li><strong>Sesso</strong>: serve per il giorno di nascita, che per le donne viene aumentato di 40.</li>"
         "<li><strong>Data di nascita</strong>: giorno, mese e anno.</li>"
         "<li><strong>Comune o Stato estero di nascita</strong>: digita almeno due lettere e scegli la voce dall'elenco. Ogni comune ha un codice catastale di quattro caratteri, per esempio H501 per Roma e F205 per Milano.</li></ol>"
         "<p>Con il pulsante «Copia risultato» puoi incollare il codice in un modulo; «Condividi» crea un link con i dati già compilati. Nella tabella del risultato vedi a quale dato corrisponde ogni blocco di caratteri, così puoi controllare il calcolo da solo.</p>"),
        ("Che cos'è il codice fiscale e a cosa serve?",
         "<p>Il codice fiscale è il codice alfanumerico di 16 caratteri che identifica ogni persona nei rapporti con il fisco e la pubblica amministrazione italiana. È stato istituito dal D.P.R. 29 settembre 1973, n. 605 e viene attribuito dall'Agenzia delle Entrate, che lo registra nell'Anagrafe Tributaria.</p>"
         "<p>Il codice serve in moltissime situazioni quotidiane: è stampato sulla tessera sanitaria del Servizio Sanitario Nazionale, va indicato nella dichiarazione dei redditi, nei contratti d'affitto, per aprire un conto in banca, per le pratiche edilizie e catastali o per iscriversi a scuola. Lo ricevono anche i cittadini stranieri che lavorano, studiano o hanno rapporti con il fisco italiano.</p>"
         "<p>Società, associazioni ed enti hanno invece un codice fiscale numerico di 11 cifre, che per le imprese coincide di solito con la partita IVA: il calcolatore riguarda solo le persone fisiche.</p>"),
        ("Come si calcola il codice fiscale, carattere per carattere",
         "<p>Il codice fiscale delle persone fisiche si ottiene da cognome, nome, data, sesso e luogo di nascita secondo le regole fissate dal D.M. 12 marzo 1974 e aggiornate dal D.M. 23 dicembre 1976. Il risultato contiene 9 lettere e 7 numeri, divisi in sei blocchi:</p>"
         "<table><thead><tr><th>Caratteri</th><th>Dato</th><th>Regola</th><th>Esempio (Mario Rossi, Roma, 1/1/1980)</th></tr></thead><tbody>"
         "<tr><td>1–3</td><td>Cognome</td><td>Prime tre consonanti; se mancano si aggiungono le vocali e infine la X</td><td>RSS</td></tr>"
         "<tr><td>4–6</td><td>Nome</td><td>Con 4 o più consonanti: 1ª, 3ª e 4ª; altrimenti come il cognome</td><td>MRA</td></tr>"
         "<tr><td>7–8</td><td>Anno</td><td>Ultime due cifre dell'anno di nascita</td><td>80</td></tr>"
         "<tr><td>9</td><td>Mese</td><td>A gen · B feb · C mar · D apr · E mag · H giu · L lug · M ago · P set · R ott · S nov · T dic</td><td>A</td></tr>"
         "<tr><td>10–11</td><td>Giorno e sesso</td><td>Giorno di nascita; donne +40 (da 41 a 71)</td><td>01</td></tr>"
         "<tr><td>12–15</td><td>Luogo</td><td>Codice catastale del comune o codice Z dello Stato estero</td><td>H501</td></tr>"
         "<tr><td>16</td><td>Controllo</td><td>Lettera calcolata dai primi 15 caratteri</td><td>U</td></tr></tbody></table>"
         "<p>Due casi pratici chiariscono le regole più insidiose. Il nome <em>Gianfranco</em> ha sei consonanti (G, N, F, R, N, C): si salta la seconda e si prendono G, F, R. Un cognome corto come <em>Fo</em> ha una sola consonante e una sola vocale, quindi diventa FOX. Laura Bianchi, nata a Milano il 15 luglio 1995, ottiene BNCLRA95L55F205E: il giorno 15 diventa 55 perché si tratta di una donna.</p>"),
        ("Come si calcola il codice fiscale di chi è nato all'estero?",
         "<p>Il codice fiscale di una persona nata all'estero si calcola con le stesse regole, ma al posto del codice del comune si inserisce il codice dello Stato estero, formato dalla lettera Z seguita da tre cifre: Z112 per la Germania, Z602 per il Brasile, Z404 per gli Stati Uniti. Nel calcolatore basta scrivere il nome dello Stato al posto del comune.</p>"
         "<p>Questa regola vale sia per i cittadini italiani nati fuori dall'Italia sia per i cittadini stranieri. Per chi arriva in Italia il codice viene di solito assegnato dall'Agenzia delle Entrate, dallo Sportello Unico per l'immigrazione o dal consolato al momento della prima pratica: il calcolo online è utile per sapere in anticipo quale codice verrà generato.</p>"),
        ("Come funziona il carattere di controllo?",
         "<p>Il carattere di controllo è la sedicesima lettera del codice fiscale e serve a intercettare gli errori di battitura. Si ottiene convertendo ciascuno dei primi 15 caratteri in un numero, con una tabella per le posizioni dispari e una diversa per quelle pari, sommando i valori e dividendo il totale per 26: il resto della divisione indica la lettera (0 = A, 1 = B, fino a 25 = Z).</p>"
         "<p>Basta cambiare un solo carattere perché la lettera finale non torni più. Per questo un codice copiato male viene quasi sempre scoperto: puoi verificarlo con lo strumento di <a href=\"../verifica-codice-fiscale/\">verifica del codice fiscale</a>.</p>"),
        ("Perché il codice calcolato può essere diverso da quello vero?",
         "<p>Il codice calcolato può differire da quello ufficiale per due motivi principali. Il primo è l'<strong>omocodia</strong>: due persone con dati simili possono ottenere lo stesso codice, e in quel caso l'Agenzia delle Entrate sostituisce una o più cifre con lettere, partendo da destra (0=L, 1=M, 2=N, 3=P, 4=Q, 5=R, 6=S, 7=T, 8=U, 9=V), e ricalcola il carattere di controllo. Nessun calcolatore online può prevedere questa sostituzione.</p>"
         "<p>Il secondo motivo è il comune. Alcuni comuni sono stati soppressi, fusi o hanno cambiato nome, e chi è nato prima della modifica conserva il codice catastale del comune originario. Nell'elenco del calcolatore i comuni soppressi sono indicati come tali: se sei nato in un comune poi accorpato, scegli quello storico.</p>"),
        ("Il codice fiscale calcolato online ha valore legale?",
         "<p>No: il codice fiscale calcolato online è corretto dal punto di vista dell'algoritmo, ma l'unico codice valido è quello attribuito dall'Agenzia delle Entrate e riportato sulla tessera sanitaria o sul certificato di attribuzione. Il calcolo serve per compilare velocemente un modulo, ricostruire un codice dimenticato o controllare un dato.</p>"
         "<p>Per pratiche importanti, come una compravendita, una successione o un contratto, conviene verificare il codice con il servizio gratuito dell'Agenzia delle Entrate, che controlla se il codice esiste davvero nell'Anagrafe Tributaria. Se hai perso la tessera sanitaria puoi chiederne un duplicato online o presso un ufficio dell'Agenzia.</p>"),
    ],
    faqs=[
        ("Il calcolo del codice fiscale online è affidabile?", "Il calcolo del codice fiscale online è affidabile nella grande maggioranza dei casi, perché applica lo stesso algoritmo dell'Agenzia delle Entrate. Il risultato può differire solo in caso di omocodia o di comune di nascita soppresso."),
        ("Come si calcola il codice fiscale di un bambino appena nato?", "Il codice fiscale di un neonato si calcola esattamente come quello di un adulto, con i suoi dati anagrafici. Quello ufficiale viene attribuito dal comune o dall'ospedale al momento della dichiarazione di nascita."),
        ("Cosa significa la Z nel codice fiscale?", "La Z nei caratteri 12–15 del codice fiscale indica che la persona è nata all'estero: le tre cifre che seguono identificano lo Stato di nascita."),
        ("Posso calcolare il codice fiscale senza conoscere tutti i dati?", "No, per calcolare il codice fiscale servono tutti i dati: cognome, nome, sesso, data e luogo di nascita. Con un dato sbagliato o mancante si ottiene un codice diverso."),
        ("Da un codice fiscale si possono ricavare i dati di nascita?", "Sì, dal codice fiscale si ricavano data di nascita, sesso e luogo di nascita con il calcolo inverso; nome e cognome invece non sono ricostruibili. Usa lo strumento del codice fiscale inverso."),
        ("Il calcolatore conserva i dati che inserisco?", "No: il calcolatore del codice fiscale funziona interamente nel tuo browser e i dati inseriti non vengono inviati né salvati."),
    ],
)

# =====================================================================================
TAB_STIP = ("<table><thead><tr><th>RAL</th><th>Netto mensile (12)</th><th>Netto mensile (13)</th><th>Netto mensile (14)</th><th>Netto annuo</th></tr></thead><tbody>"
            "<tr><td>20.000 €</td><td>1.434 €</td><td>1.324 €</td><td>1.229 €</td><td>17.208 €</td></tr>"
            "<tr><td>25.000 €</td><td>1.692 €</td><td>1.562 €</td><td>1.450 €</td><td>20.301 €</td></tr>"
            "<tr><td>28.000 €</td><td>1.845 €</td><td>1.704 €</td><td>1.582 €</td><td>22.146 €</td></tr>"
            "<tr><td>30.000 €</td><td>1.944 €</td><td>1.795 €</td><td>1.667 €</td><td>23.332 €</td></tr>"
            "<tr><td>35.000 €</td><td>2.161 €</td><td>1.995 €</td><td>1.853 €</td><td>25.937 €</td></tr>"
            "<tr><td>40.000 €</td><td>2.322 €</td><td>2.143 €</td><td>1.990 €</td><td>27.865 €</td></tr>"
            "<tr><td>50.000 €</td><td>2.706 €</td><td>2.498 €</td><td>2.319 €</td><td>32.472 €</td></tr>"
            "<tr><td>60.000 €</td><td>3.122 €</td><td>2.881 €</td><td>2.676 €</td><td>37.458 €</td></tr>"
            "</tbody></table>")

UPDATES["calcolo-stipendio-netto"] = dict(
    title="Calcolo Stipendio Netto 2026: da RAL lordo a netto",
    desc="Calcola lo stipendio netto mensile dalla RAL con IRPEF 2026 (23-33-43%), detrazioni, cuneo fiscale e addizionali. Tabella netto 12, 13 e 14 mensilità.",
    h1="Calcolo dello stipendio netto 2026 dalla RAL",
    lead="Inserisci la RAL e il numero di mensilità: il calcolatore passa dallo stipendio lordo al netto applicando contributi INPS, IRPEF 2026, detrazioni, cuneo fiscale e addizionali, e mostra ogni passaggio.",
    sections=[
        ("Come si calcola lo stipendio netto dalla RAL?",
         "<p>Lo stipendio netto si calcola togliendo dalla RAL i contributi previdenziali a carico del dipendente e l'IRPEF al netto delle detrazioni, poi le addizionali regionale e comunale, e dividendo il risultato per il numero di mensilità. In sei passaggi:</p>"
         "<ol><li><strong>Contributi INPS</strong>: il 9,19% della RAL per la generalità dei lavoratori del settore privato, più l'1% sulla parte di retribuzione oltre 56.224 € (circolare INPS n. 6/2026). Gli apprendisti versano il 5,84%.</li>"
         "<li><strong>Reddito imponibile</strong>: RAL meno contributi.</li>"
         "<li><strong>IRPEF lorda</strong> per scaglioni: 23% fino a 28.000 €, 33% da 28.000 a 50.000 €, 43% oltre.</li>"
         "<li><strong>Detrazioni</strong> per lavoro dipendente e, tra 20.000 e 40.000 €, l'ulteriore detrazione del cuneo fiscale.</li>"
         "<li><strong>Addizionali IRPEF</strong> regionale e comunale, che dipendono da dove hai la residenza.</li>"
         "<li><strong>Bonus</strong>: somma esente del cuneo fiscale fino a 20.000 € e, nei casi previsti, trattamento integrativo.</li></ol>"
         "<p>Il calcolatore esegue tutti i passaggi e li mostra in una tabella, così puoi confrontare ogni voce con il tuo cedolino.</p>"),
        ("Esempio: quanto netto con una RAL di 30.000 euro?",
         "<p>Con una RAL di 30.000 € nel 2026 lo stipendio netto è di circa 1.795 € al mese su 13 mensilità, cioè 23.332 € l'anno. Ecco il calcolo passo per passo, con addizionale regionale 1,73% e comunale 0,8%:</p>"
         "<table><thead><tr><th>Voce</th><th>Importo annuo</th></tr></thead><tbody>"
         "<tr><td>RAL</td><td>30.000,00 €</td></tr><tr><td>Contributi INPS 9,19%</td><td>− 2.757,00 €</td></tr>"
         "<tr><td>Reddito imponibile</td><td>27.243,00 €</td></tr><tr><td>IRPEF lorda (23%)</td><td>6.265,89 €</td></tr>"
         "<tr><td>Detrazione lavoro dipendente</td><td>− 2.044,29 €</td></tr><tr><td>Ulteriore detrazione cuneo fiscale</td><td>− 1.000,00 €</td></tr>"
         "<tr><td>IRPEF netta</td><td>3.221,60 €</td></tr><tr><td>Addizionali regionale e comunale</td><td>− 689,25 €</td></tr>"
         "<tr><td><strong>Netto annuo</strong></td><td><strong>23.332,16 €</strong></td></tr></tbody></table>"
         "<p>Diviso per 12 mensilità il netto è 1.944 € al mese, per 14 mensilità 1.667 €. Il netto annuo non cambia: cambia solo come viene distribuito durante l'anno.</p>"),
        ("Tabella RAL-netto 2026 su 12, 13 e 14 mensilità",
         "<p>La tabella mostra lo stipendio netto mensile medio per le RAL più comuni, calcolato con le regole 2026 per un dipendente privato a tempo indeterminato, senza familiari a carico, con addizionale regionale 1,73% e comunale 0,8%.</p>"
         + TAB_STIP +
         "<p>Oltre i 28.000 € di reddito molte regioni applicano un'addizionale regionale progressiva più alta dell'1,73%: per redditi medio-alti il netto reale può quindi essere più basso di qualche decina di euro al mese. Inserisci nel calcolatore l'aliquota della tua regione per un risultato più preciso.</p>"),
        ("Aliquote IRPEF 2026, detrazioni e cuneo fiscale",
         "<p>Nel 2026 l'IRPEF ha tre aliquote: la Legge di Bilancio 2026 (L. 199/2025) ha abbassato la seconda dal 35% al 33%.</p>"
         "<table><thead><tr><th>Reddito imponibile</th><th>Aliquota IRPEF</th></tr></thead><tbody><tr><td>fino a 28.000 €</td><td>23%</td></tr><tr><td>da 28.000 a 50.000 €</td><td>33%</td></tr><tr><td>oltre 50.000 €</td><td>43%</td></tr></tbody></table>"
         "<p>La <strong>detrazione per lavoro dipendente</strong> (art. 13 TUIR) vale 1.955 € fino a 15.000 € di reddito, scende gradualmente fino ad azzerarsi a 50.000 € e aumenta di 65 € per i redditi tra 25.000 e 35.000 €. Questo meccanismo di riduzione progressiva è il cosiddetto <em>décalage</em> delle detrazioni.</p>"
         "<p>Il <strong>taglio del cuneo fiscale</strong> (L. 207/2024) ha due forme. Fino a 20.000 € di reddito il dipendente riceve una somma esente da tasse pari al 7,1% del reddito di lavoro fino a 8.500 €, al 5,3% tra 8.500 e 15.000 € e al 4,8% tra 15.000 e 20.000 €. Tra 20.000 e 32.000 € spetta invece un'ulteriore detrazione di 1.000 €, che si riduce fino a zero a 40.000 €.</p>"
         "<p>Per il 2027 il disegno di legge di Bilancio propone di estendere l'aliquota del 33% fino a 55.000 €: finché la legge non è approvata, il calcolatore usa le aliquote in vigore.</p>"),
        ("Come passare dal lordo mensile alla RAL",
         "<p>La RAL si ottiene moltiplicando lo stipendio lordo mensile per il numero di mensilità previste dal contratto: 2.000 € lordi al mese valgono 24.000 € di RAL su 12 mensilità, 26.000 € su 13 e 28.000 € su 14. La trovi anche nella lettera di assunzione o nella Certificazione Unica, alla voce dei redditi di lavoro dipendente.</p>"
         "<p>Se conosci solo il lordo mensile, calcola prima la RAL e inseriscila nel calcolatore. Per tredicesima e quattordicesima esistono strumenti dedicati, come il <a href=\"../calcolo-tredicesima/\">calcolo della tredicesima</a>.</p>"),
        ("Perché la busta paga può essere diversa dal calcolo?",
         "<p>Il netto in busta paga può differire dalla stima perché il calcolo usa un caso standard: lavoratore a tempo pieno per tutto l'anno, nessun familiare a carico, nessuna voce variabile. Le differenze più frequenti dipendono da:</p>"
         "<ul><li><strong>Familiari a carico</strong>: coniuge e altri familiari danno diritto a detrazioni aggiuntive; per i figli sotto i 21 anni c'è invece l'Assegno Unico INPS, che non passa dalla busta paga.</li>"
         "<li><strong>Addizionali</strong>: vengono trattenute in rate nell'anno successivo, quindi il cedolino di oggi riflette le aliquote dell'anno prima.</li>"
         "<li><strong>Benefit</strong>: i buoni pasto elettronici sono esenti fino a 10 € al giorno dal 2026 (4 € quelli cartacei), i fringe benefit fino a 1.000 € l'anno (2.000 € con figli a carico).</li>"
         "<li><strong>Voci variabili</strong>: straordinari, ferie non godute, premi di risultato, conguagli di fine anno e contratti part-time o iniziati durante l'anno.</li></ul>"
         "<p>Per verificare un cedolino specifico rivolgiti all'ufficio del personale o a un consulente del lavoro.</p>"),
    ],
    faqs=[
        ("Quanto è il netto di una RAL di 30.000 euro nel 2026?", "Con una RAL di 30.000 € nel 2026 il netto è di circa 23.330 € l'anno: 1.795 € al mese su 13 mensilità, 1.944 € su 12 e 1.667 € su 14, senza familiari a carico e con addizionali medie."),
        ("Il calcolatore tiene conto delle novità fiscali 2026?", "Sì, il calcolatore dello stipendio netto applica le aliquote IRPEF 2026 (23%, 33%, 43%), le detrazioni per lavoro dipendente, il taglio del cuneo fiscale e l'aliquota INPS aggiuntiva dell'1% oltre 56.224 €."),
        ("Che differenza c'è tra stipendio lordo e netto?", "Lo stipendio lordo è l'importo prima di contributi e tasse; lo stipendio netto è quello che ricevi effettivamente dopo le trattenute INPS, l'IRPEF e le addizionali."),
        ("Cosa si intende per décalage delle detrazioni?", "Il décalage delle detrazioni è la riduzione progressiva delle detrazioni al crescere del reddito: la detrazione per lavoro dipendente parte da 1.955 € e scende fino ad azzerarsi a 50.000 €."),
        ("Il calcolo vale per part-time e contratti a termine?", "Sì, per part-time e contratti a tempo determinato il calcolo è lo stesso: inserisci la retribuzione lorda effettivamente percepita nell'anno. Per i contratti a termine la detrazione minima è più alta (1.380 € invece di 690 €)."),
        ("L'Assegno Unico è incluso nel netto?", "No, l'Assegno Unico per i figli è pagato direttamente dall'INPS e non fa parte dello stipendio netto in busta paga."),
    ],
)

# =====================================================================================
UPDATES["calcolo-giorni-tra-due-date"] = dict(
    title="Calcolo Giorni tra Due Date Online (anche lavorativi)",
    desc="Calcola quanti giorni ci sono tra due date, in settimane, mesi e anni, e i giorni lavorativi esclusi weekend e festività italiane 2026. Gratis.",
    h1="Calcolo dei giorni tra due date",
    lead="Scegli la data iniziale e la data finale: il calcolatore conta i giorni di calendario, li scompone in anni, mesi e settimane e indica quanti giorni lavorativi ci sono nel periodo, festività italiane comprese.",
    sections=[
        ("Come si contano i giorni tra due date?",
         "<p>I giorni tra due date si contano sottraendo la data iniziale da quella finale: per impostazione predefinita il primo giorno non si conta e l'ultimo sì. Dal 1° al 10 gennaio passano quindi 9 giorni, come vuole la regola giuridica <em>dies a quo non computatur</em> applicata dall'art. 2963 del Codice civile e dall'art. 155 del codice di procedura civile.</p>"
         "<p>In alcune situazioni però servono entrambi gli estremi. Per un periodo di ferie, un corso o la durata di un contratto si contano anche il primo e l'ultimo giorno: dal 1° al 10 gennaio diventano 10 giorni. Nel calcolatore basta attivare «Includi anche il giorno finale».</p>"
         "<table><thead><tr><th>Modalità</th><th>Quando si usa</th><th>1–10 gennaio</th></tr></thead><tbody>"
         "<tr><td>Iniziale escluso, finale incluso</td><td>Scadenze, termini di legge, prescrizione</td><td>9 giorni</td></tr>"
         "<tr><td>Entrambi inclusi</td><td>Ferie, permessi, durata di un soggiorno o di un contratto</td><td>10 giorni</td></tr></tbody></table>"),
        ("Quanti giorni lavorativi ci sono tra due date?",
         "<p>I giorni lavorativi tra due date si ottengono contando i giorni dal lunedì al venerdì ed escludendo le festività nazionali che cadono nel periodo. Il calcolatore li conta in automatico per qualunque anno, calcolando anche la data della Pasqua.</p>"
         "<p>Nel 2026 i giorni lavorativi sono 254 e nel 2027 sono ancora 254. Le festività nazionali sono 13 dopo che la Legge 151/2025 ha reso di nuovo festivo il 4 ottobre, festa di San Francesco d'Assisi:</p>"
         "<table><thead><tr><th>Festività</th><th>Data 2026</th></tr></thead><tbody>"
         "<tr><td>Capodanno</td><td>giovedì 1 gennaio</td></tr><tr><td>Epifania</td><td>martedì 6 gennaio</td></tr>"
         "<tr><td>Pasqua e Lunedì dell'Angelo</td><td>5 e 6 aprile</td></tr><tr><td>Festa della Liberazione</td><td>sabato 25 aprile</td></tr>"
         "<tr><td>Festa del Lavoro</td><td>venerdì 1 maggio</td></tr><tr><td>Festa della Repubblica</td><td>martedì 2 giugno</td></tr>"
         "<tr><td>Ferragosto</td><td>sabato 15 agosto</td></tr><tr><td>San Francesco d'Assisi</td><td>domenica 4 ottobre</td></tr>"
         "<tr><td>Ognissanti</td><td>domenica 1 novembre</td></tr><tr><td>Immacolata</td><td>martedì 8 dicembre</td></tr>"
         "<tr><td>Natale e Santo Stefano</td><td>25 e 26 dicembre</td></tr></tbody></table>"
         "<p>Il 4 novembre non è festivo: la Legge 27/2024 lo riconosce come Giornata dell'Unità nazionale senza effetti civili. Non sono inclusi neppure i santi patroni, perché cambiano da comune a comune: se nel tuo comune cade un patrono, sottrai un giorno.</p>"),
        ("Come calcolare anni, mesi e giorni tra due date",
         "<p>Per avere la durata in anni, mesi e giorni il calcolatore conta prima gli anni interi, poi i mesi interi del calendario e infine i giorni rimanenti. È lo stesso metodo che si usa per l'età anagrafica o l'anzianità di servizio.</p>"
         "<p>Dividere il totale dei giorni per 30 o per 365 dà invece risultati approssimati, perché i mesi durano da 28 a 31 giorni e ogni quattro anni c'è un anno bisestile. Per esempio dal 15 marzo al 10 giugno 2026 passano 87 giorni, cioè 2 mesi e 26 giorni oppure 12 settimane e 3 giorni; di questi, 59 sono lavorativi.</p>"),
        ("Come si fanno i conti a mano e con gli anni bisestili",
         "<p>Per contare a mano i giorni tra due date somma i giorni rimasti nel mese iniziale, i giorni dei mesi interi e i giorni del mese finale. Dal 15 marzo al 10 giugno: 16 giorni di marzo, 30 di aprile, 31 di maggio e 10 di giugno, per un totale di 87.</p>"
         "<p>Un anno bisestile ha 366 giorni perché febbraio ne ha 29: il 2024 era bisestile e il prossimo sarà il 2028. Gli anni divisibili per 100 sono bisestili solo se sono divisibili anche per 400, per questo il 2000 lo era e il 2100 non lo sarà. Il calcolatore applica queste regole automaticamente.</p>"),
        ("Come calcolare i giorni tra due date in Excel",
         "<p>In Excel i giorni tra due date si calcolano con una semplice sottrazione: se la data iniziale è in A1 e quella finale in B1, la formula <code>=B1-A1</code> restituisce i giorni (formatta la cella come numero). Per includere entrambi gli estremi aggiungi 1.</p>"
         "<ul><li><code>=GIORNI.LAVORATIVI.TOT(A1;B1)</code> conta i giorni dal lunedì al venerdì, estremi inclusi; nel terzo argomento puoi indicare un intervallo con le festività.</li>"
         "<li><code>=DATA.DIFF(A1;B1;\"y\")</code> restituisce gli anni interi; con \"ym\" ottieni i mesi rimanenti e con \"md\" i giorni.</li></ul>"
         "<p>Excel non conosce le festività italiane: devi inserirle tu, compresa la Pasqua che cambia ogni anno. Il calcolatore online le include già.</p>"),
        ("Si può usare per una scadenza di legge?",
         "<p>Il calcolo dei giorni tra due date è utile per un primo controllo, ma le scadenze processuali seguono regole aggiuntive: la sospensione feriale dal 1° al 31 agosto (L. 742/1969) e la proroga al primo giorno non festivo quando il termine cade di sabato o in un giorno festivo. Per questi casi usa il <a href=\"../calcolo-termini-processuali/\">calcolo dei termini processuali</a>, che applica entrambe le regole.</p>"),
    ],
    faqs=[
        ("Il giorno iniziale si conta?", "Di regola il giorno iniziale non si conta e quello finale sì; per ferie, permessi o contratti si contano invece entrambi gli estremi attivando l'opzione apposita."),
        ("Quanti giorni lavorativi ci sono nel 2026?", "Nel 2026 i giorni lavorativi dal lunedì al venerdì sono 254, tolte le festività nazionali che cadono nei giorni feriali; il santo patrono locale non è compreso."),
        ("Il sabato è un giorno lavorativo?", "Nel calcolo dei giorni lavorativi il sabato è escluso, come nella settimana corta di cinque giorni; molti contratti lo considerano però giorno feriale non lavorativo, e per le scadenze processuali è equiparato ai festivi."),
        ("Il 4 novembre è un giorno festivo?", "No, il 4 novembre non è un giorno festivo: è la Giornata dell'Unità nazionale e delle Forze armate, che per legge non produce effetti civili."),
        ("Quanti giorni ha un anno bisestile?", "Un anno bisestile ha 366 giorni, uno in più del normale perché febbraio ne ha 29; il prossimo anno bisestile è il 2028."),
        ("Cosa succede se la data iniziale è successiva a quella finale?", "Se la data iniziale è successiva a quella finale il calcolatore inverte automaticamente le due date e indica comunque i giorni che le separano."),
    ],
)

# =====================================================================================
UPDATES["calcolo-percentuale"] = dict(
    title="Calcolo Percentuale Online: formule ed esempi",
    desc="Calcola la percentuale di un numero, che percentuale è un valore su un altro, il totale, aumenti, sconti e variazioni percentuali. Gratis, con formule.",
    h1="Calcolo della percentuale online",
    lead="Scegli il tipo di calcolo, inserisci i due valori e ottieni subito il risultato: percentuale di un numero, incidenza percentuale, totale, variazione, aumento o riduzione.",
    sections=[
        ("Le formule per calcolare la percentuale",
         "<p>Per calcolare la percentuale di un numero si moltiplica il numero per la percentuale e si divide per 100. Tutti gli altri calcoli con le percentuali derivano da questa stessa relazione tra parte, totale e percentuale:</p>"
         "<table><thead><tr><th>Cosa vuoi sapere</th><th>Formula</th><th>Esempio</th></tr></thead><tbody>"
         "<tr><td>Quanto è il X% di Y (la parte)</td><td>Y × X ÷ 100</td><td>20% di 150 = 30</td></tr>"
         "<tr><td>Che percentuale è X su Y (incidenza)</td><td>X ÷ Y × 100</td><td>30 su 150 = 20%</td></tr>"
         "<tr><td>Di quale numero Y è il X% (il totale)</td><td>Y × 100 ÷ X</td><td>30 è il 20% di 150</td></tr>"
         "<tr><td>Variazione da X a Y</td><td>(Y − X) ÷ X × 100</td><td>da 80 a 100 = +25%</td></tr>"
         "<tr><td>Y aumentato del X%</td><td>Y × (1 + X ÷ 100)</td><td>150 + 10% = 165</td></tr>"
         "<tr><td>Y diminuito del X%</td><td>Y × (1 − X ÷ 100)</td><td>150 − 10% = 135</td></tr></tbody></table>"
         "<p>Nel calcolatore scegli la riga che ti serve dal menu: il risultato compare con la formula già applicata.</p>"),
        ("Come si calcola la percentuale di un numero?",
         "<p>La percentuale di un numero si calcola moltiplicando il numero per la percentuale e dividendo per 100: il 15% di 1.000 è 1.000 × 15 ÷ 100 = 150. Puoi anche trasformare la percentuale in decimale (15% = 0,15) e fare una sola moltiplicazione.</p>"
         "<p>Lo stesso risultato si ottiene con una proporzione, il metodo che si insegna a scuola: parte : totale = percentuale : 100. Per il 20% di 60 si scrive x : 60 = 20 : 100, quindi x = 60 × 20 ÷ 100 = 12. Sapere che il simbolo % significa «per cento», cioè una frazione con denominatore 100, aiuta a non sbagliare: il 60% equivale a 60/100.</p>"),
        ("Come si calcola che percentuale è un numero rispetto a un altro?",
         "<p>Per sapere che percentuale rappresenta un numero rispetto a un altro si divide la parte per il totale e si moltiplica per 100. Se in una classe di 300 alunni 75 portano gli occhiali, 75 ÷ 300 × 100 = 25%. È il calcolo dell'<strong>incidenza percentuale</strong>, usato per esempio per capire quanto pesa una spesa sul reddito mensile.</p>"
         "<p>Il metodo vale anche per le frazioni: 3/4 diventa 3 ÷ 4 × 100 = 75%, 9/10 diventa 90%. Al contrario, per passare dalla percentuale alla frazione basta scrivere la percentuale su 100 e semplificare: 15% = 15/100 = 3/20.</p>"),
        ("Come trovare il totale partendo dalla percentuale",
         "<p>Per risalire al totale conoscendo una parte e la sua percentuale si moltiplica la parte per 100 e si divide per la percentuale. Se 30 € corrispondono al 20% di una spesa, la spesa totale è 30 × 100 ÷ 20 = 150 €. Nel calcolatore scegli «Di quale numero Y è il X%».</p>"
         "<p>Questo calcolo si usa quando conosci solo il risultato finale, per esempio un acconto pari al 30% del prezzo o i voti ottenuti da un partito in percentuale. Attenzione a un caso molto comune: per togliere un aumento percentuale non si sottrae la stessa percentuale, ma si divide. Un prezzo di 122 € IVA inclusa vale 122 ÷ 1,22 = 100 € senza IVA, come spiega il <a href=\"../calcolo-iva/\">calcolo IVA e scorporo</a>.</p>"),
        ("Variazione percentuale, aumenti e sconti successivi",
         "<p>La variazione percentuale misura di quanto è cambiato un valore rispetto al valore iniziale: (valore finale − valore iniziale) ÷ valore iniziale × 100. Se il fatturato passa da 80.000 a 100.000 € la crescita è del 25%; se un titolo scende da 50 a 40 € la variazione è −20%. Un segno meno indica sempre una diminuzione.</p>"
         "<p>Aumenti e riduzioni della stessa percentuale non si annullano. Un prezzo di 100 € che sale del 10% arriva a 110 €; se poi scende del 10% diventa 99 €, perché la seconda percentuale si calcola su una base più alta. Per lo stesso motivo due sconti successivi del 20% e del 10% portano a uno sconto totale del 28%, non del 30%: lo puoi verificare con il <a href=\"../calcolo-sconto/\">calcolo dello sconto</a>, che accetta anche un secondo sconto.</p>"),
        ("Trucchi per calcolare le percentuali a mente",
         "<p>Molte percentuali si calcolano a mente partendo dal 10%, che si ottiene spostando la virgola di un posto a sinistra: il 10% di 240 è 24.</p>"
         "<ul><li><strong>5%</strong>: la metà del 10% (5% di 240 = 12).</li><li><strong>20%</strong>: il doppio del 10% (48).</li>"
         "<li><strong>25%</strong>: dividi per 4 (60). <strong>50%</strong>: dividi per 2 (120).</li><li><strong>1%</strong>: sposta la virgola di due posti (2,4).</li>"
         "<li><strong>Scambio</strong>: il X% di Y è uguale al Y% di X, quindi l'8% di 50 è uguale al 50% di 8, cioè 4.</li></ul>"),
        ("Come calcolare le percentuali in Excel",
         "<p>In Excel le percentuali si calcolano con le stesse formule, scritte con riferimenti di cella. Con il valore in A1 e la percentuale in B1 (formattata come %):</p>"
         "<ul><li>parte: <code>=A1*B1</code></li><li>incidenza: <code>=A1/B1</code>, poi formato percentuale</li>"
         "<li>variazione: <code>=(B1-A1)/A1</code></li><li>aumento: <code>=A1*(1+B1)</code> · sconto: <code>=A1*(1-B1)</code></li></ul>"
         "<p>L'errore più frequente è moltiplicare per 20 invece che per 20%: se la cella non è in formato percentuale, scrivi 0,2 oppure dividi per 100.</p>"),
    ],
    faqs=[
        ("Come si calcola la percentuale di un numero?", "La percentuale di un numero si calcola moltiplicando il numero per la percentuale e dividendo per 100: il 15% di 200 è 200 × 15 ÷ 100 = 30."),
        ("Come si calcola la percentuale tra due numeri?", "La percentuale tra due numeri si calcola dividendo il primo per il secondo e moltiplicando per 100: 45 su 180 è il 25%."),
        ("Come si calcola una variazione percentuale?", "La variazione percentuale si calcola sottraendo il valore iniziale da quello finale, dividendo per il valore iniziale e moltiplicando per 100."),
        ("Come si aggiunge una percentuale a un numero?", "Per aggiungere una percentuale a un numero lo si moltiplica per 1 più la percentuale in decimale: 80 + 15% = 80 × 1,15 = 92."),
        ("Come si toglie una percentuale da un prezzo?", "Per togliere una percentuale da un prezzo lo si moltiplica per 1 meno la percentuale in decimale: 80 − 15% = 80 × 0,85 = 68. Per eliminare un aumento già applicato, come l'IVA, si divide invece per 1 più la percentuale."),
    ],
)

# =====================================================================================
UPDATES["calcolo-iva"] = dict(
    title="Calcolo IVA Online: aggiungi l'IVA al 22%, 10%, 5%, 4%",
    desc="Calcola l'IVA da aggiungere a un imponibile con aliquote 22%, 10%, 5% e 4%: imposta e totale subito, con formule, tabella ed esempi. Gratis.",
    h1="Calcolo IVA online",
    lead="Scegli se aggiungere l'IVA a un imponibile o scorporarla da un prezzo IVA inclusa, indica l'aliquota e ottieni subito imponibile, imposta e totale.",
    sections=[
        ("Come si calcola l'IVA da aggiungere a un prezzo?",
         "<p>Per calcolare l'IVA si moltiplica l'imponibile per l'aliquota: con l'aliquota ordinaria del 22% l'IVA è imponibile × 0,22 e il totale da pagare è imponibile × 1,22. Su 500 € più IVA, l'imposta è 110 € e il prezzo finale 610 €.</p>"
         "<p>La tabella riporta gli importi più cercati, già arrotondati a due decimali:</p>"
         "<table><thead><tr><th>Imponibile</th><th>IVA 22%</th><th>Totale 22%</th><th>Totale 10%</th><th>Totale 5%</th><th>Totale 4%</th></tr></thead><tbody>"
         "<tr><td>100,00 €</td><td>22,00 €</td><td>122,00 €</td><td>110,00 €</td><td>105,00 €</td><td>104,00 €</td></tr>"
         "<tr><td>250,00 €</td><td>55,00 €</td><td>305,00 €</td><td>275,00 €</td><td>262,50 €</td><td>260,00 €</td></tr>"
         "<tr><td>500,00 €</td><td>110,00 €</td><td>610,00 €</td><td>550,00 €</td><td>525,00 €</td><td>520,00 €</td></tr>"
         "<tr><td>1.000,00 €</td><td>220,00 €</td><td>1.220,00 €</td><td>1.100,00 €</td><td>1.050,00 €</td><td>1.040,00 €</td></tr>"
         "<tr><td>2.500,00 €</td><td>550,00 €</td><td>3.050,00 €</td><td>2.750,00 €</td><td>2.625,00 €</td><td>2.600,00 €</td></tr></tbody></table>"),
        ("Come si scorpora l'IVA da un prezzo IVA inclusa?",
         "<p>Per scorporare l'IVA si divide il prezzo IVA inclusa per 1 più l'aliquota: con il 22% l'imponibile è prezzo ÷ 1,22 e l'IVA è la differenza tra prezzo e imponibile. Da 1.000 € IVA inclusa si ricavano 819,67 € di imponibile e 180,33 € di IVA.</p>"
         "<p>L'errore più comune è togliere il 22% dal totale: 1.000 − 22% dà 780 €, un imponibile sbagliato di quasi 40 €. Il motivo è che il 22% va calcolato sull'imponibile, non sul prezzo che contiene già l'imposta. Per controllare il risultato, verifica che imponibile + IVA restituisca esattamente il prezzo di partenza. Per esempi, divisori e formule Excel c'è la pagina dedicata allo <a href=\"../scorporo-iva/\">scorporo IVA</a>.</p>"
         "<table><thead><tr><th>Aliquota</th><th>Per aggiungere moltiplica per</th><th>Per scorporare dividi per</th><th>Quota IVA nel prezzo</th></tr></thead><tbody>"
         "<tr><td>22%</td><td>1,22</td><td>1,22</td><td>18,03%</td></tr><tr><td>10%</td><td>1,10</td><td>1,10</td><td>9,09%</td></tr>"
         "<tr><td>5%</td><td>1,05</td><td>1,05</td><td>4,76%</td></tr><tr><td>4%</td><td>1,04</td><td>1,04</td><td>3,85%</td></tr></tbody></table>"),
        ("Come ricavare l'aliquota IVA da prezzo lordo e netto",
         "<p>Se conosci sia il prezzo IVA inclusa sia l'imponibile, l'aliquota si ricava così: (lordo − imponibile) ÷ imponibile × 100. Con 610 € di lordo e 500 € di imponibile si ottiene (610 − 500) ÷ 500 × 100 = 22%.</p>"
         "<p>Se il risultato non è 4, 5, 10 o 22, probabilmente c'è un arrotondamento o una voce non soggetta a IVA nel totale: controlla la fattura riga per riga.</p>"),
        ("Quali sono le aliquote IVA in Italia e quale usare?",
         "<p>In Italia l'aliquota IVA ordinaria è il 22%; le aliquote ridotte sono il 10%, il 5% e il 4%. Le aliquote ridotte valgono solo per i beni e i servizi elencati nella Tabella A del Testo unico IVA (D.Lgs. 10/2026, in vigore dal 1° gennaio 2027, che ha preso il posto del D.P.R. 633/1972), mentre tutto ciò che non è elencato sconta il 22%.</p>"
         "<ul><li><strong>4%</strong>: beni di prima necessità come pane, latte, frutta e verdura, giornali e libri (Tabella A, parte II).</li>"
         "<li><strong>5%</strong>: alcuni beni e servizi specifici, per esempio alcune prestazioni socio-sanitarie (parte II-bis).</li>"
         "<li><strong>10%</strong>: tra gli altri servizi turistici e alberghieri, ristorazione, alcuni lavori edilizi e forniture di energia per uso domestico (parte III).</li>"
         "<li><strong>22%</strong>: aliquota ordinaria per tutti gli altri beni e servizi.</li></ul>"
         "<p>Dal 1° gennaio 2027 si applica il nuovo Testo unico IVA (D.Lgs. 10/2026): cambiano i riferimenti normativi da citare in fattura, ma aliquote e formule di calcolo restano le stesse.</p>"),
        ("Quando l'IVA non si calcola",
         "<p>Non tutte le operazioni prevedono l'IVA in fattura, e in questi casi non c'è nulla da aggiungere o scorporare:</p>"
         "<ul><li><strong>Operazioni esenti</strong> (già art. 10 del D.P.R. 633/1972, ora nel Testo unico IVA), come molte prestazioni sanitarie e finanziarie.</li>"
         "<li><strong>Operazioni non imponibili</strong>, soprattutto esportazioni e servizi internazionali.</li>"
         "<li><strong>Regime forfettario</strong>: chi lo applica non addebita l'IVA ai clienti.</li>"
         "<li><strong>Reverse charge</strong>: l'IVA è assolta dal cliente titolare di partita IVA e non dal fornitore.</li></ul>"
         "<p>Con lo <strong>split payment</strong>, usato verso la pubblica amministrazione, l'IVA si calcola normalmente ed è indicata in fattura, ma la versa direttamente l'ente. In caso di dubbio sull'aliquota o sul regime di un'operazione è bene chiedere a un commercialista.</p>"),
        ("Arrotondamenti e IVA in fattura",
         "<p>In fattura gli importi si indicano con due decimali. Il metodo più sicuro è calcolare imponibile e IVA riga per riga, separando le righe con aliquote diverse, e solo dopo sommare i totali: scorporare un totale che contiene aliquote diverse dà un risultato sbagliato.</p>"
         "<p>Gli sconti commerciali si applicano all'imponibile prima di calcolare l'IVA. Le spese anticipate in nome e per conto del cliente restano invece fuori dalla base imponibile (già art. 15 del D.P.R. 633/1972, ora nel Testo unico IVA).</p>"),
    ],
    faqs=[
        ("Quanto è l'IVA su 1.000 euro?", "Su 1.000 € di imponibile l'IVA al 22% è 220 €, per un totale di 1.220 €; se invece 1.000 € è il prezzo IVA inclusa, l'IVA è 180,33 € e l'imponibile 819,67 €."),
        ("Come si scorpora l'IVA al 22%?", "Per scorporare l'IVA al 22% si divide il prezzo IVA inclusa per 1,22: il risultato è l'imponibile e la differenza con il prezzo è l'IVA."),
        ("Perché non si può togliere il 22% dal prezzo?", "Togliere il 22% dal prezzo IVA inclusa dà un imponibile sbagliato, perché l'IVA è calcolata sull'imponibile e non sul totale: da 122 € si ottiene 95,16 € invece di 100 €."),
        ("Come si calcola l'IVA al 10%?", "L'IVA al 10% si calcola moltiplicando l'imponibile per 0,10; il totale è imponibile × 1,10 e per scorporarla si divide il totale per 1,10."),
        ("Cosa cambia con il Testo unico IVA dal 2027?", "Con il Testo unico IVA in vigore dal 1° gennaio 2027 cambiano i riferimenti normativi, ma le aliquote del 4, 5, 10 e 22% e le formule di calcolo restano invariate."),
    ],
)

# small additions to the sconto page for the new second-discount field
UPDATES_SCONTO_FAQ = ("Come si calcolano due sconti successivi?", "Due sconti successivi si calcolano applicando il secondo sul prezzo già scontato: 100 € con il 20% e poi il 10% diventano 72 €, uno sconto totale del 28%. Il calcolatore accetta un secondo sconto facoltativo.")
