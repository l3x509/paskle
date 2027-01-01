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
ORDER = ["cna", "hha", "lpn", "rn", "rad", "mri", "sono", "cv", "rt", "dh", "surg", "phleb", "plumb", "elec", "truck"]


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
        if p:
            src = p.get("src", [])
            pubs = {S[i]["pub"] for i in src if i in S}
            if len(set(src)) < 2 or len(pubs) < 2:
                errs.append(f"{k}: pay needs two sources from two publishers")
            for i in src:
                if i in S and S[i]["kind"] != "wage":
                    errs.append(f"{k}: pay source {i} is not a wage source")
            for f in ("median", "p10", "p25", "p75"):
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
        for b in t["branches"]:
            if b not in R:
                errs.append(f"track {t['id']}: unknown branch {b}")
        if t["branches"]:
            refs(f"track {t['id']} branches", t["branch_src"])
        if t.get("pre"):
            refs(f"track {t['id']} first steps", t.get("pre_src"))
    for m in C["money"]:
        refs(f"money {m['name']}", m["src"])
    for k, f in C.get("figures", {}).items():
        refs(f"figure {k}", f["src"])
    return errs


class Cites:
    """Numbers sources in the order a page first cites them."""
    def __init__(self, S):
        self.S, self.order = S, []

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
        # a citation like [4,3] now reads [3,4]
        def sort_sup(m):
            links = re.findall(r'<a href="#src-(\d+)"[^>]*>\d+</a>', m.group(1))
            parts = dict(zip(links, re.findall(r'<a href="#src-\d+"[^>]*>\d+</a>', m.group(1))))
            return '<sup class="ref">[' + ",".join(parts[n] for n in sorted(parts, key=int)) + "]</sup>"
        html = re.sub(r'<sup class="ref">\[(.*?)\]</sup>', sort_sup, html)
        return html.replace("<!--SOURCES-->", self._box(), 1)

    def _box(self):
        """All sources, folded away until someone opens the box or clicks a citation."""
        lead = self.lead
        items = []
        for i, k in enumerate(self.order, 1):
            s = self.S[k]
            items.append(f'<li id="src-{i}"><a href="{esc(s["url"])}" rel="noopener">{esc(s["t"])}</a> <span class="pub">{esc(s["pub"])}. Checked {fmt_date(s["checked"])}.</span></li>')
        lead = f"<p>{lead}</p>" if lead else ""
        return (f'<details class="srcbox" id="sources"><summary>Sources ({len(items)})</summary>'
                f'{lead}<ol class="srcs">{"".join(items)}</ol></details>')


def fmt_date(iso):
    d = datetime.date.fromisoformat(iso)
    return d.strftime("%B ") + str(d.day) + d.strftime(", %Y")


def absolute(html):
    """Pages under /careers/ sit one folder down, so make the shared header's relative links absolute."""
    html = re.sub(r'(href|src)="\./', r'\1="/', html)
    return re.sub(r'(href|src)="(?!https?:|/|#|mailto:|data:)([^"]*)"', r'\1="/\2"', html)


def page(slug, title, desc, body, d, ld=None):
    head = mp.head(slug, title, desc, mp.SITE + slug)
    if ld:
        head = head.replace("</head>", "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld) + "</head>", 1)
    return head + mp.header(d) + "<main>\n" + body + "\n</main>\n" + mp.footer(d)


def breadcrumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": mp.SITE + u}
                                for i, (n, u) in enumerate(items, 1)]}


def ennote(d):
    return f'<p class="ennote" data-ennote hidden {mp.T(d,"en_only")}</p>'


def url(r):
    return "/careers/" + r["slug"]


def practice_link(code, label="Practice free", cls="mini"):
    return f' <a class="{cls}" data-app="{code}" href="/app?exam={code}">{label}</a>'


CHECK_NOTE = ("Pay comes from the Bureau of Labor Statistics' May 2025 survey for Massachusetts, and we only publish a figure "
              "when two separate sources show the same number. Duties, education and licensing rules come from the Bureau of "
              "Labor Statistics and Massachusetts agencies and laws. Spot a mistake? Email "
              '<a href="mailto:support@paskleapp.com">support@paskleapp.com</a>.')


# ---------- the career map ----------
def careers_page(C, d):
    S, R = C["sources"], C["roles"]
    c = Cites(S)
    dests = sorted([k for k, r in R.items() if r["tier"] == "dest"], key=lambda k: -R[k]["pay"]["median"])

    def pay(k, what="median"):
        return money(R[k]["pay"][what])

    def node(k, cls="node"):
        r = R[k]
        practice = practice_link(r["practice"]) if r.get("practice") else ""
        return (f'<li class="{cls}"><a class="nm" href="{url(r)}">{esc(r["name"])}</a>'
                f'<span class="pay">{pay(k)} <small>median</small></span>{c.sup(r["pay"]["src"])}{practice}</li>')

    tracks = []
    for t in C["tracks"]:
        lis = []
        for p in t.get("pre", []):
            pr = practice_link(p["practice"]) if p.get("practice") else ""
            if lis:
                lis.append('<li class="step short" aria-hidden="true"></li>')
            lis.append(f'<li class="node pre"><span class="nm">{esc(p["label"])}</span><span class="how">{esc(p["note"])}</span>{pr}</li>')
        if t.get("pre"):
            lis[-1] = lis[-1].replace("</li>", c.sup(t["pre_src"]) + "</li>")
            lis.append(f'<li class="step"><span class="how">{esc(R[t["start"]]["needs"])}{c.sup(R[t["start"]]["needs_src"])}</span></li>')
            lis.append(node(t["start"]))
        else:
            lis.append(node(t["start"], "node start"))
        for st in t["steps"]:
            lis.append(f'<li class="step"><span class="how">{esc(st["how"])}{c.sup(st["src"])}</span></li>')
            lis.append(node(st["to"], "node goal" if R[st["to"]]["tier"] == "dest" else "node"))
        br = ""
        if t["branches"]:
            chips = "".join(f'<a class="chip" href="{url(R[b])}">{esc(R[b]["name"])} <b>{pay(b)}</b></a>'
                            for b in sorted(t["branches"], key=lambda b: -R[b]["pay"]["median"]))
            br = f'<div class="branches"><p>{esc(t["branch_note"])}{c.sup(t["branch_src"])}</p><div class="chips">{chips}</div></div>'
        tracks.append(f'<article class="track" id="from-{t["id"]}"><h3>{esc(t["title"])}</h3><ol class="ladder">{"".join(lis)}</ol>{br}</article>')

    rows = []
    for k in dests:
        r = R[k]
        near = ' <span class="tag">near $80k</span>' if r.get("near") else ""
        rows.append(f'<tr><th scope="row"><a href="{url(r)}">{esc(r["name"])}</a>{near}</th><td class="num">{pay(k)}</td>'
                    f'<td class="num">{pay(k, "p10")}</td><td>{esc(r["edu"])}</td></tr>')
    table = ('<div class="tablewrap"><table class="paytable"><caption>Massachusetts pay, May 2025. Open a job for its full guide and sources.</caption>'
             '<thead><tr><th scope="col">Job</th><th scope="col">Median pay</th><th scope="col">Lowest-paid 10% earn under</th><th scope="col">Typical education to start</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table></div>')

    cards = []
    for k in dests + ["phleb", "truck", "cna", "hha"]:
        r = R[k]
        p = r["pay"]
        line = f'Median {money(p["median"])} · lowest-paid 10% under {money(p["p10"])}'
        if "p75" in p:
            line += f' · top quarter over {money(p["p75"])}'
        dl = [f'<dt>Pay in Massachusetts</dt><dd>{line}{c.sup(p["src"])}</dd>']
        if r.get("edu"):
            dl.append(f'<dt>Typical education</dt><dd>{esc(r["edu"])}{c.sup(r["edu_src"])}</dd>')
        if r.get("time"):
            dl.append(f'<dt>How long</dt><dd>{esc(r["time"])}{c.sup(r["time_src"])}</dd>')
        dl.append(f'<dt>What it takes</dt><dd>{esc(r["needs"])}{c.sup(r["needs_src"])}</dd>')
        cards.append(f'<article class="role" id="{k}"><h3><a href="{url(r)}">{esc(r["name"])}</a></h3><dl>{"".join(dl)}</dl>'
                     f'<p><a class="btn small ghost" href="{url(r)}">Full guide: duties, steps and pay</a></p></article>')

    money_cards = "".join(f'<div class="feat"><h3>{esc(m["name"])}</h3><p>{esc(m["text"])}{c.sup(m["src"])}</p></div>' for m in C["money"])
    as_of = fmt_date(C["as_of"])
    body = f'''<section class="hero slim"><div class="wrap">
<p class="eyebrow">Career map · Massachusetts</p>
<h1>Where a CNA, home health aide or driver's license can take you</h1>
<p class="lead">Real next steps toward jobs that pay about $80,000 to $110,000 a year in Massachusetts, and what each one takes. Every number links to its source.</p>
<p class="note">Pay: Bureau of Labor Statistics, May 2025 · Facts checked {as_of}</p>
{ennote(d)}
</div></section>

<section class="band"><div class="wrap">
<h2>Start where you are</h2>
<p class="muted">"Median" means half of the people in that job in Massachusetts earn more and half earn less.</p>
<div class="tracks">{"".join(tracks)}</div>
</div></section>

<section class="band alt" id="jobs"><div class="wrap">
<h2>Jobs paying about $80,000 or more</h2>
<p class="muted">Sorted by median pay. New workers usually start lower, closer to the lowest-paid 10%.</p>
{table}
</div></section>

<section class="band"><div class="wrap">
<h2>What each job takes</h2>
<div class="roles">{"".join(cards)}</div>
</div></section>

<section class="band alt" id="money"><div class="wrap">
<h2>Help paying for training</h2>
<div class="feats">{money_cards}</div>
<p class="more"><a href="/cna-to-lpn-massachusetts">Read the step-by-step guide: CNA to LPN in Massachusetts</a></p>
</div></section>

<section class="band" id="how-we-check"><div class="wrap narrow">
<h2>How we check these facts</h2>
<p>{CHECK_NOTE} We re-check every source at least once a year.</p>
<p class="muted">Paskle is an independent study tool. This map is general information, not career, legal or financial advice. Confirm details with schools and licensing boards before you enroll.</p>
{c.box()}
</div></section>'''
    title = "Career map: CNA, HHA and driver's permit to $80k+ jobs in Massachusetts | Paskle"
    desc = "Where a CNA, home health aide or driver's license can lead in Massachusetts: LPN, RN, respiratory therapist, X-ray and MRI tech, dental hygienist, plumber and more, with pay and requirements from official sources."
    ld = [breadcrumbs([("Paskle", ""), ("Career map", "careers")])]
    return page("careers", title, desc, c.finish(body), d, ld)


# ---------- one page per job ----------
def an(word):
    """'an' before a vowel sound: an LPN, an RN, an MRI technologist, an electrician."""
    return "an" if word[0].lower() in "aeiou" or word.split()[0] in ("LPN", "RN", "MRI") else "a"


def role_page(C, d, k):
    S, R = C["sources"], C["roles"]
    r, p = R[k], R[k]["pay"]
    c = Cites(S)
    name, short = r["name"], r["short"]
    art = an(short)
    plain = re.sub(r" \([^)]*\)", "", name)          # "Radiologic (X-ray) technologist" -> "Radiologic technologist"
    lower = plain if plain[1:2].isupper() else plain[0].lower() + plain[1:]   # keep "MRI", lower "Registered"

    facts = [f'<dt>Median pay</dt><dd>{money(p["median"])} a year{c.sup(p["src"])}</dd>',
             f'<dt>Lowest-paid 10% earn under</dt><dd>{money(p["p10"])}</dd>']
    if r.get("edu"):
        facts.append(f'<dt>Typical education</dt><dd>{esc(r["edu"])}{c.sup(r["edu_src"])}</dd>')
    if r.get("time"):
        facts.append(f'<dt>How long</dt><dd>{esc(r["time"])}{c.sup(r["time_src"])}</dd>')

    duties = "".join(f"<li>{esc(x)}</li>" for x in r["duties"])
    steps = "".join(f'<li>{esc(st["text"])}{c.sup(st["src"])}</li>' for st in r["steps"])

    rows = [("10th percentile", "p10"), ("25th percentile", "p25"), ("Median (50th)", "median"), ("75th percentile", "p75")]
    pay_rows = "".join(f'<tr><th scope="row">{lbl}</th><td class="num">{money(p[f])}</td></tr>' for lbl, f in rows if f in p)
    gap = ""
    cna = R["cna"]["pay"]["median"]
    if k not in ("cna", "hha") and p["median"] > cna:
        gap = (f' The median is {money(p["median"] - cna)} a year more than the median for nursing assistants '
               f'({money(cna)}){c.sup(R["cna"]["pay"]["src"])}.')

    came = [j for j in ORDER if k in R[j].get("next", [])]
    went = r.get("next", [])

    def job_links(ks):
        return "".join(f'<li><a href="{url(R[j])}">{esc(R[j]["name"])}</a> <span class="muted">{money(R[j]["pay"]["median"])} median</span></li>' for j in ks)

    paths = ""
    if came or went:
        paths = '<h2>Paths to and from this job</h2><div class="pathcols">'
        if came:
            paths += f'<div><h3>Jobs that lead here</h3><ul class="joblist">{job_links(came)}</ul></div>'
        if went:
            paths += f'<div><h3>Where this job can lead</h3><ul class="joblist">{job_links(went)}</ul></div>'
        paths += "</div>"

    related = [j for j in ORDER if j != k and R[j]["group"] == r["group"] and j not in came and j not in went]
    more = [j for j in sorted(ORDER, key=lambda j: -R[j]["pay"]["median"])
            if j != k and j not in related and j not in came and j not in went and R[j]["tier"] == "dest"][:4]
    related_html = f'<h2>Related careers</h2><ul class="joblist cols">{job_links(related + more)}</ul><p class="more"><a href="/careers">See the full career map</a></p>'

    cta = ""
    if r.get("practice"):
        cta = (f'<div class="callout"><p><strong>Getting ready for the exam?</strong> Paskle has free {esc(short)} practice questions in Kreyòl, French, Spanish and English.</p>'
               f'<p>{practice_link(r["practice"], "Start free practice", "btn").strip()}</p></div>')
    elif k == "truck":
        cta = ('<div class="callout"><p><strong>Starting with your learner\'s permit?</strong> Practice the Massachusetts permit test free on Paskle in Kreyòl, French, Spanish and English.</p>'
               f'<p>{practice_link("permit", "Start permit practice", "btn").strip()}</p></div>')
    guide = ""
    if r.get("guide"):
        gtitle = next(a[2] for a in ARTICLES if a[0] == r["guide"]).split(" | ")[0]
        guide = f'<p class="more">Step-by-step guide: <a href="/{r["guide"]}">{esc(gtitle)}</a></p>'
    money_html = ""
    if r["group"] in ("nursing", "imaging", "health") and k not in ("cna", "hha"):
        money_html = "<h2>Help paying for training</h2>" + "".join(
            f'<h3>{esc(m["name"])}</h3><p>{esc(m["text"])}{c.sup(m["src"])}</p>' for m in C["money"]
            if "Career Ladder" not in m["name"] or k == "lpn")

    near = ""
    if r.get("near"):
        near = f' That is just under $80,000, but the top quarter earn over {money(p["p75"])}.'
    seo = r.get("seo", lower)            # full job name people search for, e.g. "registered nurse"
    h1 = f"How to become {an(seo)} {seo} in Massachusetts"
    intro = (f'The median {esc(lower)} in Massachusetts earns {money(p["median"])} a year.{near} '
             f'Here is what the job involves and the steps to get there.')

    body = f'''<section class="hero slim"><div class="wrap narrow">
<p class="eyebrow"><a href="/careers">Career map</a> · {esc(C["groups"][r["group"]])}</p>
<h1>{esc(h1)}</h1>
<p class="lead">{intro}</p>
<p class="note">Pay: Bureau of Labor Statistics, May 2025 · Facts checked {fmt_date(C["as_of"])}</p>
{ennote(d)}
</div></section>
<article class="band"><div class="wrap narrow prose">
<div class="glance"><h2>{esc(plain)} at a glance</h2><dl>{"".join(facts)}</dl></div>

<h2>What {art} {esc(short)} does</h2>
<p>{esc(r["what"])}{c.sup(r["about_src"])}</p>
<h3>Main duties</h3>
<ul class="duties">{duties}</ul>
<h3>Where they work</h3>
<p>{esc(r["where"])}{c.sup(r["about_src"])}</p>

<h2>How to become {art} {esc(short)} in Massachusetts</h2>
<ol class="steps">{steps}</ol>
{guide}

<h2>{esc(plain)} pay in Massachusetts</h2>
<p>Yearly wages across the state from the Bureau of Labor Statistics survey of May 2025{c.sup(p["src"])}.{gap}</p>
<div class="tablewrap fit"><table class="paytable mini"><tbody>{pay_rows}</tbody></table></div>
<p class="muted">A percentile tells you how many people earn less: 10% of workers earn under the 10th percentile, and 75% earn under the 75th. New workers usually start in the lower range.</p>

{money_html}
{paths}
{cta}
{related_html}

<p class="muted">Paskle is an independent study tool. This page is general information, not career, legal or financial advice. Rules and pay change, so confirm details with schools and licensing boards before you enroll.</p>
{c.box(CHECK_NOTE)}
</div></article>'''
    title = f"{h1} | Paskle"
    desc = (f"{plain} in Massachusetts: median pay {money(p['median'])} a year (BLS, May 2025), what the job involves, "
            f"and the training, exams and license you need. Sources cited.")
    dist = {"@type": "MonetaryAmountDistribution", "name": "base", "currency": "USD", "duration": "P1Y",
            "percentile10": p["p10"], "median": p["median"]}
    for f, key in (("p25", "percentile25"), ("p75", "percentile75")):
        if f in p:
            dist[key] = p[f]
    occ = {"@context": "https://schema.org", "@type": "Occupation", "name": name, "description": r["what"],
           "occupationLocation": [{"@type": "State", "name": "Massachusetts"}], "estimatedSalary": [dist],
           "mainEntityOfPage": mp.SITE + "careers/" + r["slug"], "dateModified": C["as_of"],
           "responsibilities": "; ".join(r["duties"])}
    if r.get("edu"):
        occ["educationRequirements"] = r["edu"]
    ld = [occ, breadcrumbs([("Paskle", ""), ("Career map", "careers"), (name, "careers/" + r["slug"])])]
    return absolute(page("careers/" + r["slug"], title, desc, c.finish(body), d, ld))


# ---------- articles ----------
def article_page(C, d, slug, frag, title, desc):
    S, R = C["sources"], C["roles"]
    c = Cites(S)
    src = open(os.path.join(ROOT, "content", "careers", frag), encoding="utf-8").read()
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S).strip()
    errs = []
    if re.search(r"\$\s?\d", src):
        errs.append(f"{frag}: typed dollar figure; use {{{{pay:...}}}} or {{{{fig:...}}}}")

    def pay(m):
        role, field = m.group(1), m.group(2)
        try:
            return money(R[role]["pay"][field])
        except KeyError:
            errs.append(f"{frag}: unknown pay {role}.{field}")
            return "?"

    def fig(m):
        f = C.get("figures", {}).get(m.group(1))
        if not f:
            errs.append(f"{frag}: unknown figure {m.group(1)}")
            return "?"
        return f["value"]

    def cite(m):
        ids = re.findall(r"\[\[(\w+)\]\]", m.group(0))
        for i in ids:
            if i not in S:
                errs.append(f"{frag}: unknown source {i}")
                return ""
        return c.sup(ids)

    def job(m):
        k = m.group(1)
        if k not in R:
            errs.append(f"{frag}: unknown job {k}")
            return "?"
        return url(R[k])

    out = re.sub(r"\{\{pay:(\w+)\.(\w+)\}\}", pay, src)
    out = re.sub(r"\{\{fig:(\w+)\}\}", fig, out)
    out = re.sub(r"\{\{job:(\w+)\}\}", job, out)
    out = out.replace("{{as_of}}", fmt_date(C["as_of"]))
    out = re.sub(r"(?:\s*\[\[\w+\]\])+", cite, out)
    if re.search(r"\{\{|\[\[", out):
        errs.append(f"{frag}: unfilled placeholder")
    if errs:
        fail(errs)
    h1 = title.split(" | ")[0]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
           "dateModified": C["as_of"], "inLanguage": "en", "mainEntityOfPage": mp.SITE + slug,
           "publisher": {"@type": "Organization", "name": "Paskle", "url": mp.SITE}}
    body = f'''<section class="hero slim"><div class="wrap narrow">
<p class="eyebrow"><a href="/careers">Career map</a> · Guide</p>
<h1>{esc(h1)}</h1>
<p class="note">Updated {fmt_date(C["as_of"])}</p>
{ennote(d)}
</div></section>
<article class="band"><div class="wrap narrow prose">
{out}
{c.box(CHECK_NOTE)}
</div></article>'''
    ld = [art, breadcrumbs([("Paskle", ""), ("Career map", "careers"), (h1, slug)])]
    return page(slug, title, desc, c.finish(body), d, ld)


def update_sitemap(C):
    p = os.path.join(ROOT, "sitemap.xml")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"\n\s*<url><loc>https://paskleapp\.com/careers/[^<]*</loc>.*?</url>", "", s)
    s = re.sub(r"(<loc>https://paskleapp\.com/(?:careers|cna-to-lpn-massachusetts)</loc><lastmod>)[^<]*", r"\g<1>" + C["as_of"], s)
    anchor = f"<loc>{mp.SITE}careers</loc><lastmod>{C['as_of']}</lastmod></url>"
    if anchor not in s:
        fail(["sitemap.xml: could not find the /careers entry to add job pages after"])
    add = "".join(f'\n  <url><loc>{mp.SITE}careers/{C["roles"][k]["slug"]}</loc><lastmod>{C["as_of"]}</lastmod></url>' for k in ORDER)
    open(p, "w", encoding="utf-8").write(s.replace(anchor, anchor + add, 1))


def main():
    C = json.load(open(DATA, encoding="utf-8"))
    errs = check(C)
    if errs:
        fail(errs)
    mp.main()                                   # homepage, exam pages, site.js (sets mp.VER)
    D = mp.load_data()
    d = mp.build_dict(D)
    open(os.path.join(ROOT, "careers.html"), "w", encoding="utf-8").write(careers_page(C, d))
    written = ["careers.html"]
    for slug, frag, title, desc in ARTICLES:
        open(os.path.join(ROOT, slug + ".html"), "w", encoding="utf-8").write(article_page(C, d, slug, frag, title, desc))
        written.append(slug + ".html")
    os.makedirs(os.path.join(ROOT, ROLE_DIR), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, ROLE_DIR)):
        os.remove(os.path.join(ROOT, ROLE_DIR, f))
    for k in ORDER:
        open(os.path.join(ROOT, ROLE_DIR, C["roles"][k]["slug"] + ".html"), "w", encoding="utf-8").write(role_page(C, d, k))
    update_sitemap(C)
    n = sum(1 for r in C["roles"].values() if r["tier"] == "dest")
    print(f"Career data OK: {len(C['sources'])} sources, {len(C['roles'])} jobs ({n} destinations). Wrote",
          ", ".join(written), f"and {len(ORDER)} career pages in {ROLE_DIR}/; sitemap updated.")


if __name__ == "__main__":
    main()
