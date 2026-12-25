# -*- coding: utf-8 -*-
"""Batch 6 (25 Dec 2026): tools from the keyword map rows 25, 29, 34, 37, 38.
calcolo-eta: calcolo età (4,400/20). calcolo-media-ponderata: 8,100/22. calcolo-voto-laurea: 3,600/10 (calcolo media voti 480).
calcolo-metri-quadri: 2,900/14 (ettaro in mq). calcolo-ritenuta-acconto: calcolo ritenuta d'acconto (6,600/14).
All numbers come from calc-core.js (C.eta, C.mediaPonderata, C.votoLaurea, C.area, C.ritenutaAcconto) and are checked in tests/core.test.js."""

SOURCES6 = {
    "calcolo-eta": [],
    "calcolo-media-ponderata": [],
    "calcolo-voto-laurea": ["Regolamenti didattici di ateneo (formula e punteggi variano per università)"],
    "calcolo-metri-quadri": [],
    "calcolo-ritenuta-acconto": [
        "D.P.R. 29 settembre 1973, n. 600, art. 25 (ritenuta sui redditi di lavoro autonomo)",
        "Legge 23 dicembre 2014, n. 190, art. 1, comma 67 (regime forfettario, niente ritenuta)",
        "D.P.R. 26 ottobre 1972, n. 642 (imposta di bollo, 2 € oltre 77,47 €)",
    ],
}

ELENCO = ('<div class="field"><label for="f-elenco">{label}</label>'
          '<textarea id="f-elenco" name="elenco" rows="6" placeholder="{ph}"></textarea>'
          '<small class="hint">Una riga per ogni voce: valore e peso separati da uno spazio.</small></div>')


def add_pages6(page, num_input, select, radios, checkbox, date_input):
    page("calcolo-eta", cat="date-e-matematica", tool="eta", ymyl=False,
         title="Calcolo Età Online: quanti anni, mesi e giorni hai",
         desc="Calcola l'età esatta da una data di nascita: anni, mesi e giorni, totale in giorni e settimane e quanti giorni mancano al prossimo compleanno.",
         h1="Calcolo età online",
         kw="calcolo età",
         lead="Inserisci la data di nascita: il calcolatore mostra l'età esatta in anni, mesi e giorni, il totale in mesi, settimane e giorni e quanti giorni mancano al prossimo compleanno. Puoi anche scegliere una data diversa da oggi.",
         form=(date_input("nascita", "Data di nascita") + date_input("rif", "Età alla data (vuoto = oggi)")),
         example={"nascita": "1990-05-15", "rif": "2026-12-25"},
         example_text="Nato il 15 maggio 1990, al 25 dicembre 2026 → 36 anni, 7 mesi e 10 giorni",
         sections=[
             ("Come si calcola l'età esatta?",
              "<p>L'età esatta si calcola contando gli anni compiuti tra la data di nascita e la data di riferimento, poi i mesi interi dopo l'ultimo compleanno e infine i giorni rimasti. Chi è nato il 15 maggio 1990 il 25 dicembre 2026 ha <strong>36 anni, 7 mesi e 10 giorni</strong>.</p>"
              "<p>Il calcolo tiene conto della diversa lunghezza dei mesi e degli anni bisestili, per questo è più preciso che dividere i giorni per 365.</p>"),
             ("Come si calcola l'età in giorni, settimane e mesi?",
              "<p>Il totale in giorni è la differenza esatta tra le due date. Diviso per 7 dà le settimane intere; gli anni moltiplicati per 12 più i mesi residui danno i mesi totali.</p>"
              "<table><thead><tr><th>Esempio: nato il 15/05/1990, al 25/12/2026</th><th>Risultato</th></tr></thead><tbody>"
              "<tr><td>Età esatta</td><td>36 anni, 7 mesi, 10 giorni</td></tr>"
              "<tr><td>In mesi</td><td>439 mesi</td></tr>"
              "<tr><td>Giorni al prossimo compleanno</td><td>141 (15 maggio 2027)</td></tr></tbody></table>"
              "<p>Per contare i giorni tra due date qualsiasi, anche lavorativi, usa il <a href=\"../calcolo-giorni-tra-due-date/\">calcolo giorni tra due date</a>.</p>"),
             ("Come si conta l'età di chi è nato il 29 febbraio?",
              "<p>Negli anni non bisestili il 29 febbraio non esiste. Il calcolatore considera compiuto il compleanno il 28 febbraio, che è la convenzione più usata nella vita di tutti i giorni. Per scopi legali conta la regola applicata dall'ufficio o dall'ente a cui ti rivolgi.</p>"),
             ("A cosa serve sapere l'età esatta?",
              "<ul><li><strong>Moduli e iscrizioni:</strong> molti bandi, concorsi e sport fissano limiti di età a una data precisa.</li>"
              "<li><strong>Pensione:</strong> l'età anagrafica è uno dei requisiti; per una stima dell'assegno c'è il <a href=\"../calcolo-pensione-netta/\">calcolo pensione netta</a>.</li>"
              "<li><strong>Bambini:</strong> l'età in mesi o settimane serve per vaccini, controlli e svezzamento.</li>"
              "<li><strong>Curiosità:</strong> sapere quanti giorni hai vissuto o quanto manca al prossimo compleanno.</li></ul>"),
             ("Si può calcolare l'età a una data passata o futura?",
              "<p>Sì. Nel secondo campo inserisci la data che ti interessa, per esempio la scadenza di un bando o la data di un evento, e il calcolatore mostra l'età a quel giorno. Se lo lasci vuoto usa la data di oggi.</p>"),
         ],
         faqs=[
             ("Come si calcola l'età di una persona?", "Si contano gli anni compiuti tra la data di nascita e oggi, poi i mesi interi dopo l'ultimo compleanno e i giorni rimasti."),
             ("Come si calcola l'età in giorni?", "Si calcola la differenza esatta in giorni tra la data di nascita e la data di riferimento, contando anche gli anni bisestili."),
             ("Quanti giorni mancano al mio compleanno?", "Inserisci la data di nascita: il risultato mostra la data del prossimo compleanno e i giorni che mancano."),
             ("Chi è nato il 29 febbraio quando compie gli anni?", "Negli anni non bisestili il calcolatore usa il 28 febbraio, la convenzione più comune."),
             ("Posso calcolare l'età a una data futura?", "Sì, inserisci la data desiderata nel secondo campo."),
             ("Il calcolatore salva la mia data di nascita?", "No, il calcolo avviene nel tuo browser e i dati non vengono inviati."),
         ],
         related=["calcolo-giorni-tra-due-date", "calcolo-ore", "calcolo-pensione-netta"])

    page("calcolo-media-ponderata", cat="date-e-matematica", tool="mediapond", ymyl=False,
         title="Calcolo Media Ponderata Online: formula ed esempi",
         desc="Calcola la media ponderata di voti, prezzi o valori con i loro pesi. Formula, differenza con la media aritmetica ed esempio con i voti e i CFU.",
         h1="Calcolo media ponderata online",
         kw="calcolo media ponderata",
         lead="Scrivi un valore e il suo peso per ogni riga, per esempio il voto e i CFU di ogni esame: il calcolatore restituisce la media ponderata e, per confronto, la media aritmetica semplice.",
         form=ELENCO.format(label="Valori e pesi (es. voto CFU)", ph="28 6&#10;30 9&#10;24 12"),
         example={"elenco": "28 6\n30 9\n24 12"},
         example_text="28 con peso 6, 30 con peso 9, 24 con peso 12 → media ponderata 26,89",
         sections=[
             ("Come si calcola la media ponderata?",
              "<p>La media ponderata si calcola moltiplicando ogni valore per il suo peso, sommando i prodotti e dividendo per la somma dei pesi:</p>"
              "<p><strong>media ponderata = (v1 × p1 + v2 × p2 + … ) ÷ (p1 + p2 + …)</strong></p>"
              "<p>In questo modo i valori con un peso maggiore contano di più nel risultato. Con tre esami da 28 (6 CFU), 30 (9 CFU) e 24 (12 CFU) la media ponderata è (168 + 270 + 288) ÷ 27 = <strong>26,89</strong>.</p>"),
             ("Che differenza c'è tra media ponderata e media aritmetica?",
              "<p>La media aritmetica dà lo stesso peso a tutti i valori: (28 + 30 + 24) ÷ 3 = 27,33. La media ponderata invece tiene conto dell'importanza di ciascun valore: nell'esempio l'esame da 24 vale 12 CFU, quindi abbassa la media più degli altri, che scende a 26,89.</p>"
              "<table><thead><tr><th>Voto</th><th>CFU (peso)</th><th>Voto × CFU</th></tr></thead><tbody>"
              "<tr><td>28</td><td>6</td><td>168</td></tr><tr><td>30</td><td>9</td><td>270</td></tr><tr><td>24</td><td>12</td><td>288</td></tr>"
              "<tr><td><strong>Totale</strong></td><td><strong>27</strong></td><td><strong>726</strong></td></tr></tbody></table>"),
             ("Dove si usa la media ponderata?",
              "<ul><li><strong>Università:</strong> la media dei voti pesata sui CFU, che serve anche per il <a href=\"../calcolo-voto-laurea/\">calcolo del voto di laurea</a>.</li>"
              "<li><strong>Scuola:</strong> verifiche scritte e orali con pesi diversi.</li>"
              "<li><strong>Acquisti:</strong> il prezzo medio di carico di merce comprata in più lotti a prezzi diversi.</li>"
              "<li><strong>Investimenti:</strong> il prezzo medio di acquisto di un titolo comprato in più volte.</li></ul>"),
             ("Come si inseriscono i dati nel calcolatore?",
              "<p>Scrivi una riga per ogni voce: prima il valore, poi il peso, separati da uno spazio, da un punto e virgola o da una tabulazione. I decimali si possono scrivere con la virgola o con il punto, per esempio <em>27,5 6</em>. Le righe con un peso pari a zero vengono ignorate.</p>"
              "<p>Puoi anche copiare due colonne da un foglio di calcolo e incollarle nel campo.</p>"),
             ("Come si calcola la media ponderata in Excel?",
              "<p>In Excel o Google Fogli si usa <strong>=MATR.SOMMA.PRODOTTO(A2:A10;B2:B10)/SOMMA(B2:B10)</strong>, dove la colonna A contiene i valori e la colonna B i pesi. Nella versione inglese la funzione si chiama SUMPRODUCT.</p>"),
         ],
         faqs=[
             ("Qual è la formula della media ponderata?", "Somma di valore per peso, divisa per la somma dei pesi."),
             ("Quando usare la media ponderata invece della media aritmetica?", "Quando i valori non hanno tutti la stessa importanza, come i voti con CFU diversi."),
             ("La media ponderata può essere più alta della media aritmetica?", "Sì, se i valori più alti hanno pesi maggiori."),
             ("I pesi devono sommare a 100?", "No, possono essere numeri qualsiasi positivi: il calcolo divide comunque per la loro somma."),
             ("Come calcolo la media dei voti universitari?", "Inserisci voto e CFU di ogni esame: il risultato è la media ponderata usata dagli atenei."),
             ("Come si calcola in Excel?", "Con =MATR.SOMMA.PRODOTTO(valori;pesi)/SOMMA(pesi)."),
         ],
         related=["calcolo-voto-laurea", "calcolo-percentuale", "calcolo-proporzione"])

    page("calcolo-voto-laurea", cat="date-e-matematica", tool="laurea", ymyl=False,
         title="Calcolo Voto di Laurea: base di partenza su 110",
         desc="Calcola il voto di laurea di partenza dalla media ponderata dei voti e dei CFU, con la formula media × 110 ÷ 30 e i punti della commissione.",
         h1="Calcolo del voto di laurea",
         kw="calcolo voto laurea",
         lead="Inserisci la media ponderata oppure l'elenco degli esami con voto e CFU, e i punti che la commissione può aggiungere: il calcolatore stima la base di partenza e il voto finale su 110.",
         form=(num_input("media", "Media ponderata (se la conosci)", "27") +
               ELENCO.format(label="Oppure esami: voto e CFU", ph="28 6&#10;30 9&#10;24 12") +
               num_input("punti", "Punti della commissione", "0", hint="Tesi, lodi, durata degli studi: dipende dal regolamento del tuo corso.")),
         example={"media": "27", "elenco": "", "punti": "5"},
         example_text="Media 27 con 5 punti di tesi → base 99, voto finale 104/110",
         sections=[
             ("Come si calcola il voto di laurea?",
              "<p>Nella maggior parte delle università italiane la base di partenza si ottiene trasformando la media ponderata dei voti, che è in trentesimi, in centodecimi:</p>"
              "<p><strong>base di laurea = media ponderata × 110 ÷ 30</strong></p>"
              "<p>A questa base la commissione aggiunge i punti per la tesi e, dove previsto, per lodi, esperienze all'estero o laurea in corso. Con una media di 27 la base è <strong>99</strong>; con 5 punti di tesi il voto finale è <strong>104/110</strong>.</p>"),
             ("Che base di partenza corrisponde alla mia media?",
              "<table><thead><tr><th>Media ponderata</th><th>Base su 110</th></tr></thead><tbody>"
              "<tr><td>24</td><td>88</td></tr><tr><td>25</td><td>91,67</td></tr><tr><td>26</td><td>95,33</td></tr>"
              "<tr><td>27</td><td>99</td></tr><tr><td>28</td><td>102,67</td></tr><tr><td>29</td><td>106,33</td></tr><tr><td>30</td><td>110</td></tr></tbody></table>"
              "<p>Molti atenei arrotondano la base all'intero più vicino, altri solo il voto finale: controlla il regolamento del tuo corso.</p>"),
             ("Come si calcola la media ponderata degli esami?",
              "<p>La media ponderata moltiplica ogni voto per i suoi CFU, somma i risultati e divide per il totale dei CFU. Così un esame da 12 crediti pesa il doppio di uno da 6. Se non conosci la media, inserisci gli esami uno per riga e il calcolatore la ricava da solo. Puoi anche usare il <a href=\"../calcolo-media-ponderata/\">calcolo della media ponderata</a>.</p>"
              "<p>La lode di solito vale 30 nella media; alcune università le danno un valore più alto o un punto extra alla discussione.</p>"),
             ("Quanti punti può dare la commissione?",
              "<p>Non esiste una regola nazionale. Le commissioni assegnano di solito da 0 a 7 punti per la tesi della laurea triennale e fino a 10 o 11 per la magistrale, ma ogni ateneo e ogni corso stabilisce il proprio massimo, i bonus e gli arrotondamenti. Il calcolatore ti permette di provare diversi valori.</p>"),
             ("Quando si ottiene la lode?",
              "<p>La lode si può dare quando il punteggio raggiunge o supera 110. In genere serve l'unanimità della commissione e alcuni corsi richiedono una base minima, per esempio 102 o 103. Se il totale supera 110, il calcolatore lo segnala.</p>"),
         ],
         faqs=[
             ("Qual è la formula del voto di laurea?", "Media ponderata × 110 ÷ 30, più i punti assegnati dalla commissione."),
             ("Con la media del 27 che voto di laurea parto?", "Con 99 su 110, prima dei punti della commissione."),
             ("Come si calcola la media per la laurea?", "Con la media ponderata sui CFU: ogni voto moltiplicato per i suoi crediti, diviso per il totale dei crediti."),
             ("La lode conta nella media?", "Di solito vale 30; alcuni atenei le danno un valore più alto o un bonus a parte."),
             ("Quanti punti dà la tesi?", "Dipende dal regolamento del corso: spesso fino a 7 nella triennale e fino a 10 o 11 nella magistrale."),
             ("Il risultato è ufficiale?", "No, è una stima: il voto lo stabilisce la commissione secondo il regolamento del tuo ateneo."),
         ],
         related=["calcolo-media-ponderata", "calcolo-percentuale", "calcolo-eta"])

    page("calcolo-metri-quadri", cat="date-e-matematica", tool="area", ymyl=False,
         title="Calcolo Metri Quadri Online: stanze, terreni, ettari",
         desc="Calcola i metri quadri di rettangoli, quadrati, triangoli, cerchi e trapezi, con conversione in ettari. Formule ed esempi per stanze e terreni.",
         h1="Calcolo metri quadri online",
         kw="calcolo metri quadri",
         lead="Scegli la forma e inserisci le misure in metri: il calcolatore restituisce la superficie in metri quadrati, in ettari e in centimetri quadrati.",
         form=(select("forma", "Forma", [("rettangolo", "Rettangolo (lunghezza × larghezza)"), ("quadrato", "Quadrato (lato)"), ("triangolo", "Triangolo (base × altezza)"), ("cerchio", "Cerchio (raggio)"), ("trapezio", "Trapezio (base maggiore, base minore, altezza)")], "rettangolo") +
               num_input("a", "Misura 1 in metri (lunghezza, lato, base o raggio)", "5") +
               num_input("b", "Misura 2 in metri (larghezza, altezza o base minore)", "4") +
               num_input("c", "Misura 3 in metri (altezza del trapezio)", "")),
         example={"forma": "rettangolo", "a": "5", "b": "4", "c": ""},
         example_text="Stanza di 5 × 4 metri → 20 m²",
         sections=[
             ("Come si calcolano i metri quadri?",
              "<p>Per calcolare i metri quadri di una superficie rettangolare si moltiplica la lunghezza per la larghezza, entrambe in metri. Una stanza di 5 × 4 metri misura <strong>20 m²</strong>. Per le altre forme si usano le formule dell'area:</p>"
              "<table><thead><tr><th>Forma</th><th>Formula</th><th>Esempio</th></tr></thead><tbody>"
              "<tr><td>Rettangolo</td><td>lunghezza × larghezza</td><td>5 × 4 = 20 m²</td></tr>"
              "<tr><td>Quadrato</td><td>lato × lato</td><td>3 × 3 = 9 m²</td></tr>"
              "<tr><td>Triangolo</td><td>base × altezza ÷ 2</td><td>6 × 4 ÷ 2 = 12 m²</td></tr>"
              "<tr><td>Cerchio</td><td>π × raggio²</td><td>π × 2² = 12,57 m²</td></tr>"
              "<tr><td>Trapezio</td><td>(base maggiore + base minore) × altezza ÷ 2</td><td>(8 + 4) × 3 ÷ 2 = 18 m²</td></tr></tbody></table>"),
             ("Come si calcolano i metri quadri di una casa?",
              "<p>Per una casa o un appartamento si divide la pianta in rettangoli, si calcola l'area di ciascuno e si sommano i risultati. Un corridoio a L, per esempio, diventa due rettangoli. Se le misure sono in centimetri, dividile per 100 prima di moltiplicare: 450 cm sono 4,5 m.</p>"
              "<p>La superficie commerciale usata nelle compravendite è diversa da quella calpestabile: comprende i muri e una parte di balconi e cantine, secondo criteri che variano. Per i calcoli di pavimenti e pitture conta invece la superficie calpestabile.</p>"),
             ("Quanti metri quadri sono un ettaro?",
              "<p>Un ettaro corrisponde a <strong>10.000 m²</strong>, cioè un quadrato di 100 metri di lato. Per passare dai metri quadri agli ettari si divide per 10.000: un terreno di 25.000 m² misura 2,5 ettari. Un'ara vale 100 m² e una centiara 1 m².</p>"),
             ("Come si calcolano i metri quadri per pavimenti e piastrelle?",
              "<p>Calcola i metri quadri della stanza e aggiungi un margine per tagli e scarti, di solito tra il 5 e il 10% per la posa dritta e di più per la posa in diagonale. Per una stanza di 20 m² con il 10% di margine servono 22 m² di piastrelle. Per aggiungere la percentuale puoi usare il <a href=\"../calcolo-percentuale/\">calcolo percentuale</a>.</p>"),
         ],
         faqs=[
             ("Come si calcolano i metri quadri di una stanza?", "Si moltiplica la lunghezza per la larghezza in metri: 5 × 4 = 20 m²."),
             ("Quanti metri quadri ha un ettaro?", "Un ettaro ha 10.000 m²."),
             ("Come si passa dai centimetri ai metri quadri?", "Si convertono prima le misure in metri dividendo per 100, poi si moltiplicano."),
             ("Come si calcola l'area di un cerchio?", "Si moltiplica pi greco, circa 3,1416, per il raggio al quadrato."),
             ("Come si calcolano i metri quadri di una stanza irregolare?", "Si divide la pianta in rettangoli e triangoli, si calcola l'area di ciascuno e si sommano."),
             ("Quanto margine aggiungere per le piastrelle?", "Di solito dal 5 al 10% per la posa dritta, di più per la posa in diagonale."),
         ],
         related=["calcolo-percentuale", "calcolo-proporzione", "calcolo-sconto"])

    page("calcolo-ritenuta-acconto", cat="fisco-e-diritto", tool="ritenuta", ymyl=True,
         title="Calcolo Ritenuta d'Acconto 20%: netto e lordo",
         desc="Calcola la ritenuta d'acconto del 20% per professionisti e prestazioni occasionali, con rivalsa INPS 4%, IVA, netto da pagare e calcolo dal netto al lordo.",
         h1="Calcolo della ritenuta d'acconto",
         kw="calcolo ritenuta d'acconto",
         lead="Scegli se si tratta di una fattura da professionista o di una prestazione occasionale e inserisci il compenso: il calcolatore mostra la ritenuta del 20%, l'IVA, il totale e il netto da pagare. Per le prestazioni occasionali puoi partire anche dal netto.",
         form=(radios("tipo", "Tipo di prestazione", [("professionista", "Professionista con partita IVA"), ("occasionale", "Prestazione occasionale")], "professionista") +
               num_input("compenso", "Compenso (€)", "1.000") +
               checkbox("rivalsa", "Aggiungi la rivalsa INPS 4% (gestione separata)") +
               checkbox("noiva", "Senza IVA (operazione esente o non soggetta)") +
               checkbox("danetto", "Prestazione occasionale: l'importo inserito è il netto")),
         example={"tipo": "professionista", "compenso": "1000", "rivalsa": True},
         example_text="Professionista, 1.000 € con rivalsa 4% → ritenuta 208 €, netto da pagare 1.060,80 €",
         sections=[
             ("Come si calcola la ritenuta d'acconto?",
              "<p>La ritenuta d'acconto sui compensi di lavoro autonomo è pari al <strong>20% del compenso</strong>, come prevede l'art. 25 del D.P.R. 600/1973. Chi paga, se è un sostituto d'imposta (un'impresa, un professionista o un ente), la trattiene dalla fattura e la versa allo Stato al posto del professionista.</p>"
              "<p>La ritenuta si calcola sull'imponibile, che comprende l'eventuale rivalsa INPS del 4%, ma non sull'IVA. Il netto da pagare è il totale della fattura meno la ritenuta.</p>"),
             ("Esempio di fattura con ritenuta d'acconto",
              "<p>Un professionista iscritto alla gestione separata INPS emette una fattura per un compenso di 1.000 € con rivalsa del 4%:</p>"
              "<table><thead><tr><th>Voce</th><th>Importo</th></tr></thead><tbody>"
              "<tr><td>Compenso</td><td>1.000,00 €</td></tr><tr><td>Rivalsa INPS 4%</td><td>40,00 €</td></tr>"
              "<tr><td>Imponibile</td><td>1.040,00 €</td></tr><tr><td>IVA 22%</td><td>228,80 €</td></tr>"
              "<tr><td>Totale fattura</td><td>1.268,80 €</td></tr><tr><td>Ritenuta d'acconto 20% su 1.040 €</td><td>− 208,00 €</td></tr>"
              "<tr><td><strong>Netto da pagare</strong></td><td><strong>1.060,80 €</strong></td></tr></tbody></table>"
              "<p>Per gli avvocati, con cassa forense e spese generali, c'è il <a href=\"../calcolo-fattura-avvocato/\">calcolo fattura avvocato</a>.</p>"),
             ("Come funziona la ritenuta nella prestazione occasionale?",
              "<p>Nella prestazione occasionale non c'è IVA. Se il committente è un sostituto d'imposta trattiene il 20% del compenso lordo: su 1.000 € la ritenuta è 200 € e il netto è <strong>800 €</strong>. Per ottenere un netto preciso si divide per 0,8: per avere 800 € netti il lordo è 1.000 €.</p>"
              "<p>Quando la ricevuta supera 77,47 € e non c'è IVA va applicata una marca da bollo da 2 €. Se il committente è un privato, la ritenuta non si applica e il compenso va dichiarato per intero.</p>"),
             ("Chi non subisce la ritenuta d'acconto?",
              "<ul><li><strong>Forfettari:</strong> chi applica il regime forfettario non subisce ritenuta (L. 190/2014, art. 1, comma 67) e deve indicarlo in fattura.</li>"
              "<li><strong>Clienti privati:</strong> le persone fisiche che non agiscono come impresa o professione non sono sostituti d'imposta e pagano l'intero importo.</li>"
              "<li><strong>Agenti e rappresentanti:</strong> hanno una ritenuta diversa, calcolata su una parte delle provvigioni (art. 25 bis D.P.R. 600/1973).</li></ul>"),
             ("Come e quando si versa la ritenuta d'acconto?",
              "<p>Il sostituto d'imposta versa la ritenuta con il modello F24 entro il <strong>16 del mese successivo</strong> al pagamento della fattura, con il codice tributo <strong>1040</strong> per i redditi di lavoro autonomo. Poi rilascia al professionista la Certificazione Unica e indica la ritenuta nel modello 770.</p>"
              "<p>Il professionista scala le ritenute subite dall'IRPEF dovuta nella dichiarazione dei redditi: per questo si chiama ritenuta d'acconto.</p>"),
         ],
         faqs=[
             ("Quanto è la ritenuta d'acconto?", "Il 20% del compenso imponibile per i professionisti e per le prestazioni occasionali."),
             ("La ritenuta si calcola sull'IVA?", "No, si calcola sull'imponibile, che comprende l'eventuale rivalsa INPS 4% ma non l'IVA."),
             ("Come si calcola il lordo partendo dal netto in una prestazione occasionale?", "Si divide il netto per 0,8: 800 € netti corrispondono a 1.000 € lordi."),
             ("Il forfettario ha la ritenuta d'acconto?", "No, i forfettari non subiscono ritenuta e lo indicano in fattura."),
             ("Entro quando si versa la ritenuta?", "Entro il 16 del mese dopo il pagamento, con F24 e codice tributo 1040."),
             ("Se pago un privato devo applicare la ritenuta?", "No, solo i sostituti d'imposta applicano la ritenuta. Il privato che paga un professionista versa l'intero importo."),
             ("Serve la marca da bollo?", "Sì, 2 € sulle fatture e ricevute senza IVA oltre 77,47 €."),
         ],
         related=["calcolo-fattura-avvocato", "calcolo-iva", "scorporo-iva"])
