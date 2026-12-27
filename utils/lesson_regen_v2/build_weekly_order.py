#!/usr/bin/env python3
"""The order weekly lessons are shown in.   python3 build_weekly_order.py  → drafts/v4/weekly_order.md

FIRST is picked by hand: the opening verse makes sense alone, anyone can relate to it, and no two
neighbors are about the same thing. The rest are sorted by hand into a topic and a group (EARLY: clear and
easy to relate to; LATE: opens on a harder or harsher verse, or leans on ideas a new reader won't know;
otherwise in between). Within a group, topics alternate and lessons that say nearly the same are kept apart.
"""
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
APP = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App/Shared"
FIRST = [8, 58, 3, 14, 6, 35, 75, 49, 111, 113, 63, 117]
TOPICS = {
    "Work": [8, 9, 10, 17, 19, 21, 24, 25, 32, 33, 34, 42, 43, 69, 74, 104, 105, 106, 108, 112],
    "Desire": [12, 13, 14, 18, 28, 47, 61, 93, 110, 111, 60, 26],
    "Mind": [7, 52, 54, 55, 58, 62, 72, 82, 83, 100, 29, 53, 97, 81],
    "Equanimity": [2, 3, 4, 11, 15, 16, 30, 35, 45, 46, 50, 76, 77, 78, 84, 90, 114, 85],
    "Growing": [0, 5, 6, 27, 39, 49, 59, 65, 73, 86, 89, 96, 101, 113, 116, 91],
    "Others": [22, 23, 31, 38, 44, 48, 51, 56, 70, 71, 75, 80, 87, 88, 98, 99, 115, 119, 66],
    "Giving and the sacred": [20, 57, 63, 64, 67, 68, 92, 102, 103, 118, 121],
    "Wisdom": [1, 36, 37, 40, 41, 79, 94, 95, 107, 109, 117, 120],
}
EARLY = [2, 5, 7, 9, 11, 12, 16, 21, 28, 31, 34, 37, 38, 39, 44, 46, 47, 50, 51, 53, 55, 57, 59, 64, 65, 68, 73, 76, 77, 86,
         88, 89, 98, 99, 100, 102, 106, 107, 118, 121]
LATE = [1, 4, 10, 18, 19, 20, 24, 26, 27, 29, 32, 36, 40, 41, 42, 60, 61, 66, 67, 72, 74, 81, 82, 83, 84, 85, 90, 91, 92, 93, 94,
        96, 101, 103, 104, 105, 109, 110, 114, 115, 116, 119, 120]

meta = json.loads((APP / "Inference/Retriever/Index/lessons_meta.json").read_text())
texts = next(v for v in meta.values() if isinstance(v, list) and isinstance(v[0], str))
E = np.fromfile(APP / "Inference/Retriever/Index/lessons_f32.bin", "<f4").reshape(len(texts), -1)
sim = E @ E.T
topic = {i: t for t, ids in TOPICS.items() for i in ids}
assert sorted(topic) == list(range(len(texts))) and sum(map(len, TOPICS.values())) == len(texts)
assert not set(EARLY) & set(LATE) and not (set(EARLY) | set(LATE)) & set(FIRST)
middle = [i for i in topic if i not in {*FIRST, *EARLY, *LATE}]

order = list(FIRST)
for group in (EARLY, middle, LATE):
    left = set(group)
    while left:
        def cost(i):
            near = max(sim[i][j] - 0.004 * d for d, j in enumerate(reversed(order[-20:])))
            behind = sum(topic[j] == topic[i] for j in left) / len(left)      # use up big topics steadily
            return near + 0.3 * (topic[i] == topic[order[-1]]) + 0.1 * (topic[i] == topic[order[-2]]) - 0.15 * behind
        pick = min(sorted(left), key=cost); order.append(pick); left.remove(pick)
# "Anyone can change" and "No mistake puts you beyond…" make the same point: move the second one later.
a, b = order.index(39), order.index(5); order[a], order[b] = 5, 39
assert sorted(order) == list(range(len(texts)))

units = json.loads((HERE.parent / "Scripts/outputs/Final V4/finalClusters_V4.json").read_text())
lines = ["# Weekly lesson order", "", "The first 12 are chosen by hand. After week 12, people with bookmarks get every other lesson from here.", ""]
for n, i in enumerate(order, 1):
    if n in (1, 13, 53, len(FIRST) + len(EARLY) + len(middle) + 1):
        lines += ["", {1: "## The first 12", 13: "## Next: clear and easy to relate to", 53: "## Then"}.get(n, "## Last: harder verses"), ""]
    lines.append(f"{n}. {texts[i]} *({topic[i]})*")
(HERE / "drafts/v4/weekly_order.md").write_text("\n".join(lines) + "\n")
(HERE / "drafts/v4/weekly_order.json").write_text(json.dumps([texts[i] for i in order], ensure_ascii=False, indent=1) + "\n")
print("\n".join(lines))
print("same topic twice running:", [n for n in range(1, 122) if topic[order[n]] == topic[order[n - 1]]])
pairs = sorted(((float(sim[order[a]][order[b]]), a + 1, b + 1) for a in range(122) for b in range(a + 1, min(122, a + 7))), reverse=True)[:12]
for s, a, b in pairs: print(f"{s:.3f}", a, texts[order[a - 1]], "|", b, texts[order[b - 1]])
