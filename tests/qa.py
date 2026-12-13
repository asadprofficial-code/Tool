"""QA: serve site/, open every page in headless Chrome, check console errors, broken internal links,
run each tool's example and print the result text; screenshots in qa/."""
import os, re, sys, json, threading, http.server, socketserver, functools
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
SHOTS = os.path.join(os.path.dirname(ROOT), "qa")
os.makedirs(SHOTS, exist_ok=True)
PORT = 8765
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Q, directory=ROOT)
socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}/"

pages = []
for d, _, files in os.walk(ROOT):
    for f in files:
        if f == "index.html":
            rel = os.path.relpath(os.path.join(d, f), ROOT).replace("index.html", "")
            pages.append(rel)
pages.sort()
problems = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, locale="it-IT")
    seen_links = set()
    for rel in pages:
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(BASE + rel)
        pg.wait_for_load_state("networkidle")
        for a in pg.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href'))"):
            if a.startswith(("http", "mailto:", "#")):
                continue
            full = urljoin(BASE + rel, a)
            seen_links.add(full)
        h1 = pg.eval_on_selector_all("h1", "e => e.length")
        if h1 != 1:
            problems.append(f"{rel}: {h1} h1")
        tool = pg.query_selector("[data-tool]")
        if tool and tool.get_attribute("data-tool") != "calcolatrice":
            if pg.query_selector("#cc-banner"):
                pg.click("#cc-banner [data-a=reject]")
            pg.click(".example-btn")
            pg.wait_for_timeout(400)
            res = pg.inner_text(".result")
            ok = "res-error" not in pg.inner_html(".result") and res.strip()
            print(f"[{'OK' if ok else 'FAIL'}] {rel:38s} {res.strip().splitlines()[0:3]}")
            if not ok:
                problems.append(f"{rel}: example failed: {res}")
        if errs:
            problems.append(f"{rel}: console {errs}")
        pg.close()
    # broken links
    for full in sorted(seen_links):
        path = urlparse(full).path
        fs = os.path.join(ROOT, path.lstrip("/"))
        if path.endswith("/"):
            fs = os.path.join(fs, "index.html")
        if not os.path.exists(fs):
            problems.append(f"broken link {path}")
    # calculator + codice fiscale autocomplete interaction
    pg = ctx.new_page()
    pg.goto(BASE)
    pg.evaluate("localStorage.clear()"); pg.reload()
    pg.click("#cc-banner [data-a=accept]")
    for k in ["(", "2", "+", "3", ")", "×", "4", "="]:
        pg.click(f'.calc-keys button[data-k="{k}"]')
    print("calc (2+3)×4 →", pg.input_value(".calc-display"))
    pg.fill(".calc-display", "200+15%"); pg.press(".calc-display", "Enter")
    print("calc 200+15% →", pg.input_value(".calc-display"))
    pg.screenshot(path=f"{SHOTS}/home-desktop.png", full_page=False)
    pg.goto(BASE + "calcolo-codice-fiscale/")
    pg.fill("[name=cognome]", "Bianchi"); pg.fill("[name=nome]", "Laura")
    pg.check("[name=sesso][value=F]"); pg.fill("[name=data]", "1995-07-15")
    pg.type("[name=luogo]", "Milan", delay=30); pg.wait_for_selector(".ac-list li")
    print("autocomplete:", pg.inner_text(".ac-list").splitlines()[:3])
    pg.click(".ac-list li >> nth=0"); pg.wait_for_timeout(300)
    print("CF result:", pg.inner_text(".result").splitlines()[:2], "| url:", pg.url)
    pg.screenshot(path=f"{SHOTS}/cf-desktop.png", full_page=False)
    pg.goto(BASE + "calcolo-contributo-unificato/")
    pg.check("[name=indeterminabile]"); print("gdp visible:", pg.is_visible(".gdp-wrap"))
    # mobile
    m = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    mp = m.new_page()
    mp.goto(BASE + "calcolo-stipendio-netto/"); mp.screenshot(path=f"{SHOTS}/stipendio-mobile-banner.png")
    mp.click("#cc-banner [data-a=custom]"); mp.screenshot(path=f"{SHOTS}/cookie-modal-mobile.png"); mp.click("#cc-modal [data-a=save]")
    mp.click(".example-btn"); mp.wait_for_timeout(300)
    mp.evaluate("document.querySelector('.result').scrollIntoView()"); mp.screenshot(path=f"{SHOTS}/stipendio-mobile-result.png")
    sw = mp.evaluate("document.documentElement.scrollWidth")
    if sw > 390:
        problems.append(f"mobile horizontal overflow {sw}px on stipendio")
    for rel in ["", "calcolo-termini-processuali/", "codice-fiscale/", "contatti/"]:
        mp.goto(BASE + rel)
        sw = mp.evaluate("document.documentElement.scrollWidth")
        if sw > 390:
            problems.append(f"mobile overflow {sw}px on /{rel}")
    mp.goto(BASE + "nonexistent/")
    br.close()
srv.shutdown()
print("\nPages:", len(pages), "| Links checked:", len(seen_links))
print("PROBLEMS:" if problems else "No problems found.")
for x in problems:
    print(" -", x)
