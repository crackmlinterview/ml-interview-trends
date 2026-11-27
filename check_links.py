#!/usr/bin/env python3
"""Check that every crackmlinterview.com link in the Markdown files loads.
All non-question links are checked; question links are sampled (--all for all)."""
import random, re, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent
pat = re.compile(r"https://crackmlinterview\.com[^\s)\]>`|]*")
urls = {}
for p in ROOT.rglob("*.md"):
    if ".research" in p.parts:
        continue
    for u in pat.findall(p.read_text()):
        urls.setdefault(u.rstrip(".,"), set()).add(str(p.relative_to(ROOT)))
q = sorted(u for u in urls if "/problems/" in u and u.count("/") > 4)
co = sorted(u for u in urls if "/company/" in u)
other = sorted(u for u in urls if u not in set(q) and u not in set(co))
random.seed(1)
if "--all" in sys.argv:
    check = other + co + q
else:  # gentle by default: every guide/topic link, a sample of company and question links
    check = other + random.sample(co, min(12, len(co))) + random.sample(q, min(6, len(q)))

def get(u):
    time.sleep(1.0)
    try:
        return u, urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8.7.1"}), timeout=30).status
    except urllib.error.HTTPError as e:
        return u, e.code
    except Exception as e:
        return u, str(e)[:40]

bad = []
for u in check:
    u, s = get(u)
    if s != 200:
        bad.append((u, s, sorted(urls[u])[:2]))
        if s == 403:
            print("403: the site is rate-limiting this machine; stopping."); break
print(f"checked {len(check)} of {len(urls)} unique links ({len(co)} company, {len(q)} question); bad: {len(bad)}")
for b in bad:
    print(b)
sys.exit(1 if bad else 0)
