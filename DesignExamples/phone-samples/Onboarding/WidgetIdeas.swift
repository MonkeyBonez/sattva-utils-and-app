import SwiftUI

/// The real end of a lesson, with the offer that would appear once, to someone without a widget.
struct AfterLessonIdea: View {
    @Environment(\.colorScheme) private var scheme
    @State private var isOffering = false
    @State private var showsHow = false

    var body: some View {
        let paper = Paper(scheme)
        GeometryReader { geo in
            ZStack(alignment: .bottom) {
                if let passage = LessonCatalog.passages(at: 8).first,
                   let explanation = LessonExplanation(lesson: LessonCatalog.lesson(at: 8), passage: passage, need: nil) {
                    ExplanationPage(explanation: explanation, colors: PageColors(scheme, isBookmarked: false), wheelDiameter: 150,
                                    numberY: (geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom) * 0.36 - geo.safeAreaInsets.top,
                                    onDefine: { _, _ in })
                }
                if isOffering {
                    WidgetOffer(onShow: { showsHow = true }, onClose: { withAnimation(.smooth(duration: 0.4)) { isOffering = false } })
                        .transition(.move(edge: .bottom).combined(with: .opacity))
                }
            }
        }
        .background(paper.background.ignoresSafeArea())
        .task {
            try? await Task.sleep(for: .seconds(2.5))
            withAnimation(.smooth(duration: 0.6)) { isOffering = true }
        }
        .sheet(isPresented: $showsHow, onDismiss: { withAnimation { isOffering = false } }) { WidgetHowTo() }
    }

}
