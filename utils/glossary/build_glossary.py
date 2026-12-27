#!/usr/bin/env python3
"""Build the app's glossary.json from sattvic-definition-terms.md (SURE table only).

Definitions are taken word for word from the table; FORMS says which words in the app's verse text
open which entry. DRAFTS are Sanskrit words the verses show that the table doesn't cover, written to
satisfy the governing rule and awaiting review.   python3 build_glossary.py [--write]
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App"
OUT = APP / "Shared/Resources/glossary.json"

# table title prefix -> (id, card title, Sanskrit forms, English forms)
# Matching is whole-word. Forms starting with a capital match only that capitalisation, which is what
# keeps "Self" apart from "self" and "Nature" apart from scenery.
FORMS = [
 ("gunas", "gunas", "The gunas", ["gunas", "guna"], ["three qualities", "qualities of Nature", "three attributes", "qualities born of Nature"]),
 ("sattva / sattwic", "sattva", "Sattva", ["sattva", "sattvic"], []),
 ("rajas / rajasic", "rajas", "Rajas", ["rajas", "rajasic"], []),
 ("tamas / tamasic", "tamas", "Tamas", ["tamas", "tamasic"], []),
 ("dharma", "dharma", "Dharma", ["dharma", "dharmas"], []),
 ("swadharma", "swadharma", "Swadharma", ["swadharma"], ["one's own duty"]),
 ("karma yoga", "karma-yoga", "Karma yoga", ["karma yoga", "karma yogis", "karma yogi"], ["Yoga of action"]),
 ("karma", "karma", "Karma", ["karma"], []),
 ("yoga", "yoga", "Yoga", ["yoga", "yogic"], []),
 ("bhakti / devotion", "bhakti", "Devotion", ["bhakti"], ["devotion"]),
 ("jnana / knowledge", "jnana", "Knowledge", ["jnana", "jnanis", "jnani"], ["knowledge"]),
 ("atman / the Self", "atman", "The Self", ["atman"], ["Self"]),
 ("Brahman", "brahman", "Brahman", ["Brahman"], []),
 ("prakriti / Nature", "prakriti", "Nature", ["prakriti"], ["Nature"]),
 ("purusha / Spirit", "purusha", "Purusha", ["purusha"], ["Spirit"]),
 ("Purushottama", "purushottama", "The Supreme Person", ["purushottama"], ["Supreme Person"]),
 ("maya", "maya", "Maya", ["maya"], ["divine illusion"]),
 ("samsara", "samsara", "Samsara", ["samsara"], []),
 ("moksha / liberation", "moksha", "Liberation", ["moksha"], ["liberation"]),
 ("vairagya / dispassion", "vairagya", "Dispassion", ["vairagya"], ["dispassion"]),
 ("renunciation", "renunciation", "Renunciation", [], ["renunciation"]),
 ("attachment /", "attachment", "Attachment", [], ["attachment", "non-attachment", "detachment"]),
 ("equanimity", "equanimity", "Equanimity", [], ["equanimity"]),
 ("discrimination", "discrimination", "Discrimination", [], ["discrimination"]),
 ("the senses", "senses", "The senses", ["indriyas", "indriya"], ["senses"]),
 ("egoism", "egoism", "Egoism", ["ahamkara"], ["egoism"]),
 ("intellect", "intellect", "Intellect", ["buddhi"], ["intellect"]),
 ("desire (kama)", "desire", "Desire", ["kama"], ["desire"]),
 ("sacrifice", "sacrifice", "Sacrifice", ["yajna"], ["sacrifice"]),
 ("austerity", "austerity", "Austerity", ["tapas"], ["austerity", "austerities"]),
 ("faith", "faith", "Faith", ["shraddha"], ["faith"]),
 ("meditation", "meditation", "Meditation", ["dhyana"], ["meditation"]),
 ("Self-realisation", "self-realisation", "Self-realisation", [], ["Self-realisation", "Self-realization"]),
 ("steadfast", "steadfast", "Steadfast", ["sthitaprajna"], ["steady wisdom", "steadfast"]),
 ("delusion", "delusion", "Delusion", ["moha"], ["delusion"]),
 ("the Field and", "field", "The Field and its Knower", ["kshetra", "kshetrajna"], ["knower of the field", "knowers of the field"]),
 ("Om", "om", "Om", ["Om"], []),
 ("the Vedas", "vedas", "The Vedas", ["Vedas", "Veda"], []),
 ("surrender", "surrender", "Taking refuge", [], ["surrender", "take refuge", "taking refuge", "taken refuge", "refuge"]),
 # Sanskrit form only (governing rule, Dec 26 2026)
 ("samadhi", "samadhi", "Samadhi", ["samadhi"], []),
 ("sannyasa", "sannyasa", "Sannyasa", ["sannyasa", "sannyasi"], []),
 ("tyaga", "tyaga", "Tyaga", ["tyaga"], []),
 ("manas", "manas", "Manas", ["manas"], []),
 ("chitta", "chitta", "Chitta", ["chitta"], []),
 ("prana", "prana", "Prana", ["prana"], []),
 ("Sankhya", "sankhya", "Sankhya", ["sankhya", "sankhyas"], []),
 ("Vedanta", "vedanta", "Vedanta", ["vedanta"], []),
 ("the Upanishads", "upanishads", "The Upanishads", ["upanishads", "upanishad"], []),
 ("guru", "guru", "Guru", ["guru"], []),
 ("Avatara", "avatara", "Avatar", ["avatara", "avatar"], []),
 ("yuga", "yuga", "Yuga", ["yuga", "yugas"], []),
 ("loka", "loka", "Loka", ["loka", "lokas"], []),
 ("vyakta", "vyakta", "Vyakta", ["vyakta"], []),
 ("avyakta", "avyakta", "Avyakta", ["avyakta"], []),
 ("kshara", "kshara", "Kshara and akshara", ["kshara", "akshara"], []),
 ("dehin", "dehin", "Dehin", ["dehin"], []),
 ("jiva", "jiva", "Jiva", ["jiva", "jivanmukta"], []),
 ("nirvana", "nirvana", "Nirvana", ["nirvana"], []),
 ("dvandva", "dvandva", "Dvandva", ["dvandva", "dvandvas"], []),
 ("krodha", "krodha", "Krodha", ["krodha"], []),
 ("lobha", "lobha", "Lobha", ["lobha"], []),
 ("Vishvarupa", "vishvarupa", "Vishvarupa", ["vishvarupa"], []),
 ("vibhuti", "vibhuti", "Vibhuti", ["vibhuti", "vibhutis"], []),
 ("ahimsa", "ahimsa", "Ahimsa", ["ahimsa"], []),
]
DRAFTS = [
 ("yogi", "Yogi", ["yogi", "yogis"], "A person who follows a path of yoga: someone training mind and heart toward union with the Divine."),
 ("kalpa", "Kalpa", ["kalpa"], "A vast cosmic age, from the beginning of a universe to its end."),
 ("adhyatma", "Adhyatma", ["adhyatma"], "What concerns the inner Self; one's own essential nature."),
 ("adhibhuta", "Adhibhuta", ["adhibhuta"], "What concerns the material elements: the changing, physical side of existence."),
 ("adhidaiva", "Adhidaiva", ["adhidaiva"], "What concerns the gods: the divine powers at work behind nature."),
 ("adhiyajna", "Adhiyajna", ["adhiyajna"], "The Divine as the one present in, and receiving, every sacrifice."),
 ("apana", "Apana", ["apana"], "The outgoing, downward breath; the partner of prana."),
 ("abhyasa", "Abhyasa", ["abhyasa"], "Steady, repeated practice."),
 ("om-tat-sat", "Tat and Sat", ["Tat", "Sat"], "Tat means \"That\" (the Absolute) and Sat means \"the real, the good\"; with Om they name Brahman."),
 ("asat", "Asat", ["Asat"], "The unreal; something empty of truth or lasting worth."),
 ("kratu", "Kratu", ["Kratu"], "A kind of Vedic ritual offering."),
 ("vaisvanara", "Vaisvanara", ["Vaisvanara"], "The fire of life within the body that digests food."),
 ("soma", "Soma", ["Soma"], "A sacred plant juice drunk in Vedic rituals."),
 ("gayatri", "Gayatri", ["Gayatri"], "A sacred Vedic verse meter, and the well-known prayer composed in it."),
]

# Dotted only where a reader would be stuck or misled without the card (audit, Dec 26 2026). Sanskrit
# words stay, by the governing rule. Of the English forms in FORMS, only these stay: they look
# ordinary but mean something else here. "senses", "desire", "faith" and the like read fine as they are.
ENGLISH_KEPT = {
 "Self", "Nature", "Spirit", "discrimination", "Yoga of action",
 "three qualities", "qualities of Nature", "three attributes", "qualities born of Nature",
 "knower of the field", "knowers of the field",
}
NOT_DOTTED = {"yogi"}   # already an everyday English word


def main():
    md = (HERE / "sattvic-definition-terms.md").read_text()
    sure = md[md.index("## SURE"):md.index("## MAYBE")]
    rows = []
    for line in sure.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("| **") and len(cells) >= 2:
            rows.append((cells[0].replace("**", ""), cells[1]))
    entries, used = [], set()
    for prefix, id_, title, sa, en in FORMS:
        hits = [i for i, r in enumerate(rows) if i not in used and r[0].lower().startswith(prefix.lower())]
        # "karma" also prefixes "karma yoga"; the longer entry is listed first in FORMS
        assert hits, f"no table row for {prefix}"
        used.add(hits[0])
        entries.append({"id": id_, "title": title, "definition": rows[hits[0]][1].replace("sattwic", "sattvic"),
                        "sanskrit": sa, "english": en})
    unused = [r[0] for i, r in enumerate(rows) if i not in used]
    assert not unused, f"rows without forms: {unused}"
    entries += [{"id": i, "title": t, "definition": d, "sanskrit": s, "english": [], "draft": True} for i, t, s, d in DRAFTS]
    for e in entries:
        e["english"] = [f for f in e["english"] if f in ENGLISH_KEPT]
    entries = [e for e in entries if e["id"] not in NOT_DOTTED and e["sanskrit"] + e["english"]]
    print(f"{len(entries)} terms kept of {len(rows)} table terms + {len(DRAFTS)} drafts")
    verses = json.loads((APP / "Shared/Resources/verses-formatted.json").read_text())
    for e in entries:
        n = sum(bool(re.search(r"\b" + re.escape(f) + r"\b", v["text"], 0 if f[0].isupper() else re.I))
                for v in verses for f in [*e["sanskrit"], *e["english"]])
        if "-v" in sys.argv: print(f"{n:4} {e['title']}")
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n"); print("wrote", OUT)


main()
