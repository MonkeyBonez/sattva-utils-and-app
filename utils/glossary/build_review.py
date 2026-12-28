#!/usr/bin/env python3
"""Build a standalone, numbered review page from the glossary shipped by the app."""

import argparse
import html
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App/Shared/Resources/glossary.json"
OUTPUT = HERE / "review.html"
NAME_LABELS = {
    "krishna": "Krishna",
    "arjuna": "Arjuna",
    "vedic-gods": "Vedic gods",
    "spirits": "Spirits",
}


def escape(value):
    return html.escape(str(value), quote=True)


def card(term, number):
    title = term["title"] or NAME_LABELS.get(term["id"], term["id"].replace("-", " ").title())
    name = " name" if term.get("isName") else ""
    forms = []
    for label, key in (("Sanskrit / names", "sanskrit"), ("English forms", "english")):
        if term.get(key):
            forms.append(
                f'<div><dt>{label}</dt><dd>{escape(", ".join(term[key]))}</dd></div>'
            )
    details = f'<dl class="forms">{"".join(forms)}</dl>' if forms else ""
    badge = '<span class="badge">Name</span>' if name else ""
    return f"""
      <article class="term{name}" id="term-{number}" data-term="{escape(term["id"])}">
        <div class="term-heading">
          <a class="number" href="#term-{number}" aria-label="Term {number}">#{number}</a>
          <h2>{escape(title)}</h2>{badge}
        </div>
        <p class="definition">{escape(term["definition"])}</p>
        {details}
      </article>"""


def page(terms):
    cards = "".join(card(term, number) for number, term in enumerate(terms, 1))
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sattva | Glossary review</title>
  <style>
    :root { color-scheme: light; --paper:#f7f5ef; --ink:#263d35; --muted:#64746c; --line:#dedfd4; --green:#355d48; --name:#6a4b7b; }
    * { box-sizing:border-box; }
    body { margin:0; background:var(--paper); color:var(--ink); font:16px/1.6 system-ui,sans-serif; }
    main { max-width:820px; margin:auto; padding:32px 24px 72px; }
    header { margin-bottom:22px; }
    .eyebrow { color:var(--muted); font-size:11px; font-weight:700; letter-spacing:.14em; text-transform:uppercase; }
    h1 { margin:4px 0; font:32px/1.2 Georgia,serif; }
    p { margin:8px 0; }
    .muted { color:var(--muted); }
    .controls { display:flex; gap:10px; flex-wrap:wrap; margin:20px 0 8px; }
    input, select { color:var(--ink); background:#fffdf8; border:1px solid var(--line); border-radius:8px; padding:9px 12px; font:inherit; }
    input { flex:1; min-width:220px; }
    select { min-width:150px; }
    .count { font-size:13px; color:var(--muted); min-height:21px; }
    .term { scroll-margin-top:18px; margin:14px 0; padding:18px 20px; border:1px solid var(--line); border-radius:12px; background:#fffdf8; }
    .term-heading { display:flex; align-items:center; gap:12px; flex-wrap:wrap; }
    .number { color:var(--green); font-size:13px; font-weight:700; text-decoration:none; min-width:32px; }
    .number:hover { text-decoration:underline; }
    h2 { margin:0; font:23px/1.25 Georgia,serif; }
    .badge { color:var(--name); background:#eee5f2; border-radius:20px; padding:2px 9px; font-size:11px; font-weight:700; }
    .definition { margin:12px 0; font:19px/1.55 Georgia,serif; }
    .forms { margin:0; display:grid; gap:4px; font-size:13px; color:var(--muted); }
    .forms div { display:flex; gap:8px; flex-wrap:wrap; }
    dt { font-weight:700; }
    dd { margin:0; }
    [hidden] { display:none !important; }
    :focus-visible { outline:3px solid #b58548; outline-offset:3px; }
    @media(max-width:520px) { main { padding:24px 14px 60px; } .term { padding:16px; } }
    @media print { body { background:white; } main { padding:0; } .controls,.count { display:none; } .term { break-inside:avoid; } }
  </style>
</head>
<body>
  <main>
    <header>
      <div class="eyebrow">Sattva / Glossary review</div>
      <h1>Words and definitions</h1>
      <p class="muted">Numbered in the same order as the app glossary. Each entry shows the exact card definition and the words that can open it.</p>
      <div class="controls">
        <input id="search" type="search" placeholder="Search a word, definition, or number" aria-label="Search glossary">
        <select id="kind" aria-label="Filter glossary"><option value="all">All entries</option><option value="terms">Terms only</option><option value="names">Names only</option></select>
      </div>
      <div class="count" id="count" aria-live="polite"></div>
    </header>
    <section aria-label="Numbered glossary">__CARDS__</section>
  </main>
  <script>
    const search = document.getElementById('search');
    const kind = document.getElementById('kind');
    const count = document.getElementById('count');
    const cards = [...document.querySelectorAll('.term')];
    function filter() {
      const query = search.value.trim().toLowerCase();
      let shown = 0;
      cards.forEach(card => {
        const number = card.id.slice(5);
        const matchesNumber = /^#?\\d+$/.test(query) && number === query.replace('#', '');
        const matchesText = card.textContent.toLowerCase().includes(query) || card.dataset.term.includes(query);
        const matchesKind = kind.value === 'all' || (kind.value === 'names' ? card.classList.contains('name') : !card.classList.contains('name'));
        card.hidden = !(matchesKind && (!query || matchesNumber || matchesText));
        if (!card.hidden) shown++;
      });
      count.textContent = `${shown} of ${cards.length} entries`;
    }
    search.addEventListener('input', filter);
    kind.addEventListener('change', filter);
    filter();
  </script>
</body>
</html>""".replace("__CARDS__", cards)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    terms = json.loads(SOURCE.read_text(encoding="utf-8"))
    if not terms or len({term["id"] for term in terms}) != len(terms):
        raise ValueError("Glossary must contain unique term IDs")
    args.output.write_text(page(terms), encoding="utf-8")
    print(f"{len(terms)} numbered terms -> {args.output}")


if __name__ == "__main__":
    main()
