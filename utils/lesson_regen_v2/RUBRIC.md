# Lesson rubric — V2 regeneration

The bar every lesson must clear. A lesson that fails any MUST rule is rewritten
or dropped; there are no per-chapter quotas — the set is exactly as large as the
number of lessons that clear this bar (hard floor: **more than 52 total**, one
year of weekly picks). **Never force a lesson into existence**: a chapter
contributes only where genuine everyday wisdom lives in its verses — a light
or empty chapter is an honest outcome, not a gap to fill.

## What a lesson is

One short line of practical wisdom, grounded in a specific verse span, that a
person can act on this week. It appears verbatim on the lock-screen widget, is
streamed verbatim by the stub explainer on low-end devices, and is the *sole
content seed* for the on-device LLM explainer (`The lesson: "<text>"` — the
model is forbidden from quoting the verse). It must stand entirely on its own.

## Copy rules (v3 — calibrated with the user, Aug 2026)

The voice is **scriptural-plain**: the timeless didactic register (fulfill,
endure, abandon, duty, attachment, moderation) — dignified without weight,
never conversational, never clever. Calibrated worked examples live in
`drafts/copy_v3.json`; when in doubt, match those.

- **MUST** be 30–72 characters, single line, no leading `#`, no newlines.
- **Match the verse's insight, not its grammar.** Command-form and law-form
  ("Attachment grows from what you dwell on") are both valid; pick whichever
  carries the teaching. Narrative verses (ch. 1) may yield a derived law.
- **Universal over particular.** State the principle at its most general
  ("in all things", "in the world"); enumerations and scenarios belong in
  `context`/`why`. Universality is a virtue; *vagueness* — a line that fits
  fifty verses equally well — is the sin. Any shape (even "X to gain Y") is
  fine if the line could only belong to its verse. Generalize past the
  verse's own framing when the teaching isn't bound to it ("any outcome",
  not "both outcomes" — the verse's win/lose binary is its scene, not its
  teaching); one covering word beats an enumeration ("what a conflict
  affects", never "who or what").
- **Second clauses must be load-bearing**: the reason ("neither lasts"), the
  instruction ("watch it closely"), or the other half of the action ("let go
  of the rest"). Never ornament, never rhetoric ("even heroes tremble") —
  and never restatement: a clause that says the first clause again in other
  words ("…nothing stays one form") is ornament too. A short line that ends
  early beats a balanced line whose second half adds nothing.
- **Carry the verse's balance and twist.** The Gita teaches in antitheses
  (pleasure/pain, work/fruits, raise/lower); keep both sides. Where the verse
  turns on a paradox, keep the turn. An added word is justified when it
  counterweights the other half ("act *fully* … untainted"). But keep the
  contrast only when the contrast *is* the teaching: a comparison that is
  scaffolding (the wise vs. the ignorant in 3:25) drops out of the line —
  "Serve the good of all with full devotion" — and lives in `why`.
- **No imported imagery.** Even verse-native images (tortoise, lotus, sea)
  stay out of the line unless the image is the only honest way to state the
  teaching; the image lives in `context`/`why`.
- **Vocabulary — concepts yes, costume no:** the Gita's *concepts* are house
  vocabulary (duty, attachment, moderation, evenness, fruits of labor), but
  its *diction* is not ("faintheartedness", unglossed "yoga", devotional
  register). No term may require tradition-knowledge to carry the line's
  full meaning. A warm universal word beats a devotional/technical term
  (heart > devotion; "who you are" > "what you are"). Heavy words
  (liberation, surrender) are judged by their meaning *in that verse*, not
  banned globally. No modern idiom ("ride out"), no clinical words
  ("monitor").
- **Universalize the action.** State the teaching at the level anyone's life
  meets it, not the level the scene happened: "seek guidance", not "ask to
  be taught". The scene lives in `context`; the line must work for a reader
  who will never open the Gita. Distill, don't quote — verse-exact phrasing
  survives only when it is already universal English currency (2:47).
- **Lock-screen positivity.** Lead with the virtue to adopt, not the flaw to
  shed ("Rise with courage…", never "Cast off faintheartedness…"). Negation
  only as the trailing contrast clause.
- **The everyday filter governs the line's framing too.** When a verse's
  consolation or reasoning is metaphysical, the line universalizes to the
  observable law (change is the nature of life); the deeper reading lives in
  `why`.
- **End on the actionable note** when a line carries both law and
  instruction: "No sincere effort is ever wasted; begin anyway."
- **Gentle strength**: the reader ends the line feeling capable — fear
  "arises" rather than "grips"; "release" rather than "surrender".
  Normalize before instructing when the verse meets a hard moment
  ("Fear is natural; …"). A verse's harsh judgment word ("a thief", 3:12)
  universalizes to the law it enforces ("life sustains those who sustain
  it") — state the reciprocity, not the accusation.
- **Exact agency**: place the power where the verse puts it — neither
  inflated ("you alone") nor diluted ("your effort").
- **Precision words are worth their cost** ("despite *its* imperfections").
  Length is fine when every word works; dead weight is the only enemy.
- **V1 verbatim can win.** A rewrite must beat the incumbent line, not
  replace it by default.
- **Cadence variety across the set**: mix single clauses, commas, semicolons,
  colons — no punctuation template may dominate (the em-dash two-beat was
  V2's tell; don't let the semicolon become v3's).
- **MUST NOT** share first three words with another lesson (validator warns
  at >3 uses of an opener).
- **SHOULD** carry the natural emotional vocabulary of its subject (anger,
  fear, grief, craving) — guidance search embeds these lines against
  emotion-phrased queries — without keyword stuffing.
- Thematic siblings are legitimate: the same principle through a different
  lens (2:47 work/fruits vs 18:66 done/release) is two lessons, not a
  duplicate; differentiate the lens, and record accepted pairs in the dedup
  report.

## Selection rules (the everyday filter)

- **MUST** answer: *what would someone do differently this week — at work, at
  home, in a relationship, or inside their own head?*
- Purely metaphysical/cosmological content (cosmic form, cycles of creation,
  states after death, ontology of field/knower) is **excluded** unless it
  translates directly into practice. Translation is encouraged where honest:
  Ch 2's immortality verses → perspective in grief; Ch 11 → humility and awe;
  Ch 1 → moral paralysis, dread before a hard conversation, duty vs. loyalty.
- **MUST** be faithful to what the verses actually say — a compression of the
  passage's teaching, not a generic proverb pinned to a verse number.
- Famous teachings are guaranteed a lesson when they pass the everyday filter;
  **2:47 is mandatory** (pinned by `VerseExplainerTests`).

## Explanation fields (user-facing, required)

Every lesson carries two short prose fields written for the app user, to be
read alongside the verse text:

- `context` — read **before** the verses: scene-setting that orients a reader
  about to read the span — who is speaking, what prompted this passage, where
  we are in the dialogue. It primes the reader to see the lesson emerge from
  the verses themselves; it must NOT paraphrase the verses' content, state
  the teaching, or overlap with `why`. Plain language, no verse numbers, no
  "in this verse".
- `why` — read **after** the verses: the bridge from what the text said to
  what the reader should do — the justification a thoughtful reader would
  want before trusting the lesson line. This is where the teaching is
  connected to everyday life; it must not merely restate `context`.

Both must stand on their own without the app open to a commentary. Target
80–280 characters each.

## Verse-bound rules

- `verses`: each entry is a contiguous span **within one chapter** —
  `"ch:v"` or `"ch:start-end"`. Span ≤6 verses preferred, ≤10 hard max.
- A genuinely repeated teaching across chapters becomes **one lesson** whose
  `verses` list holds multiple spans (decided in the dedup pass, logged in
  `drafts/dedup_report.md`) — never two near-identical lessons.
- `best_verse`: the single anchor, **inside one of the spans**, chosen as the
  verse a reader would most recognize. Navigation lands here (the asset chain
  prepends it as the first unit; the weekly pick opens `units.first`).
- `bestVerseForUnit` = `[best_verse]`, always exactly one entry, never null.
- Minimize span overlap between lessons; when a famous verse is contested, the
  canonical lesson must own it (`build_bookmark_map.py`: lowest index wins).

## Output schema (per lesson, V1.1-compatible)

```json
{
  "cluster_id": 0,                  // contiguous 0..N-1, assigned at consolidation
  "text": "…",
  "verses": ["2:47", "5:8-9"],
  "bestVerseForUnit": ["2:47"],
  "best_verse": "2:47",
  "context": "…",                   // user-facing: what is happening in the passage
  "why": "…",                       // user-facing: why these verses yield this lesson
  "source": "v1:cluster_137"        // or "new"; ignored by the asset chain
}
```

Drafts (`drafts/draft_chNN.json`) use the same schema without `cluster_id`.
