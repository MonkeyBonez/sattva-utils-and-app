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
