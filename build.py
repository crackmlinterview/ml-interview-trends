#!/usr/bin/env python3
"""Build this repo's Markdown from public data.

Reads the question bank through the public (anon) API, so it can only see what
any visitor of crackmlinterview.com can see: titles, companies, category,
difficulty and dates. Question bodies and solutions are never read.

Env: SUPABASE_URL, SUPABASE_ANON_KEY. Standard library only.
Weeks run Monday to Sunday, Pacific time, as on crackmlinterview.com/new.
"""
import json
import os
import re
import urllib.request
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SITE = "https://crackmlinterview.com"
PT = ZoneInfo("America/Los_Angeles")
ROOT = Path(__file__).resolve().parent
CHART_WEEKS = 12
MIN_COMPANY = 3  # a company page needs at least this many questions

TYPES = [
    ("coding", "Coding", ["Coding & Leetcode-style Questions"]),
    ("system-design", "System Design", ["System Design for ML"]),
    ("machine-learning", "Machine Learning", [
        "ML Fundamentals & Algorithms", "LLMs & Prompt Engineering", "Deep Learning & Architectures",
        "MLOps & Deployment", "Research & Paper Understanding", "Reinforcement Learning", "NLP (non-LLM)"]),
    ("behavioral", "Behavioral", ["Behavioral"]),
    ("mobile", "Mobile Engineering", ["Mobile Engineering (Android/iOS)"]),
]
TYPE_OF = {c: label for _, label, cats in TYPES for c in cats}


def company_slug(s: str) -> str:  # = toSlug in the site's lib/seo/companyData.ts
    return re.sub(r"^-|-$", "", re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())))


def title_slug(t: str) -> str:  # = createSEOSlug in the site's lib/seoUtils.ts
    s = re.sub(r"[^a-z0-9\s-]", "", t.lower())
    s = re.sub(r"-+", "-", re.sub(r"\s+", "-", s))
    return s.strip()[:60]


def q_url(q) -> str:
    return f"{SITE}/problems/{q['id']}/{title_slug(q['title'])}"


def fetch_questions():
    url, key = os.environ["SUPABASE_URL"].rstrip("/"), os.environ["SUPABASE_ANON_KEY"]
    rows, page = [], 1000
    while True:
        req = urllib.request.Request(
            f"{url}/rest/v1/questions?select=id,title,companies,category,difficulty,created_at,last_reported_at"
            f"&status=eq.approved&order=created_at.desc,id.asc&offset={len(rows)}&limit={page}",
            headers={"apikey": key, "Authorization": f"Bearer {key}", "Accept-Profile": "public"})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch = json.load(r)
        rows += batch
        if len(batch) < page:
            return rows


def pt_day(iso: str) -> date:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PT).date()


def monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def companies_of(q):
    seen, out = set(), []
    for c in q.get("companies") or []:
        c = (c or "").strip()
        s = company_slug(c)
        if s and s not in seen:
            seen.add(s)
            out.append((c, s))
    return out


def stars(d):
    n = min(5, max(1, round(d or 3)))
    return "★" * n + "☆" * (5 - n)


def bar(n, mx, width=24):
    return "█" * max(1 if n else 0, round(n / mx * width)) if mx else ""


def build(rows, today: date):
    this_mon = monday(today)
    weeks = [this_mon - timedelta(weeks=i) for i in range(CHART_WEEKS - 1, -1, -1)]
    per_week = Counter(monday(pt_day(q["created_at"])) for q in rows)
    last30 = [q for q in rows if pt_day(q["created_at"]) >= today - timedelta(days=29)]
    type_mix = Counter(TYPE_OF.get(q["category"], "Other") for q in last30)
    co30 = Counter()
    names = {}
    for q in last30:
        for name, slug in companies_of(q):
            co30[slug] += 1
            names.setdefault(slug, name)

    by_company = defaultdict(list)
    for q in rows:
        for name, slug in companies_of(q):
            by_company[slug].append(q)
            names.setdefault(slug, name)
    big = {s: qs for s, qs in by_company.items() if len(qs) >= MIN_COMPANY}

    # weekly history, all weeks
    hist = Counter(monday(pt_day(q["created_at"])) for q in rows)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "weekly.csv", "w") as f:
        f.write("week_start,questions_added\n")
        w, first = this_mon, min(hist) if hist else this_mon
        while w >= first:
            f.write(f"{w},{hist.get(w, 0)}\n")
            w -= timedelta(weeks=1)

    # company pages
    cdir = ROOT / "companies"
    cdir.mkdir(exist_ok=True)
    for old in cdir.glob("*.md"):
        old.unlink()
    for slug, qs in big.items():
        qs = sorted(qs, key=lambda q: (q.get("last_reported_at") or q["created_at"], q["id"]), reverse=True)
        tmix = Counter(TYPE_OF.get(q["category"], "Other") for q in qs)
        lines = [
            f"# {names[slug]} interview questions",
            "",
            f"{len(qs)} questions reported from {names[slug]} interviews, newest report first. "
            f"Mix: " + ", ".join(f"{t} {n}" for t, n in tmix.most_common()) + ".",
            "",
            f"Full list with filters: [{names[slug]} on Crack ML Interview]({SITE}/company/{slug})",
            "",
            "| Question | Type | Difficulty | Last reported |",
            "|---|---|---|---|",
        ]
        for q in qs:
            when = pt_day(q.get("last_reported_at") or q["created_at"]).strftime("%Y-%m")
            t = q["title"].replace("|", "\\|")
            lines.append(f"| [{t}]({q_url(q)}) | {TYPE_OF.get(q['category'], 'Other')} | {stars(q['difficulty'])} | {when} |")
        (cdir / f"{slug}.md").write_text("\n".join(lines) + "\n")

    # README
    mx = max([per_week.get(w, 0) for w in weeks] + [1])
    top_all = sorted(big, key=lambda s: (-len(big[s]), names[s].lower()))
    L = [
        "# ML Interview Trends",
        "",
        "What machine learning, AI and software engineering interviews are asking right now, counted week by week "
        "from real interview reports. The reports come from two places: questions people upload after their own "
        f"interviews, and interview posts on 1Point3Acres and other forums. Each one is rebuilt into a full problem on [Crack ML Interview]({SITE}).",
        "",
        f"_Updated {today.isoformat()} (weekly, Monday to Sunday, Pacific time). {len(rows):,} questions in the bank._",
        "",
        "## Questions added per week",
        "",
        "| Week of | Added | |",
        "|---|---:|---|",
    ]
    for w in reversed(weeks):
        n = per_week.get(w, 0)
        label = f"{w:%b %d}" + (" (this week)" if w == this_mon else "")
        L.append(f"| {label} | {n} | `{bar(n, mx)}` |")
    L += ["", f"Full history: [data/weekly.csv](data/weekly.csv). Day-level detail: [{SITE}/new]({SITE}/new).", "",
          "## Last 30 days", "", f"{len(last30):,} new questions from {len(co30):,} companies.", "",
          "**By interview type**", "", "| Type | Questions | Share |", "|---|---:|---:|"]
    for t, n in type_mix.most_common():
        L.append(f"| {t} | {n} | {round(100 * n / max(1, len(last30)))}% |")
    L += ["", "**Companies with the most new questions**", "", "| Company | New questions |", "|---|---:|"]
    for s, n in sorted(co30.items(), key=lambda x: (-x[1], names[x[0]].lower()))[:15]:
        link = f"[{names[s]}](companies/{s}.md)" if s in big else names[s]
        L.append(f"| {link} | {n} |")
    L += ["", "## Forward Deployed Engineer (FDE) interviews", "",
          "What each FDE round tests, with common questions answered: [fde/](fde/README.md).", "",
          "## Questions by company", "",
          f"Companies with at least {MIN_COMPANY} reported questions, most questions first:", ""]
    L.append(" · ".join(f"[{names[s]}](companies/{s}.md) ({len(big[s])})" for s in top_all))
    L += ["", "## About the data", "",
          "- Counts are of questions added to the bank, by the Pacific week they were added.",
          "- \"Last reported\" is the date of the newest interview report of that question.",
          "- Question text and solutions live on the site; this repo lists titles and links only.",
          "- This repo updates itself every week. Corrections and suggestions: open an issue.", ""]
    (ROOT / "README.md").write_text("\n".join(L))
    return len(big)


def fde_pages():
    rounds = json.loads((ROOT / "data" / "fde_free.json").read_text())
    d = ROOT / "fde"
    d.mkdir(exist_ok=True)

    def blocks(bs):
        out = []
        for b in bs:
            if b["kind"] == "p":
                out += [b["text"], ""]
            elif b["kind"] == "list":
                out += [f"- {i}" for i in b["items"]] + [""]
            elif b["kind"] == "callout":
                out += [f"> **{b['label']}:** {b['text']}", ""]
            elif b["kind"] == "qa":
                for it in b["items"]:
                    out += [f"**{it['q']}**", "", it["a"], ""]
        return out

    idx = ["# Forward Deployed Engineer (FDE) interview rounds", "",
           "A typical FDE loop, round by round: what each one tests and the questions candidates ask most. "
           f"Full guides with worked examples: [{SITE}/fde]({SITE}/fde).", ""]
    for r in rounds:
        idx.append(f"- [{r['name']}]({r['slug']}.md): {r['blurb']}")
        L = [f"# FDE {r['name'].lower()}", "", f"_Reviewed {r['updated']}._", "", "**In short:** " + r["tldr"], ""]
        for s in r["sections"]:
            L += [f"## {s['title']}", ""] + blocks(s["blocks"])
        L += ["## FAQ", ""]
        for f in r["faq"]:
            L += [f"**{f['q']}**", "", f["a"], ""]
        L += [f"Full guide, with a worked example, follow-ups and scoring: [{SITE}/fde/{r['slug']}]({SITE}/fde/{r['slug']})", ""]
        (d / f"{r['slug']}.md").write_text("\n".join(L))
    (d / "README.md").write_text("\n".join(idx) + "\n")
    return len(rounds)


if __name__ == "__main__":
    rows = fetch_questions()
    today = datetime.now(PT).date()
    n_co = build(rows, today)
    n_fde = fde_pages()
    print(f"{len(rows)} questions, {n_co} company pages, {n_fde} FDE pages")
