#!/usr/bin/env python3
"""Build a simple read-only page of policy-trial lessons under their verses.

Reads drafts/v4/trial/blind_chNN.json and writes drafts/v4/trial/review.html.
"""

import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIAL = HERE / "drafts/v4/trial"
INPUT = HERE / "drafts/v4/input"

STYLE = """
body { margin: 0; background: #f7f5ef; color: #263d35; font: 16px/1.6 system-ui, sans-serif; }
main { max-width: 760px; margin: auto; padding: 32px 22px 80px; }
h1 { font: 28px/1.3 Georgia, serif; margin: 0 0 4px; }
h2 { font: 24px/1.3 Georgia, serif; margin: 48px 0 8px; padding-top: 12px; border-top: 2px solid #263d35; }
.note { color: #64746c; }
.item { padding: 22px 0; border-bottom: 1px solid #dedfd4; }
.ref { font-size: 13px; font-weight: 700; color: #64746c; letter-spacing: .04em; }
.verses { color: #55625b; font: 15px/1.7 Georgia, serif; margin: 6px 0 12px; }
.verses b { font: 11px system-ui, sans-serif; color: #8a958f; margin-right: 4px; }
.lesson { font: 22px/1.4 Georgia, serif; color: #1f3a2f; border-left: 4px solid #355d48; padding-left: 14px; }
.flag { display: inline-block; margin-left: 8px; padding: 1px 9px; border-radius: 12px; background: #f7e6c6; color: #825416; font-size: 12px; letter-spacing: 0; }
"""


def expand(span):
    chapter, numbers = span.split(":")
    bounds = [int(n) for n in numbers.split("-")]
    return [f"{chapter}:{n}" for n in range(bounds[0], bounds[-1] + 1)]


def main():
    parts = ['<h1>Lessons for review</h1><p class="note">Verses first, then the lesson.</p>']
    for path in sorted(TRIAL.glob("blind_ch[0-9][0-9].json")):
        chapter = int(path.stem[-2:])
        verses = {v["ref"]: v["text"]
                  for v in json.loads((INPUT / f"ch{chapter:02d}_verses.json").read_text())}
        lessons = json.loads(path.read_text())
        parts.append(f"<h2>Chapter {chapter}</h2>")
        if not lessons:
            parts.append('<p class="note">No lessons in this chapter.</p>')
        for lesson in lessons:
            text = " ".join(f"<b>{r.split(':')[1]}</b>{html.escape(verses[r])}"
                            for span in lesson["verses"] for r in expand(span))
            flag = (f'<span class="flag">{html.escape(lesson["flag"])}</span>'
                    if lesson.get("flag") else "")
            parts.append(
                f'<div class="item"><div class="ref">{html.escape(", ".join(lesson["verses"]))}{flag}</div>'
                f'<p class="verses">{text}</p>'
                f'<div class="lesson">{html.escape(lesson["line"])}</div></div>'
            )
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Lessons for review</title><style>{STYLE}</style></head>'
            f'<body><main>{"".join(parts)}</main></body></html>')
    out = TRIAL / "review.html"
    out.write_text(page, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
