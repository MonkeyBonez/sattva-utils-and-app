// Guidance bake-off: Apple's on-device LLM alone, LLM + retrieval, and the shipping
// E5 + MiniLM pipeline (the app's own source files, compiled for macOS). See README.md.
import Foundation
import FoundationModels

@Generable struct Direct {
    @Guide(description: "ID of the best lesson") var first: Int
    @Guide(description: "ID of the second best lesson") var second: Int
    @Guide(description: "ID of the third best lesson") var third: Int
}
@Generable struct NeedFirst {
    @Guide(description: "What this person most needs help with, in under 12 words") var need: String
    @Guide(description: "ID of the lesson that best answers that need") var first: Int
    @Guide(description: "ID of the second best lesson") var second: Int
    @Guide(description: "ID of the third best lesson") var third: Int
}

let shipping = """
You are a catalog matching assistant for a curated Bhagavad Gita library.
Given a user's guidance search, rank supplied lesson IDs by how directly they
address the request. This is information retrieval, not therapy or crisis support.
Return three distinct supplied IDs, best first.
"""
let counsel = """
You match a person's situation to lessons from a curated Bhagavad Gita library.
First name the need underneath their words. Then choose the three lessons a wise, kind friend
would offer for that need. Match the meaning, not shared words. Prefer a lesson that helps the
person with their own part in it. Avoid any lesson that could sound like blame or dismiss their pain.
This is information retrieval, not therapy or crisis support. Return three distinct supplied IDs, best first.
"""

struct Case: Codable { var id: String; var text: String; var wheel: [String]? }
struct Row: Codable { var id, variant, input: String; var ids: [Int]; var need: String?; var seconds: Double; var error: String? }

let args = CommandLine.arguments
let cases = try JSONDecoder().decode([Case].self, from: Data(contentsOf: URL(fileURLWithPath: args[1])))
let out = URL(fileURLWithPath: args[2])
let index = LessonEmbeddingIndex()!
let lessons = (0..<index.count).map { index.text(forIndex: $0)! }
var whys: [String: String] = [:]
if args.count > 3, let d = try? Data(contentsOf: URL(fileURLWithPath: args[3])) {
    whys = (try? JSONDecoder().decode([String: String].self, from: d)) ?? [:]
}
let helper = LessonSearchHelper()!
_ = helper.search(text: "query warm up", topK: 3, retrieveTopK: 10)

func ask(_ text: String, ids: [Int], needFirst: Bool, withWhy: Bool = false) async -> ([Int], String?, String?) {
    let list = ids.map { id in
        "\(id): \(lessons[id])" + (withWhy ? (whys[lessons[id]].map { " (\($0))" } ?? "") : "")
    }.joined(separator: "\n")
    let s = LanguageModelSession(instructions: needFirst ? counsel : shipping)
    let prompt = "\(needFirst ? "What the person shared" : "User guidance search"): \(text)\nCandidate catalog (ID: text):\n\(list)\nChoose the three best distinct IDs, in order."
    let o = GenerationOptions(sampling: .greedy)
    do {
        if needFirst {
            let r = try await s.respond(to: prompt, generating: NeedFirst.self, options: o).content
            return ([r.first, r.second, r.third], r.need, nil)
        }
        let r = try await s.respond(to: prompt, generating: Direct.self, options: o).content
        return ([r.first, r.second, r.third], nil, nil)
    } catch { return ([], nil, String("\(error)".prefix(160))) }
}
func retrieve(_ t: String, _ k: Int) -> [Int] {
    helper.search(text: "query " + t, topK: k, retrieveTopK: k, doRerank: false).map { Int($0.id) }
}

// Prewritten explanations (the app asset): each lesson's explanation plus one "connection" line per need.
struct Asset: Codable { struct L: Codable { var explanation: String; var connections: [String: String] }; var lessons: [String: L] }
let assetPath = args.count > 5 ? args[5] : ""
let asset = (try? JSONDecoder().decode(Asset.self, from: Data(contentsOf: URL(fileURLWithPath: assetPath))))?.lessons ?? [:]
let tok = RetrieverWordPieceTokenizer()!, emb = E5RetrieverEmbedder()!
func embed(_ t: String, _ prefix: String) -> [Float] {
    let e = tok.encode(t, maxLen: 128, prefix: prefix); return emb.embed(inputIds: e.ids, attentionMask: e.mask)!
}
func dot(_ a: [Float], _ b: [Float]) -> Float { zip(a, b).reduce(0) { $0 + $1.0 * $1.1 } }
let conns: [(id: Int, need: String, text: String, vec: [Float])] = lessons.enumerated().flatMap { i, l in
    (asset[l]?.connections ?? [:]).sorted { $0.key < $1.key }.map { (i, $0.key, $0.value, embed($0.value, "passage: ")) }
}
/// Lessons ranked by their best-matching connection line; optionally only lines written for `need`.
func byConnection(_ t: String, need: String?, _ k: Int) -> [(id: Int, need: String, text: String)] {
    let q = embed(t, "query: "); var seen = Set<Int>()
    return conns.filter { need == nil || $0.need == need }.map { ($0, dot(q, $0.vec)) }.sorted { $0.1 > $1.1 }
        .filter { seen.insert($0.0.id).inserted }.prefix(k).map { ($0.0.id, $0.0.need, $0.0.text) }
}
@Generable enum Need: String { case worry, grief, anger, tired, doubt, lost, alone, restless, good }
@Generable struct NeedPick { @Guide(description: "The one category that best fits what the person needs") var need: Need }
func classify(_ text: String) async -> (String?, String?) {
    let s = LanguageModelSession(instructions: """
    Sort what a person wrote into the one category that best fits what they need help with:
    worry: anxious, afraid, nervous about something ahead
    grief: loss, death, heartbreak, sadness
    anger: hurt by someone, resentful, jealous, treated unfairly, frustrated by a result
    tired: exhausted, overwhelmed, burnt out, numb, no motivation
    doubt: ashamed, guilty, not good enough, insecure, failed
    lost: a decision to make, unsure of direction, purpose or meaning
    alone: lonely, isolated, missing connection
    restless: habits, cravings, addiction, distraction, a mind that won't settle
    good: happy, grateful, proud, confident, calm
    This is sorting text for a library, not therapy or crisis support.
    """)
    do { return (try await s.respond(to: "The person wrote: \(text)", generating: NeedPick.self, options: GenerationOptions(sampling: .greedy)).content.need.rawValue, nil) }
    catch { return (nil, String("\(error)".prefix(160))) }
}
/// The nine needs of the first comparison, and the twelve that replaced them. The notes file decides.
let twelve = asset.values.contains { $0.connections["guilt"] != nil }
let needDefinitions = twelve ? """
worry: anxious, afraid, nervous about something ahead that hasn't happened yet
grief: a death, a breakup or divorce, losing someone or something loved
low: sad, empty, flat or numb, with no clear loss behind it
anger: treated unfairly, unappreciated, betrayed, resentful, jealous
conflict: an argument, tension or silence with a partner, relative, friend or roommate
guilt: they hurt, lied to, snapped at or let down someone, and regret it
worth: failed at something, not good enough, ashamed of who they are, insecure, comparing themselves
tired: exhausted, overwhelmed, burnt out, caring for others without rest
lost: a decision to make, unsure of direction, purpose or meaning
alone: lonely, left out, isolated, missing connection
restless: habits, cravings, distraction, putting things off, a mind that won't settle
good: happy, grateful, proud, confident, calm
""" : """
worry: anxious, afraid, nervous about something ahead
grief: loss, death, heartbreak, sadness
anger: hurt by someone, resentful, jealous, treated unfairly, conflict with someone
tired: exhausted, overwhelmed, burnt out, numb, no motivation
doubt: ashamed, guilty, not good enough, insecure, failed
lost: a decision to make, unsure of direction, purpose or meaning
alone: lonely, isolated, missing connection
restless: habits, cravings, distraction, putting things off, a mind that won't settle
good: happy, grateful, proud, confident, calm
"""
let needNames = needDefinitions.split(separator: "\n").map { String($0.prefix { $0 != ":" }) }
/// Same sorting task, answered as plain text: Apple's permissive guardrail mode only applies to
/// String output, and the default one refuses ordinary grief and family conflict.
func classifyText(_ text: String) async -> (String?, String?) {
    let s = LanguageModelSession(model: SystemLanguageModel(guardrails: .permissiveContentTransformations), instructions: """
    Sort what a person wrote into the one category that best fits what they need help with:
    \(needDefinitions)
    Reply with the category word only.
    """)
    do {
        let r = try await s.respond(to: "The person wrote: \(text)", options: GenerationOptions(sampling: .greedy)).content.lowercased()
        let hit = needNames
            .compactMap { n in r.range(of: "\\b\(n)\\b", options: .regularExpression).map { ($0.lowerBound, n) } }.min { $0.0 < $1.0 }?.1
        return (hit, hit == nil ? "unparsed: \(r.prefix(80))" : nil)
    } catch { return (nil, String("\(error)".prefix(160))) }
}
let pairTok = PairWordPieceTokenizer()!, ce = MiniLMReranker()!
/// Lessons with a line for `need`, ranked by the MiniLM cross-encoder on lesson + connection.
func byCE(_ t: String, need: String?, _ k: Int) -> [(id: Int, need: String, text: String)] {
    let c = byConnection(t, need: need, need == nil ? 20 : 60)
    let p = c.map { "\(lessons[$0.id]) \($0.text)" }
    let sc = ce.scoreBatch(query: t, passages: p, tokenizer: pairTok, maxLen: 160, maxQuery: 48)
    return zip(c, sc).sorted { $0.1 > $1.1 }.prefix(k).map(\.0)
}
/// The LLM reads the prewritten lines and picks, as plain text so the permissive guardrails apply.
func pickText(_ text: String, _ c: [(id: Int, need: String, text: String)]) async -> ([Int], String?) {
    let list = c.enumerated().map { "\($0.offset + 1). \(lessons[$0.element.id]) \($0.element.text)" }.joined(separator: "\n")
    let s = LanguageModelSession(model: SystemLanguageModel(guardrails: .permissiveContentTransformations), instructions: """
    You match a person's situation to notes from a library. Choose the three notes that speak most directly to
    what this person is going through. Match the meaning, not shared words. Avoid any that would sound
    like blame. Reply with three note numbers only, best first, separated by commas.
    """)
    do {
        let r = try await s.respond(to: "Notes:\n\(list)\n\nThe person wrote: \(text)\nThree note numbers:", options: GenerationOptions(sampling: .greedy)).content
        var seen = Set<Int>()
        let n = r.split { !$0.isNumber }.compactMap { Int($0) }.filter { (1...c.count).contains($0) && seen.insert($0).inserted }.prefix(3)
        return (n.map { c[$0 - 1].id }, n.count < 3 ? "short: \(r.prefix(60))" : nil)
    } catch { return ([], String("\(error)".prefix(160))) }
}
func pickFrom(_ text: String, _ c: [(id: Int, need: String, text: String)]) async -> ([Int], String?) {
    let list = c.map { "\($0.id): \(lessons[$0.id]) \($0.text)" }.joined(separator: "\n")
    let s = LanguageModelSession(instructions: counsel)
    do {
        let r = try await s.respond(to: "What the person shared: \(text)\nCandidate catalog (ID: lesson and note):\n\(list)\nChoose the three best distinct IDs, in order.",
                                    generating: Direct.self, options: GenerationOptions(sampling: .greedy)).content
        return ([r.first, r.second, r.third], nil)
    } catch { return ([], String("\(error)".prefix(160))) }
}

var rows: [Row] = []
let all = Array(lessons.indices)
let variants = args.count > 4 ? Set(args[4].split(separator: ",").map(String.init))
    : ["llm", "llm_need", "rag", "rag_need", "rag_need_why", "ce"]
for c in cases {
    for v in ["llm", "llm_need", "rag", "rag_need", "rag_need_why", "ce", "conn", "need_conn", "need_conn_llm", "needt_conn", "needt_ce", "needt_llm"] where variants.contains(v) {
        let t = ContinuousClock.now
        var ids: [Int] = [], need: String?, err: String?
        switch v {
        case "llm": (ids, need, err) = await ask(c.text, ids: all, needFirst: false)
        case "llm_need": (ids, need, err) = await ask(c.text, ids: all, needFirst: true)
        case "rag": (ids, need, err) = await ask(c.text, ids: retrieve(c.text, 20), needFirst: false)
        case "rag_need": (ids, need, err) = await ask(c.text, ids: retrieve(c.text, 20), needFirst: true)
        case "rag_need_why": (ids, need, err) = await ask(c.text, ids: retrieve(c.text, 20), needFirst: true, withWhy: true)
        case "conn": ids = byConnection(c.text, need: nil, 3).map(\.id)
        case "need_conn":
            (need, err) = await classify(c.text); ids = byConnection(c.text, need: need, 3).map(\.id)
        case "need_conn_llm":
            (need, err) = await classify(c.text)
            let r = await pickFrom(c.text, byConnection(c.text, need: need, 10)); ids = r.0; err = err ?? r.1
        case "needt_conn": (need, err) = await classifyText(c.text); ids = byConnection(c.text, need: need, 3).map(\.id)
        case "needt_ce": (need, err) = await classifyText(c.text); ids = byCE(c.text, need: need, 3).map(\.id)
        case "needt_llm":
            (need, err) = await classifyText(c.text)
            let r = await pickText(c.text, byConnection(c.text, need: need, 12)); ids = r.0; err = err ?? r.1
        default: ids = helper.search(text: "query " + c.text, topK: 3, retrieveTopK: 10).map { Int($0.id) }
        }
        let e = t.duration(to: .now)
        let sec = Double(e.components.seconds) + Double(e.components.attoseconds) / 1e18
        rows.append(Row(id: c.id, variant: v, input: c.text, ids: ids, need: need, seconds: sec, error: err))
        try JSONEncoder().encode(rows).write(to: out)
    }
}
print("done", rows.count)
