# -*- coding: utf-8 -*-
"""Batch 5 (23 Dec 2026): math tools from the keyword map (rows 21 to 23).
calcolo-ore: calcolo ore (8,100/18), calcolatrice oraria 8.1K. calcolo-interesse-composto: 12.1K/20. calcolo-proporzione: proporzioni 9,900/20.
All numbers come from calc-core.js (C.proporzione, C.oreTraOrari, C.sommaOre, C.interesseComposto)."""

SOURCES5 = {
    "calcolo-proporzione": [],
    "calcolo-ore": [],
    "calcolo-interesse-composto": ["Formula dell'interesse composto: M = C × (1 + r/n)^(n × t)"],
}


def add_pages5(page, num_input, select, radios, checkbox):
    page("calcolo-proporzione", cat="date-e-matematica", tool="proporzione", ymyl=False,
         title="Calcolo Proporzione Online: risolvi a : b = c : x",
         desc="Calcolo proporzione online: inserisci tre termini e trova il quarto in un secondo. Formula, proprietà fondamentale, esempi e proporzioni con la x.",
         h1="Calcolo proporzione online",
         kw="calcolo proporzione",
         lead="Scrivi tre termini della proporzione a : b = c : d e lascia vuoto quello che non conosci: il calcolatore trova il termine mancante e mostra il controllo con la proprietà fondamentale.",
         form=(num_input("a", "a (primo termine)", "3") + num_input("b", "b (secondo termine)", "6") +
               num_input("c", "c (terzo termine)", "5") + num_input("d", "d (quarto termine)", "lascia vuoto")),
         example={"a": "3", "b": "6", "c": "5", "d": ""},
         example_text="3 : 6 = 5 : x → x = 10",
         sections=[
             ("Come si risolve una proporzione?",
              "<p>Una proporzione è un'uguaglianza tra due rapporti: <strong>a : b = c : d</strong> si legge «a sta a b come c sta a d». Per trovare un termine incognito si usa la proprietà fondamentale: il prodotto dei medi (b × c) è uguale al prodotto degli estremi (a × d).</p>"
              "<p>Quindi se l'incognita è un estremo si moltiplicano i medi e si divide per l'estremo noto; se l'incognita è un medio si moltiplicano gli estremi e si divide per il medio noto.</p>"
              "<table><thead><tr><th>Incognita</th><th>Formula</th></tr></thead><tbody>"
              "<tr><td>a</td><td>a = b × c ÷ d</td></tr><tr><td>b</td><td>b = a × d ÷ c</td></tr>"
              "<tr><td>c</td><td>c = a × d ÷ b</td></tr><tr><td>d</td><td>d = b × c ÷ a</td></tr></tbody></table>"),
             ("Esempi di proporzioni risolte",
              "<ul><li>3 : 6 = 5 : x → x = 6 × 5 ÷ 3 = <strong>10</strong></li>"
              "<li>4 : 12 = 7 : x → x = 12 × 7 ÷ 4 = <strong>21</strong></li>"
              "<li>2,5 : 10 = x : 24 → x = 2,5 × 24 ÷ 10 = <strong>6</strong></li>"
              "<li>x : 6 = 5 : 10 → x = 6 × 5 ÷ 10 = <strong>3</strong></li></ul>"
              "<p>Per controllare il risultato basta verificare che i due prodotti siano uguali: in 3 : 6 = 5 : 10 si ha 6 × 5 = 30 e 3 × 10 = 30.</p>"),
             ("A cosa servono le proporzioni nella vita di tutti i giorni?",
              "<p>Le proporzioni si usano ogni volta che due grandezze crescono insieme in modo costante:</p>"
              "<ul><li><strong>Ricette:</strong> se 300 g di farina servono per 4 persone, per 6 persone servono 300 × 6 ÷ 4 = 450 g.</li>"
              "<li><strong>Prezzi:</strong> se 2 kg costano 7 €, 5 kg costano 7 × 5 ÷ 2 = 17,50 €.</li>"
              "<li><strong>Mappe:</strong> su una carta 1 : 25.000, 4 cm corrispondono a 100.000 cm, cioè 1 km.</li>"
              "<li><strong>Percentuali:</strong> 18 : 120 = x : 100 dà x = 15, cioè il 15%. Per questi casi c'è anche il <a href=\"../calcolo-percentuale/\">calcolo percentuale</a>.</li></ul>"),
             ("Che cos'è la proprietà fondamentale delle proporzioni?",
              "<p>La proprietà fondamentale dice che in ogni proporzione il prodotto dei medi è uguale al prodotto degli estremi. È la regola che permette di risolvere qualunque proporzione con un'incognita, e anche di verificare se quattro numeri formano davvero una proporzione.</p>"
              "<p>Esistono altre proprietà utili per semplificare i calcoli: la proprietà dell'invertire (b : a = d : c), del permutare (a : c = b : d) e del comporre ((a + b) : b = (c + d) : d).</p>"),
             ("Che differenza c'è tra proporzionalità diretta e inversa?",
              "<p>Nella <strong>proporzionalità diretta</strong> se una grandezza raddoppia anche l'altra raddoppia: più chili, più spesa. Qui si usa la proporzione classica.</p>"
              "<p>Nella <strong>proporzionalità inversa</strong> se una grandezza raddoppia l'altra si dimezza: se 4 operai finiscono un lavoro in 6 giorni, 8 operai ci mettono 3 giorni. In questo caso non si imposta a : b = c : x, ma si usa il prodotto costante: 4 × 6 = 8 × x, quindi x = 3.</p>"),
         ],
         faqs=[
             ("Come si calcola la x in una proporzione?", "Si moltiplicano i due termini opposti alla x nella posizione dei medi o degli estremi e si divide per il terzo termine. In a : b = c : x, x = b × c ÷ a."),
             ("Che cosa sono medi ed estremi?", "In a : b = c : d gli estremi sono a e d, i medi sono b e c."),
             ("Si possono usare numeri decimali nelle proporzioni?", "Sì, il calcolatore accetta decimali con la virgola o con il punto, per esempio 2,5 : 10 = x : 24."),
             ("Cosa succede se un termine è zero?", "Se il termine per cui si divide è zero la proporzione non ha soluzione, e il calcolatore lo segnala."),
             ("Come si verifica una proporzione?", "Si controlla che il prodotto dei medi sia uguale al prodotto degli estremi."),
             ("Le proporzioni servono per le percentuali?", "Sì: una percentuale è una proporzione con 100 come termine, per esempio parte : totale = x : 100."),
             ("Come si risolve una proporzione inversa?", "Nella proporzionalità inversa il prodotto delle due grandezze resta costante: si eguagliano i prodotti e si ricava l'incognita."),
         ],
         related=["calcolo-percentuale", "calcolo-sconto", "calcolo-interesse-composto"])

    page("calcolo-ore", cat="date-e-matematica", tool="ore", ymyl=False,
         title="Calcolo Ore Lavorate Online: somma ore e minuti",
         desc="Calcola le ore lavorate tra due orari con la pausa, anche di notte, oppure somma ore e minuti di più giorni. Risultato in ore e in ore decimali.",
         h1="Calcolo ore online",
         kw="calcolo ore",
         lead="Inserisci orario di inizio, di fine e la pausa per sapere quante ore hai lavorato, oppure incolla un elenco di durate per sommarle. Il risultato è in ore e minuti e in ore decimali.",
         form=(radios("modo", "Cosa vuoi calcolare", [("orari", "Ore tra due orari"), ("somma", "Somma di più durate")], "orari") +
               num_input("inizio", "Inizio (hh:mm)", "9:00").replace('inputmode="decimal" ', '') +
               num_input("fine", "Fine (hh:mm)", "18:00").replace('inputmode="decimal" ', '') +
               num_input("pausa", "Pausa (minuti)", "60") +
               '<div class="field"><label for="f-elenco">Durate da sommare (una per riga, es. 7:30)</label><textarea id="f-elenco" name="elenco" rows="5" placeholder="8:00&#10;7:45&#10;8:30"></textarea></div>'),
         example={"modo": "orari", "inizio": "8:30", "fine": "17:15", "pausa": "45"},
         example_text="Dalle 8:30 alle 17:15 con 45 minuti di pausa → 8:00 ore (8 ore decimali)",
         sections=[
             ("Come si calcolano le ore lavorate?",
              "<p>Per calcolare le ore lavorate in una giornata si sottrae l'orario di inizio da quello di fine e si toglie la pausa. Dalle 8:30 alle 17:15 passano 8 ore e 45 minuti; con 45 minuti di pausa restano <strong>8 ore</strong>.</p>"
              "<p>Se il turno finisce dopo la mezzanotte, per esempio dalle 22:00 alle 6:00, il calcolatore conta la fine il giorno dopo e restituisce 8 ore.</p>"),
             ("Come si sommano ore e minuti?",
              "<p>Per sommare più durate si sommano prima i minuti e poi le ore, ricordando che ogni 60 minuti fanno un'ora. Esempio di una settimana:</p>"
              "<table><thead><tr><th>Giorno</th><th>Ore</th></tr></thead><tbody>"
              "<tr><td>Lunedì</td><td>8:00</td></tr><tr><td>Martedì</td><td>7:45</td></tr><tr><td>Mercoledì</td><td>8:30</td></tr>"
              "<tr><td>Giovedì</td><td>6:15</td></tr><tr><td>Venerdì</td><td>8:00</td></tr><tr><td><strong>Totale</strong></td><td><strong>38:30</strong></td></tr></tbody></table>"
              "<p>Nel calcolatore scegli <em>Somma di più durate</em> e scrivi una durata per riga.</p>"),
             ("Come si convertono le ore in ore decimali?",
              "<p>Le ore decimali servono per buste paga, fatture e fogli di calcolo: si dividono i minuti per 60 e si aggiungono alle ore. 7 ore e 45 minuti diventano 7 + 45 ÷ 60 = <strong>7,75</strong>.</p>"
              "<table><thead><tr><th>Minuti</th><th>Decimali</th></tr></thead><tbody>"
              "<tr><td>15</td><td>0,25</td></tr><tr><td>20</td><td>0,33</td></tr><tr><td>30</td><td>0,5</td></tr>"
              "<tr><td>40</td><td>0,67</td></tr><tr><td>45</td><td>0,75</td></tr></tbody></table>"
              "<p>Un errore comune è scrivere 7,45 per 7 ore e 45 minuti: in decimali sono 7,75. Con una tariffa di 20 € l'ora la differenza è di 6 €.</p>"),
             ("Come si calcolano le ore con Excel?",
              "<p>In Excel, con inizio in A1 e fine in B1 in formato ora, le ore lavorate sono <code>=B1-A1</code> con la cella formattata come [h]:mm. Per un turno di notte usa <code>=MOD(B1-A1;1)</code>. Per avere le ore decimali moltiplica il risultato per 24: <code>=(B1-A1)*24</code>.</p>"),
             ("Quante ore si lavorano in una settimana?",
              "<p>In Italia l'orario normale di lavoro è di 40 ore settimanali (D.Lgs. 66/2003), ma i contratti collettivi possono prevedere orari più brevi. Le ore oltre l'orario normale sono straordinario e si pagano con le maggiorazioni previste dal contratto.</p>"
              "<p>Per sapere quanti giorni lavorativi ci sono tra due date puoi usare il <a href=\"../calcolo-giorni-tra-due-date/\">calcolo dei giorni tra due date</a>.</p>"),
         ],
         faqs=[
             ("Come si calcolano le ore lavorate in un giorno?", "Si sottrae l'ora di inizio dall'ora di fine e si toglie la pausa. Dalle 9:00 alle 18:00 con un'ora di pausa si lavorano 8 ore."),
             ("Come si calcolano le ore di un turno di notte?", "Il calcolatore conta la fine il giorno dopo quando è prima dell'inizio: dalle 22:00 alle 6:00 sono 8 ore."),
             ("Quanto fa 7 ore e 45 minuti in decimali?", "7 ore e 45 minuti sono 7,75 ore in decimali, perché 45 minuti sono tre quarti d'ora."),
             ("Come si sommano le ore di più giorni?", "Si sommano i minuti, si convertono ogni 60 minuti in un'ora e si sommano le ore. Il calcolatore lo fa se scrivi una durata per riga."),
             ("Posso scrivere le ore con il punto?", "Sì, il calcolatore accetta 7:30, 7.30 o 7,30 come 7 ore e 30 minuti, e 7 come 7 ore."),
             ("Quante sono le ore settimanali normali in Italia?", "L'orario normale è di 40 ore settimanali per legge, salvo orari più brevi previsti dai contratti collettivi."),
             ("Come si calcolano le ore in Excel?", "Con =B1-A1 e il formato [h]:mm; per i turni di notte =MOD(B1-A1;1); per i decimali si moltiplica per 24."),
         ],
         related=["calcolo-giorni-tra-due-date", "calcolo-stipendio-netto", "calcolo-percentuale"])

    page("calcolo-interesse-composto", cat="date-e-matematica", tool="composto", ymyl=True,
         title="Calcolo Interesse Composto Online con versamenti",
         desc="Calcola l'interesse composto su un capitale con capitalizzazione annuale, semestrale, trimestrale o mensile e versamenti annui. Anno per anno.",
         h1="Calcolo interesse composto online",
         kw="calcolo interesse composto",
         lead="Inserisci capitale iniziale, tasso annuo, durata e frequenza di capitalizzazione: il calcolatore mostra il montante finale, gli interessi maturati e la crescita anno per anno, anche con un versamento ogni anno.",
         form=(num_input("capitale", "Capitale iniziale (€)", "10000") + num_input("tasso", "Tasso di interesse annuo (%)", "5") +
               num_input("anni", "Durata (anni)", "10") +
               select("periodi", "Capitalizzazione", [("1", "Annuale"), ("2", "Semestrale"), ("4", "Trimestrale"), ("12", "Mensile")], "1") +
               num_input("versamento", "Versamento a fine anno (€, facoltativo)", "0")),
         example={"capitale": "10000", "tasso": "5", "anni": "10", "periodi": "1", "versamento": "0"},
         example_text="10.000 € al 5% per 10 anni, capitalizzazione annuale → montante 16.288,95 €",
         sections=[
             ("Come si calcola l'interesse composto?",
              "<p>Con l'interesse composto gli interessi maturati vengono aggiunti al capitale e producono a loro volta interessi. La formula del montante è <strong>M = C × (1 + r ÷ n)<sup>n × t</sup></strong>, dove C è il capitale, r il tasso annuo in decimali, n il numero di capitalizzazioni all'anno e t gli anni.</p>"
              "<p>Esempio: 10.000 € al 5% per 10 anni con capitalizzazione annuale diventano 10.000 × 1,05<sup>10</sup> = <strong>16.288,95 €</strong>. Gli interessi maturati sono 6.288,95 €.</p>"),
             ("Che differenza c'è tra interesse semplice e composto?",
              "<p>Con l'interesse semplice gli interessi si calcolano sempre sul capitale iniziale: 10.000 € al 5% per 10 anni danno 5.000 € di interessi e un montante di 15.000 €. Con l'interesse composto lo stesso capitale arriva a 16.288,95 €, cioè 1.288,95 € in più, perché ogni anno gli interessi si calcolano anche su quelli già maturati.</p>"
              "<p>La differenza cresce con il tempo: in 20 anni al 5% il montante composto è 26.532,98 €, contro 20.000 € con l'interesse semplice. Gli interessi legali, invece, sono semplici: per quelli c'è il <a href=\"../calcolo-interessi-legali/\">calcolo degli interessi legali</a>.</p>"),
             ("Quanto conta la frequenza di capitalizzazione?",
              "<p>Più spesso gli interessi vengono capitalizzati, più cresce il montante. Con 10.000 € al 5% per 10 anni:</p>"
              "<table><thead><tr><th>Capitalizzazione</th><th>Montante</th><th>Tasso effettivo annuo</th></tr></thead><tbody>"
              "<tr><td>Annuale</td><td>16.288,95 €</td><td>5,00%</td></tr><tr><td>Semestrale</td><td>16.386,16 €</td><td>5,06%</td></tr>"
              "<tr><td>Trimestrale</td><td>16.436,19 €</td><td>5,09%</td></tr><tr><td>Mensile</td><td>16.470,09 €</td><td>5,12%</td></tr></tbody></table>"
              "<p>Il tasso effettivo annuo indica il rendimento reale dopo un anno di capitalizzazioni: è utile per confrontare prodotti con frequenze diverse.</p>"),
             ("Come cresce un capitale con l'interesse composto?",
              "<p>Esempi su un capitale di 10.000 € con capitalizzazione annuale:</p>"
              "<table><thead><tr><th>Tasso</th><th>Dopo 5 anni</th><th>Dopo 10 anni</th><th>Dopo 20 anni</th></tr></thead><tbody>"
              "<tr><td>3%</td><td>11.592,74 €</td><td>13.439,16 €</td><td>18.061,11 €</td></tr>"
              "<tr><td>5%</td><td>12.762,82 €</td><td>16.288,95 €</td><td>26.532,98 €</td></tr>"
              "<tr><td>7%</td><td>14.025,52 €</td><td>19.671,51 €</td><td>38.696,84 €</td></tr></tbody></table>"
              "<p>Con versamenti regolari l'effetto è ancora più evidente: 5.000 € iniziali più 1.200 € versati ogni anno al 4% per 15 anni diventano 33.033,02 €, di cui 10.033,02 € di interessi.</p>"),
             ("Che cos'è la regola del 72?",
              "<p>La regola del 72 è un modo rapido per stimare in quanti anni un capitale raddoppia con l'interesse composto: si divide 72 per il tasso annuo. Al 6% servono circa 72 ÷ 6 = 12 anni, al 4% circa 18 anni. È un'approssimazione che funziona bene per tassi tra il 2% e il 10%.</p>"),
             ("Di cosa tenere conto oltre agli interessi?",
              "<ul><li><strong>Tasse:</strong> in Italia i rendimenti finanziari sono tassati di regola al 26%, con aliquote più basse per alcuni titoli di Stato.</li>"
              "<li><strong>Costi:</strong> commissioni e spese di gestione riducono il rendimento ogni anno e quindi anche l'effetto dell'interesse composto.</li>"
              "<li><strong>Inflazione:</strong> un rendimento del 3% con un'inflazione del 2% fa crescere il potere d'acquisto solo di circa l'1% l'anno.</li></ul>"
              "<p>Il calcolatore mostra importi lordi e serve a capire come funziona la crescita del capitale, non a scegliere un investimento.</p>"),
         ],
         faqs=[
             ("Qual è la formula dell'interesse composto?", "La formula è M = C × (1 + r ÷ n) elevato a n × t, con C capitale, r tasso annuo in decimali, n capitalizzazioni all'anno e t anni."),
             ("Quanto rendono 10.000 euro al 5% per 10 anni?", "Con capitalizzazione annuale 10.000 € al 5% per 10 anni diventano 16.288,95 €, cioè 6.288,95 € di interessi lordi."),
             ("Che differenza c'è tra interesse semplice e composto?", "L'interesse semplice si calcola solo sul capitale iniziale; quello composto anche sugli interessi già maturati, quindi cresce più in fretta."),
             ("Conviene la capitalizzazione mensile?", "A parità di tasso nominale, sì: con capitalizzazione mensile il tasso effettivo è un po' più alto, per esempio 5,12% invece di 5% annuo."),
             ("In quanto tempo raddoppia un capitale?", "Con la regola del 72 si divide 72 per il tasso: al 6% servono circa 12 anni."),
             ("Il calcolatore considera le tasse?", "No, mostra importi lordi. In Italia i rendimenti finanziari sono di regola tassati al 26%."),
             ("Posso aggiungere versamenti periodici?", "Sì, puoi indicare un versamento a fine di ogni anno: viene sommato al capitale dopo il calcolo degli interessi dell'anno."),
         ],
         related=["calcolo-interessi-legali", "calcolo-percentuale", "calcolo-proporzione"])
