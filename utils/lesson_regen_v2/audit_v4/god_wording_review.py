"""Build god_wording_review.html: every explanation that says God, gods or divine, with a plainer option.

Answered in god_wording_answers.json and applied, so this is a record and no longer runs."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_explanations as B

# ref: (suggest changing it?, why, [(current wording, plainer wording), ...])
OPTIONS = {
"4:11": (1, "The verse only says \"Me\". \"God\" was my wording.", [("If God welcomes", "If Krishna welcomes")]),
"4:35": (1, "The verse says \"in me\", so Krishna's name is enough.", [("and in God", "and in Krishna")]),
"7:11": (1, "The verse says that Krishna is this strength. \"Divine\" was my wording.", [("only the second kind is divine", "Krishna is found in the second kind")]),
"18:63": (1, "The point is that Arjuna gets to choose. It works without this.", [("Krishna has finished teaching. He is God, and Arjuna has asked him what to do, but he doesn't give an order.", "Krishna has finished teaching. Arjuna has asked him what to do, but he doesn't give an order.")]),
"3:10-13": (0, "The verses themselves are about offerings to the gods.", [("people make offerings to the gods, and the gods send what people need", "people make offerings, and what they need is given to them in return")]),
"4:23-24": (0, "The verse says that all of it is Brahman, the reality behind everything.", [("are all God", "are all part of one reality")]),
"6:30": (0, "The lesson itself says \"divine\", and this explains who \"Me\" is.", [("Krishna is God speaking in human form, and \"Me\" in this verse means God. He says", "In this verse, \"Me\" is Krishna, who is present in everything. He says"), ("The divine isn't somewhere else in this verse. It is already here", "He isn't somewhere else in this verse. He is already here")]),
"13:28-29": (0, "The verse is about the Supreme Lord living in every being.", [("the same God lives in every being", "the same presence lives in every being"), ("they recognize the same presence in others", "they recognize it in others")]),
"18:45-46": (0, "The verse is about worshipping through work.", [("a way of worshipping God, who is present in everything", "a form of worship")]),
"11:41-44": (0, "This is what happens in the story just before these verses.", [("his divine form", "his true form")]),
"11:55": (0, "This is what happens in the story just before this verse.", [("Krishna's divine form", "Krishna's true form")]),
"16:1": (0, "The verses say \"born for a divine state\".", [("growing toward the divine", "growing in goodness")]),
"16:2": (0, "The verses say \"born for a divine state\".", [("growing toward the divine", "growing in goodness")]),
"16:3": (0, "The verse says \"born for a divine state\".", [("growing toward the divine", "growing in goodness")]),
"16:5": (0, "The verse compares a divine nature with a demonic one.", [("divine qualities with cruel", "good qualities with cruel"), ("born with the divine ones", "born with the good ones")]),
"18:13-15": (0, "The verse names a \"presiding deity\" as the fifth cause.", [("and the divine", "and a power beyond the person")]),
}
now = B.parse()
text, line = {}, {}
for p in (HERE.parent / "drafts/v4/input").glob("ch*_verses.json"):
    text |= {v["ref"]: v["text"] for v in json.loads(p.read_text())}
for p in (HERE.parent / "drafts/v4/trial").glob("blind_ch??.json"):
    for l in json.loads(p.read_text()):
        for r in l["verses"] + l.get("also", []): line[r] = l["line"]

def marked(t, words):
    parts = [t]
    for w in words:
        assert t.count(w) == 1, w
        parts = [x for s in parts for x in ([s] if isinstance(s, dict) or w not in s else [s.split(w)[0], {"m": w}, s.split(w)[1]])]
    return parts

items = []
for ref, (change, why, swaps) in OPTIONS.items():
    old = new = now[ref]["explanation"]
    for a, b in swaps: new = new.replace(a, b)
    c, r = ref.split(":"); r = r.split("-")
    items.append(dict(id=ref, line=line[ref], pick="plainer" if change else "keep", why=why, plain=new,
        old=marked(old, [a for a, _ in swaps]), new=marked(new, [b for _, b in swaps]),
        verses=[f"{c}:{i}  " + text[f"{c}:{i}"] for i in range(int(r[0]), int(r[-1]) + 1)]))
page = (HERE / "god_wording_review.template.html").read_text()
(HERE / "god_wording_review.html").write_text(page.replace("__DATA__", json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")))
print(len(items))
