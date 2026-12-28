import SwiftUI

/// Prototypes of the widget onboarding. The steps themselves (`WidgetHowTo`) and the offer after a
/// lesson (`WidgetOffer`) are the app's own.
// MARK: - Page 4

/// The last page of onboarding: what the widget is for, a button that shows how, and a way past it.
struct NewWidgetsPage: View {
    @Environment(\.colorScheme) private var scheme
    let onDone: () -> Void
    @State private var place = WidgetPlace.lock
    @State private var showsHow = false
    @State private var hasSeenHow = false

    var body: some View {
        let paper = Paper(scheme)
        VStack(spacing: 0) {
            VStack(spacing: 16) {
                Text("Wisdom at a glance")
                    .font(.custom(Fonts.verseFontName, size: 32))
                    .fontWeight(.semibold)
                Text("Keep the week’s verse or lesson where you’ll see it, as a quiet reminder through the day.")
                    .font(.custom(Fonts.supportingFontName, size: 18))
                    .opacity(0.8)
                    .fixedSize(horizontal: false, vertical: true)
                    .padding(.horizontal, 30)
                PlacePicker(place: $place).padding(.horizontal, 40)
            }
            .multilineTextAlignment(.center)
            // The top of a phone, cut off by the buttons.
            Color.clear
                .overlay(alignment: .top) {
                    PhonePicture(place: place, step: PhonePicture.finished(place))
                        .frame(width: 290, height: 290 * 19.5 / 9)
                        .padding(.top, 20)
                        .id(place)
                        .transition(.opacity)
                }
                .clipped()
                .accessibilityHidden(true)
            VStack(spacing: 4) {
                Button("Show me how") { showsHow = true }
                    .buttonStyle(PrimaryButtonStyle(accent: paper.ink, foreground: paper.page, fullWidth: true))
                Button(hasSeenHow ? "Done" : "Maybe later", action: onDone)
                    .font(.system(size: 17, weight: .medium))
                    .frame(maxWidth: .infinity, minHeight: 44)
                    .contentShape(Rectangle())
                    .buttonStyle(.plain)
            }
            .padding(.horizontal, 20)
            .padding(.top, 12)
        }
        .foregroundStyle(paper.ink)
        .sheet(isPresented: $showsHow, onDismiss: { hasSeenHow = true }) { WidgetHowTo(place: place) }
    }
}

// MARK: - After a lesson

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
                                    onDefine: { _ in })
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

// MARK: - All of it together

struct NewOnboarding: View {
    @Environment(\.colorScheme) private var scheme
    @Environment(\.dismiss) private var dismiss
    /// Starts on the widgets page when only that is being tried.
    @State var page = 0
    @State private var spin = 0

    var body: some View {
        let paper = Paper(scheme)
        VStack(spacing: 0) {
            AppIconHeader().padding(.top, 24).padding(.bottom, -10)
            switch page {
            case 0: WelcomePage()
            case 1: GitaPage()
            case 2: NotificationPage(onEnable: {})
            default: NewWidgetsPage { dismiss() }
            }
            if page < 3 {
                Spacer()
                OnboardingMandalaView(spinToken: spin).frame(width: 50, height: 50).padding(.bottom, 120)
                Button(["Begin", "Continue", "Enable notifications"][page]) {
                    spin += 1
                    if page == 2 {
                        WeeklyNotificationScheduler.requestAuthorizationAndReconcile { _ in withAnimation { page = 3 } }
                    } else {
                        withAnimation { page += 1 }
                    }
                }
                .buttonStyle(PrimaryButtonStyle(accent: paper.ink, foreground: paper.page, fullWidth: true))
                .padding(20)
            }
            HStack(spacing: 8) {
                ForEach(0..<4) { Circle().fill(paper.ink.opacity($0 == page ? 1 : 0.35)).frame(width: 8, height: 8) }
            }
            .padding(.vertical, 10)
        }
        .frame(maxWidth: .infinity)
        .foregroundStyle(paper.ink)
        .background(paper.background.ignoresSafeArea())
    }
}
