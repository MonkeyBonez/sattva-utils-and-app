#!/usr/bin/env python3
"""Score the held-out bake-off. Usage: python3 score.py"""
import collections, json, statistics as st
from pathlib import Path
R = Path(__file__).parent / "results"
rate = json.loads((R / "ratings.json").read_text())
rows = json.loads((R / "heldout.json").read_text())
g = lambda q, x: 2 if x in rate[q]["2"] else 1 if x in rate[q]["1"] else 0
agg = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    s = [g(r["id"], x) for x in r["ids"]] + [0] * (3 - len(r["ids"])); a = agg[r["variant"]]
    a["exp"].append(.5 * s[0] + .3 * s[1] + .2 * s[2])   # the app's 50/30/20 random pick
    a["off"].append(s.count(0) / 3); a["good"].append(s.count(2) / 3); a["t"].append(r["seconds"])
    a["ids"] += r["ids"]
print(f"{'approach':14}{'score/2':>8}{'helpful':>9}{'off-topic':>10}{'median s':>9}{'max s':>7}{'distinct lessons':>17}  most repeated")
for v, a in sorted(agg.items(), key=lambda x: -st.mean(x[1]["exp"])):
    c = collections.Counter(a["ids"]).most_common(1)[0]
    print(f"{v:14}{st.mean(a['exp']):8.2f}{st.mean(a['good']):9.0%}{st.mean(a['off']):10.0%}{st.median(a['t']):9.2f}{max(a['t']):7.2f}{len(set(a['ids'])):17}  #{c[0]} x{c[1]}")
