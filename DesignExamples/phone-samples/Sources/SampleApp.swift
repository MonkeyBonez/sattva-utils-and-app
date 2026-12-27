import SwiftUI
import UserNotifications

/// One project, four installed apps. `SampleKind` in the Info.plist says which one this is.
@main
struct SampleApp: App {
    @Environment(\.scenePhase) private var scenePhase
    private let quoteModel: QuoteModel?

    init() {
        guard sampleKind != "onboarding" else { quoteModel = nil; return }
        SharedDefaults.defaults.set(isWheelSample ? "page" : sampleKind, forKey: DefaultsKeys.lessonEnding)
        SampleLesson.current.makeWeekly()
        quoteModel = QuoteModel()
    }

    var body: some Scene {
        WindowGroup {
            if let quoteModel {
                VerseView(dailyQuoteModel: quoteModel)
            } else {
                OnboardingSample()
            }
        }
        .onChange(of: scenePhase) {
            // A sample must not send the weekly notifications that onboarding sets up.
            UNUserNotificationCenter.current().removeAllPendingNotificationRequests()
        }
    }
}

private struct OnboardingSample: View {
    @Environment(\.colorScheme) private var colorScheme
    @State private var isShowing = true

    var body: some View {
        ZStack {
            (colorScheme == .light ? AppColors.parchment.linearGradient : AppColors.peacockBackground).ignoresSafeArea()
            Button("Start onboarding again") { isShowing = true }
                .font(.custom(Fonts.verseFontName, size: 24))
                .foregroundStyle(colorScheme == .light ? AppColors.lightPeacock : AppColors.parchment)
        }
        .fullScreenCover(isPresented: $isShowing) { OnboardingView() }
    }
}

struct SampleLesson: Decodable, Identifiable {
    let id: Int
    let verses: String
    let line: String
    let chapter: Int
    let verse: Int
    /// Why it is worth trying, for the handful listed first.
    let tryFor: String?

    static let all: [SampleLesson] = {
        let url = Bundle.main.url(forResource: "sample_lessons", withExtension: "json")!
        return try! JSONDecoder().decode([SampleLesson].self, from: Data(contentsOf: url))
    }()

    static var current: SampleLesson {
        get { all.first { $0.id == UserDefaults.standard.integer(forKey: "sample_lesson") } ?? all[0] }
        set { UserDefaults.standard.set(newValue.id, forKey: "sample_lesson") }
    }

    /// Opens the way the weekly verse does.
    func makeWeekly() {
        WeeklyPickSync.savePick(WeeklyPick(lessonIndex: id, lessonText: line, chapter: chapter, verse: verse), forWeekOf: Date())
    }
}

struct SamplePicker: View {
    @Environment(\.dismiss) private var dismiss
    /// A new page design then shows at once, without reading the lesson again.
    var isOnExplanation = false
    let onPick: () -> Void

    var body: some View {
        NavigationStack {
            List {
                if isWheelSample {
                    Section("Feather page") {
                        ForEach(Arrangement.allCases) { arrangement in
                            option(arrangement.name, arrangement.detail,
                                   isChosen: WheelOpening.shared.arrangement == arrangement) {
                                WheelOpening.shared.arrangement = arrangement
                                if !isOnExplanation { onPick() }
                            }
                        }
                    }
                    Section("Height on the screen") {
                        ForEach(NumberHeight.allCases) { height in
                            option(height.name, height.detail, isChosen: WheelOpening.shared.numberHeight == height) {
                                WheelOpening.shared.numberHeight = height
                                if !isOnExplanation { onPick() }
                            }
                        }
                    }
                }
                Section("Try these first") {
                    ForEach(SampleLesson.all.filter { $0.tryFor != nil }) { row($0, note: $0.tryFor) }
                }
                ForEach(2..<19) { chapter in
                    Section("Chapter \(chapter)") {
                        ForEach(SampleLesson.all.filter { $0.chapter == chapter }) { row($0, note: nil) }
                    }
                }
            }
            .navigationTitle("Lessons")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { Button("Close") { dismiss() } }
        }
    }

    private func option(_ name: String, _ detail: String, isChosen: Bool, choose: @escaping () -> Void) -> some View {
        Button {
            dismiss()
            choose()
        } label: {
            HStack {
                VStack(alignment: .leading, spacing: 3) {
                    Text(name).foregroundStyle(.primary)
                    Text(detail).font(.footnote).foregroundStyle(.secondary)
                }
                Spacer()
                if isChosen { Image(systemName: "checkmark") }
            }
        }
    }

    private func row(_ lesson: SampleLesson, note: String?) -> some View {
        Button {
            SampleLesson.current = lesson
            lesson.makeWeekly()
            dismiss()
            onPick()
        } label: {
            VStack(alignment: .leading, spacing: 3) {
                Text(lesson.line).foregroundStyle(.primary)
                Text([lesson.verses, note].compactMap { $0 }.joined(separator: "  ·  "))
                    .font(.footnote).foregroundStyle(.secondary)
            }
        }
    }
}
