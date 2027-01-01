# Paskle

Exam prep in Kreyòl, English, French and Spanish: Certified Nursing Assistant (CNA, Massachusetts), Home Health Aide (HHA), and the Massachusetts learner's permit. CDL is planned.

Live site: [paskleapp.com](https://paskleapp.com)

## What's inside

- **Website:** the homepage (`index.html`, paskleapp.com) and one page per exam (`permit.html`, `cna.html`, `hha.html`, at paskleapp.com/permit and so on, the links people share) are built by `python3 tools/make_pages.py`, which also writes `site.js`. Their text is in that tool, in English, Kreyòl, French and Spanish; exam names, chapters and question counts come from the app. Styles are in `site.css`. After editing either, run the tool again.
- **Career map and guides:** `careers.html` (paskleapp.com/careers), one page per job in `career-pages/` (served at paskleapp.com/careers/registered-nurse and so on) and `cna-to-lpn-massachusetts.html` are built by `python3 tools/make_careers.py` from `content/careers/careers.json` (jobs, pay, rules and their sources) and `content/careers/*.html` (article text with placeholders). The tool refuses to build if a pay figure lacks two matching sources, a rule lacks an official source, a source is over a year old, or an article has a typed dollar figure. It runs `make_pages.py` too, so use it instead of that tool. Each job's duties, steps and work settings are in the same data file. Sources sit in a folded box at the bottom of every page, numbered in reading order. The tool also updates `sitemap.xml`. The pages are English for now; they show a note in other languages.
- **Usage counts:** anonymous daily totals (visits, sources, exams started and finished, shares and more) kept in your own Supabase, with no cookies or IDs; see `content/COUNTS.md`. The Supabase address for counts and accounts is in `config.js`, shared by the app and website.
- **Links into the app:** paskleapp.com/app?exam=permit&lang=both opens the app on that exam and language (`lang` is both, fr, es or en). New visitors still choose an exam date. The Share buttons (website and app) send paskleapp.com/<exam>?lang=… links.
- **One-page app:** `app.html` (served at paskleapp.com/app; `.htaccess` maps the clean addresses) holds the app's code, screens and styles. It works offline (`sw.js`) and can be installed on a phone (`manifest.webmanifest`). Fonts are served from `fonts/` (SIL Open Font License). Privacy policy: `privacy.html`; terms of use: `terms.html`.
- **Study guides and questions:** in `data/`.
  - HHA: 14 federal subjects, `data/hha-*.js`.
  - CNA: Massachusetts written exam outline, `data/cna-a.js` and `data/ma-cna.js`.
  - Permit: 8 chapters, 181 questions and a 62-question FAQ from the RMV Driver's Manual (April 2026), `data/permit-a.js`.
- **What the app loads:** `data/web/<exam>.js` (guides, terms, FAQ, free questions) right away, and `data/web/<exam>-more.js` (the other questions) only for people with access. `tools/split_web.js` makes them from the files above; run it after editing `data/hha-*.js` by hand.
- **Key terms practice:** a 10-question word quiz in Learn, built from each exam's glossary terms (in English-only mode it uses example sentences from the guides). Flashcards are built but switched off (`CONFIG.flashcards`) until they hold real questions and answers. Progress is saved per word in `S.words`. Glossary terms link to the guide chapter that teaches them.
- **Feedback:** Account has "Send feedback" (email to support@paskleapp.com) and, inside the Android app, "Rate Paskle on Google Play".
- **Logo and icons:** the source images are in `brand/source/`; `python3 tools/make_brand.py` makes the header logo, favicon, app icons, splash screens and store graphics from them.
- **French and Spanish:** `data/i18n-fr.js` and `data/i18n-es.js`, keyed by the English text. They load only when someone picks that language.
- **Content sources (edit these, not the data files):**
  - `content/cna/cna_src.py`: CNA chapters, in four languages side by side.
  - `content/permit/permit_src.py`: permit chapters, in four languages side by side.
  - `content/permit/permit_faq.py`: permit FAQ, in four languages side by side.
  - `content/hha/HHA-AUDIT.md`: HHA content audit.

## Rebuilding the data

Run from the repo root:

```
python3 content/cna/build_cna.py          # writes data/cna-a.js, data/ma-cna.js, merges FR/ES
python3 content/permit/build_permit.py    # writes data/permit-a.js, merges FR/ES
node tools/split_web.js                   # writes data/web/: what the app loads (both builds above run it too)
node tools/check-dupes.js                 # flags questions that test the same fact
node tools/i18n-check.js                  # lists missing or stale French/Spanish strings
```

After any change, bump `VERSION` in `sw.js` so installed copies update. The version shown in Account is `APP_VERSION` in `app.html`; the Android build reads it as its versionName and sets versionCode by itself.

## Editing the Kreyòl text

```
python3 tools/kreyol_export.py              # writes kreyol-strings.xlsx: every Kreyòl text with its English
python3 tools/kreyol_import.py kreyol-strings.xlsx   # puts the "Your edit" column back into the right files and rebuilds
```

## Android app

The Google Play app is the same web app packaged with Capacitor. Build steps, store listing text and graphics are in `android-app/`.

## Switches

Near the top of the script in `app.html`, `CONFIG={payments:false,accounts:false}` hides Premium and sign-in. With both off, everything is free and nothing is locked. Turn them on only once Google Play Billing and real accounts (with account deletion) exist.

## Content rules

- Facts come from free, public or openly licensed sources only, and every source is cited. The full list is in the app under Account → Sources.
- Every question's answer is stated in the guide section it links to, and the source and page appear under each answer.
- No competitor content and no state logos. Paskle never claims to be official and is not affiliated with the Massachusetts RMV, DPH or FMCSA.
- Before content is promoted, a fluent Kreyòl reader should check it against the official Kreyòl manuals.

## Hosting

The site is hosted on Hostinger, and this repo only holds the files. Hostinger's Git deployment (hPanel → Advanced → Git) publishes `main` to `public_html` whenever new commits are pushed. `.htaccess` sends visitors to https, hides the project folders (`content/`, `tools/`, `android-app/`) from the web, and tells browsers to check for a new app page and service worker on each visit. `robots.txt` and `sitemap.xml` are for search engines.

© Lexcellent Solutions LLC
