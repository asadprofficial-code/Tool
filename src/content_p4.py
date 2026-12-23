# -*- coding: utf-8 -*-
"""Batch 4 (23 Dec 2026): new legal and tax tools from the keyword map (rows 17 and 18).
scorporo-iva: scorporo iva (27.1K/27). calcolo-fattura-avvocato: calcolo fattura avvocato (14.8K/13), calcola fattura avvocato 6.6K.
All numbers come from calc-core.js (C.scorporoIva, C.fatturaAvvocato, C.fatturaAvvocatoInversa)."""

SOURCES4 = {
    "scorporo-iva": ["D.P.R. 26 ottobre 1972, n. 633, art. 16 e tabelle allegate (aliquote IVA)"],
    "calcolo-fattura-avvocato": [
        "D.M. 10 marzo 2014, n. 55, art. 2 (rimborso forfettario spese generali), come modificato dal D.M. 13 agosto 2022, n. 147",
        "Legge 20 settembre 1980, n. 576, art. 11 (contributo integrativo Cassa Forense)",
        "D.P.R. 29 settembre 1973, n. 600, art. 25 (ritenuta d'acconto 20%)",
        "D.P.R. 26 ottobre 1972, n. 633, art. 15 (spese anticipate esenti) e art. 16 (aliquota 22%)",
        "Legge 23 dicembre 2014, n. 190, art. 1, commi 54 a 89 (regime forfettario)",
        "D.P.R. 26 ottobre 1972, n. 642, tariffa art. 13 (marca da bollo 2 euro oltre 77,47 euro)",
        "D.L. 12 luglio 2018, n. 87, art. 12 (split payment e compensi soggetti a ritenuta)",
    ],
}


def add_pages(page, num_input, select, radios, checkbox):
    page("scorporo-iva", cat="fisco-e-diritto", tool="scorporo", ymyl=False,
         title="Scorporo IVA Online: calcola l'imponibile dal totale",
         desc="Scorporo IVA online: inserisci il prezzo IVA inclusa e ottieni imponibile e imposta al 22%, 10%, 5% o 4%. Formula, divisori ed esempi.",
         h1="Scorporo IVA online",
         kw="scorporo iva",
         lead="Inserisci un importo IVA inclusa e scegli l'aliquota: il calcolatore scorpora l'IVA e ti mostra subito imponibile e imposta, con il confronto su tutte le aliquote italiane.",
         form=(num_input("importo", "Importo IVA inclusa (€)", "122") +
               select("aliquota", "Aliquota IVA", [("22", "22%, ordinaria"), ("10", "10%, ridotta"), ("5", "5%, ridotta"), ("4", "4%, minima")], "22")),
         example={"importo": "1000", "aliquota": "22"},
         example_text="Scorporo di 1.000 € al 22% → imponibile 819,67 €, IVA 180,33 €",
         sections=[
             ("Come si fa lo scorporo dell'IVA?",
              "<p>Per scorporare l'IVA da un prezzo che la comprende si divide il totale per 1 più l'aliquota espressa in decimali. Con l'aliquota ordinaria la formula è <strong>imponibile = totale ÷ 1,22</strong> e l'IVA è la differenza tra totale e imponibile.</p>"
              "<p>Esempio: un prezzo di 1.000 € IVA inclusa al 22% diviso per 1,22 dà un imponibile di 819,67 €. L'IVA scorporata è 1.000 − 819,67 = 180,33 €. Il calcolatore qui sopra fa lo stesso conto per qualsiasi importo e aliquota.</p>"),
             ("Quali sono i divisori per lo scorporo IVA?",
              "<p>Ogni aliquota ha il suo divisore. Basta dividere il prezzo IVA inclusa per il numero della tabella:</p>"
              "<table><thead><tr><th>Aliquota IVA</th><th>Divisore</th><th>Esempio su 100 €</th></tr></thead><tbody>"
              "<tr><td>22% ordinaria</td><td>1,22</td><td>imponibile 81,97 €, IVA 18,03 €</td></tr>"
              "<tr><td>10% ridotta</td><td>1,10</td><td>imponibile 90,91 €, IVA 9,09 €</td></tr>"
              "<tr><td>5% ridotta</td><td>1,05</td><td>imponibile 95,24 €, IVA 4,76 €</td></tr>"
              "<tr><td>4% minima</td><td>1,04</td><td>imponibile 96,15 €, IVA 3,85 €</td></tr></tbody></table>"
              "<p>Se ti serve solo l'IVA contenuta in un prezzo puoi usare anche un coefficiente diretto: al 22% l'IVA è il totale moltiplicato per 0,18033 (cioè 22 ÷ 122).</p>"),
             ("Esempi di scorporo IVA al 22%",
              "<p>Ecco alcuni scorpori calcolati con lo strumento di questa pagina:</p>"
              "<table><thead><tr><th>Prezzo IVA inclusa</th><th>Imponibile</th><th>IVA 22%</th></tr></thead><tbody>"
              "<tr><td>49,90 €</td><td>40,90 €</td><td>9,00 €</td></tr>"
              "<tr><td>99,00 €</td><td>81,15 €</td><td>17,85 €</td></tr>"
              "<tr><td>250,00 €</td><td>204,92 €</td><td>45,08 €</td></tr>"
              "<tr><td>1.000,00 €</td><td>819,67 €</td><td>180,33 €</td></tr>"
              "<tr><td>2.440,00 €</td><td>2.000,00 €</td><td>440,00 €</td></tr></tbody></table>"
              "<p>Con le altre aliquote il metodo è identico: 1.500 € al 10% danno un imponibile di 1.363,64 € e 136,36 € di IVA; 80 € al 4% danno 76,92 € di imponibile e 3,08 € di IVA.</p>"),
             ("Perché non si toglie il 22% dal totale?",
              "<p>È l'errore più frequente. Il 22% si calcola sull'imponibile, non sul totale. Se togli il 22% da 1.000 € ottieni 780 €, ma 780 € più il 22% fanno 951,60 €, non 1.000 €. L'imponibile corretto è 819,67 €, perché 819,67 € più il 22% fanno esattamente 1.000 €.</p>"
              "<p>La regola vale per ogni aliquota: per scorporare si divide, non si sottrae la percentuale.</p>"),
             ("Come si scorpora l'IVA con Excel?",
              "<p>In Excel o Google Fogli, se il prezzo IVA inclusa è nella cella A1, l'imponibile si calcola con <code>=A1/1,22</code> e l'IVA con <code>=A1-A1/1,22</code>. Per un'aliquota variabile scritta in B1 come numero (per esempio 22), la formula diventa <code>=A1/(1+B1/100)</code>.</p>"
              "<p>Per avere due decimali come in fattura usa <code>=ARROTONDA(A1/1,22;2)</code>.</p>"),
             ("Quando serve lo scorporo dell'IVA?",
              "<ul><li>Per ricavare l'imponibile da uno scontrino o da un prezzo al pubblico, che per legge è sempre IVA inclusa.</li>"
              "<li>Per registrare in contabilità una spesa di cui hai solo il totale.</li>"
              "<li>Per preparare una fattura partendo dal prezzo concordato con il cliente IVA compresa.</li>"
              "<li>Per confrontare offerte di fornitori che indicano prezzi con e senza IVA.</li></ul>"
              "<p>Per aggiungere l'IVA a un imponibile usa invece il <a href=\"../calcolo-iva/\">calcolo IVA</a>. Se emetti fatture come avvocato, il <a href=\"../calcolo-fattura-avvocato/\">calcolo della fattura avvocato</a> fa anche lo scorporo con cassa e ritenuta.</p>"),
             ("Quale aliquota IVA usare per lo scorporo?",
              "<p>In Italia l'aliquota ordinaria è il 22% (art. 16 del D.P.R. 633/1972). Le aliquote ridotte del 10%, 5% e 4% valgono solo per i beni e servizi elencati nelle tabelle allegate al decreto, come alcuni alimenti, prestazioni sanitarie o lavori edilizi. Lo scorporo va fatto con la stessa aliquota usata per il prezzo: in caso di dubbio controlla la fattura o chiedi al commercialista.</p>"),
         ],
         faqs=[
             ("Come si scorpora l'IVA al 22%?", "Per scorporare l'IVA al 22% si divide il prezzo IVA inclusa per 1,22: il risultato è l'imponibile e la differenza con il totale è l'IVA."),
             ("Come si scorpora l'IVA al 10%?", "Per scorporare l'IVA al 10% si divide il totale per 1,10. Per esempio 55 € diventano 50 € di imponibile e 5 € di IVA."),
             ("Come si scorpora l'IVA al 4%?", "Per scorporare l'IVA al 4% si divide il totale per 1,04. Per esempio 1.040 € diventano 1.000 € di imponibile e 40 € di IVA."),
             ("Qual è la formula dello scorporo IVA?", "La formula dello scorporo IVA è imponibile = totale ÷ (1 + aliquota ÷ 100). L'IVA è il totale meno l'imponibile."),
             ("Perché togliendo il 22% non ottengo l'imponibile?", "Perché il 22% è calcolato sull'imponibile e non sul totale. Togliendo il 22% dal totale si ottiene un importo troppo basso: bisogna dividere per 1,22."),
             ("Quanta IVA c'è in 100 euro?", "In 100 € IVA inclusa al 22% ci sono 18,03 € di IVA e 81,97 € di imponibile."),
             ("Come si scorpora l'IVA da uno scontrino?", "Si divide il totale dello scontrino per il divisore dell'aliquota applicata, di solito 1,22. Se lo scontrino contiene prodotti con aliquote diverse, va scorporata ogni riga con la sua aliquota."),
             ("Che differenza c'è tra calcolo IVA e scorporo IVA?", "Il calcolo IVA parte dall'imponibile e aggiunge l'imposta. Lo scorporo parte dal prezzo finale IVA inclusa e separa imponibile e imposta."),
             ("Lo scorporo IVA va arrotondato?", "In fattura imponibile e IVA si arrotondano al centesimo. Il calcolatore arrotonda a due decimali come richiesto per i documenti fiscali."),
         ],
         related=["calcolo-iva", "calcolo-fattura-avvocato", "calcolo-percentuale", "calcolo-sconto"])

    page("calcolo-fattura-avvocato", cat="fisco-e-diritto", tool="fattavv", ymyl=True,
         title="Calcolo Fattura Avvocato: CPA 4%, IVA e ritenuta",
         desc="Calcola la fattura dell'avvocato: spese generali 15%, CPA 4%, IVA 22% e ritenuta 20%, anche in forfettario o al contrario dal netto da incassare.",
         h1="Calcolo fattura avvocato online",
         kw="calcolo fattura avvocato",
         lead="Inserisci il compenso, oppure il totale o il netto che vuoi incassare: il calcolatore aggiunge spese generali, cassa forense, IVA e ritenuta d'acconto e ti mostra la fattura riga per riga.",
         form=(radios("da", "Parti da", [("compenso", "Compenso"), ("totale", "Totale fattura"), ("netto", "Netto da incassare")], "compenso") +
               num_input("importo", "Importo (€)", "1000") +
               radios("regime", "Regime fiscale", [("ordinario", "Ordinario (con IVA)"), ("forfettario", "Forfettario (senza IVA)")], "ordinario") +
               checkbox("spese", "Aggiungi spese generali 15%", True) +
               checkbox("ritenuta", "Cliente sostituto d'imposta: applica ritenuta d'acconto 20%", True) +
               num_input("esenti", "Spese anticipate esenti art. 15 (€, facoltativo)", "0", hint="Contributo unificato, marche e bolli anticipati per il cliente.")),
         example={"da": "compenso", "importo": "1000", "regime": "ordinario", "spese": True, "ritenuta": True},
         example_text="Compenso 1.000 € in regime ordinario con ritenuta → totale fattura 1.459,12 €, netto a pagare 1.229,12 €",
         sections=[
             ("Come si calcola la fattura di un avvocato?",
              "<p>La fattura di un avvocato in regime ordinario si costruisce sommando, nell'ordine, il compenso, le spese generali forfettarie, il contributo alla cassa forense e l'IVA. Se il cliente è un'impresa o un professionista, dal totale si sottrae poi la ritenuta d'acconto.</p>"
              "<table><thead><tr><th>Voce</th><th>Come si calcola</th><th>Esempio</th></tr></thead><tbody>"
              "<tr><td>Compenso</td><td>Importo pattuito o da parametri</td><td>1.000,00 €</td></tr>"
              "<tr><td>Spese generali</td><td>15% del compenso</td><td>150,00 €</td></tr>"
              "<tr><td>CPA</td><td>4% di compenso + spese generali</td><td>46,00 €</td></tr>"
              "<tr><td>Imponibile IVA</td><td>Compenso + spese generali + CPA</td><td>1.196,00 €</td></tr>"
              "<tr><td>IVA</td><td>22% dell'imponibile IVA</td><td>263,12 €</td></tr>"
              "<tr><td><strong>Totale fattura</strong></td><td></td><td><strong>1.459,12 €</strong></td></tr>"
              "<tr><td>Ritenuta d'acconto</td><td>20% di compenso + spese generali</td><td>− 230,00 €</td></tr>"
              "<tr><td><strong>Netto a pagare</strong></td><td></td><td><strong>1.229,12 €</strong></td></tr></tbody></table>"),
             ("Cosa sono le spese generali del 15%?",
              "<p>Le spese generali sono un rimborso forfettario dei costi dello studio, previsto dall'art. 2 del D.M. 55/2014 sui parametri forensi. Si calcolano di norma nella misura del 15% del compenso e si aggiungono in fattura come voce separata. Su di esse si applicano cassa, IVA e ritenuta come sul compenso.</p>"
              "<p>Se con il cliente è stato pattuito un compenso onnicomprensivo, puoi togliere la spunta alle spese generali nel calcolatore.</p>"),
             ("Che cos'è la CPA del 4% in fattura?",
              "<p>La CPA è il contributo integrativo dovuto alla Cassa Nazionale di Previdenza e Assistenza Forense, pari al 4% di compenso e spese generali (art. 11 della L. 576/1980). L'avvocato lo addebita al cliente e lo versa alla cassa.</p>"
              "<p>La CPA entra nella base dell'IVA ma non in quella della ritenuta d'acconto. Si applica anche in regime forfettario.</p>"),
             ("Quando si applica la ritenuta d'acconto?",
              "<p>La ritenuta d'acconto del 20% si applica quando il cliente è un sostituto d'imposta, cioè un'impresa, una società, un ente o un altro professionista (art. 25 del D.P.R. 600/1973). Si calcola su compenso e spese generali, esclusi CPA, IVA e spese anticipate. Il cliente la trattiene e la versa all'Erario per conto dell'avvocato.</p>"
              "<p>Se il cliente è un privato cittadino la ritenuta non si applica: togli la spunta e il netto coincide con il totale della fattura.</p>"),
             ("Come si fa la fattura dell'avvocato in regime forfettario?",
              "<p>L'avvocato in regime forfettario (L. 190/2014) non addebita l'IVA e non subisce la ritenuta d'acconto. In fattura restano compenso, spese generali e CPA del 4%. Se l'importo supera 77,47 € va applicata una marca da bollo da 2 €, che di solito viene addebitata al cliente.</p>"
              "<p>Esempio: compenso 800 €, spese generali 120 €, CPA 36,80 €, marca da bollo 2 €, totale 958,80 €. Dal 1° gennaio 2024 anche i forfettari devono emettere fattura elettronica.</p>"),
             ("Come si calcola il compenso partendo dal netto da incassare?",
              "<p>Se hai concordato con il cliente l'importo netto da ricevere, scegli <em>Netto da incassare</em> nel calcolatore. In regime ordinario con ritenuta il compenso si ottiene dividendo il netto per 1,22912 (cioè 1,15 × 1,04 × 1,22 meno 0,23 di ritenuta). Partendo dal totale fattura il divisore è 1,45912.</p>"
              "<table><thead><tr><th>Vuoi ottenere</th><th>Regime</th><th>Compenso da indicare</th></tr></thead><tbody>"
              "<tr><td>Netto 1.000 €</td><td>Ordinario con ritenuta</td><td>813,59 €</td></tr>"
              "<tr><td>Totale 1.000 €</td><td>Ordinario</td><td>685,34 €</td></tr>"
              "<tr><td>Totale 1.000 €</td><td>Forfettario con bollo</td><td>834,45 €</td></tr></tbody></table>"),
             ("Come si inseriscono le spese anticipate per il cliente?",
              "<p>Le somme pagate in nome e per conto del cliente, come il contributo unificato, le marche da bollo o i diritti di notifica, sono spese esenti ai sensi dell'art. 15 del D.P.R. 633/1972. Si aggiungono al totale senza CPA, senza IVA e senza ritenuta, purché siano documentate.</p>"
              "<p>Per calcolare il contributo unificato di una causa puoi usare il <a href=\"../calcolo-contributo-unificato/\">calcolo del contributo unificato</a>.</p>"),
             ("Altri esempi di fattura avvocato",
              "<table><thead><tr><th>Caso</th><th>Totale fattura</th><th>Netto a pagare</th></tr></thead><tbody>"
              "<tr><td>Compenso 500 €, ordinario, con ritenuta</td><td>729,56 €</td><td>614,56 €</td></tr>"
              "<tr><td>Compenso 2.000 €, ordinario, cliente privato</td><td>2.918,24 €</td><td>2.918,24 €</td></tr>"
              "<tr><td>Compenso 1.500 €, ordinario, con ritenuta e 98 € di spese esenti</td><td>2.286,68 €</td><td>1.941,68 €</td></tr>"
              "<tr><td>Compenso 800 €, forfettario</td><td>958,80 €</td><td>958,80 €</td></tr></tbody></table>"),
             ("Lo split payment si applica alla fattura dell'avvocato?",
              "<p>Per le fatture verso la pubblica amministrazione l'IVA viene di regola versata direttamente dall'ente (split payment, art. 17-ter del D.P.R. 633/1972). Dal 2018, però, lo split payment non si applica ai compensi dei professionisti soggetti a ritenuta d'acconto (art. 12 del D.L. 87/2018). In caso di dubbio su un incarico pubblico conviene verificare con il commercialista.</p>"),
         ],
         faqs=[
             ("Come si calcola la fattura di un avvocato?", "Si parte dal compenso, si aggiungono le spese generali del 15%, la CPA del 4% su compenso e spese e l'IVA del 22% su tutto. Se il cliente è un sostituto d'imposta si sottrae la ritenuta del 20% su compenso e spese generali."),
             ("Su cosa si calcola la CPA del 4%?", "La CPA del 4% si calcola su compenso più spese generali. Non si calcola sulle spese anticipate esenti."),
             ("Su cosa si calcola la ritenuta d'acconto dell'avvocato?", "La ritenuta d'acconto del 20% si calcola su compenso più spese generali. CPA, IVA e spese anticipate sono escluse."),
             ("La CPA è soggetta a IVA?", "Sì, la CPA entra nella base imponibile dell'IVA insieme a compenso e spese generali."),
             ("Le spese generali sono obbligatorie?", "Il rimborso forfettario del 15% è previsto dal D.M. 55/2014, ma l'avvocato e il cliente possono concordare un compenso che lo comprende. In quel caso non si indica come voce separata."),
             ("L'avvocato forfettario applica la CPA?", "Sì, il 4% di contributo integrativo si applica anche in regime forfettario. Non si applicano invece IVA e ritenuta d'acconto."),
             ("Quando va la marca da bollo sulla fattura dell'avvocato?", "La marca da bollo da 2 € va sulle fatture senza IVA di importo superiore a 77,47 €, come quelle dei forfettari."),
             ("Come si calcola la parcella dell'avvocato?", "Il compenso si concorda con il cliente oppure si calcola con i parametri del D.M. 55/2014 in base al valore e alle fasi della causa. Questo strumento parte dal compenso già definito e calcola la fattura."),
             ("Il cliente privato paga la ritenuta d'acconto?", "No, il cliente privato non è sostituto d'imposta: paga il totale della fattura senza trattenere la ritenuta."),
             ("Il calcolo vale anche per altri professionisti?", "Lo schema è simile per molti professionisti, ma cassa e percentuali cambiano. Per esempio i commercialisti applicano anche loro il 4% di cassa, mentre altri ordini hanno regole diverse."),
         ],
         related=["calcolo-contributo-unificato", "scorporo-iva", "calcolo-interessi-legali", "calcolo-termini-processuali"])
