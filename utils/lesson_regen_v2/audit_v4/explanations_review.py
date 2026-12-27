#!/usr/bin/env python3
"""Build explanations_review.html: explanations that are new or changed since the audit commit."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_explanations as B

BASE = "de26152"
now = B.parse()
with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
    f.write(subprocess.check_output(["git", "show", f"{BASE}:./drafts/v4/explanations.txt"], text=True, cwd=HERE.parent)); f.flush()
    src, B.SRC = B.SRC, Path(f.name); old = B.parse(); B.SRC = src
trial = [l for p in sorted(B.TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())]
line = {l["verses"][0]: l["line"] for l in trial} | {a: l["line"] for l in trial for a in l.get("also", [])}
show = {l["verses"][0]: l["show"] for l in trial if "show" in l}
text = {v["ref"]: v["text"] for p in (HERE.parent / "drafts/v4/input").glob("ch*_verses.json") for v in json.loads(p.read_text())}
LABEL = dict(worry="Worried", grief="Grieving", low="Feeling low", anger="Hurt or angry", conflict="In a conflict", guilt="Regret", worth="Hard on themselves",
             tired="Worn out", lost="Looking for direction", alone="Lonely", restless="A habit or busy mind", good="Something good")
items = []
for ref, b in now.items():
    was = old.get(ref)
    kind = "New" if not was else "Changed" if was["explanation"] != b["explanation"] else ""
    notes = [[LABEL[n], t] for n, t in b["connections"].items() if not was or was["connections"].get(n) != t]
    if not kind and not notes: continue
    c, s = show.get(ref, ref).split(":"); s = s.split("-")
    items.append(dict(ref=show.get(ref, ref), id=ref, line=line[ref], kind=kind or "Only a note changed", text=b["explanation"], notes=notes,
                      verses=[f"{c}:{i}  " + text[f"{c}:{i}"] for i in range(int(s[0]), int(s[-1]) + 1)]))
items.sort(key=lambda i: ["New", "Changed", "Only a note changed"].index(i["kind"]))
from collections import Counter
print(len(items), Counter(i["kind"] for i in items))
page = (HERE / "explanations_review.template.html").read_text()
(HERE / "explanations_review.html").write_text(page.replace("__DATA__", json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")))
