#!/usr/bin/env python3
"""Check the career data and build the career pages: /careers (the career map) and the articles.

The facts live in content/careers/careers.json; article text lives in content/careers/*.html with
placeholders, so every pay figure on the site comes from one checked place. This tool refuses to build
if a fact breaks the research rules:
  * every pay figure cites at least two sources from two different publishers (same BLS release);
  * every requirement cites an official source (BLS, a Massachusetts agency, a law) or two sources;
  * destinations pay at least $80,000 (or are marked "near" and the top quarter earns $100,000+);
  * no source was checked more than a year before the data's as-of date;
  * articles contain no typed dollar figures and no unknown placeholders or sources.

It also runs tools/make_pages.py first, so the homepage, exam pages and site.js stay in step.
Run:  python3 tools/make_careers.py"""
import datetime, html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_pages as mp  # noqa: E402

ROOT = mp.ROOT
DATA = os.path.join(ROOT, "content", "careers", "careers.json")
ARTICLES = [  # (page file and URL, source fragment, title, description)
    ("cna-to-lpn-massachusetts", "cna-to-lpn.html",
     "CNA to LPN in Massachusetts: steps, pay and help paying for school | Paskle",
     "How a Massachusetts CNA becomes an LPN: Board-approved programs, the NCLEX-PN, free community college through MassEducate, the Career Ladder Program, and what LPNs earn."),
]
esc = mp.esc
PHRASE_RANGE = (79000, 111000)   # the homepage says "about $80,000 to $110,000": keep the data inside it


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

    def list(self):
        items = []
        for i, k in enumerate(self.order, 1):
            s = self.S[k]
            items.append(f'<li id="src-{i}"><a href="{esc(s["url"])}" rel="noopener">{esc(s["t"])}</a> <span class="pub">{esc(s["pub"])}. Checked {fmt_date(s["checked"])}.</span></li>')
        return '<ol class="srcs">' + "".join(items) + "</ol>"


def fmt_date(iso):
    d = datetime.date.fromisoformat(iso)
    return d.strftime("%B ") + str(d.day) + d.strftime(", %Y")


def page(slug, title, desc, body, d):
    return mp.head(slug, title, desc, mp.SITE + slug) + mp.header(d) + "<main>\n" + body + "\n</main>\n" + mp.footer(d)


def ennote(d):
    return f'<p class="ennote" data-ennote hidden {mp.T(d,"en_only")}</p>'


def careers_page(C, d):
    S, R = C["sources"], C["roles"]
    c = Cites(S)
    dests = sorted([k for k, r in R.items() if r["tier"] == "dest"], key=lambda k: -R[k]["pay"]["median"])

    def pay(k, what="median"):
        return money(R[k]["pay"][what])

    def node(k, cls="node"):
        r = R[k]
        practice = f' <a class="mini" data-app="{r["practice"]}" href="/app?exam={r["practice"]}">Practice free</a>' if r.get("practice") else ""
        return (f'<li class="{cls}"><a class="nm" href="#{k}">{esc(r["name"])}</a>'
                f'<span class="pay">{pay(k)} <small>median</small></span>{c.sup(r["pay"]["src"])}{practice}</li>')

    tracks = []
    for t in C["tracks"]:
        lis = []
        for p in t.get("pre", []):
            pr = f' <a class="mini" data-app="{p["practice"]}" href="/app?exam={p["practice"]}">Practice free</a>' if p.get("practice") else ""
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
            chips = "".join(f'<a class="chip" href="#{b}">{esc(R[b]["name"])} <b>{pay(b)}</b></a>' for b in sorted(t["branches"], key=lambda b: -R[b]["pay"]["median"]))
            br = f'<div class="branches"><p>{esc(t["branch_note"])}{c.sup(t["branch_src"])}</p><div class="chips">{chips}</div></div>'
        tracks.append(f'<article class="track" id="from-{t["id"]}"><h3>{esc(t["title"])}</h3><ol class="ladder">{"".join(lis)}</ol>{br}</article>')

    rows = []
    for k in dests:
        r = R[k]
        near = ' <span class="tag">near $80k</span>' if r.get("near") else ""
        rows.append(f'<tr><th scope="row"><a href="#{k}">{esc(r["name"])}</a>{near}</th><td class="num">{pay(k)}</td>'
                    f'<td class="num">{pay(k, "p10")}</td><td>{esc(r["edu"])}</td></tr>')
    table = ('<div class="tablewrap"><table class="paytable"><caption>Massachusetts pay, May 2025. Each job\'s sources are on its card below.</caption>'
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
        practice = f'<p><a class="btn small" data-app="{r["practice"]}" href="/app?exam={r["practice"]}">Practice for this free</a></p>' if r.get("practice") else ""
        cards.append(f'<article class="role" id="{k}"><h3>{esc(r["name"])}</h3><dl>{"".join(dl)}</dl>{practice}</article>')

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
<p class="more"><a href="cna-to-lpn-massachusetts">Read the step-by-step guide: CNA to LPN in Massachusetts</a></p>
</div></section>

<section class="band" id="sources"><div class="wrap narrow">
<h2>How we check these facts</h2>
<p>Pay comes from the Bureau of Labor Statistics' May 2025 survey for Massachusetts, and we only publish a figure when two separate sources show the same number. Education and licensing rules come from the Bureau of Labor Statistics and Massachusetts agencies and laws. We re-check every source at least once a year. Spot a mistake? Email <a href="mailto:support@paskleapp.com">support@paskleapp.com</a>.</p>
<p class="muted">Paskle is an independent study tool. This map is general information, not career, legal or financial advice. Confirm details with schools and licensing boards before you enroll.</p>
<h3>Sources</h3>
{c.list()}
</div></section>'''
    title = "Career map: CNA, HHA and driver's permit to $80k+ jobs in Massachusetts | Paskle"
    desc = "Where a CNA, home health aide or driver's license can lead in Massachusetts: LPN, RN, respiratory therapist, X-ray and MRI tech, dental hygienist, plumber and more, with pay and requirements from official sources."
    return page("careers", title, desc, body, d)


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

    out = re.sub(r"\{\{pay:(\w+)\.(\w+)\}\}", pay, src)
    out = re.sub(r"\{\{fig:(\w+)\}\}", fig, out)
    out = out.replace("{{as_of}}", fmt_date(C["as_of"]))
    out = re.sub(r"(?:\s*\[\[\w+\]\])+", cite, out)
    if re.search(r"\{\{|\[\[", out):
        errs.append(f"{frag}: unfilled placeholder")
    if errs:
        fail(errs)
    h1 = title.split(" | ")[0]
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
                     "dateModified": C["as_of"], "inLanguage": "en", "mainEntityOfPage": mp.SITE + slug,
                     "publisher": {"@type": "Organization", "name": "Paskle", "url": mp.SITE}}, ensure_ascii=False)
    body = f'''<script type="application/ld+json">{ld}</script>
<section class="hero slim"><div class="wrap narrow">
<p class="eyebrow"><a href="careers">Career map</a> · Guide</p>
<h1>{esc(h1)}</h1>
<p class="note">Updated {fmt_date(C["as_of"])}</p>
{ennote(d)}
</div></section>
<article class="band"><div class="wrap narrow prose">
{out}
<h2>Sources</h2>
{c.list()}
</div></article>'''
    return page(slug, title, desc, body, d)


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
    n = sum(1 for r in C["roles"].values() if r["tier"] == "dest")
    print(f"Career data OK: {len(C['sources'])} sources, {len(C['roles'])} jobs ({n} destinations). Wrote", ", ".join(written))


if __name__ == "__main__":
    main()
