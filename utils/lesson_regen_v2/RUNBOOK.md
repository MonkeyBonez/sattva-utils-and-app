# Lesson regeneration runbook

Repeatable process for regenerating the app's lesson dataset with an LLM
(first run: Claude Fable 5, July 2026). Read `RUBRIC.md` first — it is the
quality bar; this file is the mechanics. `STATUS.md` tracks progress and is
the resume point for any session.

## Stage 1 — Audit the current set

For each chapter 1–18, load (a) the chapter's verses from
`Bhagavad-Gita-Verses-iOS-App/Shared/Resources/verses-formatted.json` and
(b) the current lessons anchored in that chapter (filter the live source of
truth by `best_verse` / first `verses` entry). Judge each lesson against the
rubric and record in `audit/audit_chNN.json`:

```json
{"cluster_id": 137, "text": "…", "verdict": "keep|rewrite|drop",
 "reasons": ["vague-template", "not-everyday", "span-too-wide", "duplicate-of:42"],
 "salvage": {"verses_ok": true, "best_verse_ok": true, "copy_ok": false},
 "note": "good bound 5:8-9; rewrite copy to name the concrete behavior"}
```

Close the stage with `audit/audit_summary.md`: verdict tallies, per-chapter
coverage gaps (teachable passages with no surviving lesson), the everyday-
filter kill list, and the famous-teachings checklist (2:47 mandatory; 2:14,
2:62-63, 3:35, 4:7-8, 6:5-6, 6:35, 12:13-14, 16:21, 17:15, 18:63, 18:66…).

## Stage 2 — Generate per chapter

For each chapter: reread its verses, take the audit's keep/rewrite salvage
plus coverage gaps, and draft new lessons per the rubric into
`drafts/draft_chNN.json` (schema in RUBRIC.md — including the user-facing
`context` and `why` fields — no `cluster_id` yet, `source` =
`"v1:cluster_<id>"` or `"new"`). Never force a lesson to cover a chapter. Audit (stage 1) and drafting (stage 2) for
a chapter may be done in a single combined pass — both artifacts are still
written separately.

## Stage 3 — Consolidate & dedup

1. Concatenate all drafts; run `validate_lessons.py --drafts 'drafts/draft_ch*.json'`.
2. Embedding pass over all draft texts (E5-small-v2 via the repo venv);
   review every pair with cosine > 0.90: merge (best copy wins, `verses`
   unioned, anchor = most recognizable verse) or deliberately differentiate
   the copy. Log every decision in `drafts/dedup_report.md`.
3. Sort by (chapter of best_verse, best_verse), assign `cluster_id` 0..N-1,
   write `../Scripts/outputs/Final V2/finalClusters_V2.json`.

## Stage 4 — Cold start

Curate `../Scripts/outputs/Final V2/cold_start_lessons_v2.json`:
`{"source": "finalClusters_V2.json", "lessons": [{cluster_id, text, verses,
bestVerseForUnit, best_verse, position}]}` — ~12 entries, `position` 1..K
(consumed in order by new users with no bookmarks). Position 1 = the 2:47
lesson. Spread across life domains (work stress, anger, anxiety, envy,
discipline, relationships, failure, overthinking) and ≥8 chapters.

## Stage 5 — Validate, rebuild, QA, sync

From repo root with `.venv` active:

```sh
python utils/lesson_regen_v2/validate_lessons.py \
    "utils/Scripts/outputs/Final V2/finalClusters_V2.json" \
    --embeddings --cold-start "utils/Scripts/outputs/Final V2/cold_start_lessons_v2.json"

python utils/Scripts/generate_assets_from_final_v2.py   # lessons.txt + lesson_units.json
python utils/Scripts/build_embeddings.py                # E5-small-v2 NPZ
python utils/Scripts/npz_to_modelassets.py              # lessons_meta.json + lessons_f32.bin
python utils/Scripts/build_bookmark_map.py              # verse_to_lesson.json
python utils/Scripts/generate_cold_start_map.py         # cold_start_map.json
```

Check: `lessons_f32.bin` size == N×384×4; `verse_to_lesson.json` contains
`"2:47"`; every cold-start index < N. (Point the chain scripts at the V2
final JSON — check each script's input path/args before running.)

Retrieval QA (pass criteria in each bullet):

- `search_lessons.py` on ~5 real-life phrasings — top results topically sane.
- Full 72-emotion sweep (`batch_emotion_test.py` or the template-comparison
  harness) — no lesson appears in the top-3 of >10% of emotion queries; spot
  check 10 emotions against `outputs/emotion_test_analysis.md` expectations.
- `parity_check_coreml.py` — CoreML E5 still matches the Python embedder.

Sync + app verification:

```sh
python utils/Scripts/sync_assets_to_app.py        # dry-run; expect exactly 5 changed files
python utils/Scripts/sync_assets_to_app.py --write
cd Bhagavad-Gita-Verses-iOS-App && xcodebuild test -scheme "Bhagavad Gita Verses" \
    -destination 'platform=iOS Simulator,name=iPhone 16'
```

All 5 assets ship together, always — Swift indexes lesson arrays without
bounds checks, so a partial sync of a smaller dataset can crash the app.

Finish: simulator smoke (fresh-install cold-start pick, longest lesson on the
lock-screen widget, 2:47 explainer), commit the final JSON and the synced app
assets as separate commits, update `CLAUDE.md` (source of truth → Final V2).

## User-data notes (verified July 2026, no migration needed)

- Current weekly pick is served from stored `{lessonText, chapter, verse}` —
  unaffected mid-week; next pick computes over the new set.
- `WeeklyShownHistory` old indices are only used via `Set.contains` — worst
  case a few new lessons are suppressed from picks for up to 180 days.
- Bookmarks are verse-global-indexed and remap through the new
  `verse_to_lesson.json` automatically.

## V4 — blind rewrite + fresh missed-lesson read (Nov 2026)

A second pass that re-derives every line from the verses alone, then lets the
user choose between the staged V3 line and the blind line. Inputs/outputs live
in `drafts/v4/`; nothing touches `finalClusters_V3_staged.json` or app assets.

1. **Blind read.** `drafts/v4/input/chNN_verses.json` holds verse text only.
   Subagents (Opus 5.5, fresh context, forbidden from reading any lesson file)
   read whole chapters, choose their own spans, and write one line per
   everyday teaching, no rubric, no length limit →
   `blind/blind_ch*.json` `[{verses, best_verse, line, note}]`.
2. **Assemble.** `python3 v4_assemble.py` matches blind drafts to current
   lessons by verse overlap (anchor verse inside the draft span, or Jaccard
   ≥ 0.34). Unmatched drafts become *new candidates*. It writes
   `gapfill_request.json` (current lessons with no blind line → blind-write
   them into `blind/gapfill.json`) and `length_request.json` (lines outside
   30–72 → length-only trims into `blind/length_fixes*.json`). Re-run after each.
3. **Overlap check.** Assembly also writes `overlap_input.json` (every final
   line + shared-verse and E5 nearest-neighbour hints). E5-small saturates
   (~0.86–0.90 for loosely related lines), so a threshold alone either chains
   unrelated lessons or misses repeats; an Opus judge reads every line and
   writes disjoint `overlap_groups.json`
   `[{label, strength: duplicate|close, note, members}]`. Re-run assembly.
   Groups reference item ids — redo the overlap check if blind drafts change.
4. **Review.** Open `drafts/v4/lesson_review_v4.html` (single self-contained
   page; autosaves in the browser). Per item: verse text, current line, blind
   line (+ pre-trim original), overlap group with jump links; choose / edit,
   approve, flag, reject (new) or drop (rewrite). "Overlap groups together"
   ordering reviews each group in one sitting. **Export review backup.**
5. **Apply.** `python3 v4_apply.py <backup.json>` →
   `drafts/v4/finalClusters_V4_staged.json` (sorted by anchor, contiguous
   ids; warns when a `duplicate` group keeps 2+ members; fails if 2:47 is
   gone). New lessons have empty `context`/`why` — write those next, from
   verses + approved line, then rejoin the validate/rebuild/sync chain above
   (bump `LessonCorpusMigration.currentVersion`).
