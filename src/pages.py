# -*- coding: utf-8 -*-
"""Page data: categories and tool pages (Italian). Content is original; facts verified Dec 2026."""

CATEGORIES = [
    {"slug": "codice-fiscale", "name": "Codice Fiscale",
     "title": "Codice Fiscale: calcolo, inverso e verifica online",
     "desc": "Strumenti gratuiti per il codice fiscale: calcolalo dai dati anagrafici, ricava data e luogo di nascita con il calcolo inverso o verifica se è corretto.",
     "intro": "Il codice fiscale è una stringa di 16 caratteri che riassume cognome, nome, data, sesso e luogo di nascita. Qui trovi tre strumenti che lavorano sulla stessa logica dell'Agenzia delle Entrate: per calcolarlo, per decodificarlo e per controllarne la correttezza.",
     "pages": ["calcolo-codice-fiscale", "codice-fiscale-inverso", "verifica-codice-fiscale"]},
    {"slug": "lavoro-e-pensioni", "name": "Lavoro e Pensioni",
     "title": "Calcolatori Lavoro e Pensioni: stipendio, TFR, NASpI",
     "desc": "Calcola stipendio netto, pensione netta, TFR, tredicesima e NASpI con le regole 2026: aliquote IRPEF, detrazioni, cuneo fiscale e massimali INPS.",
     "intro": "Busta paga, liquidazione, tredicesima e disoccupazione seguono regole fiscali e previdenziali che cambiano quasi ogni anno. Questi calcolatori usano i valori in vigore nel 2026 e mostrano ogni passaggio, così puoi capire da dove arriva il risultato.",
     "pages": ["calcolo-stipendio-netto", "calcolo-pensione-netta", "calcolo-tfr", "calcolo-tredicesima", "calcolo-naspi"]},
    {"slug": "fisco-e-diritto", "name": "Fisco e Diritto",
     "title": "Calcolatori Fisco e Diritto: IVA, interessi, termini",
     "desc": "Calcola IVA e scorporo, fattura avvocato, ritenuta d'acconto, parcella, interessi legali, termini processuali con sospensione feriale e contributo unificato.",
     "intro": "Strumenti pensati per chi lavora con fatture, crediti e scadenze giudiziarie: dall'IVA e dallo scorporo alla fattura dell'avvocato, dal calcolo dei termini con sospensione feriale agli interessi legali periodo per periodo.",
     "pages": ["calcolo-iva", "scorporo-iva", "calcolo-fattura-avvocato", "calcolo-ritenuta-acconto", "calcolo-parcella-avvocato", "calcolo-interessi-legali", "calcolo-termini-processuali", "calcolo-contributo-unificato"]},
    {"slug": "date-e-matematica", "name": "Date e Matematica",
     "title": "Calcolatori Date e Matematica: giorni, percentuali",
     "desc": "Calcola giorni tra due date, età, ore lavorate, percentuali, sconti, proporzioni, media ponderata, voto di laurea e metri quadri, con le formule spiegate.",
     "intro": "Calcoli di tutti i giorni fatti bene: quanti giorni separano due date, quanto vale una percentuale, quanto si risparmia con uno sconto. Per i calcoli liberi c'è la calcolatrice online in homepage.",
     "pages": ["calcolo-giorni-tra-due-date", "calcolo-eta", "calcolo-ore", "calcolo-percentuale", "calcolo-sconto", "calcolo-proporzione", "calcolo-media-ponderata", "calcolo-voto-laurea", "calcolo-metri-quadri", "calcolo-interesse-composto"]},
]

# helper snippets for forms
def num_input(name, label, placeholder="", step="any", hint="", value=""):
    h = f'<small class="hint" id="h-{name}">{hint}</small>' if hint else ''
    aria = f' aria-describedby="h-{name}"' if hint else ''
    v = f' value="{value}"' if value != "" else ''
    return f'<div class="field"><label for="f-{name}">{label}</label><input id="f-{name}" name="{name}" type="text" inputmode="decimal" placeholder="{placeholder}" autocomplete="off"{v}{aria}>{h}</div>'

def date_input(name, label):
    return f'<div class="field"><label for="f-{name}">{label}</label><input id="f-{name}" name="{name}" type="date"></div>'

def select(name, label, options, selected=None):
    opts = ''.join(f'<option value="{v}"{" selected" if v == selected else ""}>{t}</option>' for v, t in options)
    return f'<div class="field"><label for="f-{name}">{label}</label><select id="f-{name}" name="{name}">{opts}</select></div>'

def radios(name, legend, options, checked):
    items = ''.join(f'<label class="radio"><input type="radio" name="{name}" value="{v}"{" checked" if v == checked else ""}> {t}</label>' for v, t in options)
    return f'<fieldset class="field radios"><legend>{legend}</legend>{items}</fieldset>'

def checkbox(name, label, checked=False):
    return f'<div class="field check"><label><input type="checkbox" name="{name}"{" checked" if checked else ""}> {label}</label></div>'

ADD_FIELDS = (num_input("addreg", "Addizionale regionale (%)", "1,73", hint="Varia per regione: 1,23%–3,33%. Default 1,73%.", value="1.73") +
              num_input("addcom", "Addizionale comunale (%)", "0,8", hint="Varia per comune: da 0 a 0,9%.", value="0.8"))

PAGES = {}

def page(slug, **kw):
    kw["slug"] = slug
    PAGES[slug] = kw

# ---------------------------------------------------------------- CODICE FISCALE
page("calcolo-codice-fiscale", cat="codice-fiscale", tool="codicefiscale", ymyl=False,
     title="Calcolo Codice Fiscale Online Gratis (anche estero)",
     desc="Calcola il codice fiscale da nome, cognome, data e luogo di nascita, anche per nati all'estero. Gratis, con spiegazione di ogni carattere.",
     h1="Calcolo del codice fiscale online",
     kw="calcolo codice fiscale",
     lead="Inserisci cognome, nome, sesso, data e comune di nascita: il codice fiscale viene calcolato subito con lo stesso algoritmo usato dall'Agenzia delle Entrate.",
     form=(num_input("cognome", "Cognome", "Rossi").replace('inputmode="decimal" ', '') +
           num_input("nome", "Nome", "Mario").replace('inputmode="decimal" ', '') +
           radios("sesso", "Sesso", [("M", "Maschio"), ("F", "Femmina")], "M") +
           date_input("data", "Data di nascita") +
           '<div class="field ac"><label for="f-luogo">Comune o Stato estero di nascita</label><input id="f-luogo" name="luogo" type="text" placeholder="Inizia a scrivere, es. Roma" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false"><input type="hidden" name="belfiore"></div>'),
     example={"cognome": "Rossi", "nome": "Mario", "sesso": "M", "data": "1980-01-01", "luogo": "ROMA (RM)", "belfiore": "H501"},
     example_text="Mario Rossi, maschio, nato a Roma il 1° gennaio 1980 → RSSMRA80A01H501U",
     sections=[
         ("Come usare il calcolatore del codice fiscale",
          "<p>Il calcolatore richiede cinque dati: cognome, nome, sesso, data di nascita e luogo di nascita. Per il luogo inizia a digitare il nome del comune e scegli la voce corretta dall'elenco: ogni comune ha un proprio codice catastale di quattro caratteri, che finisce nel codice fiscale. Se sei nato all'estero scrivi il nome dello Stato (per esempio <em>Germania</em> o <em>Brasile</em>): gli Stati esteri hanno codici che iniziano con la lettera Z.</p><p>Per un esempio pratico, Mario Rossi, maschio, nato a Roma il 1° gennaio 1980 ottiene <strong>RSSMRA80A01H501U</strong>. Puoi caricare questo esempio con il pulsante qui sopra e confrontare ogni blocco con la tabella che compare nel risultato.</p>"),
         ("Come si calcola il codice fiscale, carattere per carattere",
          "<p>Il codice fiscale delle persone fisiche è definito dal D.M. 23 dicembre 1976 e si compone di sei blocchi:</p><table><thead><tr><th>Caratteri</th><th>Contenuto</th><th>Regola</th></tr></thead><tbody><tr><td>1–3</td><td>Cognome</td><td>Prime tre consonanti; se non bastano si aggiungono le vocali e poi la X</td></tr><tr><td>4–6</td><td>Nome</td><td>Se ci sono 4 o più consonanti si prendono la 1ª, la 3ª e la 4ª; altrimenti come il cognome</td></tr><tr><td>7–8</td><td>Anno</td><td>Ultime due cifre dell'anno di nascita</td></tr><tr><td>9</td><td>Mese</td><td>Una lettera: A gennaio, B febbraio, C marzo, D aprile, E maggio, H giugno, L luglio, M agosto, P settembre, R ottobre, S novembre, T dicembre</td></tr><tr><td>10–11</td><td>Giorno e sesso</td><td>Giorno di nascita; per le donne si aggiunge 40</td></tr><tr><td>12–15</td><td>Luogo</td><td>Codice catastale del comune o codice dello Stato estero</td></tr><tr><td>16</td><td>Controllo</td><td>Lettera ottenuta da una somma pesata dei primi 15 caratteri</td></tr></tbody></table><p>La regola del nome è quella che sorprende di più: <em>Gianfranco</em> ha le consonanti G-N-F-R-N-C, quindi si saltano la seconda e si prendono G, F, R. Accenti, apostrofi e spazi vengono ignorati: <em>D'Amico</em> diventa DMC.</p>"),
         ("Perché il codice calcolato può non coincidere con quello ufficiale",
          "<p>Il calcolo matematico dà sempre lo stesso risultato per gli stessi dati, ma due persone diverse possono ottenere un codice identico. In questi casi, detti di <strong>omocodia</strong>, l'Agenzia delle Entrate sostituisce una o più cifre con lettere (L=0, M=1, N=2, P=3, Q=4, R=5, S=6, T=7, U=8, V=9) partendo da destra e ricalcola il carattere di controllo. Per questo motivo l'unico codice valido è quello riportato sulla tessera sanitaria o sul certificato rilasciato dall'Agenzia.</p><p>Un'altra causa frequente di differenza è il comune: alcuni comuni sono stati soppressi o fusi e conservano un codice catastale diverso da quello del comune attuale. Nell'elenco i comuni soppressi sono indicati come tali.</p>"),
     ],
     faqs=[
         ("Il codice fiscale calcolato online è valido?", "Il codice fiscale calcolato online è corretto dal punto di vista dell'algoritmo, ma ha valore legale solo il codice attribuito dall'Agenzia delle Entrate. Nella maggior parte dei casi i due coincidono; differiscono quando c'è omocodia."),
         ("Come si calcola il codice fiscale di una persona nata all'estero?", "Il codice fiscale di chi è nato all'estero si calcola come quello degli altri, ma al posto del codice del comune si usa il codice dello Stato estero, che inizia con Z (per esempio Z112 per la Germania)."),
         ("Che cos'è il carattere di controllo?", "Il carattere di controllo è la sedicesima lettera del codice fiscale: si ottiene sommando i valori dei caratteri in posizione dispari e pari secondo due tabelle fisse, dividendo per 26 e prendendo la lettera corrispondente al resto."),
         ("Il calcolatore salva i miei dati?", "No: il calcolo avviene interamente nel tuo browser e i dati inseriti non vengono inviati né salvati su alcun server."),
     ],
     related=["codice-fiscale-inverso", "verifica-codice-fiscale", "calcolo-giorni-tra-due-date"])

page("codice-fiscale-inverso", cat="codice-fiscale", tool="cfinverso", ymyl=False,
     title="Codice Fiscale Inverso: ricava data e luogo di nascita",
     desc="Calcolo inverso del codice fiscale: inserisci i 16 caratteri e scopri data di nascita, sesso e comune o Stato estero di nascita. Gratis e immediato.",
     h1="Codice fiscale inverso: decodifica gratuita",
     kw="codice fiscale inverso",
     lead="Incolla un codice fiscale di 16 caratteri: lo strumento ricava data di nascita, sesso e luogo di nascita e controlla che il carattere di controllo sia corretto.",
     form=num_input("cf", "Codice fiscale", "RSSMRA80A01H501U").replace('inputmode="decimal" ', 'maxlength="16" style="text-transform:uppercase" '),
     example={"cf": "RSSMRA80A01H501U"},
     example_text="RSSMRA80A01H501U → maschio, nato il 1° gennaio 1980 a Roma",
     sections=[
         ("Come funziona il calcolo inverso del codice fiscale",
          "<p>Il calcolo inverso legge il codice fiscale al contrario: i caratteri 7–8 danno l'anno, il 9° il mese, il 10° e l'11° il giorno e il sesso, i caratteri 12–15 il codice catastale del luogo di nascita. Se il giorno è maggiore di 40, la persona è di sesso femminile e il giorno reale si ottiene sottraendo 40.</p><p>Prima di decodificare, lo strumento verifica la struttura del codice e ricalcola il carattere di controllo. Se il codice è omocodico, cioè contiene lettere al posto di alcune cifre, le lettere vengono riconvertite in numeri prima della lettura.</p>"),
         ("Cosa non si può ricavare dal codice fiscale",
          "<p>Nome e cognome non sono ricostruibili: il codice contiene solo tre lettere per ciascuno, scelte tra consonanti e vocali. Anche il secolo di nascita non è scritto nel codice: un anno «05» può indicare il 1905 o il 2005. Il calcolatore propone l'anno più plausibile rispetto alla data di oggi e mostra anche l'alternativa.</p><p>Il codice catastale può infine corrispondere a più nomi storici dello stesso comune (per esempio prima e dopo una fusione). In questo caso vengono mostrati fino a tre nomi, a partire da quello attuale.</p>"),
     ],
     faqs=[
         ("Si può risalire al nome dal codice fiscale?", "No, dal codice fiscale non si può risalire al nome completo: i primi sei caratteri contengono solo tre lettere del cognome e tre del nome."),
         ("Come capisco se un codice fiscale è di una donna?", "Un codice fiscale appartiene a una donna quando il numero formato dal 10° e dall'11° carattere è compreso tra 41 e 71: al giorno di nascita viene infatti sommato 40."),
         ("Cosa significa se il codice contiene lettere al posto dei numeri?", "Se un codice fiscale contiene lettere nelle posizioni riservate ai numeri si tratta di omocodia: l'Agenzia delle Entrate ha sostituito alcune cifre per distinguere due persone con lo stesso codice."),
     ],
     related=["calcolo-codice-fiscale", "verifica-codice-fiscale"])

page("verifica-codice-fiscale", cat="codice-fiscale", tool="cfverifica", ymyl=False,
     title="Verifica Codice Fiscale: controllo validità online",
     desc="Controlla se un codice fiscale è formalmente corretto: struttura, carattere di controllo e omocodia verificati in un secondo, senza inviare dati.",
     h1="Verifica del codice fiscale online",
     kw="controllo codice fiscale",
     lead="Inserisci un codice fiscale per controllare in un istante se struttura e carattere di controllo sono corretti. Utile per moduli, fatture e anagrafiche.",
     form=num_input("cf", "Codice fiscale da verificare", "RSSMRA80A01H501U").replace('inputmode="decimal" ', 'maxlength="16" style="text-transform:uppercase" '),
     example={"cf": "RSSMRA80A01H501U"},
     example_text="RSSMRA80A01H501U → codice formalmente corretto",
     sections=[
         ("Quali controlli vengono eseguiti",
          "<p>La verifica del codice fiscale segue tre passaggi. Prima si controlla la struttura: sei lettere, due caratteri per l'anno, una lettera valida per il mese, due caratteri per il giorno, una lettera e tre caratteri per il luogo, una lettera finale. Poi si verifica che il giorno sia compreso tra 1 e 31 (uomini) o tra 41 e 71 (donne). Infine si ricalcola il carattere di controllo e lo si confronta con il sedicesimo carattere.</p><p>Se il carattere di controllo non coincide, lo strumento indica quale lettera ci si aspetterebbe: spesso l'errore è un semplice refuso di battitura.</p>"),
         ("Formalmente corretto non vuol dire attribuito",
          "<p>Un codice può superare tutti i controlli matematici senza appartenere ad alcuna persona reale. Per sapere se un codice fiscale è stato effettivamente rilasciato serve il servizio di verifica dell'Agenzia delle Entrate, che consulta l'anagrafe tributaria. Questo strumento è pensato per intercettare gli errori di digitazione prima di inviare un modulo o emettere una fattura.</p>"),
     ],
     faqs=[
         ("Come faccio a sapere se un codice fiscale esiste davvero?", "Per sapere se un codice fiscale è stato realmente attribuito occorre usare il servizio di verifica dell'Agenzia delle Entrate; il controllo formale verifica solo che il codice sia costruito correttamente."),
         ("Perché il mio codice risulta errato?", "Un codice fiscale risulta errato quando un carattere è stato digitato male, quando manca un carattere oppure quando il carattere di controllo non corrisponde agli altri quindici."),
     ],
     related=["calcolo-codice-fiscale", "codice-fiscale-inverso"])

# ---------------------------------------------------------------- LAVORO
page("calcolo-stipendio-netto", cat="lavoro-e-pensioni", tool="stipendio", ymyl=True,
     title="Calcolo Stipendio Netto 2026: dalla RAL al netto",
     desc="Calcola lo stipendio netto mensile dalla RAL con IRPEF 2026 (23-33-43%), detrazioni, cuneo fiscale e addizionali. Ogni passaggio spiegato.",
     h1="Calcolo dello stipendio netto 2026 dalla RAL",
     kw="calcolo stipendio netto",
     lead="Inserisci la RAL e il numero di mensilità: il calcolatore applica contributi INPS, IRPEF 2026, detrazioni per lavoro dipendente, cuneo fiscale e addizionali e ti mostra il netto mese per mese.",
     form=(num_input("ral", "RAL – Retribuzione annua lorda (€)", "30000") +
           select("mensilita", "Mensilità", [("12", "12"), ("13", "13"), ("14", "14")], "13") +
           select("contratto", "Contratto", [("ind", "Tempo indeterminato"), ("det", "Tempo determinato")], "ind") + ADD_FIELDS),
     example={"ral": "30000", "mensilita": "13"},
     example_text="RAL 30.000 €, 13 mensilità, addizionali standard",
     sections=[
         ("Come si passa dalla RAL allo stipendio netto",
          "<p>Lo stipendio netto si ottiene togliendo dalla RAL i contributi a carico del lavoratore e le imposte. Il calcolo segue questi passaggi:</p><ol><li><strong>Contributi INPS</strong>: per la generalità dei dipendenti il 9,19% della retribuzione lorda.</li><li><strong>Imponibile IRPEF</strong>: RAL meno contributi.</li><li><strong>IRPEF lorda</strong> per scaglioni: 23% fino a 28.000 €, 33% da 28.000 a 50.000 €, 43% oltre i 50.000 €.</li><li><strong>Detrazioni</strong> per lavoro dipendente (art. 13 TUIR) e, tra 20.000 e 40.000 €, l'ulteriore detrazione del cuneo fiscale.</li><li><strong>Addizionali</strong> regionale e comunale, che dipendono da dove abiti.</li><li>Fino a 20.000 € di reddito si aggiunge la <strong>somma esente</strong> del cuneo fiscale.</li></ol><p>Il netto annuo diviso per il numero di mensilità dà lo stipendio netto medio mensile.</p>"),
         ("Le novità fiscali del 2026 incluse nel calcolo",
          "<p>La Legge di Bilancio 2026 (L. 199/2025) ha ridotto dal 35% al 33% l'aliquota del secondo scaglione, quello tra 28.000 e 50.000 €. Il taglio del cuneo fiscale introdotto dalla L. 207/2024 resta in vigore: chi ha un reddito complessivo fino a 20.000 € riceve una somma non tassata pari al 7,1%, 5,3% o 4,8% del reddito di lavoro; tra 20.000 e 32.000 € spetta un'ulteriore detrazione di 1.000 €, che scende fino ad azzerarsi a 40.000 €.</p><p>La detrazione per lavoro dipendente parte da 1.955 € per redditi fino a 15.000 €, cala gradualmente fino a 50.000 € e ha un bonus di 65 € tra 25.000 e 35.000 €.</p>"),
         ("Quando il netto reale è diverso dalla stima",
          "<p>La busta paga reale può discostarsi dalla stima per diversi motivi: familiari a carico, contributi aggiuntivi previsti da alcuni contratti, fondi pensione, premi di produzione tassati al 5%, rimborsi spese o periodi di lavoro inferiori all'anno. Anche le addizionali vengono trattenute in rate nell'anno successivo. Usa il risultato come riferimento per confrontare offerte di lavoro, non come cedolino ufficiale.</p>"),
     ],
     faqs=[
         ("Quanto è il netto di una RAL di 30.000 euro?", "Con una RAL di 30.000 € nel 2026 lo stipendio netto annuo è di circa 23.300 €, cioè intorno a 1.795 € al mese su 13 mensilità, considerando addizionali medie e nessun familiare a carico. Usa il calcolatore per il valore preciso con la tua regione e il tuo comune."),
         ("Che differenza c'è tra RAL e stipendio lordo mensile?", "La RAL è la retribuzione annua lorda, cioè la somma di tutte le mensilità lorde dell'anno; lo stipendio lordo mensile è la RAL divisa per il numero di mensilità previste dal contratto."),
         ("Perché a parità di RAL due persone prendono netti diversi?", "A parità di RAL il netto cambia per le addizionali regionali e comunali, le detrazioni per familiari a carico e le voci previste dal singolo contratto collettivo."),
         ("Il calcolo vale anche per le partite IVA?", "No: il calcolo dello stipendio netto vale per i lavoratori dipendenti. Autonomi e forfettari seguono regole diverse per contributi e imposte."),
     ],
     related=["calcolo-tredicesima", "calcolo-tfr", "calcolo-pensione-netta"])

page("calcolo-pensione-netta", cat="lavoro-e-pensioni", tool="pensione", ymyl=True,
     title="Calcolo Pensione Netta 2026 dal Lordo",
     desc="Calcola la pensione netta mensile dal lordo con IRPEF 2026, detrazione per redditi di pensione e addizionali. Calcolo gratuito e spiegato.",
     h1="Calcolo della pensione netta dal lordo",
     kw="calcolo pensione netta",
     lead="Inserisci la pensione lorda mensile o annua: il calcolatore applica scaglioni IRPEF 2026, detrazione per i pensionati e addizionali e restituisce la pensione netta su 13 mensilità.",
     form=(num_input("lordo", "Pensione lorda (€)", "1500") +
           radios("tipo", "L'importo inserito è", [("mensile", "Mensile"), ("annuo", "Annuo")], "mensile") + ADD_FIELDS),
     example={"lordo": "1500", "tipo": "mensile"},
     example_text="Pensione lorda di 1.500 € al mese (19.500 € l'anno)",
     sections=[
         ("Come si calcola la pensione netta",
          "<p>La pensione netta è la pensione lorda meno IRPEF e addizionali; sulle pensioni non si pagano contributi. Il calcolo parte dal lordo annuo, pari al lordo mensile moltiplicato per 13 mensilità. All'importo si applicano gli scaglioni IRPEF 2026 (23%, 33%, 43%) e si sottrae la detrazione per redditi di pensione dell'art. 13, comma 3, del TUIR.</p><p>La detrazione vale 1.955 € fino a 8.500 € di reddito, che è la soglia della cosiddetta no tax area dei pensionati; tra 8.500 e 28.000 € si calcola come 700 + 1.255 × (28.000 − reddito) ÷ 19.500; tra 28.000 e 50.000 € come 700 × (50.000 − reddito) ÷ 22.000; oltre i 50.000 € non spetta.</p>"),
         ("Esempio con 1.500 euro lordi al mese",
          "<p>Con 1.500 € lordi al mese il reddito annuo è 19.500 €. L'IRPEF lorda è 4.485 € (23%). La detrazione è 700 + 1.255 × 8.500 ÷ 19.500, cioè circa 1.247 €, quindi l'IRPEF netta scende a circa 3.238 €. Togliendo anche le addizionali con le aliquote di default (2,53% in totale, circa 493 €) si arriva a un netto annuo di circa 15.769 €, pari a circa 1.213 € al mese.</p>"),
     ],
     faqs=[
         ("Fino a quanto la pensione è esente da IRPEF?", "La pensione è esente da IRPEF fino a 8.500 € l'anno, perché la detrazione per redditi di pensione (1.955 €) annulla l'imposta lorda."),
         ("Il cuneo fiscale vale anche per i pensionati?", "No: la somma esente e l'ulteriore detrazione del cuneo fiscale spettano ai lavoratori dipendenti, non ai titolari di sola pensione."),
         ("La quattordicesima è inclusa nel calcolo?", "No, la quattordicesima non è inclusa: spetta solo ad alcuni pensionati con almeno 64 anni e redditi bassi e non è tassata."),
     ],
     related=["calcolo-stipendio-netto", "calcolo-tfr", "calcolo-naspi"])

page("calcolo-tfr", cat="lavoro-e-pensioni", tool="tfr", ymyl=True,
     title="Calcolo TFR Online: quanto ti spetta di liquidazione",
     desc="Calcola il TFR maturato: quota annua (RAL diviso 13,5), contributo 0,50% e rivalutazione annua. Stima gratuita della liquidazione lorda.",
     h1="Calcolo del TFR maturato",
     kw="calcolo tfr",
     lead="Inserisci la retribuzione annua lorda, gli anni di servizio e la rivalutazione media: il calcolatore stima il trattamento di fine rapporto lordo accumulato.",
     form=(num_input("ral", "Retribuzione annua lorda utile (€)", "30000") +
           num_input("anni", "Anni di servizio", "5", hint="Solo anni interi.") +
           num_input("riv", "Rivalutazione annua media (%)", "2,5", hint="1,5% fisso + 75% dell'inflazione ISTAT. Con inflazione al 1,3% ≈ 2,5%.", value="2.5")),
     example={"ral": "30000", "anni": "5", "riv": "2.5"},
     example_text="RAL 30.000 €, 5 anni di servizio, rivalutazione 2,5%",
     sections=[
         ("Come si calcola il TFR",
          "<p>Il TFR è regolato dall'art. 2120 del Codice civile. Ogni anno il datore di lavoro accantona una quota pari alla retribuzione annua divisa per 13,5, cioè circa il 7,41% della retribuzione. Da questa quota si sottrae lo 0,50% della retribuzione, il contributo destinato al Fondo pensioni dei lavoratori dipendenti.</p><p>Il fondo già accumulato viene rivalutato ogni anno al 31 dicembre con un tasso pari all'1,5% fisso più il 75% dell'aumento dei prezzi ISTAT rispetto a dicembre dell'anno precedente. Il calcolatore usa un tasso medio costante che puoi modificare.</p>"),
         ("Esempio pratico",
          "<p>Con una retribuzione annua di 30.000 € la quota annua è 30.000 ÷ 13,5 = 2.222,22 €, meno 150 € di contributo 0,50%: restano 2.072,22 € l'anno. Dopo cinque anni, con una rivalutazione del 2,5%, il TFR lordo accumulato supera di poco i 10.800 €.</p>"),
         ("Dal TFR lordo al TFR netto",
          "<p>Il TFR non entra nella dichiarazione dei redditi ordinaria: si applica la tassazione separata, con un'aliquota media calcolata sul reddito di riferimento. La rivalutazione è invece soggetta a un'imposta sostitutiva del 17%. Se il TFR viene versato a un fondo pensione, regole e tassazione cambiano ancora.</p>"),
     ],
     faqs=[
         ("Ogni quanto matura il TFR?", "Il TFR matura ogni mese di lavoro, ma viene contabilizzato e rivalutato una volta l'anno, al 31 dicembre."),
         ("Quali voci entrano nella retribuzione utile per il TFR?", "Nella retribuzione utile per il TFR rientrano tutte le somme corrisposte in modo non occasionale, compresi tredicesima e quattordicesima; il contratto collettivo può escludere alcune voci."),
         ("Il TFR spetta anche in caso di dimissioni?", "Sì, il TFR spetta sempre alla fine del rapporto di lavoro, qualunque sia il motivo: dimissioni, licenziamento o pensionamento."),
     ],
     related=["calcolo-stipendio-netto", "calcolo-naspi", "calcolo-tredicesima"])

page("calcolo-tredicesima", cat="lavoro-e-pensioni", tool="tredicesima", ymyl=True,
     title="Calcolo Tredicesima 2026: importo lordo e mesi",
     desc="Calcola la tredicesima mensilità in base allo stipendio lordo e ai mesi lavorati nell'anno. Formula, esempi e regole sui ratei spiegati.",
     h1="Calcolo della tredicesima",
     kw="come si calcola la tredicesima",
     lead="Inserisci la retribuzione mensile lorda e i mesi lavorati nell'anno: il calcolatore restituisce subito la tredicesima lorda maturata.",
     form=(num_input("mensile", "Retribuzione mensile lorda (€)", "2000") +
           num_input("mesi", "Mesi lavorati nell'anno", "12", hint="Una frazione di almeno 15 giorni conta come mese intero.", value="12")),
     example={"mensile": "2000", "mesi": "7"},
     example_text="2.000 € lordi al mese, 7 mesi lavorati → 1.166,67 €",
     sections=[
         ("Come si calcola la tredicesima",
          "<p>La tredicesima si calcola dividendo la retribuzione mensile lorda per 12 e moltiplicando il risultato per i mesi lavorati nell'anno. Ogni mese di lavoro fa quindi maturare un rateo pari a un dodicesimo dello stipendio; nella generalità dei contratti la frazione di mese di almeno 15 giorni vale come mese intero.</p><p>Chi lavora tutto l'anno riceve una tredicesima pari a uno stipendio lordo mensile. Chi è stato assunto a giugno ne riceverà circa sette dodicesimi.</p>"),
         ("Quando arriva e quanto si prende netto",
          "<p>La tredicesima viene pagata di norma con la busta paga di dicembre, entro il 24 dicembre secondo molti contratti. Sull'importo lordo si applicano contributi e IRPEF, ma non le detrazioni mensili, che sono già godute negli stipendi ordinari: per questo il netto della tredicesima è in proporzione più basso di quello di un normale stipendio.</p>"),
     ],
     faqs=[
         ("La tredicesima matura durante la malattia?", "Sì, la tredicesima matura durante i periodi di malattia, maternità obbligatoria e ferie; non matura nei periodi di aspettativa non retribuita."),
         ("Chi ha la tredicesima?", "La tredicesima spetta a tutti i lavoratori dipendenti, a tempo pieno o parziale, determinato o indeterminato, e ai pensionati."),
     ],
     related=["calcolo-stipendio-netto", "calcolo-tfr"])

page("calcolo-naspi", cat="lavoro-e-pensioni", tool="naspi", ymyl=True,
     title="Calcolo NASpI 2026: importo, durata e riduzione",
     desc="Calcola la NASpI 2026: importo mensile (75% + 25%), massimale 1.584,70 €, durata e riduzione del 3% dal 6° o 8° mese. Gratis e spiegato.",
     h1="Calcolo della NASpI 2026",
     kw="calcolo naspi",
     lead="Inserisci la retribuzione media mensile e le settimane di contributi degli ultimi quattro anni: il calcolatore stima importo, durata e riduzione mese per mese della NASpI.",
     form=(num_input("retribuzione", "Retribuzione media mensile lorda (€)", "1800", hint="Retribuzione imponibile degli ultimi 4 anni ÷ settimane × 4,33.") +
           num_input("settimane", "Settimane di contributi negli ultimi 4 anni", "104") +
           checkbox("over55", "Avevo almeno 55 anni alla data della domanda")),
     example={"retribuzione": "1800", "settimane": "104", "over55": False},
     example_text="Retribuzione media 1.800 €, 104 settimane di contributi",
     sections=[
         ("Come si calcola l'importo della NASpI",
          "<p>La NASpI si calcola sulla retribuzione media mensile degli ultimi quattro anni: la retribuzione imponibile complessiva si divide per le settimane di contribuzione e si moltiplica per 4,33. Per il 2026 la circolare INPS n. 4 del 28 gennaio 2026 fissa la soglia a 1.456,72 € e il massimale a 1.584,70 €.</p><ul><li>Se la retribuzione media è pari o inferiore a 1.456,72 €, la NASpI è il 75% di quella cifra.</li><li>Se è superiore, al 75% della soglia (1.092,54 €) si aggiunge il 25% della parte eccedente.</li><li>In ogni caso l'importo non supera 1.584,70 € lordi al mese.</li></ul>"),
         ("Durata e riduzione del 3% al mese",
          "<p>La NASpI dura per un numero di settimane pari alla metà delle settimane di contribuzione degli ultimi quattro anni, fino a un massimo di 104 settimane (circa 24 mesi). Dal primo giorno del sesto mese l'importo si riduce del 3% ogni mese; per chi ha compiuto 55 anni alla data della domanda la riduzione parte dall'ottavo mese. La riduzione si applica ogni volta sull'importo del mese precedente.</p><p>Esempio: con 1.800 € di retribuzione media la NASpI iniziale è 1.092,54 + 25% di 343,28 = 1.178,36 € lordi al mese per i primi cinque mesi.</p>"),
     ],
     faqs=[
         ("Qual è l'importo massimo della NASpI nel 2026?", "L'importo massimo della NASpI nel 2026 è di 1.584,70 € lordi al mese, secondo la circolare INPS n. 4/2026."),
         ("La NASpI è tassata?", "Sì, la NASpI è un reddito soggetto a IRPEF: gli importi del calcolatore sono lordi e il netto dipende dalla situazione fiscale personale."),
         ("Quanti contributi servono per avere la NASpI?", "Per avere la NASpI servono almeno 13 settimane di contribuzione nei quattro anni precedenti l'inizio della disoccupazione, oltre allo stato di disoccupazione involontaria."),
     ],
     related=["calcolo-tfr", "calcolo-stipendio-netto"])

# ---------------------------------------------------------------- FISCO E DIRITTO
page("calcolo-iva", cat="fisco-e-diritto", tool="iva", ymyl=False,
     title="Calcolo IVA Online: aggiungi o scorpora l'IVA (22%)",
     desc="Calcola l'IVA da aggiungere a un importo o scorpora l'IVA da un prezzo finale, con aliquote 22%, 10%, 5% e 4%. Gratis, con formule.",
     h1="Calcolo IVA e scorporo",
     kw="calcolo iva",
     lead="Scegli se aggiungere l'IVA a un imponibile o scorporarla da un totale, indica l'aliquota e ottieni subito imponibile, imposta e totale.",
     form=(radios("modo", "Cosa vuoi calcolare", [("aggiungi", "Aggiungi IVA all'imponibile"), ("scorporo", "Scorpora IVA dal totale")], "aggiungi") +
           num_input("importo", "Importo (€)", "100") +
           select("aliquota", "Aliquota IVA", [("22", "22% – ordinaria"), ("10", "10% – ridotta"), ("5", "5% – ridotta"), ("4", "4% – minima")], "22")),
     example={"modo": "scorporo", "importo": "122", "aliquota": "22"},
     example_text="Scorporo di 122 € al 22% → imponibile 100 €, IVA 22 €",
     sections=[
         ("Le formule per calcolare l'IVA",
          "<p>Per aggiungere l'IVA si moltiplica l'imponibile per l'aliquota: <strong>IVA = imponibile × aliquota ÷ 100</strong> e il totale è imponibile + IVA. Con 100 € al 22% l'IVA è 22 € e il totale 122 €.</p><p>Per scorporare l'IVA da un prezzo che la comprende si divide il totale per (1 + aliquota ÷ 100): <strong>imponibile = totale ÷ 1,22</strong> con l'aliquota ordinaria. Un errore frequente è togliere il 22% dal totale: 122 − 22% dà 95,16 €, non 100 €.</p>"),
         ("Quale aliquota usare",
          "<p>In Italia l'aliquota ordinaria è il 22%. Le aliquote ridotte del 10%, 5% e 4% si applicano a beni e servizi indicati nella Tabella A del Testo unico IVA (D.Lgs. 10/2026, dal 1° gennaio 2027), per esempio alcuni alimenti, interventi edilizi e prestazioni sanitarie. In caso di dubbio sulla corretta aliquota di un'operazione conviene rivolgersi a un commercialista.</p>"),
     ],
     faqs=[
         ("Come si scorpora l'IVA al 22%?", "Per scorporare l'IVA al 22% si divide il prezzo finale per 1,22: il risultato è l'imponibile e la differenza è l'IVA."),
         ("Come si calcola l'IVA al 10%?", "L'IVA al 10% si calcola moltiplicando l'imponibile per 0,10; per scorporarla si divide il totale per 1,10."),
     ],
     related=["calcolo-percentuale", "calcolo-sconto", "calcolo-interessi-legali"])

page("calcolo-interessi-legali", cat="fisco-e-diritto", tool="interessi", ymyl=True,
     title="Calcolo Interessi Legali 2026 (tasso 1,6%)",
     desc="Calcola gli interessi legali su un capitale tra due date con i tassi storici dal 1990 al 2026 (1,6%). Dettaglio periodo per periodo, gratis.",
     h1="Calcolo degli interessi legali",
     kw="calcolo interessi legali",
     lead="Inserisci capitale, data iniziale e data finale: il calcolatore applica il tasso di interesse legale in vigore in ogni periodo e mostra gli interessi anno per anno.",
     form=(num_input("capitale", "Capitale (€)", "10000") + date_input("dal", "Dal (data iniziale)") + date_input("al", "Al (data finale)")),
     example={"capitale": "10000", "dal": "2024-03-01", "al": "2026-06-30"},
     example_text="10.000 € dal 1° marzo 2024 al 30 giugno 2026",
     sections=[
         ("Come si calcolano gli interessi legali",
          "<p>Gli interessi legali sono dovuti per legge sui debiti di denaro quando le parti non hanno fissato un tasso diverso (art. 1284 del Codice civile). Il tasso viene fissato ogni anno con decreto del Ministero dell'Economia: per il 2026 il DM 10 dicembre 2025 lo ha stabilito all'1,6%, contro il 2% del 2025 e il 2,5% del 2024.</p><p>La formula è quella dell'interesse semplice: <strong>interessi = capitale × tasso × giorni ÷ 365</strong>. Quando il periodo attraversa più anni, il calcolatore divide il periodo e applica a ciascuna frazione il tasso in vigore.</p>"),
         ("Tasso di interesse legale: valori recenti",
          "<table><thead><tr><th>Dal</th><th>Tasso</th></tr></thead><tbody><tr><td>1° gennaio 2022</td><td>1,25%</td></tr><tr><td>1° gennaio 2023</td><td>5%</td></tr><tr><td>1° gennaio 2024</td><td>2,5%</td></tr><tr><td>1° gennaio 2025</td><td>2%</td></tr><tr><td>1° gennaio 2026</td><td>1,6%</td></tr></tbody></table><p>Il calcolatore contiene tutti i tassi dal 16 dicembre 1990. Gli interessi non vengono capitalizzati: per la rivalutazione monetaria ISTAT o gli interessi moratori delle transazioni commerciali servono calcoli diversi.</p>"),
     ],
     faqs=[
         ("Qual è il tasso di interesse legale nel 2026?", "Il tasso di interesse legale nel 2026 è l'1,6% annuo, fissato dal decreto MEF del 10 dicembre 2025 e in vigore dal 1° gennaio 2026."),
         ("Gli interessi legali si sommano al capitale ogni anno?", "No: gli interessi legali sono semplici e non si sommano al capitale (anatocismo), salvo i casi previsti dall'art. 1283 del Codice civile."),
         ("Che differenza c'è tra interessi legali e moratori?", "Gli interessi legali si applicano in generale ai debiti di denaro; gli interessi moratori delle transazioni commerciali (D.Lgs. 231/2002) usano il tasso BCE maggiorato di 8 punti."),
     ],
     related=["calcolo-termini-processuali", "calcolo-contributo-unificato", "calcolo-giorni-tra-due-date"])

page("calcolo-termini-processuali", cat="fisco-e-diritto", tool="termini", ymyl=True,
     title="Calcolo Termini Processuali con Sospensione Feriale",
     desc="Calcola la scadenza dei termini processuali in avanti o a ritroso, con sospensione feriale di agosto e proroga se il termine cade di sabato o festivo.",
     h1="Calcolo dei termini processuali",
     kw="calcolo termini processuali",
     lead="Inserisci la data di partenza e la durata del termine in giorni: il calcolatore conta in avanti o a ritroso, salta la sospensione feriale di agosto e sposta la scadenza se cade di sabato o in un giorno festivo.",
     form=(date_input("data", "Data di partenza (es. notifica o udienza)") + num_input("giorni", "Durata del termine (giorni)", "30") +
           radios("verso", "Direzione", [("avanti", "In avanti"), ("indietro", "A ritroso")], "avanti") +
           checkbox("sospensione", "Applica la sospensione feriale (1–31 agosto)", True)),
     example={"data": "2026-07-20", "giorni": "30", "verso": "avanti", "sospensione": True},
     example_text="30 giorni dal 20 luglio 2026 con sospensione feriale → lunedì 21 settembre 2026",
     sections=[
         ("Le regole applicate dal calcolatore",
          "<p>Il conteggio segue le regole generali dell'art. 155 del codice di procedura civile: non si conta il giorno iniziale (<em>dies a quo</em>) e si conta quello finale. Se la scadenza cade in un giorno festivo o di sabato, è prorogata al primo giorno successivo non festivo; per i termini a ritroso la scadenza viene anticipata al primo giorno utile precedente.</p><p>La sospensione feriale prevista dalla legge n. 742/1969 blocca il decorso dei termini processuali dal 1° al 31 agosto: i giorni di agosto non vengono contati e il termine riprende dal 1° settembre. Dal 2026 il 4 ottobre, festa di San Francesco d'Assisi, è tornato giorno festivo (L. 151/2025) ed è incluso nel calendario.</p>"),
         ("Esempio: 30 giorni dal 20 luglio 2026",
          "<p>Partendo dal 20 luglio 2026 si contano gli 11 giorni dal 21 al 31 luglio, si saltano i 31 giorni di agosto e si riprendono 19 giorni a settembre: la data calcolata è sabato 19 settembre 2026. Poiché cade di sabato, la scadenza si sposta a lunedì 21 settembre 2026. Senza sospensione feriale lo stesso termine scadrebbe mercoledì 19 agosto 2026.</p>"),
         ("Quando la sospensione feriale non si applica",
          "<p>La sospensione feriale non si applica ad alcune materie, tra cui le controversie di lavoro e previdenza, i procedimenti cautelari, quelli per alimenti e diversi procedimenti urgenti indicati dall'art. 92 dell'ordinamento giudiziario. In questi casi togli la spunta dall'opzione. Il calcolatore è un ausilio: verifica sempre il termine sulla norma applicabile.</p>"),
     ],
     faqs=[
         ("Il sabato si considera festivo per le scadenze processuali?", "Sì, per le scadenze processuali il sabato è equiparato ai giorni festivi: se il termine cade di sabato è prorogato al lunedì (art. 155, quinto comma, c.p.c.)."),
         ("La sospensione feriale vale anche per i termini a ritroso?", "Sì, secondo l'orientamento prevalente la sospensione feriale si applica anche ai termini a ritroso, come quelli per il deposito di memorie prima dell'udienza."),
         ("Il giorno iniziale si conta?", "No, il giorno iniziale non si conta: il termine inizia a decorrere dal giorno successivo a quello della notifica o dell'evento."),
     ],
     related=["calcolo-giorni-tra-due-date", "calcolo-interessi-legali", "calcolo-contributo-unificato"])

page("calcolo-contributo-unificato", cat="fisco-e-diritto", tool="contributo", ymyl=True,
     title="Calcolo Contributo Unificato 2026 per Valore Causa",
     desc="Calcola il contributo unificato del processo civile in base al valore della causa e al grado di giudizio (appello +50%, Cassazione doppio). Tabella 2026.",
     h1="Calcolo del contributo unificato",
     kw="calcolo contributo unificato",
     lead="Inserisci il valore della causa e il grado di giudizio: il calcolatore applica gli scaglioni dell'art. 13 del DPR 115/2002 e restituisce l'importo dovuto.",
     form=(num_input("valore", "Valore della causa (€)", "15000") + checkbox("indeterminabile", "Valore indeterminabile") +
           '<div class="gdp-wrap" hidden>' + checkbox("gdp", "Causa di competenza del giudice di pace") + '</div>' +
           select("grado", "Grado di giudizio", [("primo", "Primo grado"), ("appello", "Appello"), ("cassazione", "Cassazione")], "primo")),
     example={"valore": "15000", "grado": "primo"},
     example_text="Causa da 15.000 € in primo grado → 237 €",
     sections=[
         ("Tabella del contributo unificato per il processo civile",
          "<p>Il contributo unificato è la tassa dovuta per iscrivere a ruolo una causa. Per il processo civile ordinario l'art. 13, comma 1, del DPR 115/2002 prevede questi importi:</p><table><thead><tr><th>Valore della causa</th><th>Contributo</th></tr></thead><tbody><tr><td>fino a 1.100 €</td><td>43 €</td></tr><tr><td>oltre 1.100 e fino a 5.200 €</td><td>98 €</td></tr><tr><td>oltre 5.200 e fino a 26.000 €</td><td>237 €</td></tr><tr><td>oltre 26.000 e fino a 52.000 €</td><td>518 €</td></tr><tr><td>oltre 52.000 e fino a 260.000 €</td><td>759 €</td></tr><tr><td>oltre 260.000 e fino a 520.000 €</td><td>1.214 €</td></tr><tr><td>oltre 520.000 €</td><td>1.686 €</td></tr><tr><td>valore indeterminabile</td><td>518 € (237 € davanti al giudice di pace)</td></tr></tbody></table><p>Gli estremi «fino a» sono compresi: una causa da 5.200 € paga 98 €.</p>"),
         ("Appello e Cassazione",
          "<p>Per i giudizi di impugnazione il contributo è aumentato della metà (+50%) e per il giudizio di Cassazione è raddoppiato. Una causa da 30.000 € paga quindi 518 € in primo grado, 777 € in appello e 1.036 € in Cassazione.</p><p>Restano fuori dal calcolo le esecuzioni, i procedimenti di volontaria giurisdizione, le cause di lavoro (con esenzioni legate al reddito), il processo tributario e quello amministrativo, che hanno importi propri. All'iscrizione a ruolo si aggiunge inoltre l'anticipazione forfettaria di 27 € per le notifiche, quando dovuta.</p>"),
     ],
     faqs=[
         ("Quanto costa il contributo unificato per una causa di valore indeterminabile?", "Per una causa civile di valore indeterminabile il contributo unificato è di 518 €, oppure 237 € se la causa è di competenza del giudice di pace."),
         ("Il contributo unificato si paga anche in appello?", "Sì, in appello il contributo unificato si paga aumentato del 50% rispetto all'importo del primo grado."),
     ],
     related=["calcolo-termini-processuali", "calcolo-interessi-legali"])

# ---------------------------------------------------------------- DATE E MATEMATICA
page("calcolo-giorni-tra-due-date", cat="date-e-matematica", tool="giorni", ymyl=False,
     title="Calcolo Giorni tra Due Date (anche lavorativi)",
     desc="Calcola quanti giorni ci sono tra due date, in settimane, mesi e anni, e quanti sono i giorni lavorativi escludendo weekend e festività italiane.",
     h1="Calcolo dei giorni tra due date",
     kw="calcolo giorni tra due date",
     lead="Scegli due date per sapere quanti giorni le separano, la differenza in anni, mesi e giorni e quanti giorni lavorativi ci sono nel periodo.",
     form=(date_input("da", "Data iniziale") + date_input("a", "Data finale") + checkbox("inclusivo", "Includi anche il giorno finale nel conteggio")),
     example={"da": "2026-01-01", "a": "2026-12-31", "inclusivo": True},
     example_text="Dal 1° gennaio al 31 dicembre 2026, giorno finale incluso → 365 giorni",
     sections=[
         ("Come vengono contati i giorni",
          "<p>Il calcolatore conta i giorni di calendario che separano le due date. Per impostazione predefinita il giorno iniziale non si conta e quello finale sì, come in un normale intervallo: dal 1° al 2 gennaio passa un giorno. Se ti serve contare entrambi gli estremi, per esempio per un periodo di ferie o di contratto, attiva l'opzione «Includi anche il giorno finale».</p><p>Gli anni bisestili sono gestiti automaticamente: il 2028 avrà 366 giorni.</p>"),
         ("Giorni lavorativi e festività italiane",
          "<p>I giorni lavorativi sono calcolati dal lunedì al venerdì, escludendo le festività nazionali: 1° e 6 gennaio, Pasqua e Lunedì dell'Angelo, 25 aprile, 1° maggio, 2 giugno, 15 agosto, 1° novembre, 8, 25 e 26 dicembre e, dal 2026, il 4 ottobre (festa di San Francesco d'Assisi, L. 151/2025). Le feste dei santi patroni locali non sono incluse, perché variano da comune a comune.</p>"),
     ],
     faqs=[
         ("Quanti giorni ci sono in un anno?", "Un anno ha 365 giorni, mentre un anno bisestile, come il 2028, ne ha 366."),
         ("Come si calcolano i giorni lavorativi tra due date?", "I giorni lavorativi tra due date si calcolano contando i giorni dal lunedì al venerdì e togliendo le festività nazionali che cadono nel periodo."),
     ],
     related=["calcolo-termini-processuali", "calcolo-percentuale"])

page("calcolo-percentuale", cat="date-e-matematica", tool="percentuale", ymyl=False,
     title="Calcolo Percentuale Online: formule ed esempi",
     desc="Calcola la percentuale di un numero, che percentuale è un valore rispetto a un altro, aumenti e diminuzioni percentuali. Gratis, con formule ed esempi.",
     h1="Calcolo della percentuale",
     kw="calcolo percentuale",
     lead="Scegli il tipo di calcolo, inserisci i due valori e ottieni subito il risultato: percentuale di un numero, rapporto percentuale, variazione, aumento o riduzione.",
     form=(select("modo", "Che cosa vuoi calcolare", [("di", "Quanto è il X% di Y"), ("quale", "Che percentuale è X rispetto a Y"), ("tot", "Di quale numero Y è il X%"), ("var", "Variazione % da X a Y"), ("piu", "Aggiungi X% a Y"), ("meno", "Togli X% da Y")], "di") +
           num_input("a", "Valore X", "20") + num_input("b", "Valore Y", "150")),
     example={"modo": "di", "a": "20", "b": "150"},
     example_text="Il 20% di 150 → 30",
     sections=[
         ("Le formule della percentuale",
          "<table><thead><tr><th>Domanda</th><th>Formula</th><th>Esempio</th></tr></thead><tbody><tr><td>Quanto è il X% di Y?</td><td>Y × X ÷ 100</td><td>20% di 150 = 30</td></tr><tr><td>Che percentuale è X su Y?</td><td>X ÷ Y × 100</td><td>30 su 150 = 20%</td></tr><tr><td>Variazione da X a Y</td><td>(Y − X) ÷ X × 100</td><td>da 80 a 100 = +25%</td></tr><tr><td>Y aumentato del X%</td><td>Y × (1 + X ÷ 100)</td><td>150 + 10% = 165</td></tr><tr><td>Y diminuito del X%</td><td>Y × (1 − X ÷ 100)</td><td>150 − 10% = 135</td></tr></tbody></table>"),
         ("L'errore più comune con le percentuali",
          "<p>Aumento e riduzione dello stesso valore percentuale non si annullano. Se un prezzo di 100 € sale del 10% arriva a 110 €; se poi scende del 10% torna a 99 €, non a 100 €, perché la seconda percentuale si calcola su una base più alta. Per lo stesso motivo, per scorporare l'IVA non si toglie il 22% dal totale ma si divide per 1,22.</p>"),
     ],
     faqs=[
         ("Come si calcola la percentuale di un numero?", "La percentuale di un numero si calcola moltiplicando il numero per la percentuale e dividendo per 100: il 15% di 200 è 200 × 15 ÷ 100 = 30."),
         ("Come si calcola una variazione percentuale?", "La variazione percentuale si calcola sottraendo il valore iniziale da quello finale, dividendo per il valore iniziale e moltiplicando per 100."),
     ],
     related=["calcolo-sconto", "calcolo-iva"])

page("calcolo-sconto", cat="date-e-matematica", tool="sconto", ymyl=False,
     title="Calcolo Sconto Percentuale: prezzo scontato",
     desc="Calcola il prezzo scontato e il risparmio a partire dal prezzo iniziale e dalla percentuale di sconto. Utile per saldi e offerte, gratis.",
     h1="Calcolo dello sconto percentuale",
     kw="calcolatore percentuale di sconto",
     lead="Inserisci il prezzo e la percentuale di sconto: scopri subito il prezzo finale e quanto risparmi.",
     form=(num_input("prezzo", "Prezzo iniziale (€)", "80") + num_input("sconto", "Sconto (%)", "25") + num_input("sconto2", "Secondo sconto (%) – facoltativo", "", hint="Per sconti successivi, es. 20% + 10%.")),
     example={"prezzo": "80", "sconto": "25"},
     example_text="80 € scontati del 25% → 60 €",
     sections=[
         ("Come si calcola uno sconto",
          "<p>Il risparmio si calcola moltiplicando il prezzo per la percentuale di sconto e dividendo per 100; il prezzo finale è il prezzo iniziale meno il risparmio. Un capo da 80 € scontato del 25% fa risparmiare 20 € e costa 60 €. In un solo passaggio: <strong>prezzo finale = prezzo × (1 − sconto ÷ 100)</strong>.</p>"),
         ("Sconti multipli: perché 20% + 10% non fa 30%",
          "<p>Quando due sconti si applicano uno dopo l'altro, il secondo si calcola sul prezzo già scontato. Su 100 € uno sconto del 20% porta a 80 €, e un ulteriore 10% porta a 72 €: lo sconto complessivo è il 28%, non il 30%. Per calcolarlo, applica il primo sconto e usa il risultato come nuovo prezzo iniziale.</p><p>Per sapere invece di quanto è stato scontato un prodotto, usa il calcolo della variazione percentuale tra prezzo iniziale e prezzo finale.</p>"),
     ],
     faqs=[
         ("Come si calcola lo sconto del 30%?", "Lo sconto del 30% si calcola moltiplicando il prezzo per 0,30; il prezzo scontato è il prezzo moltiplicato per 0,70."),
         ("Come capisco la percentuale di sconto applicata?", "La percentuale di sconto si trova sottraendo il prezzo finale da quello iniziale, dividendo per il prezzo iniziale e moltiplicando per 100."),
     ],
     related=["calcolo-percentuale", "calcolo-iva"])

from content_p4 import add_pages as _add_p4  # noqa: E402
_add_p4(page, num_input, select, radios, checkbox)
from content_p4 import add_parcella as _add_parc  # noqa: E402
_add_parc(page, num_input, select, radios, checkbox)
from content_p5 import add_pages5 as _add_p5  # noqa: E402
_add_p5(page, num_input, select, radios, checkbox)
from content_p6 import add_pages6 as _add_p6  # noqa: E402
_add_p6(page, num_input, select, radios, checkbox, date_input)
ORDER = [s for c in CATEGORIES for s in c["pages"]]


# ---- upgraded content for the top pages (Mega Prompt method)
from content_p1 import UPDATES, UPDATES_SCONTO_FAQ  # noqa: E402
for _slug, _upd in UPDATES.items():
    PAGES[_slug].update(_upd)
PAGES["calcolo-sconto"]["faqs"].append(UPDATES_SCONTO_FAQ)
from content_p2 import UPDATES2  # noqa: E402
for _slug, _upd in UPDATES2.items():
    PAGES[_slug].update(_upd)
# ---- batch 3 (Dec 2026): keyword map fixes for the 7 priority pages
from content_p3 import UPDATES3  # noqa: E402
for _slug, _upd in UPDATES3.items():
    _p = PAGES[_slug]
    _upd = dict(_upd)
    _rep = _upd.pop("replace_sections", {})
    _add = _upd.pop("add_sections", [])
    _faq = _upd.pop("add_faqs", [])
    _p.update(_upd)
    _p["sections"] = [(_rep[h] if h in _rep else (h, b)) for h, b in _p["sections"]] + list(_add)
    _p["faqs"] = [f for f in _p["faqs"] if not f[0].startswith("Qual è il tasso di interesse legale nel 2026")] + list(_faq)

# No dashes in the batch 3 pages (Asad's style rule): numeric ranges get a hyphen, prose dashes a colon.
import re as _re  # noqa: E402
def _nodash(s):
    s = _re.sub(r"(\d) – (\d)", r"\1 a \2", s)
    s = _re.sub(r"(\d)–(\d)", r"\1-\2", s)
    return s.replace(" – ", ": ").replace("–", "-").replace("—", ",")
for _slug in UPDATES3:
    _p = PAGES[_slug]
    for _k in ("lead", "desc", "title", "h1", "form", "example_text"):
        if isinstance(_p.get(_k), str):
            _p[_k] = _nodash(_p[_k])
    _p["sections"] = [(_nodash(h), _nodash(b)) for h, b in _p["sections"]]
    _p["faqs"] = [(_nodash(q), _nodash(a)) for q, a in _p["faqs"]]
