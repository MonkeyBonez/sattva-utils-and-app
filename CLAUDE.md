# Gita Project — repo guide

A SwiftUI Bhagavad Gita verses app with home/lock-screen widgets, weekly
notifications, and an on-device ML feature that maps an emotion (typed, picked
from an emotion wheel, or chosen by color) to a relevant verse/lesson.

## Layout

- `Bhagavad-Gita-Verses-iOS-App/` — **git submodule**, the Xcode project. This is
  where all app code lives. Three targets: the app (`Bhagavad Gita Verses`),
  `Widgets`, and `App Intent Extension`. Shared code (models, inference, notifications)
  lives in `Shared/` and is compiled into multiple targets via explicit target
  membership in the pbxproj.
- `utils/Scripts/` — Python ML pipeline that generates the app's inference assets.
- `utils/website/`, `DesignExamples/`, `DemoAnimations/` — non-app design/reference
  material; not part of any build.

The submodule tracks branch `release/3.3-wip` (per `.gitmodules`). The submodule's
`main` is a stale divergent branch — do not base work on it.

## Building & testing (run inside the submodule)

```sh
cd Bhagavad-Gita-Verses-iOS-App
xcodebuild build -scheme "Bhagavad Gita Verses" -destination 'platform=iOS Simulator,name=iPhone 17 Pro'
xcodebuild test  -scheme "Bhagavad Gita Verses" -destination 'platform=iOS Simulator,name=iPhone 17 Pro'
```

Building the app scheme also builds the embedded Widgets and App Intent extensions.
Unit tests live in `BhagavadGitaVersesTests/` (Swift Testing) and cover the pure,
deterministic logic. The test target is a hosted bundle (`@testable import
Bhagavad_Gita_Verses`); its pbxproj wiring was added via the Ruby `xcodeproj` gem.

**Explanations are prewritten, never generated on the device.** `ExplanationPage` shows text from
`lesson_explanations.json`, keyed by lesson text, with separate text for each extra passage (`also`). Edit
`utils/lesson_regen_v2/drafts/v4/explanations.txt`, then run `build_explanations.py --write`. Tap-to-define words come from
`glossary.json`: edit `utils/glossary/build_glossary.py`, then run it with `--write`.

The app bundles no generative LLM weights. Apple Intelligence is used only for guidance
selection when available; it never generates explanation text. See `Shared/Inference/llm/ONDEVICE_LLM.md`.

Persistence keys are centralized in `Shared/Model/DefaultsKeys.swift` — add new
UserDefaults keys there, never as inline string literals (a typo orphans user data).

## On-device inference

Two independent flows, both consuming assets from the bundle:

- **Weekly pick** (`Shared/Inference/swift/WeeklyRotation.swift`, rules at the top): four fixed weeks, then
  every other week follows up on a bookmark and the rest follow the list. Back-to-back weeks never share a
  topic or theme, and nothing repeats until all lessons are shown. No embeddings or randomness: order, tags
  and matches are picked by hand (`weekly_lessons.json`). `WeeklyPickSync` persists one pick per week
  (Sunday anchor) in the App Group.
- **Guidance search** (`Bhagavad Gita Verses App/Models/GuidanceSearch.swift`): need first, then lesson.
  The emotion wheel and color picker use lessons picked by hand (`feeling_lessons.json`). Typed text is
  sorted into one of twelve needs (`GuidanceNeedSorter`: Apple Intelligence, else keywords); E5 shortlists
  the notes written for that need, and Apple Intelligence picks three (else the MiniLM cross-encoder).
  With no need, E5 + MiniLM search every lesson. Results: `utils/Scripts/guidance_eval/README.md`.
- **End of a lesson** (`LessonWheelView.swift`, `ExplanationPage.swift`): the wheel spins once and opens
  onto the explanation, then follows the finger. `WheelPhase` is the pure, tested description of it.

## ML asset regeneration → app

Source of truth for lessons: `utils/lesson_regen_v2/drafts/v4/trial/blind_ch*.json` (V4: 122 lessons,
130 passages, approved December 2026), with `drafts/v4/explanations.txt` for their explanations and notes
and `FEELINGS` in `audit_v4/audit_data.py` for the hand-made feeling map. A lesson's first unit is the
passage the weekly verse opens on; guidance can open any of them. The V2 set (77 lessons) and V1.1 (396)
remain for reference only.

Regeneration chain (from repo root, with the venv active — see `utils/requirements.txt`):

0. `utils/lesson_regen_v2/build_v4_assets.py` → `outputs/Final V4/*` + `outputs/feeling_lessons.json`
1. `generate_assets_from_final_v2.py "<Final V4>/finalClusters_V4.json"` → `Embeddings/lessons.txt`
   + `outputs/lesson_units.json`
2. `build_embeddings.py` → `Embeddings/lessons_e5_small_v2.npz`
3. `npz_to_modelassets.py` → `Embeddings/ModelAssets/{lessons_meta.json, lessons_f32.bin}`
4. `build_bookmark_map.py` → `outputs/verse_to_lesson.json` (+ `verse_to_lessons_all.json`)
5. `utils/lesson_regen_v2/build_weekly_lessons.py` (order and themes; matches in `weekly_matches.py`)
   → `outputs/weekly_lessons.json`. It reads the app's copies, so sync steps 1–4 first, then sync again.
6. CoreML models: `convert_e5_coreml.py`, `convert_minilm_ce_coreml.py`, verified with
   `parity_check_coreml.py` (models live under `Embeddings/ModelAssets/`).

**Final hop — copy into the app bundle:** `python utils/Scripts/sync_assets_to_app.py`
(dry-run by default; `--write` to apply), then `build_explanations.py --write`. It syncs the small JSON/binary index +
map files. The CoreML `.mlpackage` folders and tokenizers are large and change
rarely — copy those manually into `Shared/Inference/Retriever/Model`,
`Shared/Inference/cross-encoder/Model`, and the `Tokenizer` folders when regenerated.

## Known landmines

- **Notifications have one scheduler** (`Shared/Notifications/WeeklyNotificationScheduler.swift`):
  26 weekly `regular_*` requests, Sunday 09:00 local, re-reconciled on every foreground. It also
  prunes the retired `streak_*`/`weekly_lesson_reminder_*` IDs, so keep those prefixes listed.
- **One entry point for navigation**: widgets, the control intent, links and notification taps
  (`NotificationTapRouter`) all become a deep link handled by `BhagavadGitaApp.open`. In the UI,
  move between verses with `VersePager.navigate(to:)`, which queues behind a running transition.
- **Week identity is `WeekID`** (time-zone independent), used for weekly picks and streaks. Don't
  key anything on a raw local-midnight timestamp: it changes when the user travels.
  (Notification IDs still use one, deliberately; they are rebuilt on every reconcile.)
- **Guidance search sends `"query " + text`** on top of the tokenizer's own `query: ` prefix.
  Deliberate; a blind comparison (Dec 2026) found no quality difference either way.
- **Repo `.venv` is broken** (symlinks into a deleted Xcode-beta Python). The ML
  pipeline runs fine on system `python3` (has sentence_transformers/numpy/
  coremltools); rebuild the venv from `utils/requirements.txt` if you want it back.
- **All lesson assets ship together** (meta, bin, units, verse_to_lesson, weekly_lessons —
  plus `feeling_lessons.json` and `lesson_explanations.json`, app target only)
  via `sync_assets_to_app.py`. Lesson "ids" are array positions, so a partial sync after a
  dataset change mis-grounds or crashes: index accessors are bounds-checked and
  `FeelingLessons` checks its count, but keep the assets in lockstep. **Bump `LessonCorpusMigration.currentVersion` whenever a
  regen changes lesson count or order** — it triggers the one-shot reset of
  lesson-index-keyed state (`weekly_shown_history`).
- **Verses can belong to more than one lesson**, so carry the lesson index and passage with a pick
  (`LessonSession`, `GuidanceMatch`, `WeeklyPick`); never look a lesson up by its verse.
- **App Group migration**: `AppGroupMigration` v2 (`migrateStandardToAppGroupIfNeeded`) fixes a
  v1 bug where the migration read from the App Group instead of `UserDefaults.standard` and so
  never ran. v2 union-merges bookmarks and copies other keys only if absent. Keep it idempotent
  (guarded by `DefaultsKeys.appGroupMigratedV2`).

## Working rules

- **Do all work directly in the main session.** Claude subagents run only when the user names one.
- Ask before risky work (auth, money, data).
- **Worktrees** for app code must be created from inside `Bhagavad-Gita-Verses-iOS-App/`, after
  committing.
