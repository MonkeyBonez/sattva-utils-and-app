# Sattvic tap-for-definition terms

Source text: *Bhagavadgita* by Swami Sivananda, The Divine Life Society, Rishikesh — WWW edition, https://www.dlshq.org/download2/bgita.htm (10,700 lines: preface/introduction, all 18 chapters with transliterated Sanskrit, English translation, and commentary).

App cross-check: Prima's GitHub repo `MonkeyBonez/sattva-utils-and-app` via the GitHub connector. The cold-start lesson file (`utils/Scripts/outputs/Final V1.1/cold_start_lessons_from_final_v2.json`) shows lesson headlines are plain-English paraphrases with verse references (e.g. "Act with steadiness, free from attachment to results" — 2:47-48; "Recognize the influence of nature in your actions" — 3:27; "Choose actions that lead to purity and clarity" — 14:17). So tappable terms will occur mainly in the verse translation text and in explanation sheets, not in lesson headlines. The full 396-lesson JSON was not read end-to-end, and which translation the app ships for verse text was not confirmed from the repo — Sivananda often renders Sanskrit concepts in English (Self, Nature, devotion, renunciation, sacrifice, senses, egoism), so each entry below lists the Sanskrit and the English form; mark whichever form the app actually displays.

Frequency counts are match-lines in the DLS WWW edition (translation + commentary + transliteration; substring variants included, e.g. "attachment" includes "non-attachment"). They measure presence in Sivananda's book, not in the app. A rate limit (429) stopped measurement partway; unmeasured terms are marked "not measured" rather than estimated.

Cap reminder: 1–3 marked terms per lesson, first occurrence only. This glossary is the candidate pool, not a per-lesson quota.

**Governing rule (Prima, Dec 26, 2026):** if a word appears in its Sanskrit form without its English form alongside, it gets a definition. That moved ahimsa, Vishvarupa, vibhuti, krodha, lobha, dvandva, nirvana, jiva/jivanmukta, dehin, kshara/akshara, vyakta, avyakta, loka, yuga, Avatara, samadhi, sannyasa, tyaga, manas, chitta, prana, Sankhya, Vedanta, Upanishads, and guru from MAYBE to SURE.

## SURE — definitely define (64 entries)

| Term (aliases) | Inline definition (one sentence) | Why sure / where |
|---|---|---|
| **gunas** (the three gunas) | The three qualities woven through all of nature and mind — sattva (clarity), rajas (activity/desire), and tamas (inertia) — whose mix shapes how you think and act. | 28 match-lines for "gunas", 66 for "guna"; whole of ch. 14, central in ch. 3, 13, 17, 18. The example term that started this. |
| **sattva / sattwic** (Sivananda spelling: Sattwa) | The guna of clarity, balance, purity and light; sattwic means shaped by that quality. | Separate tappable entry from gunas: ch. 14, 17, 18 classify food, faith, action, knowledge etc. by guna, so users meet the adjective alone. |
| **rajas / rajasic** | The guna of activity, passion, restlessness and desire; rajasic means driven by that quality. | Separate entry, same reason as sattva. |
| **tamas / tamasic** | The guna of inertia, dullness, darkness and delusion; tamasic means weighed down by that quality. | Separate entry, same reason as sattva. |
| **dharma** | Your duty and the right order of things — what is yours to do, done in line with truth; not just "religion." | 39 match-lines; ch. 1, 2, 4 (4.7-8), 18. Meaning shifts by context (duty / righteousness / doctrine / one's nature) — see context flags. |
| **swadharma** (one's own duty) | Your own duty, the work that fits your nature and place in life, as opposed to someone else's path. | 3.35 and 18.47 are lesson-grade verses ("better one's own duty, imperfect, than another's done well"); cold-start lesson 3 is built on 3:35. |
| **karma** | Action — and the law that actions bear fruit: what you do shapes what comes back to you, now and later. | 167 match-lines. Define despite the pop-English sense: in the Gita it primarily means action/work and its consequences, not just "what goes around comes around." |
| **yoga** | A disciplined path of union — joining the self to the Divine; in the Gita it names whole paths (of action, devotion, knowledge, meditation), not physical exercise. | 248 match-lines, every chapter title. Define precisely because the exercise sense will mislead. |
| **karma yoga** | The path of selfless action: doing your duty fully while giving up claim to the results. | Ch. 3, 5. Users will meet the compound; the gloss prevents "yoga class" reading. |
| **bhakti / devotion** | Loving devotion to God — trust, surrender and love directed to the Divine, not just belief. | bhakti 14 match-lines; devotion 54. Whole of ch. 12, major in ch. 9, 11, 18. |
| **jnana / knowledge (wisdom)** | Spiritual knowledge: direct understanding of the Self and reality, not information or book-learning. | jnana 4 match-lines (Sanskrit spelled jnaana); ch. 4, 13. "Knowledge" in translation needs the gloss or it reads as ordinary learning. |
| **atman / the Self** | Your true Self — the eternal, unchanging consciousness in you, distinct from body, mind and ego. | Atman 56 match-lines; ch. 2, 6, 13, 15. Capital-S Self vs lowercase self is a comprehension blocker throughout. |
| **Brahman** | The Absolute: the one ultimate Reality underlying everything, infinite and unchanging. | 76 match-lines; ch. 8 is titled for it. Must distinguish from Brahma (creator god) and Brahmana (priestly class) — see flags. |
| **prakriti / Nature** | Nature: the material, changing side of reality — body, mind, senses and the whole manifested world, made of the three gunas. | 36 match-lines; ch. 3, 7, 9, 13, 14. Capital-N Nature in translation is a technical term. |
| **purusha / Spirit (the Person)** | The conscious Spirit, the witnessing Self that stands apart from Nature (prakriti) and its changes. | Not measured (rate limit); paired with prakriti in ch. 13, developed in ch. 15. Without it, ch. 13 lessons don't parse. |
| **Purushottama / the Supreme Person** | The Supreme Person — God as higher than both the perishable world and the imperishable Self. | 8 match-lines; ch. 15. Chapter-specific but central there. |
| **maya** | The Divine power of appearance that makes the one Reality look like a separate, changing world — and makes us take it as final. | Not measured; ch. 7, 18. Common in pop usage with a vaguer meaning; gloss pins it down. |
| **samsara** | The cycle of birth, death and rebirth that beings move through until liberation. | Not measured; assumed background in ch. 2, 8, 13, 15. First-time readers need it to follow "rebirth" verses. |
| **moksha / liberation** | Liberation: freedom from samsara and from bondage to desire and ego — the Gita's final goal. | liberation 27 match-lines; ch. 5, 8, 18 (ch. 18 title). |
| **vairagya / dispassion** | Dispassion: loosening desire's grip on sense-objects, so the mind can rest in the Self. | Not measured; key practice term in ch. 2, 6, 13, 15, 18. Sivananda usually translates it, so mark "dispassion." |
| **renunciation** | Giving up attachment to actions and their fruits — in the Gita, inner letting-go while still acting, not necessarily leaving the world. | 41 match-lines; ch. 5 and 18 titles. The Gita's redefinition vs the everyday sense is the whole point of ch. 5. |
| **attachment / non-attachment / detachment** | Attachment is clinging to people, things or outcomes as "mine" and needing them to go a certain way; non-attachment is acting fully without that clinging. | attachment 65, detachment 5 match-lines; everywhere, esp. 2.47-48 (cold-start lesson 1). Core practice vocabulary. |
| **equanimity** | Evenness of mind in success and failure, pleasure and pain — steadiness that circumstances don't knock over. | 4 match-lines but pivotal (2.48 "equanimity is called Yoga"). Rare word, load-bearing verse. |
| **discrimination** | The ability to tell the real from the unreal, the Self from the not-Self — discernment, not prejudice. | 12 match-lines; ch. 2, 13, 18. Modern readers will import the wrong sense without a gloss. |
| **the senses (indriyas)** | The five sense-faculties (seeing, hearing, smelling, tasting, touching) plus the mind that coordinates them — the channels through which desire pulls. | senses 72 match-lines; ch. 2, 3, 5, 6, 13, 15. Ordinary word, technical role. |
| **egoism (ahamkara)** | The "I-maker": the sense of "I" and "mine" that claims doership and ownership and hides the Self. | egoism 23 match-lines; ch. 3, 7, 13, 16, 18. Not mere selfishness — gloss prevents that reading. |
| **intellect (buddhi)** | The discriminating faculty that decides and discerns, higher than the wavering mind; when steady, it guides the senses. | Not measured; ch. 2, 3, 6, 18. Needed to follow the chariot / hierarchy-of-faculties verses (3.42). |
| **desire (kama)** | Craving that pulls the mind toward sense-objects; in the Gita, desire (with anger and greed) is a chief enemy of peace. | desire 88 match-lines; ch. 2, 3, 16. Ordinary word, but its role as antagonist needs framing. |
| **sacrifice (yajna)** | An offering made for a higher purpose; in the Gita it expands from ritual offerings to any selfless act offered to God. | sacrifice 66, yajna 42 match-lines; ch. 3, 4, 9, 17. Meaning widens by context — see flags. |
| **austerity (tapas)** | Disciplined practice that burns away impurity — self-restraint of body, speech and mind, not self-punishment. | austerity 23 match-lines (tapas appears only in transliteration); ch. 17, 18. |
| **faith (shraddha)** | Deep trust and conviction that orients a person toward the Divine; the Gita says you become what your faith is. | faith 58 match-lines (shraddha only in transliteration); ch. 17 is built on threefold faith. |
| **meditation (dhyana)** | Sustained, one-pointed contemplation of the Divine/Self, stilling the mind's wanderings. | meditation 29 match-lines; ch. 6, 12, 13, 18. Define against the generic wellness sense. |
| **Self-realisation** | Directly knowing your true Self (atman) as one with Brahman — the goal the paths lead to. | 8 match-lines; preface and throughout. Hyphenated Sivananda spelling. |
| **steadfast / man of steady wisdom (sthitaprajna)** | One whose wisdom is steady and unshaken by pleasure, pain or desire — the Gita's portrait of the realised person. | steadfast 22 match-lines; 2.54-72 defines the type. Lessons will quote this portrait. |
| **delusion (moha)** | Confusion about who you are — taking body, ego and world as final reality; the root the teaching cuts. | delusion 25 match-lines; ch. 2, 4, 7, 14, 18. Not the clinical sense. |
| **the Field and the Knower of the Field (kshetra / kshetrajna)** | The Field is the body-mind and all that can be observed; the Knower of the Field is the consciousness that observes it. | kshetra 16, kshetrajna 7 match-lines (transliteration; English in translation); whole of ch. 13. One combined entry; mark either phrase. |
| **Om** | The sacred syllable symbolising Brahman, the Absolute; uttered in meditation and at the start of sacred acts. | Not measured; ch. 8, 9, 17. Short word, total blocker if unknown. |
| **the Vedas** | The ancient scriptures of India, source of ritual, duty and knowledge of the Self. | 27 match-lines; ch. 2, 9, 15, 17. Readers need to know what is being praised and also transcended (2.45-46). |
| **surrender / taking refuge** | Giving oneself over to God in trust, letting go of ego's claim to control outcomes. | Ch. 18.66 is the Gita's climactic verse; also ch. 7, 9. Phrase-level entry; mark "surrender"/"take refuge." |

| **samadhi** | Deep meditative absorption in which the mind rests one-pointedly in the Self. | 5 match-lines, mostly commentary. Real term, but the translation usually says "absorption/meditation," so users may rarely meet the Sanskrit. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **sannyasa** | Formal renunciation: the life-stage/path of one who has renounced worldly ties for liberation. | 4 match-lines; ch. 5, 18. Only needed if the app distinguishes it from tyaga; otherwise the renunciation entry covers it. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **tyaga** | Abandonment of attachment to the fruits of action, while still performing one's duty. | 4 match-lines, commentary; ch. 18. Same consideration as sannyasa — define the pair only if a lesson turns on the distinction. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **manas (mind)** | The wavering, desiring mind that coordinates the senses and must be steadied in meditation. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. Ch. 6 especially; distinct from buddhi (intellect). |
| **chitta** | The mind-stuff where impressions and memories are stored, and from which thoughts arise. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. Pair with manas/buddhi in explanation sheets. |
| **prana** | The vital life-force/breath energy that animates the body. | Not measured; ch. 4, 5, 8, 15. Familiar from yoga culture; gloss only if a lesson uses it technically. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **Sankhya** | The philosophy of enumeration: analysing reality into Spirit (purusha) and Nature (prakriti) and their evolutes. | 9 match-lines; ch. 2 title, ch. 18. Chapter-title word; define if lesson titles are shown. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **Vedanta** | The philosophy of the Upanishads: the Self is Brahman, and liberation is realising that identity. | 5 match-lines, commentary/introduction. Background label, rarely in verses. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **the Upanishads** | The philosophical concluding portion of the Vedas, teaching the identity of Self and Brahman. | 27 match-lines, mostly colophons ("the Upanishad of the Bhagavad Gita"). Define only if colophons/intro text are shown. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **guru** | A spiritual teacher who dispels ignorance and guides the disciple to Self-knowledge. | 21 match-lines. Common in English now, but with baggage; a gloss could reclaim it — or skip and let context work. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **Avatara (avatar)** | A descent of the Divine into the world in a form, to restore dharma. | 3 match-lines, preface/dedication spelling "Avatara"; concept in 4.7-8 without the word in translation. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **yuga** | A cosmic age/era; the Gita speaks of God appearing "age after age." | 5 match-lines; 4.8. Rare, and translation usually says "age." Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **loka (the worlds)** | A world or plane of existence (earthly, heavenly, etc.) within the manifested cosmos. | loka 37 match-lines but mostly transliteration/substrings; translation says "world(s)." Define the English phrase only if heaven/worlds lessons confuse. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **vyakta (the manifest)** | The expressed, visible world — reality in its manifested form. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. Ch. 2, 7, 8, 12; pair with avyakta. |
| **avyakta (the unmanifest)** | Reality in its unexpressed, seed state, before manifestation. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. Ch. 2, 7, 8, 12; pair with vyakta. |
| **kshara / akshara (perishable / imperishable)** | The perishable is all changing beings; the imperishable is the unchanging Self beyond them. | kshara 18, akshara 16 match-lines, transliteration only; ch. 8, 15. English words are semi-transparent. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **dehin (the embodied one)** | The Self as dwelling in a body, passing through its stages and beyond death. | dehin 7 match-lines, transliteration only; ch. 2. Translation phrase is understandable with atman defined. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **jiva / jivanmukta** | The individual soul (jiva); a jivanmukta is one liberated while still living. | jiva 2 match-lines, only as Jivanmukta. Commentary vocabulary, not verse vocabulary. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **nirvana** | Extinction of ego and desire; in Sivananda's preface, a synonym for Brahman/liberation. | 1 match-line, preface only. Users may import the Buddhist sense; define only if the word appears in app text. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **dvandva (pairs of opposites)** | Dualities like pleasure/pain, heat/cold, honour/dishonour that the steady person learns to endure evenly. | Ch. 2, 4, 7, 15. Phrase is fairly transparent. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **krodha (anger)** | Anger — with desire (kama) and greed (lobha), one of the three gates to self-destruction named in ch. 16. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. Also ch. 2's chain: desire blocked becomes anger. |
| **lobha (greed)** | Greed — grasping wanting-more; with desire and anger, a gate to self-destruction in ch. 16. | Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **Vishvarupa (cosmic form)** | Krishna's universal form, in which Arjuna sees all beings and worlds within God. | Ch. 11. Proper-name-adjacent; the chapter explains itself narratively. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **vibhuti (divine glories)** | The manifestations through which God's splendour shines in the world ("I am the taste in water…"). | Ch. 10. List verses are self-explanatory; header gloss optional. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |
| **ahimsa (non-violence)** | Harmlessness in thought, word and deed toward all beings. | Ch. 13, 16, 17. Well known via Gandhi; gloss optional. Approved Dec 26, 2026: define when the Sanskrit form is displayed without its English form. |

## MAYBE — consider defining (8 entries)

These remain optional because their English forms are fairly transparent or they are header/list concepts rather than Sanskrit terms displayed alone.

| Term (aliases) | Inline definition (one sentence) | Why maybe / where |
|---|---|---|
| **the four classes (Brahmana, Kshatriya, Vaishya, Shudra)** | The four traditional orders of society — priest/teacher, warrior/ruler, merchant/producer, labourer/servant — classified by quality and work. | Ch. 4, 18. Sensitive and context-heavy; a one-sentence card may do more harm than an explanation-sheet treatment. Decide deliberately. |
| **divine and demoniacal qualities** | Two opposed sets of traits — divine qualities (fearlessness, purity, compassion…) that liberate, and demoniacal ones (pride, anger, greed…) that bind. | Ch. 16. The lists largely self-explain; a header gloss could help, per-virtue glosses would swamp the cap. |
| **sin / merit** | Sin is action that binds and degrades; merit is action that purifies and uplifts — both still within karma's economy. | Frequent in translation. The Christian sense of sin can mislead; a gloss could help, but many lessons won't need it. |
| **heaven / hell** | Temporary realms of reward or suffering reached by merit or demerit, not final liberation. | Ch. 2, 9, 16. Define only to break the eternal heaven/hell assumption if a lesson raises it. |
| **oblation / ghee / altar** | An oblation is an offering poured into the sacrificial fire; ghee is clarified butter, the classic offering. | Ch. 4.24 imagery. Concrete nouns; gloss if that verse is a lesson. |
| **fruits of action** | The results/consequences of what you do, which the Gita teaches you to act without claiming. | Phrase-level; 2.47 and everywhere. Arguably sure — demoted only because attachment/karma entries cover the idea. Promote if lessons use the phrase heavily. |
| **self-restraint / sense-control** | Governing the senses and mind rather than being dragged by them. | Frequent virtue vocabulary. Transparent English; gloss adds little. |
| **contentment / serenity / purity** | Contentment: satisfaction with what comes; serenity: calm clarity; purity: freedom from impurity of motive and mind. | Ch. 12, 16, 17, 18 virtue lists. Defining each virtue would flood lessons; pick at most the one a lesson turns on. |

## Grouping decisions

- **gunas vs sattva/rajas/tamas:** separate tappable entries. "Gunas" gets the overview card; each guna and its adjective (sattwic/rajasic/tamasic) gets its own, because ch. 14/17/18 lessons use them individually. Marking "gunas" and a specific guna in the same lesson counts as two of the 1–3 slots — avoid unless the lesson is about the gunas themselves.
- **Sanskrit + English alias = one entry.** Mark whichever form appears (bhakti or devotion, prakriti or Nature, atman or Self). Do not mark both forms in one lesson.
- **Field/Knower** is one combined entry; **kama/krodha/lobha** are separate tappable entries; teach them as a trio in the ch. 16 explanation sheet.
- **renunciation, sannyasa, and tyaga** are all sure entries under the Sanskrit-form rule; the explanation sheet should still teach their distinction (ch. 18.1-12) rather than treating them as synonyms.
- **karma / karma yoga / yoga** are three entries with distinct cards; a lesson should normally mark at most one of them.

## Terms whose meaning shifts by context (need verse-specific gloss or careful card)

- **dharma** — duty, righteousness, doctrine/law, one's nature, religion. The card above is the safe general version; ch. 1 (family dharma), 4.7-8 (cosmic order) and 18.66 (all dharmas) may want lesson-specific wording in the explanation sheet.
- **karma** — action, ritual action, the law of consequences, accumulated past action. Card covers the first and third; flag in sheet when a verse means ritual/work specifically.
- **yoga** — path, discipline, union, equanimity (2.48), skill in action (2.50). Card gives the path sense; 2.48/2.50 lessons should gloss locally.
- **sacrifice (yajna)** — Vedic ritual offering (ch. 3-4) vs any selfless offering (4.24-33, 9.27). Card bridges both; sheet should say which sense a verse uses.
- **knowledge (jnana)** — Self-knowledge vs scriptural/ritual knowledge (ch. 4, 13, 18 classify knowledge by guna). Card pins the Self-knowledge sense.
- **Brahman vs Brahma vs Brahmana** — Absolute vs creator god vs priestly class. Spelling-similar; never auto-mark by substring. Brahmana belongs to the four-classes maybe-entry, not the Brahman card.
- **Self vs self** — capitalisation carries the doctrine. If app text lowercases, the atman card must do the work; consider marking "Self" only when capitalised/technical.
- **Nature (prakriti)** — technical term vs ordinary nature/scenery. Mark only capital-N/technical uses; cold-start lesson 4 ("influence of nature in your actions," 3:27) is exactly the technical sense in lowercase dress.
- **faith** — trust in God vs threefold guna-classified faith (ch. 17). Card covers trust; ch. 17 sheet should carry the classification.
- **renunciation** — outer abandonment vs inner non-attachment; the Gita argues for the second. Card states this; do not let a card imply quitting one's duties is the teaching.

## Notable exclusions, and why

- **Proper names:** Krishna, Arjuna, Sanjaya, Dhritarashtra, Kurukshetra, Mahabharata, Vyasa, and the ch. 1/10/11 name lists. Narrative context identifies them; dotted underlines on names would eat the per-lesson cap. If onboarding needs a "who's who," that's a separate card, not glossary entries.
- **vasana / samskara:** 0 match-lines in Sivananda's edition. Real concepts in later Vedanta, but users won't meet the words in this text; exclude unless explanation sheets introduce them — and then prefer not introducing them.
- **Ishvara:** 0 match-lines. Sivananda says God/Lord/Supreme Being. Exclude.
- **tapas / shraddha as Sanskrit forms:** appear only in transliterated verse lines; the translation says austerity/faith. Entries are under the English words.
- **kshetra/kshetrajna, kshara/akshara, dehin as Sanskrit forms:** transliteration-only; entries are under the English phrases.
- **Everyday virtue nouns** (humility, forgiveness, fortitude, vigour, truthfulness, compassion, etc. from ch. 12/13/16/18 lists): transparent English; defining them would flood lessons and dilute the cap. The explanation sheet can dwell on the one a lesson turns on.
- **Archaic translation words** (thou/thy, verily, slay, foe, chariot imagery): comprehension friction, but not concepts; a glossary card per archaism is the wrong tool. If the app's verse text is Sivananda's, consider modernising pronouns in display text instead — a product decision, not a definition.
- **Food/body specifics in ch. 17** (sattwic/rajasic/tamasic food lists): the guna adjective entries cover the concept; per-item glosses unnecessary.

## Method and limits

- Read the DLS WWW edition contents/preface and measured match-lines for candidate terms across the full text (translation + commentary + transliteration). Counts above are those measurements; substring variants are included and noted.
- Cross-checked the app repo via GitHub connector: lesson headlines are plain-English paraphrases with verse refs (cold-start file read in full; CLAUDE.md confirms 396 lessons in `finalClusters_FINAL_v2.json`). The full lesson JSON and the app's shipped verse translation were not read end-to-end, so per-lesson term occurrence in the app is inferred from verse references + Sivananda text, not measured in the app.
- A 429 rate limit stopped one measurement batch; vairagya, samsara, moksha, maya, purusha, sattwa, rajas, tamas, Om, prana, indriya, buddhi, manas, ahamkara, chitta were not frequency-measured. Their inclusion rests on chapter centrality, marked "not measured" above. Do not retry that batch in this task per the rate-limit stop.
- The local clone at `~/workspace/sattvic-terms/sattva-utils-and-app` was incomplete (only `.git` internals) and flagged by an execution-risk check; no git commands were run in it and no repo code was executed. Repo data was read only through the GitHub connector.
- Definitions are original one-sentence glosses, not copied from Sivananda's commentary.
