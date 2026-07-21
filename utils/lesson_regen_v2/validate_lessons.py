#!/usr/bin/env python3
"""Validate a lesson dataset against the V2 rubric (see RUBRIC.md).

Usage:
  validate_lessons.py FINAL.json [options]
  validate_lessons.py --drafts 'drafts/draft_ch*.json' [options]

Modes:
  final (default)   entries must carry contiguous cluster_id 0..N-1
  --drafts GLOB     validate concatenated draft files (no cluster_id needed)
  --allow-gaps      tolerate non-contiguous / missing cluster_id (audit of V1)

Options:
  --verses PATH     verses-formatted.json (default: app bundle copy)
  --mandatory LIST  comma-separated verse keys that must be covered (default 2:47)
  --cold-start PATH also validate a curated cold-start file against the set
  --embeddings      pairwise-cosine near-dup report (needs repo venv)
  --report PATH     write a markdown report
  --min-count N     hard floor, ERROR at or below (default 52)

Exits non-zero if any ERROR. Stdlib-only unless --embeddings.
"""
import argparse
import collections
import glob
import itertools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DEFAULT_VERSES = os.path.join(
    REPO, "Bhagavad-Gita-Verses-iOS-App", "Shared", "Resources", "verses-formatted.json")

VERSE_KEY = re.compile(r"^(\d+):(\d+)(?:-(\d+))?$")
BANNED_PHRASES = [
    "in all aspects of life",
    "to achieve success",
    "for personal growth",
    "for inner peace",
    "true fulfillment",
    "this verse",
]
SPAN_WARN, SPAN_ERROR = 6, 10
LEN_ERROR_MAX, LEN_WARN_MIN, LEN_WARN_MAX = 72, 25, 68


def parse_key(key):
    m = VERSE_KEY.match(key or "")
    if not m:
        return None
    ch, start = int(m.group(1)), int(m.group(2))
    end = int(m.group(3)) if m.group(3) else start
    return ch, start, end


def load_chapter_counts(path):
    with open(path) as f:
        verses = json.load(f)
    counts = collections.Counter(v["chapterNumber"] for v in verses)
    return dict(counts)


class Findings:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def span_verses(entry):
    """All (ch, v) covered by an entry's spans."""
    out = set()
    for key in entry.get("verses") or []:
        p = parse_key(key)
        if p:
            out.update((p[0], v) for v in range(p[1], p[2] + 1))
    return out


def check_entry(i, e, chapter_counts, f, mode):
    label = f"[{e.get('cluster_id', f'draft#{i}')}]"
    text = e.get("text")
    if not isinstance(text, str) or not text.strip():
        f.error(f"{label} missing/empty text")
        return
    label = f"{label} “{text[:40]}…”" if len(text) > 40 else f"{label} “{text}”"

    if len(text) > LEN_ERROR_MAX:
        f.error(f"{label} text is {len(text)} chars (max {LEN_ERROR_MAX})")
    elif len(text) < LEN_WARN_MIN or len(text) > LEN_WARN_MAX:
        f.warn(f"{label} text is {len(text)} chars (target 40–65)")
    if "\n" in text:
        f.error(f"{label} text contains a newline")
    if text != text.strip():
        f.error(f"{label} text has leading/trailing whitespace")
    if text.startswith("#"):
        f.error(f"{label} text starts with '#' (skipped by build_embeddings.py)")
    for phrase in BANNED_PHRASES:
        if phrase in text.lower():
            f.warn(f"{label} banned phrase: “{phrase}”")

    verses = e.get("verses")
    if not isinstance(verses, list) or not verses:
        f.error(f"{label} missing/empty verses list")
        return
    for key in verses:
        p = parse_key(key)
        if not p:
            f.error(f"{label} malformed verse key {key!r}")
            continue
        ch, start, end = p
        if ch not in chapter_counts:
            f.error(f"{label} chapter {ch} does not exist")
            continue
        if start > end:
            f.error(f"{label} span {key} has start > end")
        if end > chapter_counts[ch]:
            f.error(f"{label} span {key} exceeds chapter {ch} "
                    f"({chapter_counts[ch]} verses)")
        span = end - start + 1
        if span > SPAN_ERROR:
            f.error(f"{label} span {key} covers {span} verses (max {SPAN_ERROR})")
        elif span > SPAN_WARN:
            f.warn(f"{label} span {key} covers {span} verses (prefer ≤{SPAN_WARN})")

    best = e.get("best_verse")
    bfu = e.get("bestVerseForUnit")
    if mode != "v1-audit":
        for field in ("context", "why"):
            val = e.get(field)
            if not isinstance(val, str) or not val.strip():
                f.error(f"{label} missing user-facing {field!r} field")
            elif not (40 <= len(val) <= 340):
                f.warn(f"{label} {field} is {len(val)} chars (target 80–280)")
        if not best or not parse_key(best):
            f.error(f"{label} missing/malformed best_verse {best!r}")
        else:
            p = parse_key(best)
            if (p[0], p[1]) not in span_verses(e):
                f.error(f"{label} best_verse {best} is outside all spans")
        if not isinstance(bfu, list) or len(bfu) != 1 or bfu[0] != best:
            f.error(f"{label} bestVerseForUnit must equal [best_verse], got {bfu!r}")


def check_set(entries, chapter_counts, f, args, mode):
    n = len(entries)
    if n <= args.min_count:
        f.error(f"only {n} lessons — need more than {args.min_count} "
                f"(a year of weekly picks)")
    if n > 350:
        f.warn(f"{n} lessons — is the bar high enough?")

    if mode == "final":
        ids = [e.get("cluster_id") for e in entries]
        if any(not isinstance(i, int) for i in ids):
            f.error("non-integer or missing cluster_id in final mode")
        elif sorted(ids) != list(range(n)):
            f.error(f"cluster_id not contiguous 0..{n-1} "
                    f"(dupes/gaps: {sorted(set(range(n)) ^ set(ids))[:10]}…)")

    norm = collections.Counter(re.sub(r"\W+", " ", (e.get("text") or "").lower()).strip()
                               for e in entries)
    for text, c in norm.items():
        if c > 1 and text:
            f.error(f"exact duplicate text ×{c}: “{text[:60]}”")

    first3 = collections.Counter(" ".join((e.get("text") or "").lower().split()[:3])
                                 for e in entries)
    for words, c in first3.items():
        if c > 1 and words:
            f.warn(f"{c} lessons share first three words “{words}”")
    openers = collections.Counter(" ".join((e.get("text") or "").lower().split()[:2])
                                  for e in entries)
    for words, c in openers.most_common():
        if c > 3:
            f.warn(f"opener “{words}” used {c}× (vary openers)")

    per_ch = collections.Counter()
    covered = set()
    for e in entries:
        sv = span_verses(e)
        covered |= sv
        p = parse_key(e.get("best_verse") or "") or (min(sv)[0], 0, 0) if sv else None
        if p:
            per_ch[p[0]] += 1
    for ch in sorted(chapter_counts):
        if per_ch.get(ch, 0) == 0:
            f.warn(f"chapter {ch} has no lessons (fine if honest — never force)")
    f.info.append("per-chapter: " + ", ".join(
        f"{ch}:{per_ch.get(ch, 0)}" for ch in sorted(chapter_counts)))
    f.info.append(f"verse coverage: {len(covered)}/"
                  f"{sum(chapter_counts.values())} verses inside some span")

    for key in args.mandatory.split(","):
        key = key.strip()
        p = parse_key(key)
        if p and (p[0], p[1]) not in covered:
            f.error(f"mandatory verse {key} is not covered by any lesson")

    toks = [set(re.findall(r"[a-z']+", (e.get("text") or "").lower())) for e in entries]
    for (i, a), (j, b) in itertools.combinations(enumerate(toks), 2):
        if a and b:
            jac = len(a & b) / len(a | b)
            if jac > 0.6:
                f.warn(f"near-duplicate (jaccard {jac:.2f}): "
                       f"“{entries[i]['text']}” / “{entries[j]['text']}”")
    return per_ch


def check_cold_start(path, entries, f):
    with open(path) as cf:
        cs = json.load(cf)
    lessons = cs.get("lessons")
    if not isinstance(lessons, list) or len(lessons) < 8:
        f.error(f"cold-start needs ≥8 lessons, got "
                f"{len(lessons) if isinstance(lessons, list) else 'none'}")
        return
    by_id = {e.get("cluster_id"): e for e in entries}
    positions = [l.get("position") for l in lessons]
    if sorted(positions) != list(range(1, len(lessons) + 1)):
        f.error(f"cold-start positions must be unique 1..{len(lessons)}, got {positions}")
    for l in lessons:
        cid = l.get("cluster_id")
        if cid not in by_id:
            f.error(f"cold-start cluster_id {cid} not in final set")
            continue
        if not parse_key(l.get("best_verse") or ""):
            f.error(f"cold-start cluster_id {cid} has malformed best_verse")
    first = min(lessons, key=lambda l: l.get("position", 99))
    if first.get("best_verse") != "2:47":
        f.warn("cold-start position 1 is not anchored at 2:47")


def embeddings_report(entries, f, threshold=0.90):
    try:
        from sentence_transformers import SentenceTransformer  # noqa
        import numpy as np
    except ImportError:
        f.warn("--embeddings skipped: sentence_transformers/numpy not available "
               "(activate the repo .venv)")
        return
    model = SentenceTransformer("intfloat/e5-small-v2")
    texts = ["passage: " + e["text"] for e in entries]
    emb = model.encode(texts, normalize_embeddings=True)
    sims = emb @ emb.T
    n = len(entries)
    pairs = [(sims[i, j], i, j) for i in range(n) for j in range(i + 1, n)
             if sims[i, j] > threshold]
    for s, i, j in sorted(pairs, reverse=True):
        f.warn(f"cosine {s:.3f}: “{entries[i]['text']}” / “{entries[j]['text']}” "
               f"— merge or differentiate (dedup pass)")
    f.info.append(f"embedding pairs > {threshold}: {len(pairs)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("final", nargs="?", help="final clusters JSON")
    ap.add_argument("--drafts", help="glob of draft_chNN.json files")
    ap.add_argument("--allow-gaps", action="store_true")
    ap.add_argument("--verses", default=DEFAULT_VERSES)
    ap.add_argument("--mandatory", default="2:47")
    ap.add_argument("--cold-start")
    ap.add_argument("--embeddings", action="store_true")
    ap.add_argument("--report")
    ap.add_argument("--min-count", type=int, default=52)
    args = ap.parse_args()

    if not args.final and not args.drafts:
        ap.error("pass a final JSON or --drafts GLOB")

    entries, mode = [], "final"
    if args.drafts:
        mode = "drafts"
        for path in sorted(glob.glob(args.drafts)):
            with open(path) as df:
                entries.extend(json.load(df))
        if not entries:
            print(f"no drafts matched {args.drafts!r}", file=sys.stderr)
            return 2
    else:
        with open(args.final) as ff:
            entries = json.load(ff)
    if args.allow_gaps:
        mode = "v1-audit"

    chapter_counts = load_chapter_counts(args.verses)
    f = Findings()
    for i, e in enumerate(entries):
        check_entry(i, e, chapter_counts, f, mode)
    check_set(entries, chapter_counts, f, args, mode)
    if args.cold_start:
        check_cold_start(args.cold_start, entries, f)
    if args.embeddings:
        embeddings_report(entries, f)

    lines = [f"validate_lessons: {len(entries)} lessons, mode={mode}"]
    lines += [f"  INFO  {m}" for m in f.info]
    lines += [f"  WARN  {m}" for m in f.warnings]
    lines += [f"  ERROR {m}" for m in f.errors]
    lines.append(f"result: {len(f.errors)} errors, {len(f.warnings)} warnings")
    out = "\n".join(lines)
    print(out)
    if args.report:
        with open(args.report, "w") as rf:
            rf.write("# validate_lessons report\n\n```\n" + out + "\n```\n")
    return 1 if f.errors else 0


if __name__ == "__main__":
    sys.exit(main())
