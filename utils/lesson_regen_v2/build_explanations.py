#!/usr/bin/env python3
"""Build the app's prewritten explanations from drafts/v4/explanations.txt.

Joins each block to the current V4 trial line by verse span and writes lesson_explanations.json,
keyed by LESSON TEXT: a reworded lesson stops matching (and is listed here) rather than showing an
explanation written for another line. Read-only with respect to the lesson drafts.

  python3 build_explanations.py          # check and report
  python3 build_explanations.py --write  # also write the app asset
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "drafts/v4/explanations.txt"
TRIAL = HERE / "drafts/v4/trial"
APP = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App/Shared/Resources/lesson_explanations.json"
NEEDS = ["worry", "grief", "low", "anger", "conflict", "guilt", "worth", "tired", "lost", "alone", "restless", "good"]

# Lead-ins for a lesson that has no line written for the reader's need. They stand in front of the
# lesson's own explanation, so they must be true of any lesson.
OPENERS = {
    "worry": "You came here with something weighing on your mind. Arjuna did too, and the Gita is the conversation that followed.",
    "grief": "You came here carrying something painful. The Gita begins with someone in that same place, and Krishna stays with him through all of it.",
    "low": "You came here feeling low. So did Arjuna, who sat down and couldn't go on, and that is where Krishna began to speak to him.",
    "anger": "You came here with something that hurt or angered you. The Gita takes feelings like that seriously, and it returns to them again and again.",
    "conflict": "You came here with something hard between you and someone else. The Gita is spoken between two armies, to a man who knew people on both sides.",
    "guilt": "You came here with something you regret. Arjuna was troubled by right and wrong too, and Krishna never treats him as a bad person for it.",
    "worth": "You came here being hard on yourself. Krishna spends the whole Gita speaking to someone who doubts himself, and he never stops believing in him.",
    "tired": "You came here worn out. Arjuna had put down his bow and had nothing left when Krishna began to speak to him.",
    "lost": "You came here looking for direction. The Gita starts the same way, with someone who can't tell which way is right.",
    "alone": "You came here feeling alone. People have come to these words in that same feeling for a very long time.",
    "restless": "You came here feeling pulled around by a habit or a busy mind. Arjuna told Krishna that his own mind was as hard to hold as the wind.",
    "good": "You came here with something good in your life. The Gita has a great deal to say about joy, and about what makes it last.",
}


def parse():
    blocks, cur = {}, None
    for n, raw in enumerate(SRC.read_text().splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            span = line[1:]
            assert span not in blocks, f"line {n}: duplicate {span}"
            cur = blocks[span] = {"explanation": "", "connections": {}}
        elif (m := re.match(r"([a-z]+): (.+)", line)) and m[1] in NEEDS:
            assert m[1] not in cur["connections"], f"line {n}: duplicate need"
            cur["connections"][m[1]] = m[2]
        else:
            assert not cur["explanation"], f"line {n}: second explanation"
            cur["explanation"] = line
    return blocks


def main():
    blocks = parse()
    trial = [l for p in sorted(TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())]
    lines = {l["verses"][0]: l["line"] for l in trial}
    # Other passages that teach the same lesson. Each needs its own explanation.
    also = {a: l["verses"][0] for l in trial for a in l.get("also", [])}
    errors = [f"no lesson for {s}" for s in blocks if s not in lines and s not in also]
    for s, b in blocks.items():
        texts = [b["explanation"], *b["connections"].values()]
        if not b["explanation"] or not b["connections"]:
            errors.append(f"{s}: incomplete")
        if any("—" in t for t in texts):
            errors.append(f"{s}: em-dash")
    if errors:
        sys.exit("\n".join(errors))
    lessons = {lines[s]: {"verses": s, **b} for s, b in blocks.items() if s in lines}
    for s, main_span in also.items():
        if s in blocks and main_span in blocks:
            lessons[lines[main_span]].setdefault("also", {})[s] = blocks[s]
    missing = [f"{s}  {t}" for s, t in lines.items() if s not in blocks]
    missing += [f"{s}  (also {m}) {lines[m]}" for s, m in also.items() if s not in blocks]
    print(f"{len(lessons)} of {len(lines)} lessons and {len(set(also) & set(blocks))} of {len(also)} extra passages explained, "
          f"{sum(len(b['connections']) for b in blocks.values())} connections")
    print(f"{len(missing)} still to write:\n  " + "\n  ".join(missing))
    if "--write" in sys.argv:
        APP.write_text(json.dumps({"openers": OPENERS, "lessons": lessons}, ensure_ascii=False, indent=1) + "\n")
        print(f"wrote {APP}")


if __name__ == "__main__":
    main()
