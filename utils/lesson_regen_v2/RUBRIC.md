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

## Copy rules

- **MUST** be 30–72 characters (widget hard ceiling is 72; target 40–65).
- **MUST** be a single line: no newlines, no leading/trailing whitespace, must
  not start with `#` (the embeddings builder skips such lines).
- **MUST** be imperative second person, present tense — starts with a verb, or
  with "When ⟨situation⟩, ⟨imperative⟩."
- **MUST** be self-contained: no "this verse", no "the Lord/Krishna says", no
  Sanskrit terms beyond ones English absorbed (karma, yoga, meditation).
- **MUST** name a concrete behavior, situation, or inner move — something a
  reader could recognize themselves doing or failing to do.
- **MUST NOT** use template abstractions: "Cultivate X to achieve Y",
  "Embrace X for inner peace", "in all aspects of life", or any phrasing that
  would fit fifty different verses equally well.
- **MUST NOT** share its first three words with any other lesson; openers
  should vary across the whole set (validator warns at >3 uses of an opener).
- **SHOULD** carry the natural emotional vocabulary of its subject (anger,
  fear, envy, restlessness, grief, craving) — guidance search embeds these
  lines against emotion-phrased queries — without keyword stuffing.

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
