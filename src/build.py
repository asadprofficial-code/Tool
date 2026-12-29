# -*- coding: utf-8 -*-
"""Static site generator for CalcoloFacile (Italian calculators).
Run:  python3 src/build.py   → writes ./site  (upload the CONTENTS of site/ to public_html)
Change SITE_URL / SITE_NAME below once the domain is bought, then rebuild."""
import html, json, os, shutil, sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from pages import CATEGORIES, PAGES, ORDER  # noqa: E402

# ------------------------------------------------------------------ CONFIG
SITE_NAME = "CalcoloFacile"
SITE_URL = os.environ.get("SITE_URL", "https://www.example.it")  # [CONFIRM] replace with the real domain, no trailing slash
BASE_PATH = os.environ.get("BASE_PATH", "/")  # site root path, e.g. "/Tool/" on GitHub Pages
PREVIEW = os.environ.get("PREVIEW") == "1"  # preview build: noindex everywhere
UPDATED = date(2026, 12, 12)
UPDATED_IT = "12 dicembre 2026"
OWNER = "[CONFIRM: nome e cognome o ragione sociale del titolare]"
OWNER_ADDR = "[CONFIRM: indirizzo]"
OWNER_VAT = "[CONFIRM: P.IVA o codice fiscale, se presente]"
CONTACT_EMAIL = "[CONFIRM: email di contatto]"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
E = html.escape
CAT = {c["slug"]: c for c in CATEGORIES}

SOURCES = {
    "calcolo-codice-fiscale": ["D.M. 23 dicembre 1976 (struttura del codice fiscale)", "Elenco codici catastali dei comuni e degli Stati esteri (dati del pacchetto open source codice-fiscale-js, licenza CC BY-SA)"],
    "codice-fiscale-inverso": ["D.M. 23 dicembre 1976", "Elenco codici catastali (codice-fiscale-js, CC BY-SA)"],
    "verifica-codice-fiscale": ["D.M. 23 dicembre 1976 – algoritmo del carattere di controllo"],
    "calcolo-stipendio-netto": ["Art. 11 e 13 TUIR (D.P.R. 917/1986)", "Legge 30 dicembre 2025, n. 199 (Bilancio 2026): aliquota 33% sul secondo scaglione", "Legge 30 dicembre 2024, n. 207, art. 1 commi 4–9 (cuneo fiscale)", "Aliquota contributiva IVS a carico del lavoratore: 9,19%"],
    "calcolo-pensione-netta": ["Art. 11 e 13, comma 3, TUIR", "Legge 30 dicembre 2025, n. 199"],
    "calcolo-tfr": ["Art. 2120 Codice civile", "Legge 29 maggio 1982, n. 297 (contributo 0,50%)"],
    "calcolo-tredicesima": ["Contratti collettivi nazionali di lavoro (CCNL)"],
    "calcolo-naspi": ["D.Lgs. 4 marzo 2015, n. 22", "Circolare INPS n. 4 del 28 gennaio 2026 (importi 2026)"],
    "calcolo-iva": ["Testo unico IVA, D.Lgs. 19 gennaio 2026, n. 10, art. 34 e Tabella A (dal 1° gennaio 2027; prima D.P.R. 633/1972)"],
    "calcolo-interessi-legali": ["Art. 1284 Codice civile", "D.M. MEF 10 dicembre 2025 (tasso 1,6% dal 1° gennaio 2026)"],
    "calcolo-termini-processuali": ["Art. 155 c.p.c.", "Legge 7 ottobre 1969, n. 742 (sospensione feriale)", "Legge 151/2025 (festività del 4 ottobre)"],
    "calcolo-contributo-unificato": ["Art. 13 D.P.R. 30 maggio 2002, n. 115"],
    "calcolo-giorni-tra-due-date": ["Legge 27 maggio 1949, n. 260 e successive modifiche (festività nazionali)", "Legge 151/2025"],
    "calcolo-percentuale": [], "calcolo-sconto": [],
}
from content_p3 import EXTRA_SOURCES  # noqa: E402
for _k, _v in EXTRA_SOURCES.items():
    SOURCES[_k] = SOURCES.get(_k, []) + _v
    SOURCES[_k] = [s.replace(" – ", ": ").replace("–", "-") for s in SOURCES[_k]]
for _k in ("calcolo-stipendio-netto", "calcolo-interessi-legali", "calcolo-giorni-tra-due-date"):
    SOURCES[_k] = [s.replace(" – ", ": ").replace("–", "-") for s in SOURCES[_k]]
from content_p4 import SOURCES4  # noqa: E402
SOURCES.update(SOURCES4)
from content_p5 import SOURCES5  # noqa: E402
SOURCES.update(SOURCES5)
from content_p6 import SOURCES6  # noqa: E402
SOURCES.update(SOURCES6)
APP_CAT = {"codice-fiscale": "UtilitiesApplication", "lavoro-e-pensioni": "FinanceApplication", "fisco-e-diritto": "FinanceApplication", "date-e-matematica": "UtilitiesApplication"}


def url(path):
    return SITE_URL + "/" + path


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


# ------------------------------------------------------------------ LAYOUT
def layout(path, title, desc, body, schemas=(), base=None, noindex=False, active=None):
    depth = path.count("/")
    b = base if base is not None else ("./" if depth == 0 else "../" * depth)
    canonical = url(path)
    nav = "".join(f'<li><a href="{b}{c["slug"]}/"{" aria-current=\"page\"" if active == c["slug"] else ""}>{E(c["name"])}</a></li>' for c in CATEGORIES)
    foot_cols = "".join(
        f'<div><h2>{E(c["name"])}</h2><ul>' + "".join(f'<li><a href="{b}{s}/">{E(PAGES[s]["h1"].split(":")[0])}</a></li>' for s in c["pages"]) + "</ul></div>"
        for c in CATEGORIES)
    robots = "noindex,nofollow" if PREVIEW else ("noindex,follow" if noindex else "index,follow,max-image-preview:large")
    return f"""<!DOCTYPE html>
<html lang="it" data-base="{b}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b6e4f">
<link rel="icon" href="{b}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{b}assets/css/site.css">
<script src="{b}assets/site-config.js"></script>
<script src="{b}assets/js/consent.js"></script>
{"".join(jsonld(s) for s in schemas)}
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="site"><div class="wrap">
<a class="logo" href="{b}"><span aria-hidden="true">=</span>{SITE_NAME}</a>
<nav class="main" aria-label="Menu principale"><ul>{nav}</ul></nav>
</div></header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
<div class="cols">{foot_cols}
<div><h2>{SITE_NAME}</h2><ul>
<li><a href="{b}chi-siamo/">Chi siamo</a></li>
<li><a href="{b}contatti/">Contatti</a></li>
<li><a href="{b}privacy-policy/">Privacy policy</a></li>
<li><a href="{b}cookie-policy/">Cookie policy</a></li>
<li><a href="{b}termini-e-condizioni/">Termini e condizioni</a></li>
<li><a href="{b}disclaimer/">Disclaimer</a></li>
<li><button type="button" class="linkbtn" data-open-cookies>Preferenze cookie</button></li>
<li data-dns hidden><button type="button" class="linkbtn" data-open-cookies>Do Not Sell or Share My Personal Information</button></li>
</ul></div></div>
<p>© {UPDATED.year} {SITE_NAME}. I risultati dei calcolatori sono stime a scopo informativo e non sostituiscono la consulenza di un professionista.</p>
</div></footer>
<script src="{b}assets/js/calc-core.js" defer></script>
<script src="{b}assets/js/tools.js" defer></script>
</body>
</html>
"""


def breadcrumbs_html(items, b):
    lis = []
    for i, (n, p) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{E(n)}</li>')
        else:
            lis.append(f'<li><a href="{b}{p}">{E(n)}</a></li>')
    return f'<nav class="crumbs" aria-label="Percorso"><ol>{"".join(lis)}</ol></nav>'


def tool_box(tool, form, example):
    ex = E(json.dumps(example, ensure_ascii=False), quote=True)
    return f"""<section class="tool" data-tool="{tool}" aria-label="Calcolatore">
<form novalidate>{form}<div class="actions"><button class="btn" type="submit">Calcola</button><button type="button" class="btn ghost btn-reset">Azzera</button></div></form>
<div class="result" aria-live="polite" hidden></div>
<div class="tool-extra"><button type="button" class="btn ghost small example-btn" data-example="{ex}">Prova con un esempio</button><button type="button" class="btn ghost small btn-copy">Copia risultato</button><button type="button" class="btn ghost small btn-share">Condividi</button></div>
</section>"""


def faq_html(faqs):
    return '<section class="faq" id="faq"><h2>Domande frequenti</h2>' + "".join(
        f'<details><summary><h3>{E(q)}</h3></summary><p>{E(a)}</p></details>' for q, a in faqs) + "</section>"


def slugify_h(t):
    import re, unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]


# ------------------------------------------------------------------ PAGES
def build_tool(slug):
    p = PAGES[slug]
    c = CAT[p["cat"]]
    path = f"{slug}/"
    b = "../"
    items = [("Home", ""), (c["name"], f'{c["slug"]}/'), (p["h1"].split(":")[0], path)]
    sec_html = ""
    toc = []
    for h, body in p["sections"]:
        hid = slugify_h(h)
        toc.append((hid, h))
        sec_html += f'<section id="{hid}"><h2>{E(h)}</h2>{body}</section>'
    toc.append(("faq", "Domande frequenti"))
    toc_html = '<nav class="toc" aria-label="In questa pagina"><strong>In questa pagina</strong><ol>' + "".join(f'<li><a href="#{i}">{E(t)}</a></li>' for i, t in toc) + "</ol></nav>"
    srcs = SOURCES.get(slug) or []
    src_html = ('<section id="fonti"><h2>Fonti e aggiornamento</h2><ul>' + "".join(f"<li>{E(s)}</li>" for s in srcs) +
                f'</ul><p class="meta">Valori e regole verificati il {UPDATED_IT}.</p></section>') if srcs else f'<p class="meta">Pagina aggiornata il {UPDATED_IT}.</p>'
    disclaimer = ('<p class="disclaimer"><strong>Nota:</strong> il risultato è una stima basata sulle regole generali in vigore nel 2026. '
                  'Per decisioni economiche, fiscali o legali verifica sempre con un professionista (commercialista, consulente del lavoro, avvocato) o con l\'ente competente.</p>') if p["ymyl"] else ""
    siblings = [s for s in c["pages"] if s != slug]
    rel = [s for s in p.get("related", []) if s not in siblings]
    side = '<aside class="side">' + f'<div class="box"><h2>Altri strumenti: {E(c["name"])}</h2><ul>' + "".join(
        f'<li><a href="{b}{s}/">{E(PAGES[s]["h1"].split(":")[0])}</a></li>' for s in siblings) + f'<li><a href="{b}{c["slug"]}/">Tutti gli strumenti {E(c["name"])} →</a></li></ul></div>'
    if rel:
        side += '<div class="box"><h2>Potrebbero servirti</h2><ul>' + "".join(f'<li><a href="{b}{s}/">{E(PAGES[s]["h1"].split(":")[0])}</a></li>' for s in rel) + "</ul></div>"
    side += '<div class="ad-slot" data-ad-slot=""></div></aside>'
    body = f"""{breadcrumbs_html(items, b)}
<h1>{E(p["h1"])}</h1>
<p class="lead">{E(p["lead"])}</p>
<div class="layout"><div>
{tool_box(p["tool"], p["form"], p["example"])}
<p class="meta">Esempio: {E(p["example_text"])}. Il calcolo avviene nel tuo browser: nessun dato viene inviato.</p>
<div class="ad-slot" data-ad-slot=""></div>
<article class="content">
{toc_html}
{sec_html}
{disclaimer}
{faq_html(p["faqs"])}
{src_html}
</article></div>
{side}</div>"""
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": p["h1"], "url": url(path), "description": p["desc"],
           "applicationCategory": APP_CAT[p["cat"]], "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
           "inLanguage": "it-IT", "isAccessibleForFree": True, "dateModified": UPDATED.isoformat(),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
           "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL + "/"}}
    return path, layout(path, p["title"], p["desc"], body, [app, crumbs_schema(items), faq_schema(p["faqs"])], active=c["slug"])


def build_hub(c):
    path = f'{c["slug"]}/'
    b = "../"
    items = [("Home", ""), (c["name"], path)]
    cards = "".join(f'<a class="card" href="{b}{s}/"><strong>{E(PAGES[s]["h1"].split(":")[0])}</strong><span>{E(PAGES[s]["desc"])}</span></a>' for s in c["pages"])
    others = "".join(f'<a class="card" href="{b}{o["slug"]}/"><strong>{E(o["name"])}</strong><span>{len(o["pages"])} strumenti</span></a>' for o in CATEGORIES if o is not c)
    body = f"""{breadcrumbs_html(items, b)}
<h1>{E(c["title"].split(":")[0])}</h1>
<p class="lead">{E(c["intro"])}</p>
<h2>Gli strumenti di questa sezione</h2>
<div class="cards">{cards}</div>
<div class="ad-slot" data-ad-slot=""></div>
<h2>Altre sezioni</h2>
<div class="cards">{others}</div>"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["title"], "url": url(path), "description": c["desc"], "inLanguage": "it-IT",
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(s + "/"), "name": PAGES[s]["h1"]} for i, s in enumerate(c["pages"])]}}
    return path, layout(path, c["title"], c["desc"], body, [schema, crumbs_schema(items)], active=c["slug"])


CALC_KEYS = [("C", "C", ""), ("⌫", "⌫", ""), ("(", "(", "op"), (")", ")", "op"),
             ("√", "√", "op"), ("x²", "²", "op"), ("xʸ", "^", "op"), ("÷", "÷", "op"),
             ("7", "7", ""), ("8", "8", ""), ("9", "9", ""), ("×", "×", "op"),
             ("4", "4", ""), ("5", "5", ""), ("6", "6", ""), ("−", "−", "op"),
             ("1", "1", ""), ("2", "2", ""), ("3", "3", ""), ("+", "+", "op"),
             ("0", "0", ""), (",", ",", ""), ("%", "%", "op"), ("=", "=", "eq")]

HOME_FAQ = [
    ("La calcolatrice online è gratuita?", "Sì, la calcolatrice online è gratuita, non richiede registrazione e funziona su computer, tablet e smartphone."),
    ("Come si calcola la percentuale con la calcolatrice?", "Con la calcolatrice online scrivi 200×15% per ottenere il 15% di 200 (30); scrivi 200+15% per aggiungere il 15% a 200 (230), come nelle calcolatrici tascabili."),
    ("Posso usare la tastiera del computer?", "Sì: la calcolatrice accetta i tasti numerici, + − * / ( ) e la virgola; Invio calcola il risultato ed Esc cancella."),
    ("Perché 2 + 3 × 4 fa 14?", "2 + 3 × 4 fa 14 perché la calcolatrice online rispetta la precedenza delle operazioni: la moltiplicazione viene eseguita prima dell'addizione. Usa le parentesi per cambiare l'ordine."),
    ("Come si calcola una radice quadrata online?", "Per calcolare una radice quadrata premi il tasto √ e poi il numero: √144 dà 12. Per le potenze usa il tasto xʸ o il simbolo ^."),
    ("Quali sono gli altri calcolatori del sito?", "Oltre alla calcolatrice online il sito offre calcolatori per codice fiscale, stipendio netto, pensione, TFR, NASpI, IVA, interessi legali, termini processuali, giorni tra due date, percentuali e sconti."),
]


def build_home():
    keys = "".join(f'<button type="button" data-k="{E(k)}"{f" class={chr(34)}{cl}{chr(34)}" if cl else ""} aria-label="{E(lbl)}">{E(lbl)}</button>' for lbl, k, cl in CALC_KEYS)
    cats = "".join(f'<a class="card" href="./{c["slug"]}/"><strong>{E(c["name"])}</strong><span>' + ", ".join(E(PAGES[s]["h1"].split(":")[0]) for s in c["pages"]) + "</span></a>" for c in CATEGORIES)
    body = f"""<div class="home-hero">
<div><h1>Calcolatrice online gratis</h1>
<p class="lead">Una calcolatrice online semplice e precisa per operazioni, percentuali, potenze e radici, più {len(ORDER)} calcolatori specifici per codice fiscale, lavoro, fisco e date aggiornati alle regole del 2026.</p>
<p class="meta">Funziona anche da tastiera: Invio per il risultato, Esc per cancellare.</p></div>
<section class="calc" data-tool="calcolatrice" aria-label="Calcolatrice">
<p class="calc-history" aria-live="polite"></p>
<label class="skip" for="calc-display">Espressione</label>
<input id="calc-display" class="calc-display" type="text" inputmode="decimal" autocomplete="off" placeholder="0" aria-label="Espressione da calcolare">
<div class="calc-keys">{keys}</div>
</section></div>
<h2>Tutti i calcolatori per categoria</h2>
<div class="cards">{cats}</div>
<div class="ad-slot" data-ad-slot=""></div>
<article class="content">
<h2>Come usare la calcolatrice online</h2>
<p>La calcolatrice online esegue le quattro operazioni, le percentuali, le potenze (tasto xʸ), il quadrato (x²) e la radice quadrata (√). Puoi scrivere un'intera espressione, per esempio <strong>(12,5 + 7,5) × 3</strong>, e premere = oppure Invio: la calcolatrice rispetta le parentesi e la precedenza delle operazioni, quindi moltiplicazioni e divisioni vengono eseguite prima di addizioni e sottrazioni.</p>
<p>I decimali si scrivono con la virgola, come nell'uso italiano. Se cambi idea, il tasto ⌫ cancella l'ultimo carattere e C azzera tutto. L'ultima operazione resta visibile sopra il display, così puoi controllare cosa hai calcolato.</p>
<h2>Come funziona il tasto percentuale</h2>
<p>Il tasto % segue la logica delle calcolatrici tascabili. Moltiplicando, <strong>200 × 15%</strong> dà 30, cioè il 15% di 200. Sommando o sottraendo, la percentuale si calcola sul numero precedente: <strong>200 + 15%</strong> dà 230 e <strong>200 − 15%</strong> dà 170. È il modo più veloce per aggiungere l'IVA o togliere uno sconto; per i casi più complessi usa il <a href="./calcolo-percentuale/">calcolo percentuale</a> o il <a href="./calcolo-sconto/">calcolo sconto</a>.</p>
<h2>Tasti e funzioni della calcolatrice</h2>
<p>Ogni tasto della calcolatrice online ha un equivalente sulla tastiera del computer, così puoi lavorare senza mouse.</p>
<table><thead><tr><th>Tasto</th><th>Funzione</th><th>Esempio</th><th>Da tastiera</th></tr></thead><tbody>
<tr><td>+ − × ÷</td><td>Quattro operazioni</td><td>12 × 3 = 36</td><td>+ - * /</td></tr>
<tr><td>%</td><td>Percentuale</td><td>80 − 25% = 60</td><td>%</td></tr>
<tr><td>x²</td><td>Quadrato</td><td>9² = 81</td><td>nessuna</td></tr>
<tr><td>xʸ</td><td>Potenza</td><td>2^10 = 1024</td><td>^</td></tr>
<tr><td>√</td><td>Radice quadrata</td><td>√144 = 12</td><td>nessuna</td></tr>
<tr><td>( )</td><td>Parentesi</td><td>(5 + 3) × 2 = 16</td><td>( )</td></tr>
<tr><td>⌫ / C</td><td>Cancella l'ultimo carattere / tutto</td><td>nessuno</td><td>Backspace / Esc</td></tr>
<tr><td>=</td><td>Risultato</td><td>nessuno</td><td>Invio</td></tr></tbody></table>
<h2>In che ordine vengono eseguite le operazioni?</h2>
<p>La calcolatrice online segue l'ordine delle operazioni insegnato a scuola: prima le parentesi, poi potenze e radici, poi moltiplicazioni e divisioni, infine addizioni e sottrazioni. Per questo 2 + 3 × 4 dà 14 e non 20: se vuoi sommare prima, scrivi (2 + 3) × 4.</p>
<p>Molte calcolatrici tascabili economiche eseguono invece le operazioni nell'ordine in cui vengono digitate, e lo stesso calcolo darebbe 20. Se un risultato ti sembra strano rispetto a quello di un'altra calcolatrice, controlla l'ordine e aggiungi le parentesi. La divisione per zero e la radice di un numero negativo vengono segnalate con un messaggio invece di un risultato.</p>
<h2>Calcolatori pronti per i casi più comuni</h2>
<p>Molti calcoli di tutti i giorni seguono regole precise che una calcolatrice generica non conosce. Per questo il sito raccoglie strumenti dedicati: il <a href="./calcolo-codice-fiscale/">calcolo del codice fiscale</a> con tutti i comuni italiani, lo <a href="./calcolo-stipendio-netto/">stipendio netto dalla RAL</a> con le aliquote IRPEF 2026, il <a href="./calcolo-iva/">calcolo e lo scorporo dell'IVA</a>, gli <a href="./calcolo-interessi-legali/">interessi legali</a> con i tassi storici e i <a href="./calcolo-giorni-tra-due-date/">giorni tra due date</a> con i giorni lavorativi.</p>
{faq_html(HOME_FAQ)}
</article>"""
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/", "inLanguage": "it-IT"}
    org = {"@context": "https://schema.org", "@type": "Organization", "name": SITE_NAME, "url": SITE_URL + "/", "logo": SITE_URL + "/favicon.svg"}
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Calcolatrice online", "url": SITE_URL + "/", "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Any", "inLanguage": "it-IT", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    return "", layout("", f"Calcolatrice Online Gratis e {len(ORDER)} Calcolatori | {SITE_NAME}",
                      "Calcolatrice online gratuita con percentuali, potenze e radici, più calcolatori 2026 per codice fiscale, stipendio netto, IVA, TFR, NASpI e date.",
                      body, [site, org, app, faq_schema(HOME_FAQ)])


# ------------------------------------------------------------------ LEGAL / INFO
def simple(path, title, desc, h1, content, noindex=False):
    b = "../"
    items = [("Home", ""), (h1, path)]
    body = f'{breadcrumbs_html(items, b)}<article class="content"><h1>{E(h1)}</h1>{content}<p class="meta">Ultimo aggiornamento: {UPDATED_IT}.</p></article>'
    return path, layout(path, title, desc, body, [crumbs_schema(items)], noindex=noindex)


def legal_pages():
    out = []
    out.append(simple("chi-siamo/", f"Chi siamo | {SITE_NAME}", f"Chi c'è dietro {SITE_NAME}, come vengono costruiti e verificati i calcolatori e quali fonti usiamo.", "Chi siamo", f"""
<p>{SITE_NAME} è un sito di calcolatori online gratuiti pensato per chi vive e lavora in Italia. L'obiettivo è semplice: rendere veloci e comprensibili i calcoli che servono davvero, dal codice fiscale alla busta paga, dall'IVA alle scadenze processuali.</p>
<h2>Chi gestisce il sito</h2>
<p>Il sito è gestito da {OWNER}. [CONFIRM: breve presentazione del titolare o del team, esperienza e competenze rilevanti.]</p>
<h2>Come costruiamo i calcolatori</h2>
<p>Ogni calcolatore parte dalla norma o dal documento ufficiale che regola quel calcolo: testi di legge, decreti ministeriali, circolari INPS e dell'Agenzia delle Entrate. Le formule vengono tradotte in codice, verificate con esempi numerici calcolati a mano e ricontrollate quando cambiano le regole, per esempio con la Legge di Bilancio. In fondo a ogni pagina trovi le fonti usate e la data dell'ultima verifica.</p>
<p>I calcoli avvengono interamente nel tuo browser: i dati che inserisci non vengono inviati a nessun server.</p>
<h2>Limiti dei risultati</h2>
<p>I risultati sono stime basate sulle regole generali. Situazioni particolari, come contratti collettivi specifici, familiari a carico o regimi fiscali agevolati, possono cambiare il risultato. Per decisioni importanti rivolgiti a un professionista.</p>
<h2>Crediti</h2>
<p>L'elenco dei comuni e degli Stati esteri con i relativi codici catastali proviene dal progetto open source <em>codice-fiscale-js</em> di Luca Vandro, distribuito con licenza Creative Commons BY-SA. L'elenco è redistribuito con la stessa licenza.</p>
<h2>Segnalazioni</h2>
<p>Hai trovato un errore o una regola non aggiornata? Scrivici dalla pagina <a href="../contatti/">Contatti</a>: ogni segnalazione viene verificata.</p>"""))

    out.append(simple("contatti/", f"Contatti | {SITE_NAME}", f"Scrivi alla redazione di {SITE_NAME} per segnalazioni, suggerimenti di nuovi calcolatori o richieste di collaborazione.", "Contatti", f"""
<p>Per segnalare un errore, suggerire un nuovo calcolatore o per qualsiasi altra richiesta compila il modulo. Rispondiamo di solito entro pochi giorni lavorativi.</p>
<p>Non possiamo fornire consulenze fiscali, legali o del lavoro personalizzate.</p>
<form class="contact-form" id="contact-form" novalidate>
<div class="field"><label for="c-name">Nome</label><input id="c-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="c-msg">Messaggio</label><textarea id="c-msg" name="message" required></textarea></div>
<input type="checkbox" name="botcheck" hidden tabindex="-1" autocomplete="off">
<div class="field check"><label><input type="checkbox" name="privacy" required> Ho letto la <a href="../privacy-policy/">privacy policy</a></label></div>
<button class="btn" type="submit">Invia messaggio</button>
<p class="res-note" id="contact-status" role="status"></p>
</form>
<p class="meta">Email: <span id="contact-email"></span></p>
<script src="../assets/js/contact.js" defer></script>"""))

    out.append(simple("privacy-policy/", f"Privacy policy | {SITE_NAME}", f"Informativa sul trattamento dei dati personali di {SITE_NAME} ai sensi del Regolamento UE 2016/679 (GDPR).", "Privacy policy", f"""
<p>Questa informativa descrive come vengono trattati i dati personali degli utenti di {SITE_NAME} ai sensi degli articoli 13 e 14 del Regolamento (UE) 2016/679 (GDPR) e del D.Lgs. 196/2003 come modificato dal D.Lgs. 101/2018.</p>
<h2>Titolare del trattamento</h2>
<p>{OWNER}, {OWNER_ADDR}, {OWNER_VAT}. Email: {CONTACT_EMAIL}.</p>
<h2>Dati inseriti nei calcolatori</h2>
<p>I dati inseriti nei calcolatori (per esempio nome, data di nascita o retribuzione) sono elaborati solo nel browser dell'utente e non vengono trasmessi né conservati dal titolare. Il pulsante «Condividi» inserisce i valori nell'indirizzo della pagina: chi riceve il link può vederli.</p>
<h2>Dati di navigazione</h2>
<p>Il server che ospita il sito registra automaticamente alcuni dati tecnici (indirizzo IP, data e ora, pagina richiesta, browser) per garantire la sicurezza e il funzionamento del servizio. Base giuridica: legittimo interesse (art. 6.1.f GDPR). I log sono conservati per il tempo stabilito dal fornitore di hosting [CONFIRM: nome del provider e durata].</p>
<h2>Modulo di contatto</h2>
<p>Se ci scrivi tramite il modulo trattiamo nome, email e messaggio solo per rispondere alla richiesta (art. 6.1.b GDPR). Il modulo è gestito dal servizio Web3Forms, che inoltra il messaggio alla nostra casella email. I messaggi sono conservati per il tempo necessario a gestire la richiesta e comunque non oltre 24 mesi.</p>
<h2>Statistiche e pubblicità</h2>
<p>Solo con il consenso dell'utente il sito usa Google Analytics 4 (Google Ireland Ltd.) per statistiche aggregate di utilizzo e Google AdSense per mostrare annunci personalizzati. Senza consenso vengono mostrati solo annunci non personalizzati. Google può trasferire dati negli Stati Uniti sulla base del Data Privacy Framework UE-USA e delle clausole contrattuali standard. I dettagli sono nella <a href="../cookie-policy/">cookie policy</a>.</p>
<h2>Diritti dell'interessato</h2>
<p>Puoi chiedere in ogni momento accesso, rettifica, cancellazione, limitazione, portabilità dei dati e opporti al trattamento (artt. da 15 a 22 GDPR), scrivendo a {CONTACT_EMAIL}. Puoi revocare il consenso ai cookie con il pulsante «Preferenze cookie» a fondo pagina. Hai inoltre diritto di proporre reclamo al Garante per la protezione dei dati personali.</p>"""))

    out.append(simple("cookie-policy/", f"Cookie policy | {SITE_NAME}", f"Quali cookie usa {SITE_NAME}, a cosa servono, quanto durano e come dare, negare o revocare il consenso in qualsiasi momento.", "Cookie policy", """
<p>Questa pagina spiega quali cookie e tecnologie simili usa il sito, secondo le Linee guida del Garante privacy del 10 giugno 2021.</p>
<h2>Cookie tecnici (sempre attivi)</h2>
<table><thead><tr><th>Nome</th><th>Durata</th><th>Scopo</th></tr></thead><tbody><tr><td>cc_consent (memoria locale del browser)</td><td>Fino a revoca, rinnovo dopo 12 mesi</td><td>Ricorda le scelte sul consenso</td></tr></tbody></table>
<h2>Cookie analitici (solo con consenso)</h2>
<table><thead><tr><th>Nome</th><th>Fornitore</th><th>Durata</th><th>Scopo</th></tr></thead><tbody><tr><td>_ga, _ga_*</td><td>Google Analytics 4</td><td>2 anni</td><td>Statistiche aggregate sull'uso delle pagine</td></tr></tbody></table>
<h2>Cookie pubblicitari (solo con consenso)</h2>
<table><thead><tr><th>Nome</th><th>Fornitore</th><th>Durata</th><th>Scopo</th></tr></thead><tbody><tr><td>__gads, __gpi, __eoi</td><td>Google AdSense</td><td>13 mesi</td><td>Misurazione e frequenza degli annunci</td></tr><tr><td>IDE, test_cookie</td><td>Google (doubleclick.net)</td><td>fino a 13 mesi</td><td>Annunci personalizzati</td></tr></tbody></table>
<p>Il sito usa la Modalità di consenso di Google (Consent Mode v2): finché non accetti, i servizi Google funzionano senza cookie analitici o pubblicitari.</p>
<h2>Come gestire il consenso</h2>
<p>Alla prima visita un banner ti permette di accettare, rifiutare o scegliere le categorie. Chiudere il banner non equivale a dare il consenso. Puoi cambiare idea in ogni momento:</p>
<p><button type="button" class="btn" data-open-cookies>Apri le preferenze cookie</button></p>
<p>Puoi anche cancellare i cookie dalle impostazioni del browser. Per maggiori informazioni sui cookie di Google consulta la pagina «Come Google utilizza i cookie» nella sezione privacy di Google.</p>"""))

    out.append(simple("termini-e-condizioni/", f"Termini e condizioni | {SITE_NAME}", f"Condizioni d'uso del sito {SITE_NAME} e dei suoi calcolatori online gratuiti: limiti di responsabilità, uso dei risultati e proprietà dei contenuti.", "Termini e condizioni", f"""
<p>L'uso di {SITE_NAME} implica l'accettazione di queste condizioni.</p>
<h2>Servizio</h2>
<p>Il sito offre calcolatori online gratuiti a scopo informativo. Il titolare può modificare, sospendere o interrompere uno strumento in qualsiasi momento.</p>
<h2>Nessuna consulenza professionale</h2>
<p>I risultati sono stime automatiche basate sulle regole generali e sui dati inseriti dall'utente. Non costituiscono consulenza fiscale, legale, previdenziale o finanziaria. L'utente è responsabile dell'uso dei risultati e della verifica presso fonti ufficiali o professionisti abilitati.</p>
<h2>Limitazione di responsabilità</h2>
<p>Nei limiti consentiti dalla legge, il titolare non risponde di danni derivanti da errori, omissioni, interruzioni del servizio o dall'uso dei risultati.</p>
<h2>Proprietà intellettuale</h2>
<p>Testi, codice e grafica del sito appartengono al titolare, salvo i contenuti di terzi indicati nella pagina <a href="../chi-siamo/">Chi siamo</a> e distribuiti con le rispettive licenze.</p>
<h2>Legge applicabile</h2>
<p>Queste condizioni sono regolate dalla legge italiana. Restano salvi i diritti inderogabili riconosciuti ai consumatori.</p>"""))

    out.append(simple("disclaimer/", f"Disclaimer | {SITE_NAME}", f"Limiti dei calcolatori di {SITE_NAME}: i risultati sono stime informative e non sostituiscono un professionista.", "Disclaimer", f"""
<p>I calcolatori di {SITE_NAME} applicano regole generali verificate alla data indicata in ogni pagina. Le norme fiscali, previdenziali e processuali cambiano spesso e prevedono numerose eccezioni che uno strumento automatico non può considerare.</p>
<p>Per questo i risultati vanno intesi come stime. Prima di prendere decisioni economiche o di rispettare una scadenza legale, verifica il risultato con un commercialista, un consulente del lavoro, un avvocato o con l'ente competente (Agenzia delle Entrate, INPS, cancelleria del tribunale).</p>
<p>Il sito può mostrare annunci pubblicitari di Google AdSense. Gli annunci sono selezionati automaticamente e non rappresentano un'approvazione dei prodotti pubblicizzati.</p>"""))
    return out


def build_404():
    body = """<article class="content"><h1>Pagina non trovata</h1>
<p class="lead">La pagina che cerchi non esiste o è stata spostata.</p>
<p><a class="btn" href="{BP}">Vai alla calcolatrice</a></p>
<h2>Strumenti più usati</h2><ul>""".replace("{BP}", BASE_PATH) + "".join(f'<li><a href="{BASE_PATH}{s}/">{E(PAGES[s]["h1"].split(":")[0])}</a></li>' for s in ["calcolo-codice-fiscale", "calcolo-stipendio-netto", "calcolo-iva", "calcolo-percentuale", "calcolo-giorni-tra-due-date"]) + "</ul></article>"
    return "404.html", layout("404.html", f"Pagina non trovata | {SITE_NAME}", "La pagina richiesta non esiste.", body, base=BASE_PATH, noindex=True)


# ------------------------------------------------------------------ STATIC FILES
def write(rel, content):
    path = os.path.join(OUT, rel)
    if rel.endswith("/") or rel == "":
        path = os.path.join(path, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def extras(indexable):
    today = UPDATED.isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in indexable:
        sm.append(f"<url><loc>{url(p)}</loc><lastmod>{today}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nDisallow: /\n" if PREVIEW else f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    llms = [f"# {SITE_NAME}", "", f"> Calcolatori online gratuiti in italiano, aggiornati alle regole del 2026. I calcoli avvengono nel browser. Ultima verifica: {today}.", "",
            f"- [Calcolatrice online]({SITE_URL}/): calcolatrice con percentuali, potenze e radici", ""]
    for c in CATEGORIES:
        llms.append(f"## {c['name']}")
        llms.append("")
        for s in c["pages"]:
            llms.append(f"- [{PAGES[s]['h1']}]({url(s + '/')}): {PAGES[s]['desc']}")
        llms.append("")
    llms += ["## Informazioni", "", f"- [Chi siamo]({url('chi-siamo/')}): metodo e fonti", f"- [Disclaimer]({url('disclaimer/')}): limiti dei risultati", ""]
    write("llms.txt", "\n".join(llms))
    write(".htaccess", """# CalcoloFacile – Apache / cPanel
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# Force HTTPS (enable SSL in cPanel first, e.g. AutoSSL)
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
# Choose ONE version of the domain: by default www -> without www is OFF.
# To force www, uncomment the next two lines:
# RewriteCond %{HTTP_HOST} !^www\\. [NC]
# RewriteRule ^ https://www.%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
# Add trailing slash to folder URLs
RewriteCond %{REQUEST_FILENAME} -d
RewriteCond %{REQUEST_URI} !/$
RewriteRule ^(.*)$ /$1/ [L,R=301]
# /index.html -> /
RewriteCond %{THE_REQUEST} \\s/+(.*/)?index\\.html[\\s?] [NC]
RewriteRule ^(.*/)?index\\.html$ /$1 [L,R=301]
</IfModule>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
Header always set Permissions-Policy "geolocation=(), camera=(), microphone=()"
<FilesMatch "\\.(html)$">
Header set Cache-Control "no-cache"
</FilesMatch>
<FilesMatch "\\.(css|js|json|svg|png|webp|ico)$">
Header set Cache-Control "public, max-age=604800"
</FilesMatch>
<FilesMatch "site-config\\.js$">
Header set Cache-Control "no-cache"
</FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json image/svg+xml text/plain application/xml
</IfModule>
""")
    write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b6e4f"/><path d="M18 24h28M18 40h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>\n')
    write("ads.txt", "# Paste here the line from AdSense > Sites > ads.txt, e.g.\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n")


def og_image():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    img = Image.new("RGB", (1200, 630), "#0b6e4f")
    d = ImageDraw.Draw(img)
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 44)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    d.text((80, 200), SITE_NAME, font=f1, fill="white")
    d.text((80, 340), "Calcolatori online gratuiti · 2026", font=f2, fill="#d6f2e7")
    os.makedirs(os.path.join(OUT, "assets/img"), exist_ok=True)
    img.save(os.path.join(OUT, "assets/img/og.png"))


def main():
    # clean generated html (keep assets)
    for name in os.listdir(OUT):
        p = os.path.join(OUT, name)
        if name != "assets":
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    pages = [build_home()] + [build_hub(c) for c in CATEGORIES] + [build_tool(s) for s in ORDER] + legal_pages()
    for path, content in pages:
        write(path, content)
    p404, c404 = build_404()
    write(p404, c404)
    indexable = [p for p, _ in pages]
    extras(indexable)
    og_image()
    print(f"Built {len(pages) + 1} pages into {OUT}")


if __name__ == "__main__":
    main()
