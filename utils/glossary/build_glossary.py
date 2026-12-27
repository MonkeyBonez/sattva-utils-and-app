#!/usr/bin/env python3
"""Build the app's glossary.json.   python3 build_glossary.py [--write] [-v]

Who it is for: someone who knows English but not the Gita, dropped into a verse at random. A word is
listed only if that reader would have trouble following the verse without it, or would misread it.
Each definition must make sense on its own: plain words, and no term that itself needs a definition.

`sattvic-definition-terms.md` is the background research this list was cut down from.
"""
import json, re, sys
from pathlib import Path

APP = Path(__file__).resolve().parents[2] / "Bhagavad-Gita-Verses-iOS-App"
OUT = APP / "Shared/Resources/glossary.json"

# The card is titled with the word that was tapped, so a definition must fit every form listed for it;
# give a form its own entry when it needs different words (Sannyasa the practice, Sannyasi the person).
# (id, name in this list, Sanskrit forms and names, English forms, definition)
# Whole-word matching. A form starting with a capital matches only that capitalisation, which keeps
# "Self" apart from "self". Sanskrit forms are marked first, and skipped where the verse itself
# explains them: "Madhava (Krishna)". Use a longer phrase where a word has more than one meaning.
TERMS = [
 # Ideas
 ("gunas", "The gunas", ["gunas", "guna"], ["three qualities", "qualities of Nature", "three attributes", "qualities born of Nature"],
  "Three forces said to run through all of nature and every mind: clarity (sattva), restlessness (rajas) and dullness (tamas)."),
 ("sattva", "Sattva", ["sattva"], [],
  "Clarity, calm and goodness. One of three forces said to shape every mind, along with restlessness (rajas) and dullness (tamas)."),
 ("rajas", "Rajas", ["rajas"], [],
  "Restlessness, passion and craving. One of three forces said to shape every mind, along with clarity (sattva) and dullness (tamas)."),
 ("tamas", "Tamas", ["tamas"], [],
  "Dullness, laziness and confusion. One of three forces said to shape every mind, along with clarity (sattva) and restlessness (rajas)."),
 ("sattvic", "Sattvic", ["sattvic"], [], "Clear, calm and good. One of three kinds; the others are restless (rajasic) and dull (tamasic)."),
 ("rajasic", "Rajasic", ["rajasic"], [], "Restless, driven by passion and craving. One of three kinds; the others are clear (sattvic) and dull (tamasic)."),
 ("tamasic", "Tamasic", ["tamasic"], [], "Dull, lazy or confused. One of three kinds; the others are clear (sattvic) and restless (rajasic)."),
 ("dharma", "Dharma", ["dharma"], [],
  "What is right, and what is yours to do: your duty, and the moral order that holds the world together."),
 ("adharma", "Adharma", ["Adharma"], [], "What is wrong or unjust; the opposite of dharma, which is right and duty."),
 ("swadharma", "Your own duty", ["swadharma"], ["one's own duty"],
  "The work that fits your nature and your place in life, rather than someone else's."),
 ("karma-yoga", "Karma yoga", ["karma yoga"], ["Yoga of action"],
  "The spiritual path of action: doing what needs doing without being driven by what you'll get for it."),
 ("karma-yogis", "Karma yogis", ["karma yogis"], [], "People on the spiritual path of action, who do what needs doing without being driven by what they'll get for it."),
 ("karma", "Karma", ["karma"], [], "What you do, and the way it comes back to shape your life later."),
 ("yoga", "Yoga", ["yoga", "yogic"], [],
  "Not physical exercise here. A spiritual path that joins a person with God, through action, devotion, knowledge or meditation."),
 ("jnana", "Jnanis", ["jnanis"], [], "People who follow the path of spiritual knowledge: seeing for themselves who they really are."),
 ("atman", "The Self", ["atman"], ["Self"],
  "Not your personality or ego. The deepest you: an unchanging awareness that is not born and does not die."),
 ("brahman", "Brahman", ["Brahman"], [], "The one ultimate reality behind everything that exists, without beginning, end or form."),
 ("brahmic", "Brahmic", ["Brahmic"], [], "Belonging to Brahman, the one ultimate reality behind everything that exists."),
 ("prakriti", "Nature", ["prakriti"], ["Nature"],
  "More than the outdoors: everything that is made of matter or that changes, including your own body and mind."),
 ("purusha", "Spirit", ["purusha"], ["Spirit"], "The conscious part of a being, which watches and experiences but is not made of matter."),
 ("unmanifest", "Unmanifest", ["avyakta"], ["unmanifested", "unmanifest"],
  "Without any form that can be seen or sensed; the hidden state things come from and return to."),
 ("field", "The field and its knower", [], ["knower of the field", "the field"],
  "The field is your body and mind, and everything you can observe. Its knower is the awareness in you that observes."),
 ("maya", "Maya", ["maya"], [], "God's mysterious power, which makes the passing world appear and hides what lies behind it."),
 ("samsara", "Samsara", ["samsara"], [], "The cycle of being born, dying and being born again."),
 ("moksha", "Moksha", ["moksha"], [], "Final freedom from the cycle of birth and death."),
 ("discrimination", "Discrimination", [], ["discrimination"], "Not prejudice here. The ability to tell what is real and lasting from what isn't."),
 ("samadhi", "Samadhi", ["samadhi"], [], "The deepest state of meditation, where the mind is completely still and absorbed."),
 ("sannyasa", "Sannyasa", ["sannyasa"], [], "Giving up possessions, home and worldly life for a spiritual one."),
 ("sannyasi", "Sannyasi", ["sannyasi"], [], "Someone who has given up possessions, home and worldly life for a spiritual one."),
 ("sannyasins", "Sannyasins", ["Sannyasins"], [], "People who have given up possessions, home and worldly life for a spiritual one."),
 ("tyaga", "Tyaga", ["tyaga"], [], "Letting go of the rewards of your work while still doing the work."),
 ("abhyasa", "Abhyasa", ["abhyasa"], [], "Steady, repeated practice."),
 ("sankhya", "Sankhya", ["sankhya"], [], "An old Indian philosophy that reaches freedom through knowledge, by telling spirit apart from matter."),
 ("sankhyas", "Sankhyas", ["sankhyas"], [], "Followers of an old Indian philosophy that reaches freedom through knowledge."),
 ("vedanta", "Vedanta", ["vedanta"], [], "The teaching found at the end of the Vedas, India's oldest scriptures, about the ultimate reality."),
 ("fruit", "The fruit", [], ["the fruit"], "The fruit is the result of an action: what you hope to get out of it."),
 ("opposites", "Pairs of opposites", [], ["pairs of opposites"],
  "The ups and downs that pull us back and forth, like pleasure and pain, gain and loss, or praise and blame."),
 ("nine-gated", "The nine-gated city", [], ["nine-gated city"], "The human body. The gates are its nine openings, such as the eyes, ears and mouth."),

 # Practices and ritual
 ("sacrifice", "Sacrifice", ["yajna"], ["sacrifice", "sacrifices"],
  "Not giving something up here. An offering to God, such as a gift placed in a sacred fire. In the Gita, any selfless act can be one."),
 ("austerity", "Austerity", ["tapas"], ["austerity", "austerities"],
  "Choosing to go without comfort or indulgence as spiritual training for the body, speech or mind."),
 ("om", "Om", ["Om"], [], "A sacred sound that stands for the ultimate reality, spoken in prayer and meditation."),
 ("om-tat-sat", "Om Tat Sat", ["Tat", "Sat"], [], "Sacred words for the ultimate reality. Tat means \"That\"; Sat means \"what is real and good\"."),
 ("asat", "Asat", ["Asat"], [], "Unreal or worthless; the opposite of Sat, \"what is real and good\"."),
 ("vedas", "The Vedas", ["Vedas", "Brahmanic word"], [], "India's oldest sacred scriptures, a source of its hymns, rituals and philosophy."),
 ("gayatri", "Gayatri", ["Gayatri"], [], "A famous verse form in India's oldest scriptures, and the prayer written in it."),
 ("kratu", "Kratu", ["Kratu"], [], "A kind of ritual offering from ancient India."),
 ("soma", "Soma", ["Soma"], [], "The juice of a sacred plant, drunk in ancient rituals."),
 ("manes", "The manes", [], ["manes"], "The spirits of dead ancestors."),
 ("brahmachari", "Brahmachari", ["Brahmachari"], [], "Someone living under a vow of celibacy and spiritual study."),
 ("guru", "Guru", ["guru"], [], "A spiritual teacher."),
 ("twice-born", "Twice-born", [], ["twice-born"],
  "People of the upper classes in ancient India, whose religious initiation was seen as a second birth."),
 ("prana", "Prana", ["prana"], [], "The breath, and the life-energy it carries through the body."),
 ("apana", "Apana", ["apana"], [], "The downward, outgoing breath."),
 ("vaisvanara", "Vaisvanara", ["Vaisvanara"], [], "The fire of life in the body that digests food."),
 ("adhyatma", "Adhyatma", ["adhyatma"], [], "A person's own deepest nature."),
 ("adhibhuta", "Adhibhuta", ["adhibhuta"], [], "The physical, changing side of existence."),
 ("adhidaiva", "Adhidaiva", ["adhidaiva"], [], "The divine powers at work behind the world."),
 ("adhiyajna", "Adhiyajna", ["adhiyajna"], [], "God as the one present in every offering."),
 ("yuga", "Yuga", ["yugas"], [], "An age of the world, lasting many thousands of years."),
 ("kalpa", "Kalpa", ["kalpa"], [], "The full lifetime of a universe, from its beginning to its end."),

 # Who is who (NAMES: marked only when ideas leave room)
 ("krishna", "Krishna", ["Kesava", "Janardana", "Madhava", "Madhusudana", "Hrishikesha", "Hrishikesa", "Varshneya", "Vaasudeva", "Hari", "slayer of Kesi"], [],
  "A name for Krishna, who speaks most of the Gita. He is God in human form, and Arjuna's friend and chariot driver."),
 ("arjuna", "Arjuna", ["Partha", "Parantapa", "Gudakesa", "Dhananjaya", "O son of Kunti", "O son of Pritha", "O joy of the Kurus", "O best of the Bharatas", "O Lord of the Bharatas"], [],
  "A name for Arjuna, the prince at the center of the Gita. He is afraid to fight a war against his own family, and Krishna helps him through it."),
 ("pandavas", "The Pandavas", ["Pandavas"], [], "Arjuna and his four brothers, one side in the war."),
 ("kauravas", "The Kauravas", ["Kauravas", "Kaurava"], [], "Arjuna's cousins, the other side in the war."),
 ("brahma", "Brahma", ["world of Brahma", "day of Brahma", "Brahma the Lord"], [], "Brahma is the god who creates each universe."),
 ("vivasvan", "Vivasvan", ["Vivasvan"], [], "The sun god."),
 ("manu", "Manu", ["Manu", "Manus"], [], "In Indian tradition, the first man and lawgiver. Each age of the world has its own Manu."),
 ("vedic-gods", "Groups of gods", ["Adityas", "Rudras", "Vasus", "Maruts", "Asvins"], [], "One of the groups of gods in India's oldest scriptures."),
 ("spirits", "Spirits", ["Yakshas", "Rakshasas", "Gandharvas"], [],
  "Beings from Indian legend: Yakshas guard treasure, Rakshasas are fierce demons, and Gandharvas are heavenly musicians."),
]

NAMES = {"krishna", "arjuna", "pandavas", "kauravas", "brahma", "vivasvan", "manu", "vedic-gods", "spirits"}


def matches(form, text):
    return re.search(r"(?<![\w-])" + re.escape(form) + r"(?![\w-])", text, 0 if form[0].isupper() else re.I)


def main():
    verses = json.loads((APP / "Shared/Resources/verses-formatted.json").read_text())
    entries = [{"id": i, "title": t, "definition": d, "sanskrit": s, "english": e, "isName": i in NAMES} for i, t, s, e, d in TERMS]
    for e in entries:
        hits = [v for v in verses if any(matches(f, v["text"]) for f in e["sanskrit"] + e["english"])]
        if "-v" in sys.argv: print(f"{len(hits):4} {e['id']}: " + " ".join(f"{v['chapterNumber']}.{v['verseNumber']}" for v in hits[:12]))
        if not hits: print(f"   0 {e['id']} appears in no verse")
        dead = [f for f in e["sanskrit"] + e["english"] if hits and not any(matches(f, v["text"]) for v in verses)]
        if dead and "-v" in sys.argv: print("      unused forms:", dead)
    print(len(entries), "terms")
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n"); print("wrote", OUT)


main()
