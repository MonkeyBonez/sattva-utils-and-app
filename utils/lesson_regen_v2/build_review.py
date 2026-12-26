#!/usr/bin/env python3
"""Build an offline lesson-review page from the current staged corpus."""

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REVIEW_DIR = Path(__file__).resolve().parent


def build_page() -> str:
    lessons = json.loads(
        (REVIEW_DIR / "drafts/finalClusters_V3_staged.json").read_text()
    )
    copy = json.loads((REVIEW_DIR / "drafts/copy_v3.json").read_text())
    verses = json.loads(
        (ROOT / "Bhagavad-Gita-Verses-iOS-App/Shared/Resources/verses-formatted.json")
        .read_text()
    )
    by_id = {entry["cluster_id"]: entry for entry in copy}
    if len(by_id) != len(copy) or len(copy) != len(lessons):
        raise ValueError("Copy review and staged corpus must have matching unique IDs")
    for index, lesson in enumerate(lessons):
        review = by_id[lesson["cluster_id"]]
        if (
            lesson["cluster_id"] != index
            or review["best_verse"] != lesson["best_verse"]
            or review["v3_text"] != lesson["text"]
        ):
            raise ValueError(f"Staged lesson and copy review disagree at index {index}")
    payload = {"lessons": lessons, "copy": copy, "verses": verses}
    serialized = json.dumps(payload, ensure_ascii=True)
    payload["version"] = hashlib.sha256(serialized.encode()).hexdigest()[:16]
    # Keep corpus text inert even if a future lesson contains HTML closing tags.
    embedded = json.dumps(payload, ensure_ascii=True).replace("<", "\\u003c")
    template = (REVIEW_DIR / "review.template.html").read_text()
    if template.count("__REVIEW_DATA__") != 1:
        raise ValueError("Review template must contain exactly one data placeholder")
    return template.replace("__REVIEW_DATA__", embedded)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=REVIEW_DIR / "drafts/lesson_review.html",
    )
    args = parser.parse_args()
    page = build_page()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")
    print(f"Review page: {args.output.resolve()}")


if __name__ == "__main__":
    main()
