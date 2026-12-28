# Guidance comparison, December 26, 2026

The messages in these files were made up for testing. None came from people using the app.
The app has since switched to the recommended approach; the text below is from before that.

**Recommendation: sort the need first, then let Apple Intelligence choose from the prewritten notes for that need.**
It gave the best picks on both typed text and the emotion wheel, and took about a third as long as sending it the full catalog.
It is not switched on in the app. The app still uses the full catalog, with E5 + MiniLM as backup.

## Results

18 typed problems that were not used while writing the notes, against the 119 new (V4) lessons.
Score is 0 to 2, weighted 50/30/20 like the app's random pick from the top three.

| Approach | Score | Helpful picks | Off-topic picks | Typical time | Slowest |
|---|---|---|---|---|---|
| **Need first, then Apple picks from that need's notes** (`needt_llm`) | **1.22** | 30% | **7%** | 0.57 s | 0.68 s |
| Need first, then MiniLM ranks (`needt_ce`) | 1.04 | 22% | 24% | 0.24 s | 0.29 s |
| Need first, then E5 ranks (`needt_conn`) | 1.00 | 22% | 22% | 0.19 s | 0.22 s |
| Apple + retrieval: E5 top 20, then Apple (`rag`) | 0.73 | 19% | 48% | 0.78 s | 0.86 s |
| Apple alone, full catalog (`llm`, in the app now) | 0.66 | 17% | 54% | 1.59 s | 2.56 s |
| Apple + retrieval, with explanations appended (`rag_need_why`) | 0.57 | 11% | 63% | 1.74 s | 1.93 s |
| E5 + MiniLM (`ce`, the app's backup) | 0.54 | 13% | 61% | 0.04 s | 0.06 s |
| Apple + retrieval, asked to name the need (`rag_need`) | 0.53 | 13% | 61% | 1.18 s | 1.37 s |
| Apple alone, asked to name the need (`llm_need`) | 0.32 | 6% | 69% | 2.12 s | 2.27 s |

Rerun the table with `python3 score.py`.

## On an iPhone 18 Pro

The same 162 runs in a small standalone app (release build, phone cool throughout). The ranking of the main approaches held, and the phone was faster than the Mac.

| Approach | Score | Typical time | Slowest |
|---|---|---|---|
| **`needt_llm`** (recommended) | **1.21** | **0.45 s** | 0.50 s |
| `needt_ce` | 1.04 | 0.20 s | 0.22 s |
| `needt_conn` | 0.99 | 0.16 s | 0.18 s |
| `rag` | 0.75 | 0.52 s | 0.62 s |
| `llm` (in the app now) | 0.66 | 1.09 s | 2.28 s (the first search) |
| `rag_need_why` | 0.54 | 1.12 s | 1.26 s |
| `ce` (the app's backup) | 0.54 | 0.03 s | 0.03 s |
| `rag_need` | 0.41 | 0.74 s | 0.84 s |
| `llm_need` | 0.32 | 1.36 s | 1.66 s |

Apple's filter refused 4 of 18 with `rag_need` and 1 with `llm_need`; none with the recommended approach. Six picks that never came up on the
Mac are unrated and count as 0, none of them in the recommended approach. Times cover the search only, not the page animation,
and older iPhones will be slower. Rows are in `results/heldout_iphone18pro.json`.

## Where each one falls short

- **Apple alone** repeats a few general lessons: "Meet what cannot be avoided with acceptance" came up for 8 of 18 problems.
  Asking it to name the need first made this worse: one lesson came up for 10 of 18.
- **Apple + retrieval** can only choose from what E5 finds, and E5 matches wording more than meaning.
  For "I'm waiting for biopsy results" it led with "Once your doubts are settled, act with conviction".
- **E5 + MiniLM** is the fastest but has the same problem. For the same person it led with "See yourself in every being".
- **Appending explanations to the prompt** cost about 0.6 s and did not clearly help.
- **Need first** depends on the sorting. A pet's death, a divorce and a quiet teenager all sort to grief and get nearly the same
  three lessons, partly because the lesson set has few lines for loss.
- **Apple's default safety filter** refused some ordinary messages about grief and family. Plain-text replies can use a more
  permissive setting; none of the 38 typed problems were refused with it. In the simulator, the app's current prompt refused
  "I feel worried about my job interview" and used the backup.

## Emotion wheel and color picker

12 feelings, three ways of wording them:

| Input | Example | Score with the recommended approach | Sorted to the right need |
|---|---|---|---|
| **Sentence** | "I'm feeling abandoned and lonely. Help me work through it." | **1.30** | 12 of 12 |
| Current template | "overcome abandoned and lonely" | 1.12 | 11 of 12 |
| Path | "Sad > Lonely > Abandoned" | 0.75 | 6 of 12 |

With the current E5 + MiniLM backup, the sentence also beat the template (0.76 to 0.61).

**Recommendation:** don't ask the model to sort a wheel or color pick. The app already knows the feeling, so
`GuidanceNeedSorter` maps it straight to a need. Send Apple the sentence form only to choose among that need's notes.
If Apple Intelligence is off, use the same mapping with E5 ranking the notes; for typed text, use the keyword sorter.

## Nine needs or twelve

The nine needs were made up from common sense. After comparing them with emotion research and counseling data, `doubt` became `guilt` and
`worth`, and `conflict` and `low` were added. Some notes were re-sorted, and 45 were added (240 to 285), including 12 more for grief.

| Test | Nine | Twelve |
|---|---|---|
| 36 new messages, 3 per need: score | 1.10 | **1.29** |
| 36 new messages: off-topic picks | 26% | **12%** |
| The 18 earlier messages: score | 1.22 | 1.21 |
| The 18 earlier messages: off-topic picks | 7% | 9% |

Twelve sorted 31 of the 36 as expected. The sorting instructions were then revised once. On 24 fresh messages, sorting went from 20 to 22
right; on the 36 it stayed at 31. The two misses were "My boss wants to talk tomorrow and won't say why" (conflict) and "My ex is
spreading lies about me" (guilt).

The new notes were written after the 36 messages, by the same author, and the messages were chosen to cover all twelve needs, so this
comparison favors twelve. The older 18 messages, which show no change, are the fairer check on ordinary use.
`needs.json` and `needs_fresh.json` hold the messages. The tables above this section used the nine-need notes, kept in
`results/notes_nine_needs.json`.

## Limits

- Claude did all the ratings. The typed picks were pooled with the approach hidden, though a few outputs from the earlier
  20-problem set had been seen. The wheel ratings were made after the typed results were known.
- Claude also wrote the notes that the need-first approaches use.
- 18 problems and 12 feelings is a small sample. The gap to today's approach is large; the order among the lower rows is not reliable.
- The first results table was timed on a Mac; the iPhone 18 Pro times are in their own table. No older iPhone was tested.
- 21 of the 119 lessons have no notes yet because they are still being reviewed, so need-first could not pick them.
- It needs the V4 lessons and notes in the app. The shipped V2 lessons have no notes.

## Files

`main.swift` runs the comparison using the app's own retrieval code on macOS. `typed.json`, `heldout.json` and `wheel.json` are the inputs.
`results/` has every pick, time and rating.
