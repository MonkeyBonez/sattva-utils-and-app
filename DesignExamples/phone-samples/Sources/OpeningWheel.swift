import SwiftUI

let sampleKind = Bundle.main.object(forInfoDictionaryKey: "SampleKind") as? String ?? "sheet"
var isWheelSample: Bool { sampleKind == "wheel" }

/// What happens after the first time, when the reader goes back to the verse and in again.
enum Reentry: String, CaseIterable, Identifiable {
    case follow, open, replay
    var id: String { rawValue }
    var name: String {
        switch self {
        case .follow: "1. Follows your finger"
        case .open: "2. Already open"
        case .replay: "3. Plays again"
        }
    }
    var detail: String {
        switch self {
        case .follow: "The wheel opens and closes with the swipe, without the spin"
        case .open: "The page fades in and out, without the wheel"
        case .replay: "The wheel spins and opens every time"
        }
    }
}

enum PageLook: String, CaseIterable, Identifiable {
    case plain, feather, frame, hub, night
    var id: String { rawValue }
    var name: String {
        switch self {
        case .plain: "1. Plain"
        case .feather: "2. Feather"
        case .frame: "3. Framed page"
        case .hub: "4. Inside the wheel"
        case .night: "5. Another world"
        }
    }
    var detail: String {
        switch self {
        case .plain: "As it is now"
        case .feather: "The logo on top, with everything centered"
        case .frame: "A fine border with the logo set into it"
        case .hub: "The wheel's center glows and turns slowly around the page"
        case .night: "The wheel's center opens onto the opposite color"
        }
    }
}

/// What goes where on the feather page. Each has one part that stays put (`NumberHeight`), with the
/// rest growing up and down from it.
enum Arrangement: String, CaseIterable, Identifiable {
    case top, wheelPlace, middle, numberFirst, end, behind
    var id: String { rawValue }
    var name: String {
        switch self {
        case .top: "1. Feather on top"
        case .wheelPlace: "2. Feather where the wheel was"
        case .middle: "3. Feather in the middle"
        case .numberFirst: "4. Verse number on top"
        case .end: "5. Feather at the end"
        case .behind: "6. Large feather behind"
        }
    }
    var detail: String {
        switch self {
        case .top: "Feather, title, number, text"
        case .wheelPlace: "The feather stays up there; title, number, text"
        case .middle: "Title, feather, number, text"
        case .numberFirst: "Number, feather, title, text"
        case .end: "Title, number, text, then a small feather to close"
        case .behind: "Title, number, text over a faint feather"
        }
    }
}

/// Where the part that stays put sits on the screen.
enum NumberHeight: String, CaseIterable, Identifiable {
    case middle, higher, highest
    var id: String { rawValue }
    var name: String {
        switch self {
        case .middle: "1. Exact center"
        case .higher: "2. Higher"
        case .highest: "3. Highest"
        }
    }
    var detail: String {
        switch self {
        case .middle: "The part between title and text is in the middle of the screen"
        case .higher: "The title and text together look centered"
        case .highest: "Close to the top"
        }
    }
    var fraction: CGFloat {
        switch self {
        case .middle: 0.5
        case .higher: 0.42
        case .highest: 0.36
        }
    }
}

/// The wheel fills with the swipe, spins once, then carries the reader through its center.
@MainActor @Observable
final class WheelOpening {
    static let shared = WheelOpening()
    let reentry = Reentry.follow // chosen by the user
    let look = PageLook.feather // chosen by the user

    var numberHeight = NumberHeight(rawValue: UserDefaults.standard.string(forKey: "number_height") ?? "") ?? .higher {
        didSet { UserDefaults.standard.set(numberHeight.rawValue, forKey: "number_height") }
    }

    var arrangement = Arrangement(rawValue: UserDefaults.standard.string(forKey: "arrangement") ?? "") ?? .top {
        didSet { UserDefaults.standard.set(arrangement.rawValue, forKey: "arrangement") }
    }

    private static let spinTime = 1.0
    private static let openTime = 1.1
    // Seconds spent on the explanation. They stop while the reader is swiping.
    @ObservationIgnored private var start: Date?
    @ObservationIgnored private var before = 0.0
    @ObservationIgnored private var seconds = 0.0
    /// The wheel has opened once in this lesson.
    var hasOpened: Bool { seconds >= Self.spinTime + Self.openTime }

    func reset() { set(0) }

    private func set(_ value: Double) { start = nil; before = value; seconds = value }

    /// Back on the verse. An opening that was cut short starts over next time.
    func settledBefore() {
        if !hasOpened || reentry == .replay { reset() }
    }

    /// On past the explanation: coming back finds it open, even if the reader skipped the opening.
    func settledAfter() { set(Self.spinTime + Self.openTime) }

    /// A tap during the spin goes straight to the opening. False when there is nothing to hurry.
    func hurry() -> Bool {
        guard !hasOpened else { return false }
        if seconds < Self.spinTime { before += Self.spinTime - seconds; seconds = Self.spinTime }
        return true
    }

    struct Phase {
        /// How much of the last step is filled.
        var fill = 0.0
        /// From its place above the verse to the middle of the screen.
        var center = 0.0
        /// From there to its hub filling the screen.
        var open = 0.0
        var wheelOpacity = 1.0
        var page = 0.0
        /// The page's own color, when it is behind the page rather than inside the hub.
        var backdrop = 0.0
        var pageScale = 1.0
        /// The first time, the wheel stops in the middle to spin.
        var pausesInMiddle = true
        /// Degrees.
        var spin = 0.0
    }

    func phase(wheel: LessonWheel, session: LessonSession, at date: Date) -> Phase {
        if let since = wheel.spinningSince {
            if since != start { start = since; before = seconds }
            seconds = max(before + date.timeIntervalSince(since), 0)
        }
        let near = max(0, 1 - abs(wheel.position - session.explanationPosition))
        let isPast = wheel.position > session.explanationPosition
        let fades = ease((near - 0.45) / 0.55)
        var phase = Phase()
        if hasOpened, isPast || reentry != .follow {
            // No shrinking: the page fades, and before it, the small wheel is back in its place.
            phase.page = fades
            phase.backdrop = fades
            phase.fill = ease(near)
            phase.wheelOpacity = isPast ? 0 : ease((0.45 - near) / 0.45)
        } else if hasOpened {
            phase.fill = ease(near / 0.35)
            phase.open = ease((near - 0.2) / 0.8)
            phase.center = phase.open
            phase.pausesInMiddle = false
            phase.page = ease((phase.open - 0.72) / 0.28)
            phase.pageScale = 0.7 + 0.3 * phase.open
        } else {
            let opened = ease((seconds - Self.spinTime) / Self.openTime)
            phase.fill = isPast ? 1 : ease(near)
            phase.spin = LessonWheel.spin(after: seconds, quickTurn: true)
            phase.center = isPast ? 1 : ease(near)
            phase.open = isPast ? opened : opened * ease(near)
            phase.page = ease((phase.open - 0.55) / 0.45) * fades
            phase.pageScale = 0.7 + 0.3 * phase.open
            if isPast { phase.wheelOpacity = fades }
        }
        return phase
    }

    /// Where the wheel is drawn, and its outer ring's radius.
    static func place(_ phase: Phase, diameter: CGFloat, topInset: CGFloat, in size: CGSize) -> (center: CGPoint, radius: CGFloat) {
        let small = diameter / 2 / 1.17
        let middle = phase.pausesInMiddle ? size.width * 0.36 : small
        let large = 90 * hypot(size.width, size.height) / 2 * 1.15 / 15 // the hub is wider than the screen
        let restingY = topInset + LessonWheel.topPadding + diameter / 2
        return (CGPoint(x: size.width / 2, y: restingY + (size.height / 2 - restingY) * phase.center),
                small * pow(middle / small, phase.center) * pow(large / middle, phase.open))
    }
}

private func ease(_ x: Double) -> Double {
    let t = min(max(x, 0), 1)
    return t * t * (3 - 2 * t)
}

private func circle(_ x: Double, _ y: Double, _ r: Double) -> Path {
    Path(ellipseIn: CGRect(x: x - r, y: y - r, width: 2 * r, height: 2 * r))
}

/// `LessonWheelView`, drawn on the whole screen so that it can grow past its edges.
struct OpeningWheelView: View {
    let wheel: LessonWheel
    let session: LessonSession
    let diameter: CGFloat
    let color: Color
    /// Height of the top safe area.
    let topInset: CGFloat
    private let opening = WheelOpening.shared

    var body: some View {
        TimelineView(.animation) { timeline in
            let phase = opening.phase(wheel: wheel, session: session, at: timeline.date)
            Canvas { context, size in
                draw(phase, at: timeline.date, in: &context, size: size)
            }
            .opacity(phase.wheelOpacity)
        }
        .ignoresSafeArea()
        .opacity(wheel.position > session.explanationPosition ? 1 : session.presence(at: wheel.position))
        .opacity(wheel.isVisible ? 1 : 0)
        .animation(.easeInOut(duration: wheel.isVisible ? 0.15 : 0.8), value: wheel.isVisible)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }

    private func draw(_ phase: WheelOpening.Phase, at date: Date, in context: inout GraphicsContext, size: CGSize) {
        let small = diameter / 2 / 1.17
        let (center, radius) = WheelOpening.place(phase, diameter: diameter, topInset: topInset, in: size)
        let scale = radius / 90
        context.translateBy(x: center.x, y: center.y)
        context.scaleBy(x: scale, y: scale)

        let ink = 1 - ease((phase.open - 0.6) / 0.4) // the last of it clears the page
        let weight = 1.5 * pow(78 / radius, 0.7)
        let bright = pow(small / radius, 0.7)
        let rimWidth = 4 * min(max(radius / 60, 0.7), 1) / scale

        let steps = session.verses.count + 1
        let last = Double(session.verses.upperBound)
        let read = session.progress(at: min(wheel.position, last), arrived: wheel.arrived(at: date, reduceMotion: false))
        let progress = min(read + phase.fill / Double(steps), 1)
        let step = 360 / Double(steps)
        let gap = min(13, step * 0.4)
        let rimStyle = StrokeStyle(lineWidth: rimWidth, lineCap: .round)
        for i in 0..<steps {
            let start = Double(i) * step + gap / 2, sweep = step - gap
            context.stroke(arc(102, from: start, sweep: sweep), with: .color(color.opacity(0.2 * ink)), style: rimStyle)
            let fill = min(max(progress * Double(steps) - Double(i), 0), 1)
            if fill > 0 { context.stroke(arc(102, from: start, sweep: sweep * fill), with: .color(color.opacity(ink)), style: rimStyle) }
        }

        let turn = progress * 360
        let onPage = max(0, 1 - abs(wheel.position - session.explanationPosition))
        context.rotate(by: .degrees(turn + (phase.pausesInMiddle ? phase.spin * onPage : phase.open * 60)))
        let faint = GraphicsContext.Shading.color(color.opacity(0.4 * ink))
        for (r, width) in [(90.0, 0.5), (75, 0.3), (30, 0.4), (15, 0.3)] {
            context.stroke(circle(0, 0, r), with: faint, lineWidth: width * weight)
        }
        for i in 0..<6 {
            let a = Double(i) * .pi / 3
            context.stroke(circle(cos(a) * 20, sin(a) * 20, 3), with: faint, lineWidth: 0.2 * weight)
        }
        // The spokes let go of the hub as it opens, so they never cross the text.
        let inner = 30 * ease(phase.open / 0.6)
        for i in 0..<8 {
            let a = Double(i) * .pi / 4
            var spoke = Path()
            spoke.move(to: CGPoint(x: cos(a) * inner, y: sin(a) * inner))
            spoke.addLine(to: CGPoint(x: cos(a) * 70, y: sin(a) * 70))
            let bead = circle(cos(a) * 50, sin(a) * 50, 8)
            context.stroke(spoke, with: faint, lineWidth: 0.2 * weight)
            context.stroke(bead, with: faint, lineWidth: 0.3 * weight)
            let lit = min(max((turn - Double((14 - i) % 8) * 45) / 10, 0), 1)
            if lit > 0 {
                let shading = GraphicsContext.Shading.color(color.opacity(0.95 * lit * ink))
                context.stroke(spoke, with: shading, lineWidth: 0.68 * bright)
                context.stroke(bead, with: shading, lineWidth: 1.02 * bright)
            }
        }
    }

    private func arc(_ r: CGFloat, from start: Double, sweep: Double) -> Path {
        Path { $0.addArc(center: .zero, radius: r, startAngle: .degrees(start - 90),
                         endAngle: .degrees(start + sweep - 90), clockwise: false) }
    }
}

/// Behind the pages: what the wheel's center opens onto.
struct OpeningBackdrop: View {
    @Environment(\.colorScheme) private var colorScheme
    let wheel: LessonWheel
    let session: LessonSession
    let diameter: CGFloat
    let ink: Color
    let topInset: CGFloat
    private let opening = WheelOpening.shared

    var body: some View {
        if opening.look == .night || opening.look == .hub {
            TimelineView(.animation) { timeline in
                let phase = opening.phase(wheel: wheel, session: session, at: timeline.date)
                Canvas { context, size in
                    if opening.look == .night { night(phase, &context, size) } else { hub(phase, timeline.date, &context, size) }
                }
            }
            .ignoresSafeArea()
            .allowsHitTesting(false)
            .accessibilityHidden(true)
        }
    }

    private func night(_ phase: WheelOpening.Phase, _ context: inout GraphicsContext, _ size: CGSize) {
        let paper = colorScheme == .light ? GraphicsContext.Shading.linearGradient(
            Gradient(colors: [AppColors.greenPeacock, AppColors.bluePeacock]), startPoint: .zero, endPoint: CGPoint(x: 0, y: size.height))
            : .color(AppColors.parchment)
        if phase.backdrop > 0 {
            context.opacity = phase.backdrop
            context.fill(Path(CGRect(origin: .zero, size: size)), with: paper)
        } else if phase.open > 0 {
            let (center, radius) = WheelOpening.place(phase, diameter: diameter, topInset: topInset, in: size)
            context.opacity = ease(phase.open / 0.12) * phase.wheelOpacity
            context.fill(circle(center.x, center.y, radius * 15 / 90), with: paper)
        }
    }

    /// The hub, its six small circles still turning, with light in the middle.
    private func hub(_ phase: WheelOpening.Phase, _ date: Date, _ context: inout GraphicsContext, _ size: CGSize) {
        guard phase.page > 0 else { return }
        let middle = CGPoint(x: size.width / 2, y: size.height * 0.45)
        let ring = size.height * 0.40
        context.opacity = phase.page
        context.fill(circle(middle.x, middle.y, ring), with: .radialGradient(
            Gradient(colors: [.white.opacity(colorScheme == .light ? 0.55 : 0.09), .white.opacity(0)]), center: middle, startRadius: 0, endRadius: ring))
        context.translateBy(x: middle.x, y: middle.y)
        let line = GraphicsContext.Shading.color(ink.opacity(0.28))
        context.stroke(circle(0, 0, ring), with: line, lineWidth: 1)
        context.stroke(circle(0, 0, ring * 1.12), with: line, lineWidth: 0.6)
        context.rotate(by: .degrees(date.timeIntervalSinceReferenceDate.truncatingRemainder(dividingBy: 120) * 3))
        for i in 0..<24 {
            let a = Double(i) * .pi / 12
            context.stroke(circle(cos(a) * ring * 1.06, sin(a) * ring * 1.06, ring * 0.035), with: line, lineWidth: 0.8)
        }
    }
}

/// Toolbar buttons change color with the page they are on.
struct PageInk: ViewModifier {
    @Environment(\.colorScheme) private var colorScheme
    let color: Color
    let wheel: LessonWheel
    let session: LessonSession?

    func body(content: Content) -> some View {
        if isWheelSample, WheelOpening.shared.look == .night, let session {
            TimelineView(.animation) { timeline in
                let isInside = WheelOpening.shared.phase(wheel: wheel, session: session, at: timeline.date).page > 0.4
                content.foregroundStyle(isInside ? (colorScheme == .light ? AppColors.parchment : AppColors.lightPeacock) : color)
            }
        } else {
            content.foregroundStyle(color)
        }
    }
}

/// Brings the explanation out of the wheel's center.
struct RevealedByWheel: ViewModifier {
    let wheel: LessonWheel
    let session: LessonSession

    func body(content: Content) -> some View {
        TimelineView(.animation) { timeline in
            let phase = WheelOpening.shared.phase(wheel: wheel, session: session, at: timeline.date)
            content
                .scaleEffect(phase.pageScale)
                .opacity(phase.page)
        }
    }
}

/// The explanation in each of the looks.
struct SpecialExplanationPage: View {
    @Environment(\.colorScheme) private var colorScheme
    let explanation: LessonExplanation
    let colors: PageColors
    let onDefine: (GlossaryTerm) -> Void

    var body: some View {
        let look = WheelOpening.shared.look
        switch look {
        case .plain:
            ExplanationPage(explanation: explanation, colors: colors, top: 40, bottom: 100, onDefine: onDefine)
        case .feather, .hub:
            anchored(look == .feather ? WheelOpening.shared.arrangement : .top)
                .foregroundStyle(colors.ink)
        case .night:
            anchored(.top)
                .foregroundStyle(colorScheme == .light ? AppColors.parchment : AppColors.lightPeacock)
                .environment(\.colorScheme, colorScheme == .light ? .dark : .light)
        case .frame:
            scroll(sides: 44, top: 96, bottom: 122) { centered }
                .background { border }
                .foregroundStyle(colors.ink)
        }
    }

    private func scroll(sides: CGFloat, top: CGFloat, bottom: CGFloat, @ViewBuilder _ content: @escaping () -> some View) -> some View {
        GeometryReader { geo in
            ScrollView {
                content()
                    .padding(.horizontal, sides)
                    .padding(.vertical, 12)
                    .frame(maxWidth: .infinity, minHeight: max(geo.size.height - top - bottom, 0))
            }
            .scrollBounceBehavior(.basedOnSize)
            .scrollIndicators(.hidden)
            .padding(.top, top)
            .padding(.bottom, bottom)
        }
    }

    private func logo(_ size: CGFloat) -> some View {
        Image("IconNoBackground").resizable().scaledToFit().frame(width: size, height: size).accessibilityHidden(true)
    }

    /// One part stays at one height, whatever the length of the title and the text.
    private func anchored(_ arrangement: Arrangement) -> some View {
        let window = UIApplication.shared.connectedScenes.compactMap { ($0 as? UIWindowScene)?.keyWindow }.first
        let screen = window?.bounds.height ?? 874
        let anchor = screen * WheelOpening.shared.numberHeight.fraction - (window?.safeAreaInsets.top ?? 62)
        let isFeatherAnchor = arrangement == .middle || arrangement == .numberFirst
        let anchorHeight: CGFloat = isFeatherAnchor ? 80 : 20
        let wheel = LessonWheel.diameter(screenHeight: screen)
        return ScrollView {
            VStack(spacing: 18) {
                VStack(spacing: 14) {
                    if arrangement == .top { logo(84) }
                    if arrangement == .numberFirst { number } else { title }
                }
                .frame(minHeight: max(anchor - anchorHeight / 2 - 18, 0), alignment: .bottom)
                Group { if isFeatherAnchor { logo(anchorHeight) } else { number } }
                    .frame(height: anchorHeight)
                if arrangement == .middle { number }
                if arrangement == .numberFirst { title }
                bodyText
                if arrangement == .end { logo(52).padding(.top, 6) }
            }
            .multilineTextAlignment(.center)
            .fixedSize(horizontal: false, vertical: true)
            .padding(.horizontal, 34)
            .padding(.bottom, 12)
            .frame(maxWidth: .infinity)
        }
        .scrollBounceBehavior(.basedOnSize)
        .scrollIndicators(.hidden)
        .padding(.bottom, 100)
        .background(alignment: .top) {
            if arrangement == .wheelPlace {
                logo(wheel * 0.8).padding(.top, LessonWheel.topPadding + wheel * 0.1)
            } else if arrangement == .behind {
                logo(430).opacity(0.1).offset(y: anchor - 215 + 40)
            }
        }
    }

    private var title: some View {
        Text(explanation.lesson)
            .font(.custom(Fonts.verseFontName, size: 28))
            .fontWeight(.semibold)
    }

    private var number: some View {
        HStack(spacing: 10) {
            Rectangle().frame(width: 44, height: 0.8).opacity(0.4)
            Text(explanation.reference).font(.custom(Fonts.supportingFontName, size: 16)).opacity(0.75).frame(height: 20)
            Rectangle().frame(width: 44, height: 0.8).opacity(0.4)
        }
    }

    private var bodyText: some View {
        let texts = [explanation.connection, explanation.body].compactMap { $0 }
        let marks = Glossary.shared.marks(in: texts)
        return ForEach(texts.indices, id: \.self) { i in
            DefinableText(text: texts[i], marks: marks[i], onDefine: onDefine)
                .font(.custom(Fonts.verseFontName, size: 20))
                .lineSpacing(5)
        }
    }

    private var centered: some View {
        VStack(spacing: 18) { title; number; bodyText }
            .multilineTextAlignment(.center)
            .fixedSize(horizontal: false, vertical: true)
    }

    /// Two fine lines, a bead in each corner, and the logo where the top line opens.
    private var border: some View {
        GeometryReader { geo in
            let box = CGRect(x: 20, y: 62, width: geo.size.width - 40, height: geo.size.height - 62 - 92)
            Canvas { context, _ in
                context.clip(to: Path(CGRect(x: geo.size.width / 2 - 48, y: box.minY - 12, width: 96, height: 30)), options: .inverse)
                let line = GraphicsContext.Shading.color(colors.ink.opacity(0.55))
                context.stroke(Path(box), with: line, lineWidth: 1.2)
                context.stroke(Path(box.insetBy(dx: 7, dy: 7)), with: line, lineWidth: 0.6)
                for (x, y) in [(box.minX, box.minY), (box.maxX, box.minY), (box.minX, box.maxY), (box.maxX, box.maxY)] {
                    context.fill(circle(x, y, 9), with: .color(colors.paperColor))
                    context.stroke(circle(x, y, 9), with: line, lineWidth: 1)
                    context.stroke(circle(x, y, 3.5), with: line, lineWidth: 0.8)
                }
            }
            logo(76).position(x: geo.size.width / 2, y: box.minY + 4)
        }
    }
}
