#!/usr/bin/env python3
"""Check the career data and build the career pages.

Pages built:
  /careers                       the career map            -> careers.html
  /careers/<slug>                one guide per job         -> career-pages/<slug>.html
  /cna-to-lpn-massachusetts      articles                  -> <slug>.html

The facts live in content/careers/careers.json; article text lives in content/careers/*.html with
placeholders, so every pay figure on the site comes from one checked place. This tool refuses to build
if a fact breaks the research rules:
  * every pay figure cites at least two sources from two different publishers (same BLS release);
  * every requirement, duty and step cites an official source (BLS, a Massachusetts agency, a law,
    or the organization that runs a program) or two sources;
  * destinations pay at least $80,000 (or are marked "near" and the top quarter earns $100,000+);
  * no source was checked more than a year before the data's as-of date;
  * articles contain no typed dollar figures and no unknown placeholders or sources.

Sources are folded into a "Sources" box at the bottom of every page; citation links open it.
It also runs tools/make_pages.py first (homepage, exam pages, site.js) and updates sitemap.xml.
Run:  python3 tools/make_careers.py"""
import datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_pages as mp  # noqa: E402

ROOT = mp.ROOT
DATA = os.path.join(ROOT, "content", "careers", "careers.json")
ROLE_DIR = "career-pages"          # files for /careers/<slug> (.htaccess maps the clean address here)
ARTICLES = [  # (page file and URL, source fragment, title, description)
    ("cna-to-lpn-massachusetts", "cna-to-lpn.html",
     "CNA to LPN in Massachusetts: steps, pay and help paying for school | Paskle",
     "How a Massachusetts CNA becomes an LPN: Board-approved programs, the NCLEX-PN, free community college through MassEducate, the Career Ladder Program, and what LPNs earn."),
]
esc = mp.esc
PHRASE_RANGE = (79000, 111000)   # the homepage says "about $80,000 to $110,000": keep the data inside it
ORDER = ["cna", "hha", "lpn", "rn", "rad", "mri", "sono", "cv", "rt", "dh", "surg", "phleb", "ptech", "medasst", "dentasst", "emt", "para",
         "plumb", "elec", "hvac", "itsupport", "claims", "teller", "machinist", "security", "frontdesk", "concierge",
         "truck", "schoolbus", "transit", "delivery", "rideshare"]


def money(n):
    return "${:,}".format(n)


def fail(errs):
    print("Career data check FAILED:")
    for e in errs:
        print("  -", e)
    sys.exit(1)


def check(C):
    errs = []
    S, R = C["sources"], C["roles"]
    as_of = datetime.date.fromisoformat(C["as_of"])
    for k, s in S.items():
        if not s.get("url", "").startswith("https://"):
            errs.append(f"source {k}: needs an https URL")
        for f in ("t", "pub", "kind", "checked"):
            if not s.get(f):
                errs.append(f"source {k}: missing {f}")
        try:
            age = (as_of - datetime.date.fromisoformat(s["checked"])).days
            if age > 365:
                errs.append(f"source {k}: last checked {s['checked']}, over a year before {C['as_of']}")
        except Exception:
            errs.append(f"source {k}: bad checked date")

    def refs(where, ids, need_official=True):
        if not ids:
            errs.append(f"{where}: no sources")
            return
        for i in ids:
            if i not in S:
                errs.append(f"{where}: unknown source {i}")
        if need_official and not any(S.get(i, {}).get("official") for i in ids) and len(set(ids)) < 2:
            errs.append(f"{where}: needs an official source or two sources")

    slugs = set()
    for k, r in R.items():
        p = r.get("pay")
        if not p:
            if not r.get("nopay") or r["tier"] == "dest":
                errs.append(f"{k}: needs pay, or a sourced 'nopay' note (and it can't be a destination)")
            else:
                refs(f"{k}.nopay", r["nopay"].get("src"))
        if p:
            src = p.get("src", [])
            pubs = {S[i]["pub"] for i in src if i in S}
            if len(set(src)) < 2 or len(pubs) < 2:
                errs.append(f"{k}: pay needs two sources from two publishers")
            for i in src:
                if i in S and S[i]["kind"] != "wage":
                    errs.append(f"{k}: pay source {i} is not a wage source")
            for f in ("median", "p10", "p25", "p75", "p90"):
                if f in p and not (isinstance(p[f], int) and 10000 < p[f] < 500000):
                    errs.append(f"{k}: pay {f} looks wrong")
            if "p10" in p and p["p10"] > p["median"]:
                errs.append(f"{k}: 10th percentile above the median")
            if "p25" in p and not (p.get("p10", 0) <= p["p25"] <= p["median"]):
                errs.append(f"{k}: 25th percentile out of order")
        if r["tier"] == "dest":
            if r.get("near"):
                if not (p.get("p75", 0) >= 100000 and p["median"] >= 75000):
                    errs.append(f"{k}: 'near' destinations need a median of $75,000+ and a top quarter at $100,000+")
            elif p["median"] < 80000:
                errs.append(f"{k}: destination pays under $80,000")
            if not (PHRASE_RANGE[0] <= p["median"] <= PHRASE_RANGE[1]):
                errs.append(f"{k}: median outside the range the homepage promises")
            for f in ("edu", "needs"):
                if not r.get(f):
                    errs.append(f"{k}: destination needs '{f}'")
        for f in ("needs", "edu", "time"):
            if r.get(f):
                refs(f"{k}.{f}", r.get(f + "_src"))
        # career page fields
        for f in ("slug", "short", "group", "what", "duties", "where", "steps"):
            if not r.get(f):
                errs.append(f"{k}: career page needs '{f}'")
        if r.get("slug"):
            if not re.fullmatch(r"[a-z0-9-]+", r["slug"]) or r["slug"] in slugs:
                errs.append(f"{k}: bad or repeated slug")
            slugs.add(r["slug"])
        if r.get("group") not in C.get("groups", {}):
            errs.append(f"{k}: unknown group")
        refs(f"{k}.about", r.get("about_src"))
        for i, st in enumerate(r.get("steps", []), 1):
            refs(f"{k} step {i}", st.get("src"))
        for n in r.get("next", []):
            if n not in R:
                errs.append(f"{k}: unknown next job {n}")
            if r.get("next_type", {}).get(n) not in LINKS:
                errs.append(f"{k} -> {n}: every link needs a type ({', '.join(LINKS)})")
        b = r.get("bls") or {}
        if not b and r.get("class"):
            pass  # no federal occupation (app-based work): the entry class is set by hand, with its source
        elif not all(b.get(f) for f in ("edu", "exp", "ojt")):
            errs.append(f"{k}: needs the BLS education, experience and training fields")
        else:
            refs(f"{k}.bls", b.get("src"))
            if entry_class(r) not in CLASSES:
                errs.append(f"{k}: unknown entry class")
        if r.get("class"):
            refs(f"{k}.class", r["class"].get("src"))
        for f in ("note", "titles"):
            if r.get(f):
                refs(f"{k}.{f}", r.get(f + "_src"))
        if p and "p90" in p and not (p["median"] <= p.get("p75", p["median"]) <= p["p90"]):
            errs.append(f"{k}: 75th/90th percentiles out of order")
        if r.get("guide") and r["guide"] not in [a[0] for a in ARTICLES]:
            errs.append(f"{k}: unknown guide {r['guide']}")
    if set(ORDER) != set(R):
        errs.append("ORDER in make_careers.py must list every job once")
    for t in C["tracks"]:
        if t["start"] not in R:
            errs.append(f"track {t['id']}: unknown start {t['start']}")
        for st in t["steps"]:
            if st["to"] not in R:
                errs.append(f"track {t['id']}: unknown step {st['to']}")
            refs(f"track {t['id']} -> {st['to']}", st["src"])
            if st.get("type") not in LINKS:
                errs.append(f"track {t['id']} -> {st['to']}: needs a link type")
        for b in t["branches"]:
            if b not in R:
                errs.append(f"track {t['id']}: unknown branch {b}")
        if t["branches"]:
            refs(f"track {t['id']} branches", t["branch_src"])
            if t.get("branch_type") not in LINKS:
                errs.append(f"track {t['id']}: branches need a link type")
        if t.get("pre"):
            refs(f"track {t['id']} first steps", t.get("pre_src"))
    for m in C["money"]:
        refs(f"money {m['name']}", m["src"])
    for k, f in C.get("figures", {}).items():
        refs(f"figure {k}", f["src"])
    return errs


# ---------- languages ----------
LANGS = ["en", "ht", "fr", "es", "pt"]
TR_DIR = os.path.join(ROOT, "content", "careers", "tr")
MONTHS = {
    "en": "January February March April May June July August September October November December".split(),
    "ht": "janvye fevriye mas avril me jen jiyè out septanm oktòb novanm desanm".split(),
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(),
}


class Lang:
    """Text for one language. English is the key; ht/fr/es come from content/careers/tr/<lang>.json.
    A missing translation is recorded, and the build stops with the list (see main)."""
    missing = {}

    def __init__(self, code, table):
        self.code, self.table = code, table

    def __call__(self, s, **kw):
        if self.code == "en":
            out = s
        else:
            out = self.table.get(s)
            if out is None:
                Lang.missing.setdefault(self.code, set()).add(s)
                out = s
        return out.format(**kw) if kw else out

    def e(self, s, **kw):
        """Translated and HTML-escaped (placeholders are filled after escaping, so pass escaped values)."""
        return esc(self(s)).format(**kw) if kw else esc(self(s))

    def money(self, n):
        if self.code == "fr":
            return "{:,}".format(n).replace(",", "\u202f") + "\u00a0$"
        return "${:,}".format(n)

    def date(self, iso):
        d = datetime.date.fromisoformat(iso)
        m = MONTHS[self.code][d.month - 1]
        if self.code == "en":
            return f"{m} {d.day}, {d.year}"
        if self.code == "fr":
            return f"{'1er' if d.day == 1 else d.day} {m} {d.year}"
        if self.code == "ht":
            return f"{'1ye' if d.day == 1 else d.day} {m} {d.year}"
        if self.code == "pt":
            return f"{'1º' if d.day == 1 else d.day} de {m} de {d.year}"
        return f"{d.day} de {m} de {d.year}"


def load_langs():
    out = {"en": Lang("en", {})}
    for code in LANGS[1:]:
        p = os.path.join(TR_DIR, code + ".json")
        out[code] = Lang(code, json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {})
    return out


class Cites:
    """Numbers sources in the order a page first cites them."""
    def __init__(self, S, X):
        self.S, self.X, self.order = S, X, []

    def n(self, k):
        if k not in self.order:
            self.order.append(k)
        return self.order.index(k) + 1

    def sup(self, ids):
        ids = list(dict.fromkeys(ids))
        links = ",".join(f'<a href="#src-{self.n(i)}" title="{esc(self.S[i]["pub"])}">{self.n(i)}</a>' for i in ids)
        return f'<sup class="ref">[{links}]</sup>'

    def box(self, lead=""):
        """Placeholder for the sources box; finish() fills it once the whole page is written."""
        self.lead = lead
        return "<!--SOURCES-->"

    def finish(self, html):
        """Number sources in reading order (1, 2, 3 down the page) and fill in the folded sources box."""
        seen = []
        for n in re.findall(r'href="#src-(\d+)"', html):
            if int(n) not in seen:
                seen.append(int(n))
        new = {old: i for i, old in enumerate(seen, 1)}
        self.order = [self.order[old - 1] for old in seen]
        html = re.sub(r'href="#src-(\d+)"( title="[^"]*")?>\d+<',
                      lambda m: f'href="#src-{new[int(m.group(1))]}"{m.group(2) or ""}>{new[int(m.group(1))]}<', html)

        def sort_sup(m):  # a citation like [4,3] now reads [3,4]
            parts = dict(zip(re.findall(r'<a href="#src-(\d+)"', m.group(1)), re.findall(r'<a href="#src-\d+"[^>]*>\d+</a>', m.group(1))))
            return '<sup class="ref">[' + ",".join(parts[n] for n in sorted(parts, key=int)) + "]</sup>"
        html = re.sub(r'<sup class="ref">\[(.*?)\]</sup>', sort_sup, html)
        return html.replace("<!--SOURCES-->", self._box(), 1)

    def _box(self):
        """All sources, folded away until someone opens the box or clicks a citation."""
        X = self.X
        items = []
        for i, k in enumerate(self.order, 1):
            s = self.S[k]
            items.append(f'<li id="src-{i}"><a href="{esc(s["url"])}" rel="noopener">{esc(s["t"])}</a> '
                         f'<span class="pub">{esc(s["pub"])}. {X.e("Checked {date}.", date=X.date(s["checked"]))}</span></li>')
        lead = f"<p>{self.lead}</p>" if self.lead else ""
        return (f'<details class="srcbox" id="sources"><summary>{X.e("Sources ({n})", n=len(items))}</summary>'
                f'{lead}<ol class="srcs">{"".join(items)}</ol></details>')


def absolute(html):
    """Pages under /careers/ sit one folder down, so make the shared header's relative links absolute."""
    html = re.sub(r'(href|src)="\./', r'\1="/', html)
    return re.sub(r'(href|src)="(?!https?:|/|#|mailto:|data:)([^"]*)"', r'\1="/\2"', html)


def page(slug, title, desc, bodies, d, ld=None):
    """English goes in <main>, where search engines read it. The other languages ride along in <template>s,
    and site.js swaps one in when someone picks that language."""
    head = mp.head(slug, title, desc, mp.SITE + slug)
    if ld:
        head = head.replace("</head>", "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld) + "</head>", 1)
    tpls = "".join(f'<template data-lang="{code}">\n{bodies[code]}\n</template>\n' for code in LANGS[1:])
    return head + mp.header(d) + '<main data-swap>\n' + bodies["en"] + "\n</main>\n" + tpls + mp.footer(d)


def breadcrumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": mp.SITE + u}
                                for i, (n, u) in enumerate(items, 1)]}


def url(r):
    return "/careers/" + r["slug"]


def practice_link(code, label, cls="mini"):
    return f' <a class="{cls}" data-app="{code}" href="/app?exam={code}">{label}</a>'


CHECK_NOTE = ("Pay comes from the Bureau of Labor Statistics' May 2025 survey for Massachusetts, and we only publish a figure "
              "when two separate sources show the same number. Duties, education and licensing rules come from the Bureau of "
              "Labor Statistics and Massachusetts agencies and laws. Spot a mistake? Email {email}.")
EMAIL = '<a href="mailto:support@paskleapp.com">support@paskleapp.com</a>'


def an(word):
    """'an' before a vowel sound: an LPN, an RN, an MRI technologist, an electrician."""
    return "an" if word[0].lower() in "aeiou" or word.split()[0] in ("LPN", "RN", "MRI") else "a"


def plain_name(r):
    return re.sub(r" \([^)]*\)", "", r["name"])            # "Radiologic (X-ray) technologist" -> "Radiologic technologist"


def lower_name(r):
    p = plain_name(r)
    return p if p[1:2].isupper() else p[0].lower() + p[1:]   # keep "MRI", lower "Registered"


# ---------- shared pieces for /careers ----------
GROUP_ORDER = ["nursing", "imaging", "health", "trades", "it", "office", "manufacturing", "service", "driving"]
# How people get into a job, worked out from the BLS education and training fields (Table 5.4), or set by hand
# with a source when a Massachusetts or federal rule changes the picture (home health aides need 75 hours of training first).
CLASSES = {
    "A": ("Learn on the job", "A high school diploma is typical, and the employer trains you."),
    "B": ("Training program first", "A certificate or short program (no college degree), or a required license, comes before the job."),
    "C": ("Paid apprenticeship", "You earn wages while you train on the job and in class."),
    "D": ("College degree", "An associate's degree or more."),
    "E": ("Experience first", "Employers expect related work experience."),
}
DEGREES = {"Associate's degree", "Bachelor's degree", "Master's degree", "Doctoral or professional degree"}
LINKS = {"next": "Next step", "specialty": "Specialty", "school": "New program"}


def med(r):
    """The job's Massachusetts median, or 0 for work with no official pay figure (self-employed app drivers)."""
    return r["pay"]["median"] if r.get("pay") else 0


def pay_html(X, r, word):
    if not r.get("pay"):
        return f'<span class="pay nopay">{X.e("No official pay figure")}</span>'
    return f'<span class="pay">{X.money(r["pay"]["median"])} <small>{X.e(word)}</small></span>'


def entry_class(r):
    if r.get("class"):
        return r["class"]["id"]
    b = r["bls"]
    if b["exp"] != "None":
        return "E"
    if b["ojt"] == "Apprenticeship":
        return "C"
    if b["edu"] in DEGREES:
        return "D"
    if b["edu"] in ("Postsecondary nondegree award", "Some college, no degree"):
        return "B"
    return "A"


def class_src(r):
    return r["class"]["src"] if r.get("class") else r["bls"]["src"]

STARTS = ["cna", "hha", "license"]        # where a reader can start on the map and in the finder


def edges(C):
    """Every typed link between jobs: each job's next steps, the ladders' steps and their branches."""
    R, E = C["roles"], {}
    for k, r in R.items():
        for n in r.get("next", []):
            E.setdefault(k, {})[n] = r["next_type"][n]
    for t in C["tracks"]:
        src = "license" if t["id"] == "permit" else t["start"]
        if src == "license":
            E.setdefault(src, {})[t["start"]] = "next"
        for st in t["steps"]:
            E.setdefault(src, {}).setdefault(st["to"], st["type"])
        for a in t.get("also", []):
            E.setdefault(src, {}).setdefault(a, t["also_type"])
        for br in t["branches"]:
            E.setdefault(src, {}).setdefault(br, t["branch_type"])
    return E


def reach(C):
    """For each starting point: the jobs it leads to by next steps alone (near), and the ones that need a new program on the way (far)."""
    E, out = edges(C), {}
    for s0 in STARTS:
        near, todo = set(), [n for n, t in E.get(s0, {}).items() if t != "school"]
        while todo:
            k = todo.pop()
            if k not in near and k != s0:
                near.add(k)
                todo.extend(n for n, t in E.get(k, {}).items() if t != "school")
        every, todo = set(), list(E.get(s0, {}))
        while todo:
            k = todo.pop()
            if k not in every and k != s0:
                every.add(k)
                todo.extend(E.get(k, {}))
        out[s0] = {"near": near, "far": every - near}
    return out


def reach_from(C, k):
    """Every job reachable from one job, through each job's next steps."""
    R, seen, todo = C["roles"], set(), list(C["roles"][k].get("next", []))
    while todo:
        j = todo.pop()
        if j not in seen:
            seen.add(j)
            todo.extend(R[j].get("next", []))
    return seen


def fresh_set(C):
    """Jobs you can start without a college degree or related work experience (entry classes A, B and C), plus a driver's license."""
    return {"license"} | {k for k, r in C["roles"].items() if entry_class(r) in ("A", "B", "C")}


def from_attr(rm, k, which=("near", "far")):
    return " ".join(s for s in STARTS if any(k in rm[s][w] for w in which))


def by_group_then_pay(R):
    return sorted(R, key=lambda k: (GROUP_ORDER.index(R[k]["group"]), -med(R[k])))


def job_card(C, X, c, k, tag="li", cls="jobcard", extra=""):
    r = C["roles"][k]
    pr = practice_link(r["practice"], X.e("Practice free")) if r.get("practice") else ""
    ec = entry_class(r)
    edu = f'<span class="cls cls-{ec}">{X.e(CLASSES[ec][0])}</span>'

    near = f' <span class="tag">{X.e("near $80k")}</span>' if r.get("near") else ""
    kind = "dest" if r["tier"] == "dest" else "entry"
    return (f'<{tag} class="{cls}" data-kind="{kind}" data-group="{r["group"]}" data-class="{ec}"{" data-practice" if pr else ""}{extra}>'
            f'<span class="grp">{X.e(C["groups"][r["group"]])}</span>'
            f'<a class="nm" href="{url(r)}">{X.e(r["name"])}</a>{near}'
            f'{pay_html(X, r, "median a year")}'
            f'{edu}{pr}</{tag}>')


SHORT_GROUPS = {"nursing": "Nursing", "imaging": "Imaging", "health": "Other health", "trades": "Trades", "it": "IT",
                "office": "Office", "manufacturing": "Manufacturing", "service": "Service", "driving": "Driving"}


def field_chips(C, X, attr):
    """A row of field buttons (All fields, Nursing and direct care, ...), for the hub and the map."""
    used = [g for g in GROUP_ORDER if any(r["group"] == g for r in C["roles"].values())]
    # short names keep the whole row on one line; the full name is the button's tooltip and accessible name
    btns = [("", "All", "All fields")] + [(g, SHORT_GROUPS[g], C["groups"][g]) for g in used]
    chips = "".join(f'<button type="button" class="fchip small" {attr}="{v}" aria-pressed="{"true" if not v else "false"}" title="{X.e(full)}" aria-label="{X.e(full)}">{X.e(t)}</button>' for v, t, full in btns)
    return f'<div class="filters fields" role="group" aria-label="{X.e("Field")}"><span class="flabel">{X.e("Field:")}</span>{chips}</div>'


def class_key(X):
    items = "".join(f'<li><span class="cls cls-{k}">{X.e(v[0])}</span> {X.e(v[1])}</li>' for k, v in CLASSES.items())
    return (f'<details class="clskey"><summary>{X.e("How people get into each job")}</summary><ul>{items}</ul>'
            f'<p class="muted">{X.e("Based on the typical education, work experience and on-the-job training the Bureau of Labor Statistics lists for each job.")}</p></details>')


def money_band(C, X, c):
    cards = "".join(f'<div class="feat"><h3>{X.e(m["name"])}</h3><p>{X.e(m["text"])}</p></div>' for m in C["money"])
    return f'''<section class="band alt" id="money"><div class="wrap">
<h2>{X.e("Help paying for training")}</h2>
<div class="feats">{cards}</div>
<p class="more"><a href="/cna-to-lpn-massachusetts">{X.e("Read the step-by-step guide: CNA to LPN in Massachusetts")}</a></p>
</div></section>'''


def check_band(C, X, c):
    return f'''<section class="band" id="how-we-check"><div class="wrap narrow">
<h2>{X.e("How we check these facts")}</h2>
<p>{X.e(CHECK_NOTE, email=EMAIL)} {X.e("We re-check every source at least once a year.")}</p>
<p class="muted">{X.e("Paskle is an independent study tool. This is general information, not career, legal or financial advice. Confirm details with schools and licensing boards before you enroll.")}</p>
{c.box()}
</div></section>'''


def hero(C, X, eyebrow, h1, lead, **kw):
    return f'''<section class="hero slim"><div class="wrap">
<p class="eyebrow">{X.e(eyebrow)}</p>
<h1>{X.e(h1)}</h1>
<p class="lead">{X.e(lead, **kw)}</p>
</div></section>'''


# ---------- /careers: one page to explore every job (map or list), start from where you are ----------
def reach_attrs(C, rm, fresh, k):
    """Which starts reach this job: near = by next steps alone, far = with a new program on the way."""
    near = (from_attr(rm, k, ("near",)) + (" fresh" if k in fresh else "")).strip()
    self_ = f' data-self="{k}"' if k in STARTS else ""
    return f' data-key="{k}" data-near="{near}" data-far="{from_attr(rm, k, ("far",))}"{self_}'


def item_attrs(C, rm, fresh, k):
    """Everything the page's script filters on: field, kind, entry class, practice, and reach."""
    r = C["roles"][k]
    return (f' data-group="{r["group"]}" data-kind="{"dest" if r["tier"] == "dest" else "entry"}" data-class="{entry_class(r)}"'
            f'{" data-practice" if r.get("practice") else ""}' + reach_attrs(C, rm, fresh, k))


def mnode(C, X, c, rm, fresh, k):
    r = C["roles"][k]
    pr = practice_link(r["practice"], X.e("Practice free")) if r.get("practice") else ""
    near = f' <span class="tag">{X.e("near $80k")}</span>' if r.get("near") else ""
    ec = entry_class(r)
    return (f'<li class="mnode" data-pay="{med(r)}"{item_attrs(C, rm, fresh, k)}><a class="nm" href="{url(r)}">{X.e(r["name"])}</a>{near}'
            f'{pay_html(X, r, "median")}'
            f'<span class="cls cls-{ec}">{X.e(CLASSES[ec][0])}</span>{pr}</li>')


def careers_body(C, X):
    R, rm, fresh = C["roles"], reach(C), fresh_set(C)
    c = Cites(C["sources"], X)
    permit_track = next(t for t in C["tracks"] if t["id"] == "permit")
    doors = [("cna", "I'm a CNA", "The nursing ladder and other health jobs"),
             ("hha", "I'm a home health aide", "Your steps to CNA, LPN and beyond"),
             ("license", "I have a driver's license", "Or I'm getting one: driving and the trades"),
             ("fresh", "I'm starting fresh", "Jobs with no degree or experience needed")]
    door_html = "".join(f'<button type="button" class="door" data-pick="{v}" aria-pressed="false"><b>{X.e(t)}</b><span>{X.e(s)}</span></button>'
                        for v, t, s in doors)
    names = {"cna": X("CNA"), "hha": X("Home health aide"), "license": X("Driver's license"), "fresh": X("Starting fresh")}
    shows = [("all", "All jobs"), ("entry", "Entry-level"), ("dest", "About $80,000 or more"), ("nodegree", "No college degree"), ("practice", "Practice free on Paskle")]
    show_short = {"all": "All", "entry": "Entry-level", "dest": "$80k+", "nodegree": "No degree", "practice": "Practice free"}
    show_chips = "".join(f'<button type="button" class="fchip small" data-filter="{v}" aria-pressed="{"true" if v == "all" else "false"}" title="{X.e(t)}" aria-label="{X.e(t)}">{X.e(show_short[v])}</button>' for v, t in shows)
    seg = (f'<div class="seg" role="group" aria-label="{X.e("View")}"><button type="button" data-view="map" aria-pressed="true">{X.e("Career map")}</button>'
           f'<button type="button" data-view="list" aria-pressed="false">{X.e("Job list")}</button></div>')
    show_opts = "".join(f'<option value="{v}">{X.e(t)}</option>' for v, t in shows)
    used = [g for g in GROUP_ORDER if any(r["group"] == g for r in R.values())]
    field_opts = f'<option value="">{X.e("All fields")}</option>' + "".join(f'<option value="{g}">{X.e(C["groups"][g])}</option>' for g in used)
    # What the page says about the chosen start: the start itself, so the map below can be all about where it leads.
    def start_box(v, title, line, links):
        return (f'<div class="startbox" data-start="{v}" hidden><p class="sbh">{X.e(title)}</p><p class="sbl">{line}</p>'
                f'<p class="sblinks">{links}</p></div>')
    def job_start(k, title):
        r = R[k]
        line = X.e("{pay} median pay in Massachusetts", pay=X.money(r["pay"]["median"]))
        links = (f'<a href="{url(r)}">{X.e("What the job is and how to get it")}</a>'
                 + practice_link(r["practice"], X.e("Practice the exam free"), "strong"))
        return start_box(k, title, line, links)
    starts = (job_start("cna", "You're starting as a CNA") + job_start("hha", "You're starting as a home health aide")
              + start_box("license", "You're starting with a driver's license",
                          X.e("Learner's permit, then a Class D license"),
                          practice_link("permit", X.e("Practice the permit test free"), "strong"))
              + start_box("fresh", "You're starting fresh",
                          X.e("Every job below can be started without a college degree or related work experience."), ""))
    entry = sorted([k for k, r in R.items() if r["tier"] != "dest"], key=lambda k: -med(R[k]))
    dests = sorted([k for k, r in R.items() if r["tier"] == "dest"], key=lambda k: -med(R[k]))
    cards = "".join(job_card(C, X, c, k, extra=reach_attrs(C, rm, fresh, k)) for k in by_group_then_pay(R))
    body = hero(C, X, "Careers · Massachusetts", "Careers in Massachusetts",
                "{n} jobs in health care, the trades, IT, office work, manufacturing, service and driving. Pick where you're starting to see where it can lead, what each job pays and what it takes. Every fact links to its source.", n=len(R)) + f'''

<section class="band" id="explore"><div class="wrap">
<h2>{X.e("Where are you starting?")}</h2>
<div class="doors" role="group" aria-label="{X.e("Start from")}">{door_html}</div>
<details class="finderbox" id="finder"><summary>{X.e("Not sure where to start? Answer 3 quick questions")}</summary>
<p class="muted">{X.e("Nothing is saved or sent. Your answers stay on this page.")}</p>
{finder_html(C, X, c)}
</details>

<div class="chiprows">
{field_chips(C, X, "data-field")}
<div class="filters shows" role="group" aria-label="{X.e("Filter jobs")}"><span class="flabel">{X.e("Show:")}</span>{show_chips}{seg}</div>
</div>
<div class="subbar">
{seg.replace('class="seg"', 'class="seg seg-m"', 1)}
<p class="fcount" aria-live="polite" aria-atomic="true" data-count="{X.e("Showing {n} of {t} jobs")}" data-count-start="{X.e("From {start}. Next steps: {n}. With a new program: {m}.")}" data-count-fresh="{X.e("Starting fresh: {n} jobs with no college degree or work experience needed")}" data-names='{esc(json.dumps(names, ensure_ascii=False))}'></p>
<button type="button" class="linkbtn" data-clear hidden>{X.e("Start over")}</button>
{class_key(X)}
</div>
<p class="muted fnone" hidden>{X.e("No jobs match these filters.")} <button type="button" class="linkbtn" data-clear>{X.e("Clear filters")}</button></p>

<div class="startboxes">{starts}</div>
<div class="mapwrap" data-view-pane="map">
<div class="mapcols">
<section data-col="a"><h3 class="colh" data-h="{X.e("First jobs")}" data-h-pick="{X.e("Next steps")}">{X.e("First jobs")}</h3><p class="colsub" data-h="{X.e("Jobs you can start with little or no college.")}" data-h-pick="{X.e("These build on what you already do.")}">{X.e("Jobs you can start with little or no college.")}</p><ol class="mcol">{"".join(mnode(C, X, c, rm, fresh, k) for k in entry)}</ol></section>
<section data-col="b"><h3 class="colh" data-h="{X.e("Jobs paying about $80,000 or more")}" data-h-pick="{X.e("With a new school program or apprenticeship")}">{X.e("Jobs paying about $80,000 or more")}</h3><p class="colsub" data-h="{X.e("Higher-paying jobs to aim for.")}" data-h-pick="{X.e("You would go back to school or train for these.")}">{X.e("Higher-paying jobs to aim for.")}</p><ol class="mcol">{"".join(mnode(C, X, c, rm, fresh, k) for k in dests)}</ol></section>
</div>
<div class="restbox" hidden><button type="button" class="linkbtn" data-rest data-t-show="{X.e("Show the other {n} jobs")}" data-t-hide="{X.e("Hide the other jobs")}"></button>
<ol class="mcol restcol" hidden></ol></div>
</div>
<ul class="jobgrid alljobs" data-view-pane="list" hidden>{cards}</ul>
<p class="muted">{X.e('"Median" means half of the people in that job in Massachusetts earn more and half earn less. New workers usually start lower.')}</p>
</div></section>

{money_band(C, X, c)}

{check_band(C, X, c)}'''
    return c.finish(body)


def careers_page(C, d, XS):
    title = "Careers in Massachusetts: career map, pay and how to get there | Paskle"
    desc = (f"An interactive map of {len(C['roles'])} careers in Massachusetts, from CNA, security officer and school bus driver to RN, HVAC technician, help desk "
            "and claims adjuster. Pick where you're starting and see where it leads, with pay, duties and steps, all sourced.")
    ld = [breadcrumbs([("Paskle", ""), ("Careers", "careers")])]
    return page("careers", title, desc, {code: careers_body(C, XS[code]) for code in LANGS}, d, ld)


# ---------- ladders and the 3-question finder (both on /careers) ----------
def tracks_html(C, X, c):
    R = C["roles"]

    def node(k, cls="node"):
        r = R[k]
        practice = practice_link(r["practice"], X.e("Practice free")) if r.get("practice") else ""
        return (f'<li class="{cls}"><a class="nm" href="{url(r)}">{X.e(r["name"])}</a>'
                f'{pay_html(X, r, "median")}{practice}</li>')

    out = []
    for t in C["tracks"]:
        lis = []
        for p in t.get("pre", []):
            pr = practice_link(p["practice"], X.e("Practice free")) if p.get("practice") else ""
            if lis:
                lis.append('<li class="step short" aria-hidden="true"></li>')
            lis.append(f'<li class="node pre"><span class="nm">{X.e(p["label"])}</span><span class="how">{X.e(p["note"])}</span>{pr}</li>')
        if t.get("pre"):
            lis[-1] = lis[-1].replace("</li>", c.sup(t["pre_src"]) + "</li>")
            lis.append(f'<li class="step"><span class="how">{X.e(R[t["start"]]["needs"])}{c.sup(R[t["start"]]["needs_src"])}</span></li>')
            lis.append(node(t["start"]))
        else:
            lis.append(node(t["start"], "node start"))
        for st in t["steps"]:
            lis.append(f'<li class="step"><span class="how">{X.e(st["how"])}{c.sup(st["src"])}</span></li>')
            lis.append(node(st["to"], "node goal" if R[st["to"]]["tier"] == "dest" else "node"))
        br = ""
        if t["branches"]:
            chips = "".join(f'<a class="chip" href="{url(R[b])}">{X.e(R[b]["name"])} <b>{X.money(med(R[b])) if med(R[b]) else ""}</b></a>'
                            for b in sorted(t["branches"], key=lambda b: -med(R[b])))
            br = f'<div class="branches"><p>{X.e(t["branch_note"])}{c.sup(t["branch_src"])}</p><div class="chips">{chips}</div></div>'
        if t.get("also"):
            chips = "".join(f'<a class="chip" href="{url(R[b])}">{X.e(R[b]["name"])} <b>{X.money(med(R[b])) if med(R[b]) else ""}</b></a>'
                            for b in sorted(t["also"], key=lambda b: -med(R[b])))
            br += f'<div class="branches"><p>{X.e(t["also_note"])}{c.sup(t["also_src"])}</p><div class="chips">{chips}</div></div>'
        out.append(f'<article class="track" id="from-{t["id"]}"><h3>{X.e(t["title"])}</h3><ol class="ladder">{"".join(lis)}</ol>{br}</article>')
    return "".join(out)


def finder_html(C, X, c):
    R, rm = C["roles"], reach(C)
    qs = [
        ("f1", "What kind of work interests you most?",
         [("nursing", "Caring for people"), ("imaging health", "Other health care jobs"), ("trades", "Building and fixing"),
          ("it", "Computers and IT"), ("office", "Office and money"), ("manufacturing", "Making things"),
          ("service", "Security, hotels and service"), ("driving", "Driving")]),
        ("f2", "When do you need to be working?",
         [("entry", "As soon as I can"), ("dest", "I can train for a year or more first")]),
        ("f3", "Do you already have any of these?",
         [("cna", "CNA"), ("hha", "Home health aide"), ("license", "Driver's license"), ("none", "None of these")]),
    ]
    sets = []
    for name, q, opts in qs:
        radios = "".join(f'<label class="opt"><input type="radio" name="{name}" value="{v}"> <span>{X.e(t)}</span></label>' for v, t in opts)
        sets.append(f'<fieldset><legend>{X.e(q)}</legend>{radios}</fieldset>')
    # data-below: the starting points this job leads to, so a CNA isn't offered home health aide as a "next step".
    below = {k: " ".join(s for s in STARTS if s in R and k != s and s in reach_from(C, k)) for k in R}
    items = "".join(job_card(C, X, c, k, cls="jobcard fit",
                             extra=f' data-from="{from_attr(rm, k)}" data-below="{below[k]}" data-key="{k}" data-pay="{med(R[k])}" hidden')
                    for k in by_group_then_pay(R))
    return f'''<form class="finder" data-finder novalidate>
{"".join(sets)}
<p class="ferr" id="finder-err" aria-live="polite" data-err="{X.e("Answer all 3 questions to see your matches.")}"></p>
<button class="btn" type="submit" aria-describedby="finder-err">{X.e("Show my best matches")}</button>
</form>
<div class="fitres" aria-live="polite">
<h3 class="fithead" hidden>{X.e("Your best matches")}</h3>
<ol class="jobgrid fitlist">{items}</ol>
<p class="muted fitnote" hidden>{X.e("These matches only use your answers and the facts on this site. Open a job to see its full steps, or see every job on the careers page.")} <a href="/careers#explore">{X.e("All jobs")}</a></p>
</div>'''


# ---------- one page per job ----------
# ---------- "Your path" on every job page: built from the same links as the map ----------
def needs_text(r):
    return r.get("needs") or r["steps"][0]["text"]


def chain_from(C, E, k, depth=2):
    """The main ladder up from a job: each time, the closest higher-paying next step or specialty."""
    R, out, cur = C["roles"], [], k
    for _ in range(depth):
        opts = [j for j, t in E.get(cur, {}).items() if t != "school" and j in R and j != k and j not in out and med(R[j]) > med(R[cur])]
        if not opts:
            break
        cur = min(opts, key=lambda j: med(R[j]))
        out.append(cur)
    return out


def path_html(C, X, k):
    R, E = C["roles"], edges(C)
    r = R[k]

    def chip(j):
        rj = R[j]
        pay = f' <b>{X.money(med(rj))}</b>' if med(rj) else ""
        return f'<a class="chip" href="{url(rj)}">{X.e(rj["name"])}{pay}</a>'

    def node(j, cls):
        rj = R[j]
        pr = practice_link(rj["practice"], X.e("Practice free")) if rj.get("practice") else ""
        here = f'<span class="here">{X.e("This job")}</span>' if j == k else ""
        name = f'<span class="nm">{X.e(rj["name"])}</span>' if j == k else f'<a class="nm" href="{url(rj)}">{X.e(rj["name"])}</a>'
        return f'<li class="node {cls}">{here}{name}{pay_html(X, rj, "median")}{pr}</li>'

    # How people get here: the jobs that lead here, a driver's license, or no experience at all.
    came = sorted([j for j, d in E.items() if k in d and j != k], key=lambda j: med(R[j]) if j in R else -1)
    froms = []
    for j in came:
        froms.append(f'<span class="chip plain">{X.e("Driver's license")}</span>' if j == "license" else chip(j))
    if entry_class(r) in ("A", "B", "C"):
        froms.append(f'<a class="chip plain" href="/careers?from=fresh#explore">{X.e("Starting fresh")}</a>')
    lis = []
    if froms:
        lis.append(f'<li class="node pre"><span class="nm">{X.e("How people get here")}</span><span class="chips">{"".join(froms)}</span></li>')
        lis.append(f'<li class="step"><span class="how">{X.e(needs_text(r))}</span></li>')
    lis.append(node(k, "start here-node"))
    main = chain_from(C, E, k)
    for j in main:
        lis.append(f'<li class="step"><span class="how">{X.e(needs_text(R[j]))}</span></li>')
        lis.append(node(j, "goal" if R[j]["tier"] == "dest" else ""))

    # Everything else this job links to, by kind of move.
    went = {j: t for j, t in E.get(k, {}).items() if j in R and j not in main and j != k}
    groups = []
    near = sorted([j for j, t in went.items() if t != "school"], key=lambda j: -med(R[j]))
    school = sorted([j for j, t in went.items() if t == "school"], key=lambda j: -med(R[j]))
    if near:
        groups.append((X.e("Other next steps"), near))
    if school:
        groups.append((X.e("With a new school program or apprenticeship"), school))
    # Jobs with few links also get higher-paying jobs that need training but no experience in this job.
    shown = set(main) | set(went) | {k}
    if len(shown) - 1 < 3:
        cand = [j for j, rj in R.items() if j not in shown and rj["tier"] == "dest" and med(rj) > med(r)
                and entry_class(rj) in ("A", "B", "C", "D")]
        fam = {"nursing": "care", "health": "care", "imaging": "care", "trades": "build", "manufacturing": "build"}
        f0 = fam.get(r["group"], r["group"])
        cand.sort(key=lambda j: (R[j]["group"] != r["group"], fam.get(R[j]["group"], R[j]["group"]) != f0, entry_class(R[j]) == "D", -med(R[j])))
        extra = cand[:3]
        if extra:
            groups.append((X.e("Or train for a higher-paying job. These need a new program or on-the-job training, but no experience in this job."), extra))
    used = shown | {j for _, js in groups for j in js} | set(c for c in came if c in R)
    br = "".join(f'<div class="branches"><p>{t}</p><div class="chips">{"".join(chip(j) for j in js)}</div></div>' for t, js in groups)
    return (f'<section class="yourpath"><h2>{X.e("Your path")}</h2><ol class="ladder">{"".join(lis)}</ol>{br}'
            f'<p class="more"><a href="/careers?job={k}#explore">{X.e("See all paths on the career map")}</a></p></section>'), used


def role_body(C, k, X):
    S, R = C["sources"], C["roles"]
    r, p = R[k], R[k]["pay"] or {}
    nop = not p                                  # work with no official pay figure (self-employed app drivers)
    c = Cites(S, X)
    en = X.code == "en"
    seo = r.get("seo", lower_name(r))            # the job name people search for, e.g. "registered nurse"
    short, plain = r["short"], plain_name(r)
    # English headings name the job (good for search); the translations use their own phrasing for each heading.
    job_h1 = X("How to become {a} {job} in Massachusetts", a=an(seo), job=X(seo))
    ec = entry_class(r)
    if nop:
        facts = [f'<dt>{X.e("Pay")}</dt><dd>{X.e(r["nopay"]["text"])}{c.sup(r["nopay"]["src"])}</dd>']
    else:
        facts = [f'<dt>{X.e("Median pay")}</dt><dd>{X.e("{pay} a year", pay=X.money(p["median"]))}{c.sup(p["src"])}'
                 f' <span class="muted">{X.e("about {h} an hour", h=X.money(round(p["median"] / 2080)))}</span></dd>']
    if "p10" in p:
        facts.append(f'<dt>{X.e("Lowest-paid 10% earn under")}</dt><dd>{X.money(p["p10"])}</dd>')
    facts.append(f'<dt>{X.e("How people get in")}</dt><dd><span class="cls cls-{ec}">{X.e(CLASSES[ec][0])}</span> '
                 f'{X.e(CLASSES[ec][1])}{c.sup(class_src(r))}</dd>')
    if r.get("titles"):
        facts.append(f'<dt>{X.e("Also called")}</dt><dd>{esc(", ".join(X(t) for t in r["titles"]))}{c.sup(r["titles_src"])}</dd>')
    if r.get("edu"):
        facts.append(f'<dt>{X.e("Typical education")}</dt><dd>{X.e(r["edu"])}{c.sup(r["edu_src"])}</dd>')
    if r.get("time"):
        facts.append(f'<dt>{X.e("How long")}</dt><dd>{X.e(r["time"])}{c.sup(r["time_src"])}</dd>')
    duties = "".join(f"<li>{X.e(x)}</li>" for x in r["duties"])
    steps = "".join(f'<li>{X.e(st["text"])}{c.sup(st["src"])}</li>' for st in r["steps"])

    rows = [("10th percentile", "p10"), ("25th percentile", "p25"), ("Median (50th)", "median"), ("75th percentile", "p75"), ("90th percentile", "p90")]
    pay_rows = "".join(f'<tr><th scope="row">{X.e(lbl)}</th><td class="num">{X.money(p[f])}</td></tr>' for lbl, f in rows if f in p)
    if "p10" in p or "p75" in p:
        pay_note = (f'<p class="muted">{X.e("A percentile tells you how many people earn less: 10% of workers earn under the 10th percentile, and 75% earn under the 75th. New workers usually start in the lower range.")} '
                    f'{X.e("The 10th percentile is not a starting wage: some new workers earn less, especially part-time or while training.")}</p>')
    else:
        pay_note = f'<p class="muted">{X.e("Half of the people in this job in Massachusetts earn more than the median and half earn less. New workers usually start lower. We show only the median here because it is the one figure our sources give exactly for this job.")}</p>'
    gap = ""
    cna = R["cna"]["pay"]["median"]
    if nop:
        pass
    elif k not in ("cna", "hha") and r["group"] in ("nursing", "imaging", "health") and p["median"] - cna >= 5000:
        gap = " " + X.e("The median is {diff} a year more than the median for nursing assistants ({cna})",
                        diff=X.money(p["median"] - cna), cna=X.money(cna)) + c.sup(R["cna"]["pay"]["src"]) + "."

    path, used = path_html(C, X, k)
    came = went = []

    def job_links(ks, types=None):
        def tag(j):
            t = (types or {}).get(j)
            return f' <span class="ltype lt-{t}">{X.e(LINKS[t])}</span>' if t else ""
        return "".join(f'<li><a href="{url(R[j])}">{X.e(R[j]["name"])}</a>{tag(j)} <span class="muted">{X.e("{pay} median", pay=X.money(med(R[j]))) if med(R[j]) else X.e("No official pay figure")}</span></li>' for j in ks)

    paths = ""
    if came or went:
        paths = f'<h2>{X.e("Paths to and from this job")}</h2><div class="pathcols">'
        if came:
            paths += f'<div><h3>{X.e("Jobs that lead here")}</h3><ul class="joblist">{job_links(came, {j: R[j]["next_type"][k] for j in came})}</ul></div>'
        if went:
            paths += f'<div><h3>{X.e("Where this job can lead")}</h3><ul class="joblist">{job_links(went, r.get("next_type"))}</ul></div>'
        paths += "</div>"
    # Related: the same field first, then close fields. Never filler from unrelated fields.
    fam = {"nursing": "care", "health": "care", "imaging": "care", "trades": "build", "manufacturing": "build", "office": "desk", "service": "desk"}
    f0 = fam.get(r["group"], r["group"])
    byp = sorted(ORDER, key=lambda j: -med(R[j]))
    related = ([j for j in byp if j not in used and R[j]["group"] == r["group"]]
               + [j for j in byp if j not in used and R[j]["group"] != r["group"] and fam.get(R[j]["group"], R[j]["group"]) == f0])[:6]
    # When a field has few jobs on the site, show jobs people start the same way instead (same entry class).
    same = [j for j in byp if j not in used and j not in related and entry_class(R[j]) == ec][:6] if not related else []
    related_html = ((f'<h2>{X.e("Related careers")}</h2><ul class="joblist cols">{job_links(related)}</ul>' if related else "")
                    + (f'<h2>{X.e("Other jobs you can start the same way")}</h2><p class="muted"><span class="cls cls-{ec}">{X.e(CLASSES[ec][0])}</span></p><ul class="joblist cols">{job_links(same)}</ul>' if same else "")
                    + f'<p class="more"><a href="/careers?job={k}#explore">{X.e("See this job on the career map")}</a></p>')

    cta = ""
    if r.get("practice"):
        cta = (f'<div class="callout"><p><strong>{X.e("Getting ready for the exam?")}</strong> '
               f'{X.e("Paskle has free {short} practice questions in Kreyòl, French, Spanish, Portuguese and English.", short=esc(X(short)))}</p>'
               f'<p>{practice_link(r["practice"], X.e("Start free practice"), "btn").strip()}</p></div>')
    elif k == "truck":
        cta = (f'<div class="callout"><p><strong>{X.e("Starting with your learner's permit?")}</strong> '
               f'{X.e("Practice the Massachusetts permit test free on Paskle in Kreyòl, French, Spanish, Portuguese and English.")}</p>'
               f'<p>{practice_link("permit", X.e("Start permit practice"), "btn").strip()}</p></div>')
    guide = ""
    if r.get("guide"):
        gtitle = next(a[2] for a in ARTICLES if a[0] == r["guide"]).split(" | ")[0]
        guide = f'<p class="more">{X.e("Step-by-step guide:")} <a href="/{r["guide"]}">{X.e(gtitle)}</a></p>'
    money_html = ""
    if r["group"] in ("nursing", "imaging", "health") and k not in ("cna", "hha"):
        money_html = f'<h2>{X.e("Help paying for training")}</h2>' + "".join(
            f'<h3>{X.e(m["name"])}</h3><p>{X.e(m["text"])}{c.sup(m["src"])}</p>' for m in C["money"]
            if "Career Ladder" not in m["name"] or k == "lpn")

    pay_section = (f'''<h2>{X.e("{job} pay in Massachusetts", job=esc(X(plain)))}</h2>
<p>{X.e(r["nopay"]["text"])}{c.sup(r["nopay"]["src"])}</p>''' if nop else f'''<h2>{X.e("{job} pay in Massachusetts", job=esc(X(plain)))}</h2>
<p>{X.e("Yearly wages across the state from the Bureau of Labor Statistics survey of May 2025")}{c.sup(p["src"])}.{gap}</p>
<div class="tablewrap fit"><table class="paytable mini"><tbody>{pay_rows}</tbody></table></div>
{pay_note}''')
    intro = (X.e("There is no official pay figure for this work, because these drivers work for themselves.") if nop else
             X.e("The median {job} in Massachusetts earns {pay} a year.", job=esc(X(lower_name(r))), pay=X.money(p["median"])))
    if r.get("near"):
        intro += " " + X.e("That is just under {k80}, but the top quarter earn over {p75}.", k80=X.money(80000), p75=X.money(p["p75"]))
    intro += " " + X.e("Here is what the job involves and the steps to get there.")
    art = an(short)
    body = f'''<section class="hero slim"><div class="wrap narrow">
<p class="eyebrow"><a href="/careers">{X.e("Careers")}</a> · {X.e(C["groups"][r["group"]])}</p>
<h1>{esc(job_h1)}</h1>
<p class="lead">{intro}</p>
<p class="maplink"><a href="/careers?job={k}#explore">{X.e("See this job on the career map")}</a></p>
</div></section>
<article class="band"><div class="wrap narrow prose">
<div class="glance"><h2>{X.e("{job} at a glance", job=esc(X(plain)))}</h2><dl>{"".join(facts)}</dl></div>

<h2>{X.e("What {a} {short} does", a=art, short=esc(X(short)))}</h2>
<p>{X.e(r["what"])}{c.sup(r["about_src"])}</p>
<h3>{X.e("Main duties")}</h3>
<ul class="duties">{duties}</ul>
<h3>{X.e("Where they work")}</h3>
<p>{X.e(r["where"])}{c.sup(r["about_src"])}</p>
{f'<div class="callout"><p><strong>{X.e("Good to know:")}</strong> {X.e(r["note"])}{c.sup(r["note_src"])}</p></div>' if r.get("note") else ""}

<h2>{X.e("How to become {a} {short} in Massachusetts", a=art, short=esc(X(short)))}</h2>
<ol class="steps">{steps}</ol>
{guide}

{path}

{pay_section}

{money_html}
{cta}
{related_html}

<p class="muted">{X.e("Paskle is an independent study tool. This page is general information, not career, legal or financial advice. Rules and pay change, so confirm details with schools and licensing boards before you enroll.")}</p>
{c.box(X.e(CHECK_NOTE, email=EMAIL))}
</div></article>'''
    return c.finish(body), job_h1


def role_page(C, d, k, XS):
    R = C["roles"]
    r, p = R[k], R[k]["pay"] or {}
    bodies = {}
    for code in LANGS:
        bodies[code], h = role_body(C, k, XS[code])
        if code == "en":
            h1 = h
    plain = plain_name(r)
    title = f"{h1} | Paskle"
    desc = ((f"{plain} in Massachusetts: median pay {XS['en'].money(p['median'])} a year (BLS, May 2025), what the job involves, "
             f"and the training, exams and license you need. Sources cited.") if p else
            f"{plain} in Massachusetts: the age, license and background check rules, what the work involves and how to start. Sources cited.")
    dist = {"@type": "MonetaryAmountDistribution", "name": "base", "currency": "USD", "duration": "P1Y",
            "median": p.get("median")}
    for f, key in (("p10", "percentile10"), ("p25", "percentile25"), ("p75", "percentile75"), ("p90", "percentile90")):
        if f in p:
            dist[key] = p[f]
    occ = {"@context": "https://schema.org", "@type": "Occupation", "name": r["name"], "description": r["what"],
           "occupationLocation": [{"@type": "State", "name": "Massachusetts"}],
           "mainEntityOfPage": mp.SITE + "careers/" + r["slug"], "dateModified": C["as_of"],
           "responsibilities": "; ".join(r["duties"])}
    if p:
        occ["estimatedSalary"] = [dist]
    if r.get("edu"):
        occ["educationRequirements"] = r["edu"]
    ld = [occ, breadcrumbs([("Paskle", ""), ("Careers", "careers"), (r["name"], "careers/" + r["slug"])])]
    return absolute(page("careers/" + r["slug"], title, desc, bodies, d, ld))


# ---------- articles ----------
def article_body(C, frag, X, title):
    """An article is written once per language: content/careers/<name>.html (English) and <name>.<lang>.html."""
    S, R = C["sources"], C["roles"]
    c = Cites(S, X)
    name = frag if X.code == "en" else frag.replace(".html", f".{X.code}.html")
    path = os.path.join(ROOT, "content", "careers", name)
    if not os.path.exists(path):
        Lang.missing.setdefault(X.code, set()).add(f"(article file {name})")
        path = os.path.join(ROOT, "content", "careers", frag)
    src = open(path, encoding="utf-8").read()
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S).strip()
    errs = []
    if re.search(r"\$\s?\d|\d\s?\$", src):
        errs.append(f"{name}: typed dollar figure; use {{{{pay:...}}}} or {{{{fig:...}}}}")

    def pay(m):
        try:
            return X.money(R[m.group(1)]["pay"][m.group(2)])
        except KeyError:
            errs.append(f"{name}: unknown pay {m.group(1)}.{m.group(2)}")
            return "?"

    def fig(m):
        f = C.get("figures", {}).get(m.group(1))
        if not f:
            errs.append(f"{name}: unknown figure {m.group(1)}")
            return "?"
        return X.money(f["amount"]) if "amount" in f else f["value"]

    def cite(m):
        ids = re.findall(r"\[\[(\w+)\]\]", m.group(0))
        for i in ids:
            if i not in S:
                errs.append(f"{name}: unknown source {i}")
                return ""
        return c.sup(ids)

    def job(m):
        if m.group(1) not in R:
            errs.append(f"{name}: unknown job {m.group(1)}")
            return "?"
        return url(R[m.group(1)])

    out = re.sub(r"\{\{pay:(\w+)\.(\w+)\}\}", pay, src)
    out = re.sub(r"\{\{fig:(\w+)\}\}", fig, out)
    out = re.sub(r"\{\{job:(\w+)\}\}", job, out)
    out = out.replace("{{as_of}}", X.date(C["as_of"]))
    out = re.sub(r"(?:\s*\[\[\w+\]\])+", cite, out)
    if re.search(r"\{\{|\[\[", out):
        errs.append(f"{name}: unfilled placeholder")
    if errs:
        fail(errs)
    body = f'''<section class="hero slim"><div class="wrap narrow">
<p class="eyebrow"><a href="/careers">{X.e("Careers")}</a> · {X.e("Guide")}</p>
<h1>{X.e(title)}</h1>
<p class="note">{X.e("Updated {date}", date=X.date(C["as_of"]))}</p>
</div></section>
<article class="band"><div class="wrap narrow prose">
{out}
{c.box(X.e(CHECK_NOTE, email=EMAIL))}
</div></article>'''
    return c.finish(body)


def article_page(C, d, slug, frag, title, desc, XS):
    h1 = title.split(" | ")[0]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
           "dateModified": C["as_of"], "inLanguage": "en", "mainEntityOfPage": mp.SITE + slug,
           "publisher": {"@type": "Organization", "name": "Paskle", "url": mp.SITE}}
    ld = [art, breadcrumbs([("Paskle", ""), ("Career map", "careers"), (h1, slug)])]
    return page(slug, title, desc, {code: article_body(C, frag, XS[code], h1) for code in LANGS}, d, ld)


def update_sitemap(C):
    p = os.path.join(ROOT, "sitemap.xml")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"\n\s*<url><loc>https://paskleapp\.com/careers/[^<]*</loc>.*?</url>", "", s)
    s = re.sub(r"(<loc>https://paskleapp\.com/(?:careers|cna-to-lpn-massachusetts)</loc><lastmod>)[^<]*", r"\g<1>" + C["as_of"], s)
    anchor = f"<loc>{mp.SITE}careers</loc><lastmod>{C['as_of']}</lastmod></url>"
    if anchor not in s:
        fail(["sitemap.xml: could not find the /careers entry to add job pages after"])
    add = "".join(f'\n  <url><loc>{mp.SITE}careers/{s}</loc><lastmod>{C["as_of"]}</lastmod></url>'
                  for s in [C["roles"][k]["slug"] for k in ORDER])
    open(p, "w", encoding="utf-8").write(s.replace(anchor, anchor + add, 1))


def main():
    C = json.load(open(DATA, encoding="utf-8"))
    errs = check(C)
    if errs:
        fail(errs)
    XS = load_langs()
    mp.main()                                   # homepage, exam pages, site.js (sets mp.VER)
    D = mp.load_data()
    d = mp.build_dict(D)
    out = {"careers.html": careers_page(C, d, XS),
}
    for slug, frag, title, desc in ARTICLES:
        out[slug + ".html"] = article_page(C, d, slug, frag, title, desc, XS)
    for k in ORDER:
        out[os.path.join(ROLE_DIR, C["roles"][k]["slug"] + ".html")] = role_page(C, d, k, XS)
    if Lang.missing:
        # Write the untranslated English text so it can be translated, and stop before publishing half-translated pages.
        os.makedirs(TR_DIR, exist_ok=True)
        with open(os.path.join(TR_DIR, "missing.json"), "w", encoding="utf-8") as f:
            json.dump({k: sorted(v) for k, v in Lang.missing.items()}, f, ensure_ascii=False, indent=1)
        fail([f"{code}: {len(v)} texts have no translation (listed in content/careers/tr/missing.json)" for code, v in Lang.missing.items()])
    mp_missing = os.path.join(TR_DIR, "missing.json")
    if os.path.exists(mp_missing):
        os.remove(mp_missing)
    os.makedirs(os.path.join(ROOT, ROLE_DIR), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, ROLE_DIR)):
        os.remove(os.path.join(ROOT, ROLE_DIR, f))
    for name, html in out.items():
        open(os.path.join(ROOT, name), "w", encoding="utf-8").write(html)
    update_sitemap(C)
    n = sum(1 for r in C["roles"].values() if r["tier"] == "dest")
    print(f"Career data OK: {len(C['sources'])} sources, {len(C['roles'])} jobs ({n} destinations), all text in "
          f"{', '.join(LANGS)}. Wrote careers.html, {len(ARTICLES)} article(s) and {len(ORDER)} career pages; sitemap updated.")


if __name__ == "__main__":
    main()
