import SwiftUI
import UserNotifications

/// The app's onboarding on its own, next to prototypes of a better way to teach the widgets.
@main
struct OnboardingApp: App {
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup { Start() }
            .onChange(of: scenePhase) {
                // A sample must not send the weekly notifications that onboarding sets up.
                UNUserNotificationCenter.current().removeAllPendingNotificationRequests()
            }
    }
}

private enum Idea: String, CaseIterable, Identifiable {
    case now = "Onboarding as it is now"
    case together = "New: the whole onboarding"
    case page = "1. “Show me how” button"
    case home = "2. Home Screen in two steps"
    case lock = "3. Lock Screen on one page"
    case lesson = "4. Offer after a lesson"
    case permanent = "5. Find it again later"
    case picture = "6. The picture, fixed"
    var id: Self { self }
    var isSheet: Bool { self == .home || self == .lock }
    /// Screens with no way out of their own.
    var needsClose: Bool { [.lesson, .permanent, .picture].contains(self) }
}

private struct Start: View {
    @Environment(\.colorScheme) private var scheme
    @State private var cover: Idea?
    @State private var sheet: Idea?

    var body: some View {
        let paper = Paper(scheme)
        ScrollView {
            VStack(alignment: .leading, spacing: 10) {
                Text("Widget ideas")
                    .font(.custom(Fonts.verseFontName, size: 34)).fontWeight(.semibold)
                    .padding(.vertical, 12)
                ForEach(Idea.allCases) { idea in
                    Button { if idea.isSheet { sheet = idea } else { cover = idea } } label: {
                        HStack {
                            Text(idea.rawValue).font(.system(size: 17, weight: .medium))
                            Spacer()
                            Image(systemName: "chevron.right").font(.footnote).opacity(0.5)
                        }
                        .padding(.horizontal, 18)
                        .frame(minHeight: 56)
                        .background(RoundedRectangle(cornerRadius: 18, style: .continuous).fill(paper.ink.opacity(0.07)))
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .padding(.bottom, idea == .together ? 14 : 0)
                }
            }
            .padding(20)
        }
        .foregroundStyle(paper.ink)
        .background(paper.background.ignoresSafeArea())
        .fullScreenCover(item: $cover) { idea in
            screen(idea).overlay(alignment: .topLeading) {
                if idea.needsClose {
                    Button { cover = nil } label: {
                        Image(systemName: "xmark").font(.system(size: 17, weight: .semibold))
                            .frame(width: 44, height: 44)
                            .background(Circle().fill(paper.page).shadow(color: .black.opacity(0.15), radius: 6))
                    }
                    .buttonStyle(.plain)
                    .foregroundStyle(paper.ink)
                    .padding(.leading, 16)
                    .accessibilityLabel("Close")
                }
            }
        }
        .sheet(item: $sheet) { WidgetHowTo(place: $0 == .home ? .home : .lock) }
    }

    @ViewBuilder
    private func screen(_ idea: Idea) -> some View {
        switch idea {
        case .now: OnboardingView()
        case .together: NewOnboarding()
        case .page: NewOnboarding(page: 3)
        case .lesson: AfterLessonIdea()
        case .permanent: PermanentPlaceIdea()
        case .picture: PictureIdea()
        case .home, .lock: EmptyView()
        }
    }
}
