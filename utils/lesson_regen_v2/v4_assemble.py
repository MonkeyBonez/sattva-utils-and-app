#!/usr/bin/env python3
"""Assemble the blind V4 drafts into one review page.

Inputs (all under drafts/v4/):
  blind/blind_ch*.json   blind drafts [{verses, best_verse, line, note}]
  blind/gapfill.json     optional blind lines for current lessons the fresh
                         read did not produce [{key, line, note}]
  blind/length_fixes*.json optional length-only rewrites [{original, line}]
  overlap_groups.json    optional groups of items teaching the same thing
                         [{label, strength, note, members: [item ids]}]

Outputs:
  gapfill_request.json   current lessons still lacking a blind line
  length_request.json    lines still outside 30-72 characters
  overlap_input.json     every final line + shared-verse/meaning hints, for
                         the overlap judge that writes overlap_groups.json
  review_data.json       everything the review page shows
  lesson_review_v4.html  the single review page (self-contained)
"""

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V4 = HERE / "drafts/v4"
MIN_CHARS, MAX_CHARS = 30, 72
NEIGHBOUR = 0.88


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def expand(span):
    chapter, numbers = span.split(":")
    bounds = [int(n) for n in numbers.split("-")]
    if len(bounds) > 2 or bounds[0] > bounds[-1]:
        raise ValueError(f"Bad span {span!r}")
    return [f"{chapter}:{n}" for n in range(bounds[0], bounds[-1] + 1)]


def refs(spans):
    out = []
    for span in spans:
        out.extend(expand(span))
    return out


def order_key(ref):
    chapter, verse = ref.split(":")
    return int(chapter), int(verse)


def key_for(verses):
    return "|".join(verses)


def in_range(line):
    return MIN_CHARS <= len(line) <= MAX_CHARS and "\n" not in line


def load_blind(verse_text):
    drafts = []
    for path in sorted((V4 / "blind").glob("blind_ch*.json")):
        for i, entry in enumerate(load_json(path)):
            where = f"{path.name}[{i}]"
            if not isinstance(entry.get("line"), str) or not entry["line"].strip():
                raise ValueError(f"{where}: missing line")
            span_refs = refs(entry["verses"])
            missing = [r for r in span_refs if r not in verse_text]
            if missing:
                raise ValueError(f"{where}: unknown verses {missing}")
            if entry["best_verse"] not in span_refs:
                raise ValueError(f"{where}: best_verse outside span")
            drafts.append({
                "verses": entry["verses"],
                "best_verse": entry["best_verse"],
                "line": entry["line"].strip(),
                "note": str(entry.get("note", "")).strip(),
                "file": path.name,
            })
    drafts.sort(key=lambda d: (order_key(d["best_verse"]), d["verses"]))
    for i, draft in enumerate(drafts):
        draft["id"] = f"b{i:03d}"
    return drafts


def match(lessons, drafts):
    """Pair each current lesson with the blind draft that best covers it."""
    best = {}
    others = {}
    for lesson in lessons:
        lesson_set = set(refs(lesson["verses"]))
        scored = []
        for draft in drafts:
            draft_set = set(refs(draft["verses"]))
            shared = lesson_set & draft_set
            if not shared:
                continue
            jaccard = len(shared) / len(lesson_set | draft_set)
            anchored = lesson["best_verse"] in draft_set
            if anchored or jaccard >= 0.34:
                scored.append((jaccard + (0.5 if anchored else 0), draft["id"]))
        scored.sort(reverse=True)
        if scored:
            best[lesson["cluster_id"]] = scored[0][1]
            others[lesson["cluster_id"]] = [d for _, d in scored[1:]]
    return best, others


def similarity(texts_a, texts_b):
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        return None
    model = SentenceTransformer("intfloat/e5-small-v2")
    encode = lambda texts: model.encode(
        [f"query: {t}" for t in texts], normalize_embeddings=True
    )
    return encode(texts_a) @ encode(texts_b).T


def item_lines(item):
    lines = [item["current"]] if item.get("current") else []
    if item["blind"]:
        lines.append(item["blind"]["line"])
    return lines


def write_overlap_input(items, embed):
    """Hints for the overlap judge: shared verses + nearest neighbours in meaning."""
    verse_sets = [set(refs(it["verses"])) for it in items]
    hints = [{"same_verses": [], "similar_meaning": []} for _ in items]
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if verse_sets[i] & verse_sets[j]:
                hints[i]["same_verses"].append(items[j]["id"])
                hints[j]["same_verses"].append(items[i]["id"])
    if embed:
        texts, owner = [], []
        for i, item in enumerate(items):
            for line in item_lines(item):
                texts.append(line)
                owner.append(i)
        sims = similarity(texts, texts)
        if sims is not None:
            best = {}
            for a in range(len(texts)):
                for b in range(len(texts)):
                    i, j = owner[a], owner[b]
                    if i != j and sims[a][b] >= NEIGHBOUR:
                        best[(i, j)] = max(best.get((i, j), 0), float(sims[a][b]))
            for i in range(len(items)):
                ranked = sorted(((v, j) for (x, j), v in best.items() if x == i), reverse=True)
                hints[i]["similar_meaning"] = [items[j]["id"] for _, j in ranked[:6]]
    rows = [{
        "id": item["id"], "kind": item["kind"], "verses": item["verses"],
        "current": item.get("current"), "blind": item["blind"]["line"] if item["blind"] else None,
        **hints[i],
    } for i, item in enumerate(items)]
    (V4 / "overlap_input.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))


def attach_groups(items):
    path = V4 / "overlap_groups.json"
    if not path.exists():
        return []
    by_id = {it["id"]: it for it in items}
    seen, groups = set(), []
    for n, group in enumerate(load_json(path)):
        members = group["members"]
        unknown = [m for m in members if m not in by_id]
        if unknown:
            raise ValueError(f"overlap group {n}: unknown ids {unknown} (re-run the overlap check)")
        if len(members) < 2 or seen & set(members):
            raise ValueError(f"overlap group {n}: needs 2+ members, each in only one group")
        seen |= set(members)
        gid = f"G{n + 1}"
        # The judge cites members by id; readers know them by verse.
        note = re.sub(r"\b[bc]\d{3}\b",
                      lambda m: ", ".join(by_id[m.group()]["verses"]) if m.group() in by_id else m.group(),
                      group.get("note", ""))
        groups.append({"gid": gid, "label": group["label"], "strength": group["strength"],
                       "note": note, "members": members})
        for m in members:
            by_id[m]["group"] = gid
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-embed", action="store_true", help="skip E5 neighbour hints")
    args = parser.parse_args()

    lessons = load_json(HERE / "drafts/finalClusters_V3_staged.json")
    verse_rows = load_json(
        ROOT / "Bhagavad-Gita-Verses-iOS-App/Shared/Resources/verses-formatted.json"
    )
    verse_text = {f"{v['chapterNumber']}:{v['verseNumber']}": v["text"] for v in verse_rows}
    drafts = load_blind(verse_text)
    if not drafts:
        raise SystemExit("No blind drafts found in drafts/v4/blind/")
    by_id = {d["id"]: d for d in drafts}

    gapfill_path = V4 / "blind/gapfill.json"
    gapfill = {g["key"]: g for g in load_json(gapfill_path)} if gapfill_path.exists() else {}
    fixes = {}
    for path in sorted((V4 / "blind").glob("length_fixes*.json")):
        for fix in load_json(path):
            fixes[fix["original"]] = fix["line"].strip()

    best, others = match(lessons, drafts)
    matched_ids = set(best.values())

    def blind_entry(line, note, verses, best_verse, source, original=None):
        fixed = fixes.get(line, line)
        original = original or line
        return {"line": fixed, "line_original": original if original != fixed else None,
                "note": note, "verses": verses, "best_verse": best_verse, "source": source}

    rewrites, gap_requests = [], []
    for lesson in lessons:
        cid = lesson["cluster_id"]
        if cid in best:
            d = by_id[best[cid]]
            blind = blind_entry(d["line"], d["note"], d["verses"], d["best_verse"], d["id"])
        elif key_for(lesson["verses"]) in gapfill:
            g = gapfill[key_for(lesson["verses"])]
            blind = blind_entry(g["line"].strip(), str(g.get("note", "")).strip(),
                                lesson["verses"], lesson["best_verse"], "gapfill",
                                str(g.get("line_free", "")).strip() or None)
        else:
            blind = None
            gap_requests.append({
                "key": key_for(lesson["verses"]),
                "verses": lesson["verses"],
                "text": {r: verse_text[r] for r in refs(lesson["verses"])},
            })
        rewrites.append({
            "kind": "rewrite",
            "id": f"c{cid:03d}",
            "cluster_id": cid,
            "verses": lesson["verses"],
            "best_verse": lesson["best_verse"],
            "current": lesson["text"],
            "blind": blind,
            "also": [
                {"id": o, "line": fixes.get(by_id[o]["line"], by_id[o]["line"]),
                 "verses": by_id[o]["verses"]}
                for o in others.get(cid, []) if o not in matched_ids
            ],
        })

    candidates = []
    for d in drafts:
        if d["id"] in matched_ids:
            continue
        draft_set = set(refs(d["verses"]))
        overlaps = [
            {"cluster_id": l["cluster_id"], "text": l["text"], "verses": l["verses"]}
            for l in lessons if draft_set & set(refs(l["verses"]))
        ]
        candidates.append({
            "kind": "new",
            "id": d["id"],
            "verses": d["verses"],
            "best_verse": d["best_verse"],
            "blind": blind_entry(d["line"], d["note"], d["verses"], d["best_verse"], d["id"]),
            "overlaps": overlaps,
        })

    length_requests = []
    for item in rewrites + candidates:
        blind = item["blind"]
        if blind and not in_range(blind["line"]):
            length_requests.append({
                "line": blind["line"],
                "chars": len(blind["line"]),
                "verses": blind["verses"],
                "text": {r: verse_text[r] for r in refs(blind["verses"])},
            })

    items = rewrites + candidates
    items.sort(key=lambda it: (order_key(it["best_verse"]), it["kind"] == "new", it["id"]))
    for item in items:
        item["verse_text"] = [[r, verse_text[r]] for r in refs(item["verses"])]

    write_overlap_input(items, embed=not args.no_embed)
    groups = attach_groups(items)

    data = {"items": items, "groups": groups, "min_chars": MIN_CHARS, "max_chars": MAX_CHARS}
    data["version"] = hashlib.sha256(
        json.dumps(data, ensure_ascii=True, sort_keys=True).encode()
    ).hexdigest()[:16]

    V4.mkdir(parents=True, exist_ok=True)
    (V4 / "gapfill_request.json").write_text(json.dumps(gap_requests, indent=1, ensure_ascii=False))
    (V4 / "length_request.json").write_text(json.dumps(length_requests, indent=1, ensure_ascii=False))
    (V4 / "review_data.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))

    template = (HERE / "review_v4.template.html").read_text(encoding="utf-8")
    if template.count("__REVIEW_DATA__") != 1:
        raise ValueError("Template must contain exactly one data placeholder")
    embedded = json.dumps(data, ensure_ascii=True).replace("<", "\\u003c")
    page = V4 / "lesson_review_v4.html"
    page.write_text(template.replace("__REVIEW_DATA__", embedded), encoding="utf-8")

    shared = len(best) - len(matched_ids)
    print(f"blind drafts: {len(drafts)} | current lessons: {len(lessons)}")
    print(f"matched: {len(best)} (sharing a draft: {shared}) | gapfilled: "
          f"{sum(1 for r in rewrites if r['blind'] and r['blind']['source'] == 'gapfill')} | "
          f"still unmatched: {len(gap_requests)}")
    print(f"new candidates: {len(candidates)} | lines outside {MIN_CHARS}-{MAX_CHARS}: "
          f"{len(length_requests)}")
    print(f"overlap groups: {len(groups)} covering "
          f"{sum(len(g['members']) for g in groups)} items")
    print(f"page: {page}")


if __name__ == "__main__":
    main()
