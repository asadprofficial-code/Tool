# CalcoloFacile – Italian calculator site (Route A, static)

16 tools · 4 category hubs · 6 legal/info pages · 404 · sitemap · robots · llms.txt · .htaccess · cookie banner (Consent Mode v2).
All text is Italian. All the calculations run in the browser (no server, no API).

## Folder
| Path | Kya hai |
|---|---|
| `site/` | **Yehi upload hota hai** (iske andar ki files, folder nahi) |
| `site/assets/site-config.js` | GA4, AdSense, Web3Forms key, email: sirf yeh file edit karni hai |
| `src/pages.py` | Har tool page ka Italian content, FAQ, form |
| `src/build.py` | Generator: SITE_NAME, SITE_URL, owner details yahan |
| `site/assets/js/calc-core.js` | Saari formulas (IRPEF 2026, NASpI, CF, etc.) |
| `tests/core.test.js` | 68 formula tests → `node tests/core.test.js` |
| `tests/qa.py` | Browser QA (links, console errors, examples, mobile) |

## Domain milne ke baad (zaroori)
1. `src/build.py` mein `SITE_URL = "https://www.example.it"` → apna domain (www ya non-www, jo final ho).
2. Owner details: `OWNER`, `OWNER_ADDR`, `OWNER_VAT`, `CONTACT_EMAIL` bharein (Privacy policy aur Chi siamo inhi se bante hain).
   `chi-siamo` mein ek `[CONFIRM]` line apni intro ke liye hai.
3. Rebuild karein: `python3 src/build.py` (Python 3, koi package zaroori nahi; og.png ke liye Pillow).
4. Search: `grep -r "CONFIRM" site/` → result khaali hona chahiye.

## cPanel upload
1. `website.zip` → cPanel → File Manager → `public_html` → Upload → Extract.
2. Agar files `public_html/site/` mein chali gayi hon to sab select karke ek level upar move karein (`index.html` seedha `public_html` mein ho).
3. Hidden files dikhane ke liye File Manager Settings → "Show Hidden Files" (`.htaccess` check karein).
4. SSL: cPanel → SSL/TLS Status → AutoSSL run. Phir site https par khulegi (.htaccess redirect pehle se on hai).

## site-config.js (upload ke baad)
- `ga4: "G-XXXX"` · `adsense: "ca-pub-XXXX"` · `contactFormKey` (web3forms.com free key) · `contactEmail`.
- AdSense approve ho jaye to `ads.txt` mein apni line paste karein; ad units ke liye pages mein `data-ad-slot=""` khaali slots hain (slot ID daalne ke liye bata dein, rebuild kar dunga).

## Launch checklist
- Search Console → property add → `sitemap.xml` submit → homepage + 3–4 tool pages URL Inspection.
- Mobile par 3–4 tools khud test karein (codice fiscale, stipendio, termini).
- Content publish ke baad bhi: numbers har saal Legge di Bilancio ke baad update hote hain (IRPEF, tasso legale, NASpI). Har page ke neeche "Fonti" section hai.

## Data credit
Comuni list: codice-fiscale-js (Luca Vandro), CC BY-SA → credit "Chi siamo" page par hai, isse hatayein nahi.
