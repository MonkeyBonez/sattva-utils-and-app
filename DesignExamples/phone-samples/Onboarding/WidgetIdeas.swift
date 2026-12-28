import SwiftUI

/// Prototypes of the widget onboarding, to try before any of it goes into the app.
enum WidgetPlace: String, CaseIterable { case home = "Home Screen", lock = "Lock Screen" }

private let sampleLesson = "Act without attachment to the outcome."

/// The app's onboarding colors.
struct Paper {
    let isLight: Bool
    init(_ scheme: ColorScheme) { isLight = scheme == .light }
    var ink: Color { isLight ? AppColors.lightPeacock : AppColors.parchment }
    var page: Color { isLight ? AppColors.parchment : AppColors.greenPeacock }
    var background: LinearGradient { isLight ? AppColors.parchment.linearGradient : AppColors.peacockBackground }
    /// What the real widget is painted with.
    var widget: LinearGradient { isLight ? AppColors.parchmentSolidAsGradient : AppColors.peacockBackground }
}

struct PlacePicker: View {
    @Environment(\.colorScheme) private var scheme
    @Binding var place: WidgetPlace

    var body: some View {
        let paper = Paper(scheme)
        HStack(spacing: 4) {
            ForEach(WidgetPlace.allCases, id: \.self) { option in
                Button { withAnimation(.smooth(duration: 0.3)) { place = option } } label: {
                    Text(option.rawValue)
                        .font(.system(size: 15, weight: .semibold))
                        .foregroundStyle(option == place ? paper.page : paper.ink)
                        .frame(maxWidth: .infinity, minHeight: 40)
                        .background(Capsule().fill(paper.ink.opacity(option == place ? 1 : 0)))
                        .contentShape(Capsule())
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(option == place ? .isSelected : [])
            }
        }
        .padding(4)
        .background(Capsule().fill(paper.ink.opacity(0.08)))
        .sensoryFeedback(.selection, trigger: place)
    }
}

// MARK: - Page 4

/// The last page of onboarding: what the widget is for, a button that shows how, and a way past it.
struct NewWidgetsPage: View {
    @Environment(\.colorScheme) private var scheme
    let onDone: () -> Void
    @State private var place = WidgetPlace.home
    @State private var showsHow = false
    @State private var hasSeenHow = false

    var body: some View {
        let paper = Paper(scheme)
        VStack(spacing: 0) {
            VStack(spacing: 16) {
                Text("Wisdom at a glance")
                    .font(.custom(Fonts.verseFontName, size: 32))
                    .fontWeight(.semibold)
                Text("Keep the week’s lesson where you’ll see it, as a quiet reminder through the day.")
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

// MARK: - How to add it

/// All the steps on one screen, acted out above in a loop.
struct WidgetHowTo: View {
    @Environment(\.colorScheme) private var scheme
    @Environment(\.dismiss) private var dismiss
    @State var place: WidgetPlace
    @State private var step = 0

    private var instructions: [(text: String, steps: ClosedRange<Int>)] {
        switch place {
        case .home:
            return [("Go to your Home Screen and hold the Sattvic icon.", 0...1), ("Tap the small widget symbol.", 2...3)]
        case .lock:
            let customize: String
            if #available(iOS 26.0, *) { customize = "Tap Customize." } else { customize = "Tap Customize, then your Lock Screen." }
            return [("Hold your Lock Screen.", 0...0), (customize, 1...1), ("Tap the space under the clock.", 2...2),
                    ("Find Sattvic and tap its widget.", 3...3), ("Close the list and tap Done.", 4...4)]
        }
    }

    var body: some View {
        let paper = Paper(scheme)
        VStack(spacing: 18) {
            Text("Add the widget")
                .font(.custom(Fonts.verseFontName, size: 28))
                .fontWeight(.semibold)
                .accessibilityAddTraits(.isHeader)
                .padding(.top, 28)
            PlacePicker(place: $place).padding(.horizontal, 40)
            Group {
                if place == .home {
                    // Everything happens at the top, so the phone comes closer and its bottom is cut off.
                    Color.clear
                        .overlay(alignment: .top) { PhonePicture(place: .home, step: step).frame(width: 320, height: 320 * 19.5 / 9).padding(.top, 2) }
                        .clipped()
                } else {
                    PhonePicture(place: .lock, step: step).aspectRatio(9 / 19.5, contentMode: .fit).frame(maxHeight: .infinity)
                }
            }
            .transition(Self.swap)
            .accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 10) {
                ForEach(instructions.indices, id: \.self) { i in
                    let isNow = instructions[i].steps.contains(step)
                    HStack(alignment: .firstTextBaseline, spacing: 12) {
                        Text("\(i + 1)")
                            .font(.system(size: 14, weight: .bold))
                            .foregroundStyle(isNow ? paper.page : paper.ink)
                            .frame(width: 26, height: 26)
                            .background(Circle().fill(paper.ink.opacity(isNow ? 1 : 0.12)))
                        Text(instructions[i].text)
                            .font(.system(size: 17, weight: .medium))
                            .fixedSize(horizontal: false, vertical: true)
                    }
                    .opacity(isNow || step == PhonePicture.finished(place) ? 1 : 0.6)
                    .accessibilityElement(children: .combine)
                }
                if place == .home {
                    Text("The icon turns into the week’s lesson. Tapping it still opens Sattvic.")
                        .font(.system(size: 15))
                        .opacity(0.75)
                        .fixedSize(horizontal: false, vertical: true)
                        .padding(.top, 2)
                }
            }
            .id(place)
            .transition(Self.swap)
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.horizontal, 32)
            Button("Got it") { dismiss() }
                .buttonStyle(PrimaryButtonStyle(accent: paper.ink, foreground: paper.page, fullWidth: true))
                .padding(.horizontal, 20)
                .padding(.bottom, 12)
        }
        .foregroundStyle(paper.ink)
        .background(paper.background.ignoresSafeArea())
        .presentationDragIndicator(.visible)
        .task(id: place) { await play() }
    }

    /// The old steps are gone before the new ones come in, so the two never overlap.
    private static let swap = AnyTransition.asymmetric(insertion: .opacity.animation(.easeIn(duration: 0.2).delay(0.15)),
                                                       removal: .opacity.animation(.easeOut(duration: 0.12)))

    private func play() async {
        step = 0
        while !Task.isCancelled {
            let last = PhonePicture.finished(place)
            let seconds = step == last ? 3.0 : place == .home ? [1.0, 1.4, 1.5, 0.9][step] : 1.9
            guard (try? await Task.sleep(for: .seconds(seconds))) != nil else { return }
            withAnimation(.smooth(duration: 0.45)) { step = step == last ? 0 : step + 1 }
        }
    }
}

// MARK: - The drawing

struct PhonePicture: View {
    @Environment(\.colorScheme) private var scheme
    let place: WidgetPlace
    let step: Int

    static func finished(_ place: WidgetPlace) -> Int { place == .home ? 4 : 5 }

    var body: some View {
        GeometryReader { geo in
            let w = geo.size.width, h = geo.size.height, ink = Paper(scheme).ink
            ZStack {
                if place == .home { home(w, h, ink) } else { lock(w, h, ink) }
                RoundedRectangle(cornerRadius: w * 0.15, style: .continuous).stroke(ink.opacity(0.75), lineWidth: 2)
                Capsule().stroke(ink.opacity(0.75), lineWidth: 2)
                    .frame(width: w * 0.28, height: h * 0.032)
                    .position(x: w / 2, y: h * 0.042)
                finger(w, h, ink)
            }
            .clipShape(RoundedRectangle(cornerRadius: w * 0.15, style: .continuous).inset(by: -2))
        }
    }

    // MARK: Home Screen: 0 rest, 1 hold the icon, 2 the menu, 3 tap the small widget, 4 the widget

    @ViewBuilder
    private func home(_ w: CGFloat, _ h: CGFloat, _ ink: Color) -> some View {
        let isDone = step == 4, isMenu = step == 2 || step == 3
        let slot = cell(row: 2, column: 1, w, h), size = w * 0.185
        Group {
            ForEach(0..<9, id: \.self) { i in
                RoundedRectangle(cornerRadius: size * 0.24, style: .continuous)
                    .stroke(ink.opacity(0.45), lineWidth: 1.5)
                    .frame(width: size, height: size)
                    .position(cell(row: i / 4, column: i % 4, w, h))
            }
            RoundedRectangle(cornerRadius: w * 0.08, style: .continuous)
                .stroke(ink.opacity(0.45), lineWidth: 1.5)
                .frame(width: w * 0.88, height: h * 0.1)
                .position(x: w / 2, y: h * 0.925)
        }
        .opacity(isMenu ? 0.35 : 1)

        // The icon, which grows into the small widget over two rows and two columns.
        let wide = size + w * 0.225
        RoundedRectangle(cornerRadius: isDone ? wide * 0.16 : size * 0.24, style: .continuous)
            .fill(Paper(scheme).widget)
            .overlay {
                RoundedRectangle(cornerRadius: isDone ? wide * 0.16 : size * 0.24, style: .continuous).stroke(ink.opacity(0.75), lineWidth: 1.5)
            }
            .overlay {
                Image("IconNoBackground").resizable().scaledToFit().padding(size * 0.1).opacity(isDone ? 0 : 1)
            }
            .overlay {
                Text(sampleLesson)
                    .font(.custom(Fonts.verseFontName, size: w * 0.052))
                    .foregroundStyle(ink)
                    .multilineTextAlignment(.center)
                    .frame(width: wide * 0.86)
                    .opacity(isDone ? 1 : 0)
            }
            .shadow(color: .black.opacity(isDone || isMenu ? 0.18 : 0), radius: 8, y: 3)
            .frame(width: isDone ? wide : size, height: isDone ? wide : size)
            .scaleEffect(step == 1 ? 0.88 : isMenu ? 1.1 : 1)
            .position(x: slot.x + (isDone ? (wide - size) / 2 : 0), y: slot.y + (isDone ? (wide - size) / 2 : 0))

        // The menu that opens over the icon: icon, small, medium, large.
        VStack(alignment: .leading, spacing: h * 0.012) {
            ForEach(0..<2, id: \.self) { i in
                Capsule().fill(ink.opacity(0.25)).frame(width: w * (i == 0 ? 0.28 : 0.38), height: h * 0.011)
            }
            HStack(spacing: w * 0.035) {
                symbol("square.grid.2x2.fill", w, ink, isOn: false)
                symbol("widget.small", w, ink, isOn: true)
                symbol("widget.medium", w, ink, isOn: false).opacity(0.35)
                symbol("widget.large", w, ink, isOn: false).opacity(0.35)
            }
        }
        .padding(w * 0.045)
        .background(RoundedRectangle(cornerRadius: w * 0.07, style: .continuous).fill(Paper(scheme).widget).shadow(color: .black.opacity(0.2), radius: 10, y: 4))
        .overlay(RoundedRectangle(cornerRadius: w * 0.07, style: .continuous).stroke(ink.opacity(0.5), lineWidth: 1.5))
        .scaleEffect(isMenu ? 1 : 0.4, anchor: .bottom)
        .opacity(isMenu ? 1 : 0)
        .position(menuCenter(w, h))
    }

    private func symbol(_ name: String, _ w: CGFloat, _ ink: Color, isOn: Bool) -> some View {
        Image(systemName: name)
            .font(.system(size: w * 0.06))
            .foregroundStyle(ink)
            .frame(width: w * 0.105, height: w * 0.105)
            .background(RoundedRectangle(cornerRadius: w * 0.025).fill(ink.opacity(isOn ? 0.16 : 0)))
    }

    private func cell(row: Int, column: Int, _ w: CGFloat, _ h: CGFloat) -> CGPoint {
        CGPoint(x: w * (0.1625 + 0.225 * Double(column)), y: h * 0.145 + w * 0.225 * Double(row))
    }

    private func menuCenter(_ w: CGFloat, _ h: CGFloat) -> CGPoint {
        let icon = cell(row: 2, column: 1, w, h)
        return CGPoint(x: w * 0.45, y: icon.y - w * 0.27)
    }

    // MARK: Lock Screen: 0 hold, 1 Customize, 2 the space under the clock, 3 the list, 4 Done, 5 the widget

    @ViewBuilder
    private func lock(_ w: CGFloat, _ h: CGFloat, _ ink: Color) -> some View {
        let hasWidget = step >= 4
        ZStack {
            RoundedRectangle(cornerRadius: w * 0.13, style: .continuous).stroke(ink.opacity(step == 1 ? 0.6 : 0), lineWidth: 2)
            Text("Monday, January 4")
                .font(.system(size: w * 0.055, weight: .semibold))
                .position(x: w / 2, y: h * 0.115)
            Text("9:41")
                .font(.system(size: w * 0.27, weight: .light))
                .position(x: w / 2, y: h * 0.195)
            RoundedRectangle(cornerRadius: w * 0.04, style: .continuous)
                .stroke(ink.opacity(0.75), style: StrokeStyle(lineWidth: 1.5, dash: step == 2 ? [5, 4] : []))
                .overlay { Label("Add Widgets", systemImage: "plus").font(.system(size: w * 0.05, weight: .medium)).opacity(step == 2 ? 1 : 0) }
                .frame(width: w * 0.8, height: h * 0.085)
                .position(x: w / 2, y: h * 0.305)
                .opacity((2...4).contains(step) ? 1 : 0)
            Text("Act without attachment\nto the outcome.")
                .font(.custom(Fonts.verseFontName, size: w * 0.062))
                .multilineTextAlignment(.center)
                .position(x: w / 2, y: h * 0.305)
                .opacity(hasWidget ? 1 : 0)
            ForEach([0.18, 0.82], id: \.self) { x in
                Circle().stroke(ink.opacity(0.5), lineWidth: 1.5).frame(width: w * 0.15).position(x: w * x, y: h * 0.9)
            }
        }
        .foregroundStyle(ink)
        .scaleEffect(step == 1 ? 0.72 : 1)

        pill("Customize", w, ink).position(x: w / 2, y: h * 0.915).opacity(step == 1 ? 1 : 0)
        pill("Done", w, ink).position(x: w * 0.8, y: h * 0.048).opacity(step == 4 ? 1 : 0)

        // The list of widgets, from the bottom.
        VStack(spacing: h * 0.018) {
            HStack(spacing: w * 0.03) {
                Image("IconNoBackground").resizable().scaledToFit().frame(width: w * 0.12, height: w * 0.12)
                Text("Sattvic").font(.system(size: w * 0.06, weight: .semibold))
                Spacer()
            }
            Text("Act without attachment\nto the outcome.")
                .font(.custom(Fonts.verseFontName, size: w * 0.062))
                .multilineTextAlignment(.center)
                .frame(width: w * 0.66, height: h * 0.09)
                .background(RoundedRectangle(cornerRadius: w * 0.04).fill(ink.opacity(0.1)))
            Spacer(minLength: 0)
        }
        .foregroundStyle(ink)
        .padding(w * 0.07)
        .frame(width: w, height: h * 0.42)
        .background(Paper(scheme).widget)
        .overlay(alignment: .top) { Rectangle().fill(ink.opacity(0.4)).frame(height: 1.5) }
        .position(x: w / 2, y: h * (step == 3 ? 0.79 : 1.25))
    }

    private func pill(_ text: String, _ w: CGFloat, _ ink: Color) -> some View {
        Text(text)
            .font(.system(size: w * 0.055, weight: .semibold))
            .foregroundStyle(Paper(scheme).page)
            .padding(.horizontal, w * 0.05)
            .padding(.vertical, w * 0.025)
            .background(Capsule().fill(ink))
    }

    // MARK: The finger

    @ViewBuilder
    private func finger(_ w: CGFloat, _ h: CGFloat, _ ink: Color) -> some View {
        let accent = scheme == .light ? AppColors.vividPurple : AppColors.lavender
        let spot = fingerSpot(w, h)
        // Holding is a wide ring that fills; tapping is a small dot.
        let isHolding = place == .home ? step == 1 : step == 0
        ZStack {
            Circle().fill(accent.opacity(0.35)).frame(width: w * 0.13)
            Circle().stroke(accent, lineWidth: 2.5).frame(width: w * (isHolding ? 0.27 : 0.13)).opacity(isHolding ? 1 : 0.7)
        }
        .position(spot ?? CGPoint(x: w * 0.6, y: h * 0.7))
        .opacity(spot == nil ? 0 : 1)
    }

    private func fingerSpot(_ w: CGFloat, _ h: CGFloat) -> CGPoint? {
        switch (place, step) {
        case (.home, 1): return cell(row: 2, column: 1, w, h)
        case (.home, 3): return CGPoint(x: menuCenter(w, h).x - w * 0.07, y: menuCenter(w, h).y + h * 0.022)
        case (.lock, 0): return CGPoint(x: w / 2, y: h * 0.6)
        case (.lock, 1): return CGPoint(x: w / 2, y: h * 0.915)
        case (.lock, 2): return CGPoint(x: w / 2, y: h * 0.305)
        case (.lock, 3): return CGPoint(x: w / 2, y: h * 0.735)
        case (.lock, 4): return CGPoint(x: w * 0.8, y: h * 0.048)
        default: return nil
        }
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
                    offer(paper).transition(.move(edge: .bottom).combined(with: .opacity))
                }
            }
        }
        .background(paper.background.ignoresSafeArea())
        .task {
            try? await Task.sleep(for: .seconds(2.5))
            withAnimation(.smooth(duration: 0.6)) { isOffering = true }
        }
        .sheet(isPresented: $showsHow, onDismiss: { withAnimation { isOffering = false } }) { WidgetHowTo(place: .home) }
    }

    private func offer(_ paper: Paper) -> some View {
        VStack(spacing: 12) {
            HStack(spacing: 14) {
                Text(sampleLesson)
                    .font(.custom(Fonts.verseFontName, size: 11))
                    .multilineTextAlignment(.center)
                    .padding(6)
                    .frame(width: 78, height: 78)
                    .background(RoundedRectangle(cornerRadius: 17, style: .continuous).fill(paper.widget))
                    .overlay(RoundedRectangle(cornerRadius: 17, style: .continuous).stroke(paper.ink.opacity(0.4), lineWidth: 1))
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 4) {
                    Text("Keep this lesson in sight")
                        .font(.custom(Fonts.verseFontName, size: 21)).fontWeight(.semibold)
                    Text("Put each week’s lesson on your Home Screen or Lock Screen.")
                        .font(.custom(Fonts.supportingFontName, size: 15)).opacity(0.8)
                }
                .fixedSize(horizontal: false, vertical: true)
                Spacer(minLength: 0)
            }
            HStack(spacing: 10) {
                Button("Not now") { withAnimation(.smooth(duration: 0.4)) { isOffering = false } }
                    .buttonStyle(SecondaryButtonStyle(foreground: paper.ink))
                Button("Show me how") { showsHow = true }
                    .buttonStyle(PrimaryButtonStyle(accent: paper.ink, foreground: paper.page, fullWidth: true))
            }
        }
        .foregroundStyle(paper.ink)
        .padding(18)
        .background(RoundedRectangle(cornerRadius: 28, style: .continuous).fill(paper.page).shadow(color: .black.opacity(0.2), radius: 18, y: 6))
        .padding(.horizontal, 14)
        .padding(.bottom, 8)
    }
}

// MARK: - Somewhere permanent

/// Two places in the app that could keep the steps: the sparkles menu and the end of the bookmarks.
struct PermanentPlaceIdea: View {
    @Environment(\.colorScheme) private var scheme
    @State private var showsHow = false
    @State private var showsBookmarks = false

    var body: some View {
        let paper = Paper(scheme)
        VStack {
            HStack {
                VStack(spacing: 2) {
                    Button { showsBookmarks = true } label: { icon("book.pages") }.accessibilityLabel("Bookmarks")
                    Text("A. Bookmarks").font(.caption)
                }
                Spacer()
                VStack(spacing: 2) {
                    Menu {
                        Section {
                            Button("Write", systemImage: "square.and.pencil") {}
                            Button("Emotion Wheel", systemImage: "circle.hexagongrid") {}
                            Button("Pick Color", systemImage: "paintpalette") {}
                        }
                        Section { Button("Add the Widget", systemImage: "widget.small") { showsHow = true } }
                    } label: { icon("sparkles") }.accessibilityLabel("Guidance")
                    Text("B. Menu").font(.caption)
                }
            }
            .padding(.horizontal, 8)
            .padding(.top, 52)
            Spacer()
            Text("You have the right to work only, but never to its fruits.")
                .font(.custom(Fonts.verseFontName, size: 30))
                .multilineTextAlignment(.center)
            Text("Try both buttons above")
                .font(.custom(Fonts.supportingFontName, size: 16)).opacity(0.7).padding(.top, 12)
            Spacer()
            HStack {
                icon("bookmark")
                Spacer()
                icon("square.and.arrow.up")
            }
            .accessibilityHidden(true)
        }
        .padding(.horizontal, 12)
        .foregroundStyle(paper.ink)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(paper.background.ignoresSafeArea())
        .sheet(isPresented: $showsHow) { WidgetHowTo(place: .home) }
        .sheet(isPresented: $showsBookmarks) { bookmarks(paper) }
    }

    private func icon(_ name: String) -> some View {
        Image(systemName: name).font(.system(size: 24)).frame(width: 52, height: 52).contentShape(Rectangle())
    }

    @State private var showsHowFromBookmarks = false

    private func bookmarks(_ paper: Paper) -> some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Bookmarks").font(.system(size: 28, weight: .semibold)).padding(.top, 28)
            ForEach(["2.47", "6.5"], id: \.self) { number in
                VStack(alignment: .leading, spacing: 10) {
                    Text(number).font(.system(size: 13, weight: .semibold)).padding(.horizontal, 10).padding(.vertical, 4)
                        .background(Capsule().fill(paper.ink.opacity(0.12)))
                    Text(number == "2.47" ? "You have the right to work only, but never to its fruits." : "Let a person lift themselves by their own self.")
                        .font(.custom(Fonts.verseFontName, size: 19))
                }
                .padding(16)
                .frame(maxWidth: .infinity, alignment: .leading)
                .background(RoundedRectangle(cornerRadius: 18, style: .continuous).fill(paper.ink.opacity(0.06)))
            }
            Spacer()
            Button { showsHowFromBookmarks = true } label: {
                HStack {
                    Label("Add the widget", systemImage: "widget.small")
                    Spacer()
                    Image(systemName: "chevron.right").font(.footnote)
                }
                .font(.system(size: 17, weight: .medium))
                .frame(minHeight: 48)
                .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
        }
        .padding(.horizontal, 20)
        .foregroundStyle(paper.ink)
        .background(paper.background.ignoresSafeArea())
        .presentationDetents([.medium, .large])
        .sheet(isPresented: $showsHowFromBookmarks) { WidgetHowTo(place: .home) }
    }
}

// MARK: - The picture

struct PictureIdea: View {
    @Environment(\.colorScheme) private var scheme
    @State private var isNew = false

    var body: some View {
        let paper = Paper(scheme)
        VStack(spacing: 18) {
            Picker("Version", selection: $isNew.animation(.smooth(duration: 0.3))) {
                Text("Now").tag(false)
                Text("Fixed").tag(true)
            }
            .pickerStyle(.segmented)
            .padding(.horizontal, 60)
            Group {
                if isNew {
                    PhonePicture(place: .home, step: 4).aspectRatio(9 / 19.5, contentMode: .fit).padding()
                } else {
                    PhoneHomeScreenSketchView()
                }
            }
            .frame(maxHeight: .infinity)
            Text(isNew ? "The lesson in the small square widget, in its real colors." : "The lesson in a wide widget, which doesn’t exist: ours shows the verse.")
                .font(.custom(Fonts.supportingFontName, size: 17))
                .multilineTextAlignment(.center)
                .frame(minHeight: 50)
                .padding(.horizontal, 30)
        }
        .padding(.top, 60)
        .foregroundStyle(paper.ink)
        .frame(maxWidth: .infinity)
        .background(paper.background.ignoresSafeArea())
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
