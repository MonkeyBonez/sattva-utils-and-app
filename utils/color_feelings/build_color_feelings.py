#!/usr/bin/env python3
"""Build color_feelings.json: how well each feeling fits each place in the app's color field.

  python3 build_color_feelings.py          # score today's design on picks it hasn't seen
  python3 build_color_feelings.py --write  # also write the app asset

Three sources, combined once here. Nothing is learned from the app's users.
- LISTS: the feelings most often linked to 16 colors across 132 studies (Jonauskaite & Mohr, 2025, tables 7-10).
- Free color picks of 95 people for 23 feelings (Kushkin et al., 2023, doi.org/10.14714/CP102.1821). Downloaded to
  cache/, which stays out of git: only the numbers worked out from them ship.
- GUILT and LOVE, which that study didn't ask about: 8,615 people in 37 countries (Jonauskaite, 2024, osf.io/2w6gh).
"""
import json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
APP = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App"
PICKS = "https://raw.githubusercontent.com/reirby/cognitively-congruent-color-palette-for-emotional-mapping/main/3d_plots/{}_hex_3d_plot.html"
SIZE = 16        # places across and down
KEEP = 0.4       # how much of the older lists to keep; they are better at the most common feelings
PICK_REACH = LIST_REACH = 0.07  # in Oklab
CHOICES = 4

LISTS = {
    "Pink": ((242, 184, 198), "loving happy playful shy"),
    "Yellow": ((255, 216, 77), "happy excited hopeful anxious"),
    "Pale green": ((181, 201, 168), "calm content hopeful tired"),
    "Light blue": ((169, 211, 240), "calm happy hopeful lonely"),
    "Red": ((218, 58, 48), "angry loving excited anxious"),
    "Orange": ((242, 140, 40), "happy playful excited frustrated"),
    "Green": ((63, 158, 91), "calm content jealous hopeful"),
    "Blue": ((47, 111, 214), "sad calm proud lonely"),
    "Dark red": ((107, 26, 42), "angry ashamed guilty loving"),
    "Brown": ((111, 74, 48), "disgusted sad bored content"),
    "Dark green": ((28, 78, 58), "afraid jealous disgusted calm"),
    "Dark blue": ((27, 42, 85), "sad afraid lonely calm"),
    "Purple": ((123, 79, 201), "proud sad loving calm"),
    "White": ((251, 250, 245), "calm happy hopeful empty"),
    "Gray": ((142, 145, 150), "sad disappointed tired calm"),
    "Black": ((20, 20, 20), "sad afraid guilty strong"),
}
# Share of people linking the feeling to each color word, and how much it counts next to LISTS.
SURVEY = {"guilty": (0.7, "guilt"), "loving": (0.5, "love")}
SHADES = {"black": ["Black"], "blue": ["Blue", "Light blue", "Dark blue"], "brown": ["Brown"], "green": ["Green", "Dark green", "Pale green"],
          "grey": ["Gray"], "orange": ["Orange"], "pink": ["Pink"], "purple": ["Purple"], "red": ["Red", "Dark red"], "white": ["White"], "yellow": ["Yellow"]}
RATES = {
    "guilt": {"black": 0.32, "blue": 0.10, "brown": 0.14, "green": 0.07, "grey": 0.25, "orange": 0.07, "pink": 0.05, "purple": 0.12, "red": 0.12, "white": 0.07, "yellow": 0.08},
    "love": {"black": 0.04, "blue": 0.11, "brown": 0.04, "green": 0.11, "grey": 0.03, "orange": 0.12, "pink": 0.52, "purple": 0.16, "red": 0.69, "white": 0.18, "yellow": 0.11},
}
STUDY = {"anger": "angry", "annoyance": "frustrated", "fear": "afraid", "sadness": "sad", "happiness": "happy", "joy": "happy", "elation": "excited",
         "amusement": "playful", "contentment": "content", "serenity": "calm", "pride": "proud", "boredom": "bored", "disgust": "disgusted",
         "disappointment": "disappointed", "shame": "ashamed"}
EASY = {"loving", "happy", "playful", "excited", "hopeful", "calm", "content", "proud", "strong"}

NAMES = list(LISTS)
FEELINGS = sorted({f for _, l in LISTS.values() for f in l.split()})
COL = {f: i for i, f in enumerate(FEELINGS)}


def oklab(c):
    c = np.asarray(c, float)
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    m = np.cbrt(c @ np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]).T)
    return m @ np.array([[.2104542553, .793617785, -.0040720468], [1.9779984951, -2.428592205, .4505937099], [.0259040371, .4072456426, -.808675766]]).T


def field():
    """The app's own field, read from FeelingField in FeelingPalette.swift."""
    src = (APP / "Bhagavad Gita Verses App/Models/FeelingPalette.swift").read_text().split("enum FeelingField")[1]
    pale, bright, deep = (np.array(re.findall(r"\d\.\d+", re.search(name + r": \[SIMD3<Double>\] = \[(.*?)\]\n", src)[1]), float).reshape(8, 3)
                          for name in ("pale", "bright", "deep"))
    heights = np.array(re.search(r"heights = \[(.*?)\]", src)[1].split(","), float)
    rows = [pale, bright, bright * .47 + deep * .53, deep]

    def color(x, y):
        a = min(x / .86, 1) * 7; i = min(int(a), 6)
        column = np.array([[.985] * 3] + [r[i] + (r[i + 1] - r[i]) * (a - i) for r in rows] + [[.04] * 3])
        hue = np.array([np.interp(y, heights, column[:, c]) for c in range(3)])
        gray = np.interp(y, [heights[0], heights[-1]], [.985, .04])
        return hue + (gray - hue) * np.clip((x - .82) / .12, 0, 1)
    return color


color = field()
ANCHORS = oklab(np.array([rgb for rgb, _ in LISTS.values()]) / 255)
OLD = np.zeros((16, len(FEELINGS)))
for i, (_, l) in enumerate(LISTS.values()):
    for f, w in zip(l.split(), (1, .8, .6, .45)):
        OLD[i, COL[f]] = w
SHARE = OLD / OLD.sum(0)
for f, (weight, word) in SURVEY.items():
    s = np.zeros(16)
    for c, shades in SHADES.items():
        for n in shades:
            s[NAMES.index(n)] = RATES[word][c] / len(shades)
    SHARE[:, COL[f]] = (1 - weight) * SHARE[:, COL[f]] + weight * s / s.sum()

near = lambda x, m, reach: np.exp(-((x[:, None] - m[None]) ** 2).sum(2) / 2 / reach ** 2)
AXIS = (np.arange(80) + .5) / 80
FIELD = np.array([color(x, y) for y in AXIS for x in AXIS])
FIELD_LAB = oklab(FIELD)


def grid(picks, size=SIZE):
    """Scores at size x size places, edges included. `picks`: feeling -> Oklab colors."""
    at = np.linspace(0, 1, size)
    nodes = oklab([color(x, y) for y in at for x in at])

    def density(x):
        q = near(x, ANCHORS, LIST_REACH) @ SHARE
        for f, p in picks.items():
            q[:, COL[f]] = .2 * q[:, COL[f]] + .8 * near(x, p, PICK_REACH).mean(1)
        return q

    def old(x):
        w = near(x, ANCHORS, LIST_REACH)
        return w / w.sum(1, keepdims=True) @ OLD
    # Every feeling gets the same height where it fits best, so a narrow one can't win everywhere.
    whole = density(FIELD_LAB)
    height = np.sort(whole, 0)[-len(whole) // 8:].mean(0)
    height[[COL[f] for f in FEELINGS if f not in picks]] /= 1.1
    s = (1 - KEEP) * density(nodes) / height + KEEP * old(nodes) / old(FIELD_LAB).max()
    return s.reshape(size, size, -1)


def scores(g, x, y):
    n = len(g) - 1
    c, r = np.minimum((x * n).astype(int), n - 1), np.minimum((y * n).astype(int), n - 1)
    u, v = (x * n - c)[:, None], (y * n - r)[:, None]
    return (g[r, c] * (1 - u) + g[r, c + 1] * u) * (1 - v) + (g[r + 1, c] * (1 - u) + g[r + 1, c + 1] * u) * v


def four(q):
    out = []
    for row in q:
        ranked = [FEELINGS[i] for i in np.argsort(-row, kind="stable")]
        best = ranked[:CHOICES]
        easy = sum(f in EASY for f in best)
        if easy in (0, CHOICES):
            best[-1] = next(f for f in ranked if (f in EASY) == (easy == 0))
        out.append(best)
    return out


def load():
    def fetch(e):
        f = HERE / "cache" / f"{e}.json"
        if not f.exists():
            f.parent.mkdir(exist_ok=True)
            t = urllib.request.urlopen(PICKS.format(e), timeout=60).read().decode(errors="ignore")
            t = t[t.rfind("Plotly.newPlot"):]
            f.write_text(json.dumps([c for c, x in re.findall(r'"marker":\{"color":"(#[0-9a-f]{6})".*?"x":\[([^\]]*)\]', t) for _ in x.split(",")]))
        return e, json.loads(f.read_text())
    out = {}
    with ThreadPoolExecutor(8) as pool:
        for e, hexes in pool.map(fetch, STUDY):
            assert len(hexes) == 91, (e, len(hexes))
            rgb = np.array([[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)] for h in hexes])
            # The nearest place in our field: the picker can't show every color the study's could.
            out.setdefault(STUDY[e], []).append(((oklab(rgb)[:, None] - FIELD_LAB[None]) ** 2).sum(2).argmin(1))
    return {f: np.concatenate(v) for f, v in out.items()}


def main():
    spots = load()
    px, py = np.tile(AXIS, 80), np.repeat(AXIS, 80)
    hits = {f: [] for f in spots}
    rng = np.random.RandomState(0)
    fold = {f: rng.permutation(len(s)) % 5 for f, s in spots.items()}
    for k in range(5):
        g = grid({f: FIELD_LAB[s[fold[f] != k]] for f, s in spots.items()})
        for f, s in spots.items():
            t = s[fold[f] == k]
            hits[f] += [f in l for l in four(scores(g, px[t], py[t]))]
    print(f"feeling meant is among the four: {np.mean([np.mean(h) for h in hits.values()]):.0%} (guessing {CHOICES / len(FEELINGS):.0%})")
    print("  " + ", ".join(f"{f} {np.mean(h):.0%}" for f, h in sorted(hits.items(), key=lambda h: -np.mean(h[1]))))
    g = np.round(grid({f: FIELD_LAB[s] for f, s in spots.items()}) * 100).astype(int)
    lists = four(scores(g, px, py))
    share = {f: np.mean([f in l for l in lists]) for f in FEELINGS}
    print("share of the field:\n  " + ", ".join(f"{f} {v:.0%}" for f, v in sorted(share.items(), key=lambda v: -v[1])))
    if "--write" in sys.argv:
        out = APP / "Shared/Resources/color_feelings.json"
        rows = ",\n".join(f'  "{f}": {json.dumps(g[:, :, i].ravel().tolist(), separators=(",", ":"))}' for f, i in COL.items())
        out.write_text(f'{{\n "size": {SIZE},\n "scores": {{\n{rows}\n }}\n}}\n')
        print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
