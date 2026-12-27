#!/usr/bin/env python3
"""Build explanations_review.html: every lesson's explanation, by chapter."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_explanations as B

now = B.parse()
trial = [l for p in sorted(B.TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())]
line = {l["verses"][0]: l["line"] for l in trial} | {a: l["line"] for l in trial for a in l.get("also", [])}
show = {l["verses"][0]: l["show"] for l in trial if "show" in l}
text = {v["ref"]: v["text"] for p in (HERE.parent / "drafts/v4/input").glob("ch*_verses.json") for v in json.loads(p.read_text())}
LABEL = dict(worry="Worried", grief="Grieving", low="Feeling low", anger="Angry", conflict="Conflict with someone", guilt="Regretting something",
             worth="Hard on yourself", tired="Worn out", lost="Lost", alone="Lonely", restless="Restless", good="Something good")
items = [dict(ref="Any lesson", id="opener-" + n, line=LABEL[n], kind="General opening lines", text=t, notes=[], verses=[]) for n, t in B.OPENERS.items()]
for ref, b in now.items():
    c, r = show.get(ref, ref).split(":"); r = r.split("-")
    items.append(dict(ref=show.get(ref, ref), id=ref, line=line[ref], kind="Chapter " + c, text=b["explanation"], notes=[[LABEL[n], t] for n, t in b["connections"].items()],
                      verses=[f"{c}:{i}  " + text[f"{c}:{i}"] for i in range(int(r[0]), int(r[-1]) + 1)]))
print(len(items))
page = (HERE / "explanations_review.template.html").read_text()
(HERE / "explanations_review.html").write_text(page.replace("__DATA__", json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")))
