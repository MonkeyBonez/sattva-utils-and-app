# Dedup pass — V2 drafts

E5-small-v2 pairwise cosine over all 77 draft texts (threshold 0.90), via
`validate_lessons.py --embeddings`. Three pairs surfaced; all three resolved by
**differentiation** (no merges — each pair is two genuinely distinct teachings
whose copy shared surface vocabulary).

| Cosine | Pair | Decision |
|--------|------|----------|
| 0.924 | 2:40 "Begin anyway — no sincere effort…" ↔ 6:37-40 "Keep going — no sincere step…" | Same promise applied at different moments (starting vs lapsing). Kept both; rewrote 6:40 copy to the restart angle: "When you fall off the path, resume — nothing you built is voided." |
| 0.915 | 1:45-47 "Admit when you are overwhelmed — that honesty is where wisdom begins" ↔ 13:8-12 "Measure your wisdom in humility, honesty, and self-restraint" | Distinct teachings (admitting overwhelm vs character-as-knowledge); overlap was token-level (honesty/wisdom). 1:47 → "…it opens the door to guidance"; 13:8 → "humility, patience, and self-restraint" (patience is in the verse list). |
| 0.909 | 1:45-47 ↔ 7:16-18 "Start from your honest motive…" | Resolved by the 1:47 rewrite above (shared "honesty/begins" vocabulary removed). |

Deliberately NOT merged (checked, semantically distinct, cosine < 0.90):
- 5:18 equal regard / 6:32 empathy scale / 12:13-14 no-hatred — three different relational moves.
- 2:47-48 results / 18:7-10 unpleasant duties / 9:27-28 dedication — different aspects of karma yoga.
- 14:16-17 act-aftermath / 17:8-10 food / 18:37-39 happiness time-profile — the three-guna lens at different grains.
- No multi-chapter verse merges were needed: unlike V1 (19 cross-chapter lessons), each V2 lesson keeps a single-chapter identity with repeated themes differentiated by angle instead.

## v3 revision (Aug 2026)

**Sibling recovery** — the audit's merge conservatism re-examined under the
rule "same principle through a different lens is a sibling, not a duplicate."
Four lessons recovered (73 → 77): 3:25 (wholehearted energy for the whole),
6:19 (sheltered attention, the verse's own flame simile), 12:18-19 (praise
and blame), 18:26 (the ideal worker's temperament). Re-judged as NOT
recoverable: 2:48 (evenness — now carried by the 2:50 line), 9:22 (divine
provision; fails the everyday filter honestly).

**Accepted pairs** (embedding >0.90, kept deliberately — distinct teachings,
shared antithesis syntax):
- 3:42 "Let judgment rule impulse…" / 14:17 "Judge an act by what it leaves behind…" (0.907)
- 2:56 "Rest yourself on who you are…" / 5:2 "Seek peace through action…" (0.904)
- 2:47 / 18:66 — pre-accepted from calibration (work-vs-fruits / done-vs-release)

**Read-through merge (94 → 93, Aug 2026).** With the user's pick of V1
verbatim for 2:60 ("Restrain the senses to maintain mental clarity"), 2:58
and 2:60 collapsed to the same lens (restrain senses → clarity) — not
siblings. Merged into one lesson: text = the 2:58 line ("Control your
senses to gain wisdom and clarity."), span 2:58-61 (2:59 continues the same
teaching), anchor 2:58, source v1:cluster_46+48; the 2:60-61 "even the
striving wise" vigilance angle lives in the merged `why`.

**Candidate-queue adoption (all 17 added, 77 → 94).** Embedding pass flagged 8
pairs >0.90 — all reviewed and accepted as siblings (distinct teachings,
shared syntax/token shapes): 3:5/17:28, 3:42/14:17, 2:56/5:2, 3:33/5:2,
13:8/17:16, 4:11/4:34, 3:33/15:3, 16:2/17:16. Note the deliberate virtue trio:
16:2 (outward conduct) / 13:8 (wisdom measured as character) / 17:16 (inner
thought-discipline). 4:34 lesson span trimmed to 4:34-35 so 4:33 anchors the
understanding-first lesson.
