#!/usr/bin/env python3
"""Apply an exported V4 review backup to build the V4 staged lesson corpus.

Usage:
  python3 v4_apply.py path/to/sattva-v4-review-backup.json [--allow-undecided]

Approved rewrites take your chosen line (verses, anchor, context/why carried
over from V3 until the context/why round). Dropped rewrites are removed.
Accepted new candidates become lessons with empty context/why. Output is
sorted by best verse with contiguous cluster_ids:
  drafts/v4/finalClusters_V4_staged.json
"""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE / "drafts/v4"
MIN_CHARS, MAX_CHARS = 30, 72


def refs(spans):
    out = []
    for span in spans:
        chapter, numbers = span.split(":")
        bounds = [int(n) for n in numbers.split("-")]
        out.extend(f"{chapter}:{n}" for n in range(bounds[0], bounds[-1] + 1))
    return out


def order_key(ref):
    chapter, verse = ref.split(":")
    return int(chapter), int(verse)


def build(backup, data, staged, allow_undecided=False):
    if backup.get("version") != data["version"]:
        raise ValueError("Backup was exported from a different version of the review page")
    items = data["items"]
    records = backup["records"]
    if [r["id"] for r in records] != [it["id"] for it in items]:
        raise ValueError("Backup records do not line up with the review items")

    undecided = [it["id"] for it, r in zip(items, records)
                 if r["status"] in ("pending", "flagged")]
    if undecided and not allow_undecided:
        raise ValueError(f"{len(undecided)} items are still pending/flagged "
                         f"(first: {undecided[:5]}); finish them or pass --allow-undecided")

    by_cid = {l["cluster_id"]: l for l in staged}
    out, warnings = [], []
    for item, record in zip(items, records):
        status, line = record["status"], record["chosen"].strip()
        if item["kind"] == "rewrite":
            if status == "rejected":
                continue
            lesson = dict(by_cid[item["cluster_id"]])
            if status == "approved":
                lesson["text"] = line
            lesson["v3_text"] = by_cid[item["cluster_id"]]["text"]
            out.append(lesson)
        elif status == "approved":
            out.append({
                "text": line,
                "verses": item["verses"],
                "bestVerseForUnit": [item["best_verse"]],
                "best_verse": item["best_verse"],
                "context": "",
                "why": "",
                "source": f"new:v4:{item['id']}",
            })

    status_of = {r["id"]: r["status"] for r in records}
    kind_of = {it["id"]: it["kind"] for it in items}
    for group in data.get("groups", []):
        kept = [m for m in group["members"]
                if (status_of[m] != "rejected" if kind_of[m] == "rewrite"
                    else status_of[m] == "approved")]
        if group["strength"] == "duplicate" and len(kept) > 1:
            warnings.append(f"overlap {group['gid']} ({group['label']}): kept {len(kept)} "
                            f"likely-duplicate items {kept}")

    out.sort(key=lambda l: (order_key(l["best_verse"]), l["verses"]))
    for i, lesson in enumerate(out):
        lesson["cluster_id"] = i
        n = len(lesson["text"])
        if not MIN_CHARS <= n <= MAX_CHARS or "\n" in lesson["text"]:
            warnings.append(f"#{i} {lesson['best_verse']}: {n} chars")
    if not any("2:47" in refs(l["verses"]) for l in out):
        raise ValueError("2:47 must be covered by a lesson (pinned by VerseExplainerTests)")
    return out, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("backup", type=Path)
    parser.add_argument("--allow-undecided", action="store_true",
                        help="keep pending/flagged rewrites at their V3 line, skip such new items")
    parser.add_argument("--output", type=Path, default=V4 / "finalClusters_V4_staged.json")
    args = parser.parse_args()

    load = lambda p: json.loads(p.read_text(encoding="utf-8"))
    lessons, warnings = build(load(args.backup), load(V4 / "review_data.json"),
                              load(HERE / "drafts/finalClusters_V3_staged.json"),
                              args.allow_undecided)
    args.output.write_text(json.dumps(lessons, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    new = sum(1 for l in lessons if l["source"].startswith("new:v4"))
    print(f"wrote {len(lessons)} lessons ({new} new) -> {args.output}")
    for w in warnings:
        print("WARN", w)


if __name__ == "__main__":
    main()
