import SwiftUI

let sampleKind = Bundle.main.object(forInfoDictionaryKey: "SampleKind") as? String ?? "sheet"
var isWheelSample: Bool { sampleKind == "wheel" }

/// Four ways for the wheel to open onto the explanation.
enum OpeningStyle: String, CaseIterable, Identifiable {
    case fillThenOpen, spinThenOpen, openThenFill, together
    var id: String { rawValue }

    var name: String {
        switch self {
        case .fillThenOpen: "A. Completes, then opens"
        case .spinThenOpen: "B. Completes, spins, opens by itself"
        case .openThenFill: "C. Opens, then completes"
        case .together: "D. Completes while it opens"
        }
    }

    var detail: String {
        switch self {
        case .fillThenOpen: "Your swipe fills the wheel, then carries you through its center"
        case .spinThenOpen: "Your swipe fills it, it spins once, then takes you through its center"
        case .openThenFill: "It frames the page, then its last step fills in around the text"
        case .together: "Your swipe does both, and the wheel keeps turning behind the text"
        }
    }

    /// The reader goes through the hub, so nothing of the wheel is left on the page.
    var goesThrough: Bool { self == .fillThenOpen || self == .spinThenOpen }
}

@MainActor @Observable
final class WheelOpening {
    static let shared = WheelOpening()
    var style = OpeningStyle(rawValue: UserDefaults.standard.string(forKey: "opening_style") ?? "") ?? .fillThenOpen {
        didSet { UserDefaults.standard.set(style.rawValue, forKey: "opening_style") }
    }
    // Seconds spent on the explanation. They stop, and don't restart, when the reader swipes away.
    @ObservationIgnored private var start: Date?
    @ObservationIgnored private var before = 0.0
    @ObservationIgnored private var seconds = 0.0

    func reset() { start = nil; before = 0; seconds = 0 }

    struct Phase {
        /// How much of the last step is filled.
        var fill = 0.0
        /// From its place above the verse to the middle of the screen.
        var center = 0.0
        /// From there to its full size.
        var open = 0.0
        var opacity = 1.0
        var text: Double { ease((open - 0.55) / 0.45) }
    }

    func phase(wheel: LessonWheel, session: LessonSession, at date: Date) -> Phase {
        if let since = wheel.spinningSince {
            if since != start { start = since; before = seconds }
            seconds = max(before + date.timeIntervalSince(since), 0)
        }
        let isLeaving = wheel.position > session.explanationPosition
        let near = max(0, 1 - abs(wheel.position - session.explanationPosition))
        var phase = Phase()
        switch style {
        case .fillThenOpen:
            phase.fill = ease(near / 0.4)
            phase.open = ease((near - 0.35) / 0.65)
            phase.center = phase.open
        case .spinThenOpen:
            phase.fill = ease(near)
            phase.center = ease(near)
            phase.open = ease((seconds - 1.0) / 1.1) * ease(near)
        case .openThenFill:
            phase.open = ease(near)
            phase.center = phase.open
            phase.fill = ease((seconds - 0.1) / 0.9) * ease(near)
        case .together:
            phase.fill = near
            phase.open = ease(near)
            phase.center = phase.open
        }
        if isLeaving {
            // Back to its place, still complete, and gone by the time the next verse arrives.
            phase.fill = 1
            phase.opacity = ease(near / 0.35)
        }
        return phase
    }
}

private func ease(_ x: Double) -> Double {
    let t = min(max(x, 0), 1)
    return t * t * (3 - 2 * t)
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
            .opacity(phase.opacity)
        }
        .ignoresSafeArea()
        .opacity(wheel.position > session.explanationPosition ? 1 : session.presence(at: wheel.position))
        .opacity(wheel.isVisible ? 1 : 0)
        .animation(.easeInOut(duration: wheel.isVisible ? 0.15 : 0.8), value: wheel.isVisible)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }

    private func draw(_ phase: WheelOpening.Phase, at date: Date, in context: inout GraphicsContext, size: CGSize) {
        let style = opening.style
        let small = diameter / 2 / 1.17
        let corner = hypot(size.width, size.height) / 2
        let large: CGFloat = switch style {
        case .fillThenOpen, .spinThenOpen: 90 * corner * 1.15 / 15 // the hub is wider than the screen
        case .openThenFill: 90 / 102 * (size.height / 2 - 16) // the rim runs along the top and bottom
        case .together: size.width * 1.9 // the inner circles are around the text
        }
        let middle = style == .spinThenOpen ? size.width * 0.36 : small
        let radius = small * pow(middle / small, phase.center) * pow(large / middle, phase.open)
        let scale = radius / 90
        let restingY = topInset + LessonWheel.topPadding + diameter / 2
        context.translateBy(x: size.width / 2, y: restingY + (size.height / 2 - restingY) * phase.center)
        context.scaleBy(x: scale, y: scale)

        // Behind text it is only a trace; on the way through, the last of it clears the page.
        let ink = style.goesThrough ? 1 - ease((phase.open - 0.6) / 0.4) : 1 - 0.85 * phase.text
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
        let rimInk = style == .openThenFill ? 1 - 0.45 * phase.fill : ink
        for i in 0..<steps {
            let start = Double(i) * step + gap / 2, sweep = step - gap
            context.stroke(arc(102, from: start, sweep: sweep), with: .color(color.opacity(0.2 * rimInk)), style: rimStyle)
            let fill = min(max(progress * Double(steps) - Double(i), 0), 1)
            if fill > 0 { context.stroke(arc(102, from: start, sweep: sweep * fill), with: .color(color.opacity(rimInk)), style: rimStyle) }
        }

        let turn = progress * 360
        let onPage = max(0, 1 - abs(wheel.position - session.explanationPosition))
        context.rotate(by: .degrees(turn + wheel.spinAngle(at: date) * onPage + (style == .spinThenOpen ? 0 : phase.open * 60)))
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

    private func circle(_ x: Double, _ y: Double, _ r: Double) -> Path {
        Path(ellipseIn: CGRect(x: x - r, y: y - r, width: 2 * r, height: 2 * r))
    }

    private func arc(_ r: CGFloat, from start: Double, sweep: Double) -> Path {
        Path { $0.addArc(center: .zero, radius: r, startAngle: .degrees(start - 90),
                         endAngle: .degrees(start + sweep - 90), clockwise: false) }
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
                .scaleEffect(0.7 + 0.3 * phase.open)
                .opacity(phase.text)
        }
    }
}
