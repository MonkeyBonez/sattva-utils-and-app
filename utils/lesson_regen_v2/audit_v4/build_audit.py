#!/usr/bin/env python3
"""Check audit_data.py against the lesson files and build audit.html (choices autosave; Export saves JSON).

A record of the lessons as they were on Dec 26 2026. The answers (audit_answers.json) have since been
applied to the drafts, so this no longer runs against them; round2.py is the follow-up."""
import collections, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGEN = HERE.parent
sys.path.insert(0, str(REGEN)); sys.path.insert(0, str(HERE))
from build_explanations import parse, TRIAL
import audit_data as D

ROOT = REGEN.parents[1]
lessons = {l["verses"][0]: l["line"] for p in sorted(TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())}
notes = parse()
added = {a[0]: a[1] for a in D.ADD}
liked = {r["reference"] for n in (1, 2) for r in json.loads((TRIAL / f"feedback_set{n}.json").read_text())["results"] if r["choice"] == "like"}


def verses(ref):
    c, r = ref.split(":"); a = r.split("-")
    return {(int(c), v) for v in range(int(a[0]), int(a[-1]) + 1)}


text = {}
for p in (REGEN / "drafts/v4/input").glob("ch*_verses.json"):
    for v in json.loads(p.read_text()):
        c, n = v["ref"].split(":"); text[int(c), int(n)] = v["text"]
passage = lambda ref: [[f"{c}:{n}", text[c, n]] for c, n in sorted(verses(ref))]

old = []
for name, path in [("In the app now", "utils/Scripts/outputs/Final V2/finalClusters_V2.json"),
                   ("V3", "utils/lesson_regen_v2/drafts/finalClusters_V3_staged.json")]:
    for x in json.loads((ROOT / path).read_text()):
        old.append((name, x["text"], x["verses"]))


def olds(ref):
    v, seen, out = verses(ref), set(), []
    for name, line, refs in old:
        if line not in seen and any(verses(r) & v for r in refs):
            seen.add(line); out.append([name, line])
    return out


for group in (D.REWORD, D.REMOVE, D.WORDING, D.FIXES):
    for row in group: assert row[0] in lessons, row
for r in D.REMOVE: assert r[1] in lessons, r
for ref, need, kind, line in D.FIXES:
    assert need == "main" or need in notes[ref]["connections"], (ref, need)
for t in [a[1] for a in D.ADD] + [r[1] for r in D.REWORD + D.WORDING] + [a[6] for a in D.ADD] + [f[3] for f in D.FIXES]:
    assert "—" not in t, t

NEEDS = {"Joyful": "good", "Powerful": "good", "Peaceful": "good"}


def rows(block, typed=False):
    for line in block.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        name, refs, grade, comment = (parts[0], parts[2], parts[3], parts[4]) if typed else parts
        out = []
        for r in refs.split():
            new = r.startswith("+"); r = r.lstrip("+")
            out.append([r, added[r] if new else lessons[r], new])
        assert (grade == "gap") <= any(x[2] for x in out), name
        if grade == "good":
            assert not out[0][2] and out[0][0] in notes, name
            if name.split(" > ")[0] in NEEDS: assert "good" in notes[out[0][0]]["connections"], (name, out[0])
        yield {"name": name, "need": parts[1] if typed else "", "lessons": out, "grade": grade, "comment": comment}


feelings, typed = list(rows(D.FEELINGS)), list(rows(D.TYPED, True))
wheel = [f for f in feelings if not f["name"].startswith("Color")]
assert len(wheel) == 72, len(wheel)

decisions = []
for ref, line, tier, why, who, was, draft in D.ADD:
    decisions.append(dict(id="add " + ref, group="Add" if tier == "strong" else "Could add", ref=ref, line=line, why=why, who=who, old=was, draft=draft, yes="Add it", no="Leave out"))
for ref, line, why in D.REWORD:
    decisions.append(dict(id="reword " + ref, group="Reword", ref=ref, line=line, now=lessons[ref], why=why, yes="Use the new line", no="Keep the current line"))
for ref, line, why in D.WORDING:
    decisions.append(dict(id="wording " + ref, group="Older wording", ref=ref, line=line, now=lessons[ref], why=why, yes="Use this line", no="Keep the current line"))
for ref, keep, why in D.REMOVE:
    decisions.append(dict(id="remove " + ref, group="Remove as a repeat", ref=ref, line=lessons[ref], keep=[keep, lessons[keep]], why=why, yes="Remove it", no="Keep both"))
for d in decisions: d["verses"] = passage(d["ref"])

flag = {r[0]: "Reword" for r in D.REWORD} | {r[0]: "Repeat" for r in D.REMOVE} | {r[0]: "Good; older wording to consider" for r in D.WORDING}
table = [dict(ref=r, line=l, verdict=flag.get(r, "Good"), liked=r in liked, notes=len(notes[r]["connections"]) if r in notes else 0, olds=olds(r)) for r, l in lessons.items()]
fixes = [dict(ref=r, lesson=lessons[r], need=n, kind=D.FIX_LABEL[k], now=notes[r]["explanation"] if n == "main" else notes[r]["connections"][n], new=t) for r, n, k, t in D.FIXES]
covered = set().union(*map(verses, lessons))
uncovered = [[n, l, r] for n, l, r in old if not any(verses(x) & covered for x in r)]
data = dict(left=[list(x) for x in D.LEFT_OUT], decisions=decisions, feelings=feelings, typed=typed, lessons=table, fixes=fixes,
            missing=[[r, l] for r, l in lessons.items() if r not in notes])
grades = collections.Counter(f["grade"] for f in wheel)
stats = dict(lessons=len(lessons), good=sum(t["verdict"].startswith("Good") for t in table), wheel=dict(grades),
             colors=dict(collections.Counter(f["grade"] for f in feelings if f["name"].startswith("Color"))),
             typed=dict(collections.Counter(f["grade"] for f in typed)), decisions=len(decisions), fixes=len(fixes),
             notes=sum(len(n["connections"]) for n in notes.values()), missing=len(data["missing"]),
             fix_kinds=dict(collections.Counter(f["kind"] for f in fixes)),
             krishna=sum(n["explanation"].startswith("Krishna") for n in notes.values()),
             after=len(lessons) - len(D.REMOVE) + sum(a[2] == "strong" for a in D.ADD))
print(json.dumps(stats, indent=1))
for u in uncovered: print("old, no shared verse:", u)
html = (HERE / "audit.template.html").read_text().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
(HERE / "audit.html").write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: str({**stats, **{"w_" + k: v for k, v in grades.items()}}[m[1]]), html))
