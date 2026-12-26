# Regeneration status

## V4 blind rewrite — IN REVIEW (Nov 2026)
Blind read of all 701 verses done (269 drafts, Opus 5.5, verses-only context).
93/93 current lessons have a blind alternative (92 matched + 1 gap-filled);
177 new candidates (143 on verses no lesson covers); all lines 30–72 after the
length pass; 57 overlap groups (19 duplicate, 38 close) over 163 items.
Next: user reviews `drafts/v4/lesson_review_v4.html`, exports the backup →
`v4_apply.py` → context/why round for approved lines. See RUNBOOK "V4".

## V2 (shipped)

Stage: **COMPLETE (2026-07-21)** — 77 lessons shipped to the app.
Final: `outputs/Final V2/finalClusters_V2.json` (+ cold_start_lessons_v2.json).
Validator: 0 errors. Emotion sweep + parity: pass (see QA_REPORT.md).
Assets synced (5 files) · iOS tests 65/65 green · simulator launch smoke OK.
Commits: submodule c0f646f (5 assets) · outer a11b252 (data + process + docs).
Run: Fable 5, started 2026-07-21.

| Ch | Audited | Drafted | V1 lessons | Draft count |
|----|---------|---------|-----------|-------------|
| 1  | ☑ | ☑ | 0  | 5 |
| 2  | ☑ | ☑ | 49 | 14 |
| 3  | ☑ | ☑ | 44 | 8 |
| 4  | ☑ | ☑ | 21 | 3 |
| 5  | ☑ | ☑ | 25 | 4 |
| 6  | ☑ | ☑ | 41 | 7 |
| 7  | ☑ | ☑ | 26 | 4 |
| 8  | ☑ | ☑ | 15 | 2 |
| 9  | ☑ | ☑ | 16 | 3 |
| 10 | ☑ | ☑ | 8 | 2 |
| 11 | ☑ | ☑ | 9 | 3 |
| 12 | ☑ | ☑ | 12 | 4 |
| 13 | ☑ | ☑ | 17 | 1 |
| 14 | ☑ | ☑ | 15 | 2 |
| 15 | ☑ | ☑ | 9 | 1 |
| 16 | ☑ | ☑ | 25 | 3 |
| 17 | ☑ | ☑ | 17 | 4 |
| 18 | ☑ | ☑ | 46 | 7 |

Remaining stages: 3 consolidate/dedup → 4 cold-start → 5 validate/rebuild/QA/sync.

Notes:
- Validator self-test on V1.1 (`--allow-gaps`): 10 errors, 178 warnings — matches
  the audit findings (ch1 empty, cluster 223 broken, spans >10, template copy).
- Cluster 223 ("Practice dispassion…", no verses) audited under its topical home
  (ch 6 dispassion/abhyāsa-vairāgya context) as a drop/replace.
- Review artifact: https://claude.ai/code/artifact/6d48ed07-74b5-4720-98ee-be13b75c7a4e
