#!/usr/bin/env python3
"""Build round2.html: wording options, repeats, and the ch. 16-18 lessons not yet rated."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build_explanations import TRIAL

# (id, verses, current line or "", options with my pick first, comment)
WORDING = [
 ("4:22", "Accept what comes, steady in success and failure.", ["Love the life you have, without comparing it to anyone else's.", "Find contentment in your own life, free from comparison.", "Be content with what you have, free from envy."],
  "Your \"Love Yourz\" idea. The verse says \"content with what comes to him\" and \"free from envy\", so it fits well."),
 ("6:40-45", "Trust that no good effort is ever wasted.", ["When you fall away, begin again; your past effort still carries you.", "Pick up where you left off; what you've done still counts.", "Begin again; the good you've done stays with you."],
  "These say what isn't lost. In 6:44, the person is \"borne on\" by their earlier practice."),
 ("6:7-8", "Keep an even mind through pleasure and pain.", ["Stay grounded, whatever life brings you.", "Stay grounded, no matter what life throws at you.", "Stay grounded in good times and in hard ones."],
  "From your note."),
 ("8:6-8", "Keep what matters most in mind through everything you do.", ["Set your mind on what you want to become.", "You become what you set your mind on.", "Choose your thoughts with care; you become what you dwell on."],
  "I put the first one on top because it tells you how to live. The second is closest to your note, but it reads more like a law, which you've steered away from before."),
 ("16:5", "", ["Trust the good that is already in you.", "Don't lose heart; there is real good in you.", "Look for the real good in everyone, including yourself."],
  "I'd keep it about \"you\". Krishna says this to one person who needs to hear it, and that is what helps someone who feels ashamed. Two lessons already say it about everyone: \"See the same worth in every being\" (5:18) and \"Recognize the same light in every living being\" (13:28-29). This chapter also says that some people are not good, so \"everyone\" goes against it."),
 ("6:30", "", ["Remember that you belong, wherever you are.", "Feel at home in the world; the sacred is everywhere in it.", "See the sacred everywhere, and let it keep you company."],
  "More about belonging, and less like someone is watching you."),
 ("2:22-25", "", ["Remember that the deepest part of us never dies.", "Take comfort that what is deepest in us does not die.", "Grieve gently; what is deepest in those you love does not die."],
  "You were right on both points. \"Hold on\" is gone. I also cut verses 20 and 21, which talk about killing. What's left is the clothes, weapons and fire images, and \"you should not grieve\"."),
 ("2:59", "", ["Turn toward what matters most, and let the craving fade.", "Let go of a craving by turning to what matters more.", "Let what matters most loosen the hold of a craving."],
  "The verse says that holding back leaves the longing behind, and that it fades only on seeing something higher."),
 ("2:50", "", ["Be balanced and devoted in your work.", "Bring care and a balanced mind to your work.", "Do your work with care, devotion, and balance."],
  "Yours is first. The verse has all of it: evenness of mind, devotion to yoga, and skill in action."),
]
REPEATS = [("4:19-21", "2:47"), ("4:23-24", "9:27-28"), ("5:7-9", "3:27-28"), ("6:1-4", "5:1-6"), ("18:9", "3:19"), ("18:13-17", "11:32-34"), ("18:20-22", "13:28-29"), ("3:17-18", "2:55-57")]
lessons = {l["verses"][0]: l["line"] for p in sorted(TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())}
text = {v["ref"]: v["text"] for p in (HERE.parent / "drafts/v4/input").glob("ch*_verses.json") for v in json.loads(p.read_text())}


def passage(ref):
    c, s = ref.split(":"); s = s.split("-")
    return [[f"{c}:{n}", text[f"{c}:{n}"]] for n in range(int(s[0]), int(s[-1]) + 1)]


items = []
for ref, now, opts, why in WORDING:
    assert not now or lessons[ref] == now, ref
    assert all(len(o) <= 72 and "—" not in o for o in opts), ref
    items.append(dict(id="wording " + ref, group="wording", ref=ref, now=now, why=why, verses=passage(ref), options=opts + (["Keep the current line"] if now else ["Leave this lesson out"])))
REPEAT_LINES = {"3:17-18": "Find your contentment within."}
items.append(dict(id="repeats", group="repeats", options=["Yes, link all of them", "No, remove them", "No, keep them as separate lessons"],
                  table=[[a, lessons.get(a) or REPEAT_LINES[a], b, lessons[b]] for a, b in REPEATS]))
skip = {a for a, _ in REPEATS}
rated = [r for r in json.loads((TRIAL / "next_set.json").read_text()) if r["tag"] != "Could bring back" and r["reference"] not in skip]
for r in rated:
    ref = r["reference"]; assert lessons[ref] == r["lesson"], ref
    items.append(dict(id="lesson " + ref, group="lessons", ref=ref, line=r["lesson"], why=r.get("note") or "", verses=passage(ref), options=["Like", "Unsure", "Dislike"]))
print(len(items), "items;", len(rated), "lessons to rate")
(HERE / "round2.html").write_text((HERE / "round2.template.html").read_text().replace("__DATA__", json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")))
