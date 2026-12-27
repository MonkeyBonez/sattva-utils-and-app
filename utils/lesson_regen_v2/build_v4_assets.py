#!/usr/bin/env python3
"""Turn the approved V4 lessons into the files the app's asset scripts read.

  python3 utils/lesson_regen_v2/build_v4_assets.py      # from the repo root

Reads drafts/v4/trial/blind_ch??.json, drafts/v4/explanations.txt and the hand-made feeling map in
audit_v4/audit_data.py. Writes, under utils/Scripts/outputs:
  Final V4/finalClusters_V4.json   the lesson set, weekly passage first
  feeling_lessons.json             feeling -> lesson indices, best first
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "audit_v4")]
import audit_data
import build_explanations as B

OUT = HERE.parent / "Scripts/outputs"
# The first weeks for someone without bookmarks: the V4 lines closest to the twelve V2 starters, in the same order.
STARTERS = ["2:47", "2:62-63", "6:5-6", "17:15", "2:41", "5:23", "6:35-36", "10:41", "18:36-39", "2:6-8", "18:47-48", "18:66"]
# In the feeling map, but left out of the final set.
DROPPED = {"2:20-25"}


def load():
    lessons = [l for p in sorted(B.TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())]
    blocks = B.parse()
    out = []
    for i, l in enumerate(lessons):
        main = l["verses"][0]
        passages = [main, *l.get("also", [])]
        weekly = l.get("weekly", main)
        passages.sort(key=lambda p: p != weekly)  # the weekly verse opens on the first one
        shown = [l.get("show", p) if p == main else p for p in passages]
        out.append({"cluster_id": i, "text": l["line"], "verses": shown, "main": main,
                    "needs": sorted(blocks[main]["connections"], key=B.NEEDS.index)})
    return out


def feelings(lessons):
    index = {l["main"]: l["cluster_id"] for l in lessons}
    wheel, color = {}, {}
    for row in audit_data.FEELINGS.strip().splitlines():
        name, refs = [x.strip() for x in row.split("|")][:2]
        ids = [index[r] for r in refs.replace("+", "").split() if r not in DROPPED]
        assert ids and len(set(ids)) == len(ids), row
        if name.startswith("Color > "):
            color[name.removeprefix("Color > ").lower()] = ids
        else:
            wheel[name] = ids
    return {"count": len(lessons), "wheel": wheel, "color": color}


def main():
    lessons = load()
    texts = [l["text"] for l in lessons]
    assert len(set(texts)) == len(texts)
    path = OUT / "Final V4/finalClusters_V4.json"
    path.write_text(json.dumps(lessons, ensure_ascii=False, indent=1) + "\n")
    by_main = {l["main"]: l for l in lessons}
    starters = [{"cluster_id": by_main[s]["cluster_id"], "position": n, "text": by_main[s]["text"],
                 "best_verse": by_main[s]["verses"][0].split("-")[0]} for n, s in enumerate(STARTERS, 1)]
    (OUT / "Final V4/cold_start_lessons_v4.json").write_text(json.dumps({"lessons": starters}, ensure_ascii=False, indent=1) + "\n")
    f = feelings(lessons)
    (OUT / "feeling_lessons.json").write_text(json.dumps(f, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"{len(lessons)} lessons, {sum(len(l['verses']) for l in lessons)} passages, "
          f"{len(f['wheel'])} wheel feelings, {len(f['color'])} color feelings, {len(starters)} starters")


if __name__ == "__main__":
    main()
