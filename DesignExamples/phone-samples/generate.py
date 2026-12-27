#!/usr/bin/env python3
"""Generate the data and the patched VerseView for the phone samples. Run by build.sh."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = ROOT / "Bhagavad-Gita-Verses-iOS-App"
REGEN = ROOT / "utils/lesson_regen_v2"
OUT = HERE / "Generated"; OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(REGEN))
import build_explanations as B

TRY = {
    "2:62-63": "two verses, the usual size",
    "2:47": "one verse",
    "2:41": "one short verse",
    "6:10-15": "six verses, the longest lesson",
    "2:31-33": "the longest explanation",
    "10:8-9": "the shortest explanation",
    "4:39": "a long title",
    "11:41-44": "very long verses",
}
blocks = B.parse()
lessons = [l for p in sorted(B.TRIAL.glob("blind_ch??.json")) for l in json.loads(p.read_text())]
units, sample, verse_map = [], [], {}
for i, l in enumerate(lessons):
    c, span = l.get("show", l["verses"][0]).split(":")
    a, b = (span.split("-") * 2)[0], span.split("-")[-1]
    units.append({"units": [{"chapter": int(c), "start": int(a), "end": int(b)}]})
    for v in range(int(a), int(b) + 1): verse_map.setdefault(f"{c}:{v}", i)
    sample.append(dict(id=i, verses=f"{c}:{span}", line=l["line"], chapter=int(c), verse=int(a), tryFor=TRY.pop(l["verses"][0], None)))
assert not TRY, TRY
texts = [l["line"] for l in lessons]
assert len(set(texts)) == len(texts)
write = lambda name, data: (OUT / name).write_text(json.dumps(data, ensure_ascii=False))
write("lesson_units.json", units)
write("verse_to_lesson.json", verse_map)
write("sample_lessons.json", sample)
write("lessons_meta.json", dict(model="sample", count=len(texts), dim=384, ids=list(range(len(texts))), texts=texts))
write("lessons_context.json", [dict(cluster_id=i, context="", why="") for i in range(len(texts))])
write("lesson_explanations.json", dict(openers={}, lessons={l["line"]: dict(explanation=blocks[l["verses"][0]]["explanation"], connections={}) for l in lessons}))

view = (APP / "Bhagavad Gita Verses App/Views/VerseView.swift").read_text()
def swap(old, new):
    global view
    assert view.count(old) == 1, old
    view = view.replace(old, new)
# The picker takes the place of the guidance button, and the chosen lesson is the one that opens.
swap("            Spacer()\n            guidanceButtonView\n", """            Spacer()
            Button { showingSamplePicker = true } label: { actionIcon(systemName: "list.bullet") }
                .accessibilityLabel("Choose a lesson")
                .sheet(isPresented: $showingSamplePicker) { SamplePicker(isOnExplanation: pager.isOnExplanation) { viewModel.setToVerseOfDay() } }
""")
swap("    @State private var showGuidanceSheet: Bool = false\n", "    @State private var showGuidanceSheet: Bool = false\n    @State private var showingSamplePicker = false\n")
swap("begin(VerseLessonMap.index(chapter: verse.chapterNumber, verse: verse.verseNumber).flatMap {", "begin(Optional(SampleLesson.current.id).flatMap {")
swap("        let verse = viewModel.quote\n        begin(", "        begin(")
swap("|| showingBookmarkList { return }", "|| showingBookmarkList || showingSamplePicker { return }")

# The fourth sample: the wheel opens onto the explanation.
swap("                case .page:\n                    ExplanationPage(", """                case .page where isWheelSample:
                    let dx = geo.frame(in: .named("scroll")).minX
                    SpecialExplanationPage(explanation: explanation, colors: colors, onDefine: showDefinition)
                        .modifier(RevealedByWheel(wheel: wheel, session: session))
                        .offset(x: -dx)
                        .opacity(abs(dx) < geo.size.width - 0.5 ? 1 : 0)
                case .page:
                    ExplanationPage(""")
swap("                LessonWheelView(wheel: wheel, session: session, diameter: wheelDiameter, color: foregroundColor)\n", """                if isWheelSample {
                    OpeningWheelView(wheel: wheel, session: session, diameter: wheelDiameter, color: foregroundColor,
                                     topInset: screenHeight - pageHeight - safeAreaBottom)
                } else {
                LessonWheelView(wheel: wheel, session: session, diameter: wheelDiameter, color: foregroundColor)
""")
swap("                    .frame(maxHeight: .infinity, alignment: .top)\n            }\n            VStack {\n                headerActionView", "                    .frame(maxHeight: .infinity, alignment: .top)\n                }\n            }\n            VStack {\n                headerActionView")
swap("                .opacity(isUnderSheet ? 0 : 1)\n", """                .opacity(isUnderSheet ? 0 : 1)
                .opacity(isWheelSample && !pager.isAnimating && session.map { globalIndex == $0.verses.upperBound && dx < 0 || globalIndex == $0.verses.upperBound + 1 } == true
                         ? max(0, 1 - 1.6 * abs(dx) / max(screenWidth, 1)) : 1)
""")
swap("        wheel.reset()\n", "        wheel.reset()\n        WheelOpening.shared.reset()\n")
swap("            background.ignoresSafeArea()\n", """            background.ignoresSafeArea()
            if isWheelSample, let session {
                OpeningBackdrop(wheel: wheel, session: session, diameter: wheelDiameter, ink: foregroundColor,
                                topInset: screenHeight - pageHeight - safeAreaBottom)
            }
""")
assert view.count("        .foregroundStyle(foregroundColor)\n") == 2
view = view.replace("        .foregroundStyle(foregroundColor)\n", "        .modifier(PageInk(color: foregroundColor, wheel: wheel, session: session))\n")
swap("        .allowsHitTesting(!pager.isAnimating)\n", "        .allowsHitTesting(!pager.isAnimating)\n        .statusBarHidden(isWheelSample && WheelOpening.shared.look == .night && pager.isOnExplanation)\n")
# The explanation stays in the book after the reader goes on, so that they can come back to it.
swap("            wheel.showBriefly()\n        } else {\n            begin(nil)\n", """            if isWheelSample, pager.selectedIndex == session.verses.upperBound { WheelOpening.shared.settledBefore() }
            wheel.showBriefly()
        } else if isWheelSample {
            if pager.selectedIndex > session.verses.upperBound { WheelOpening.shared.settledAfter() }
            wheel.hide()
        } else {
            begin(nil)
""")
swap("            } else if forward {\n", """            } else if isWheelSample, pager.isOnExplanation, forward, WheelOpening.shared.hurry() {
                return
            } else if forward {
""")
(OUT / "VerseView.swift").write_text(view)
print(len(lessons), "lessons")
