#!/usr/bin/env python3
"""Readout for the onboarding discussion: wording history, drafts of a Gita page, defined words. Writes index.html."""
import base64, html, io, json, math
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image

HERE = Path(__file__).resolve().parent
APP = HERE.parents[1] / "Bhagavad-Gita-Verses-iOS-App"
b64 = lambda b: base64.b64encode(b).decode()

def font(name):
    f = TTFont(APP / "Shared/Resources/Fonts/EB_Garamond" / name)
    s = subset.Subsetter(); s.populate(unicodes=[*range(32, 256), 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D]); s.subset(f)
    out = io.BytesIO(); f.save(out); return b64(out.getvalue())

def icon(name):
    im = Image.open(APP / "Bhagavad Gita Verses App/Assets.xcassets/IconNoBackground.imageset" / name).convert("RGBA"); im.thumbnail((270, 270))
    out = io.BytesIO(); im.save(out, "PNG"); return "data:image/png;base64," + b64(out.getvalue())

spokes = "".join(f'<path d="M50 50L{50+39*math.cos(a):.1f} {50+39*math.sin(a):.1f}"/><circle cx="{50+28*math.cos(a):.1f}" cy="{50+28*math.sin(a):.1f}" r="4.5"/>' for a in [i*math.pi/4 for i in range(8)])
WHEEL = f'<svg class="wheel" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49"/><circle cx="50" cy="50" r="41"/><circle cx="50" cy="50" r="16"/><circle cx="50" cy="50" r="8"/>{spokes}</svg>'
SATTVIC = '<div class="term"><b>Sattvic (adj.)</b><i>Full of truth, purity, and goodness; living in harmony and clarity, as taught in the Gita.</i></div>'

def phone(inner, caption, button="Begin", dots=3, at=0, dark=False):
    d = "".join(f'<span class="{"on" if i == at else ""}"></span>' for i in range(dots))
    return (f'<figure><div class="phone{" dark" if dark else ""}"><div class="feather"></div>{inner}<div class="gap"></div>{WHEEL}'
            f'<div class="btn">{button}</div><div class="dots">{d}</div></div><figcaption>{caption}</figcaption></figure>')

NOW = '<h3>Live aligned with the Gita</h3><p class="sub">Weekly lessons and personalized guidance</p>' + SATTVIC
WELCOME = '<h3>Live aligned with the Gita</h3>' + SATTVIC
story = {
 "A": '<h3>What is the Gita?</h3><p>Prince Arjuna is about to fight a great battle when he sees his own family on the other side. Fear and doubt overcome him, and he can’t go on.</p><p>His chariot driver is Krishna, who is God in human form. The Gita is what Krishna tells him.</p><p>The lessons here come from that conversation.</p>',
 "B": '<h3>The Gita is a conversation</h3><p>On a battlefield, Prince Arjuna is overcome with fear. Krishna, who is God in human form, guides him through it.</p><p>People have turned to his words ever since.</p>',
 "C": '<h3>What is the Gita?</h3><div class="trio"><p><b>Arjuna</b>a prince, overcome with fear before a battle</p><p><b>Krishna</b>God in human form, who guides him through it</p><p><b>The Gita</b>what Krishna tells him, and where every lesson here comes from</p></div>',
}
ONE = '<h3>Live aligned with the Gita</h3><p>In the Gita, Prince Arjuna is overcome with fear on a battlefield, and Krishna, who is God in human form, guides him through it. The lessons here come from that conversation.</p>' + SATTVIC

groups = [
 ("The big ideas", "dharma adharma swadharma karma atman brahman brahmic prakriti purusha unmanifest field maya samsara moksha opposites fruit discrimination nine-gated"),
 ("The three forces", "gunas sattva rajas tamas sattvic rajasic tamasic"),
 ("Paths and practice", "yoga karma-yoga karma-yogis jnana samadhi abhyasa tyaga sannyasa sannyasi sannyasins austerity sacrifice sankhya sankhyas vedanta brahmachari guru"),
 ("People and gods", "krishna arjuna pandavas kauravas brahma vivasvan manu vedic-gods spirits manes"),
 ("Sacred words, texts and rituals", "om om-tat-sat asat vedas gayatri kratu soma twice-born"),
 ("Body, time and rarer terms", "prana apana vaisvanara yuga kalpa adhyatma adhibhuta adhidaiva adhiyajna"),
]
terms = {t["id"]: t for t in json.loads((APP / "Shared/Resources/glossary.json").read_text())}
listed = [i for _, ids in groups for i in ids.split()]
assert sorted(listed) == sorted(terms), set(terms) ^ set(listed)
def row(t):
    forms = [f for f in t["sanskrit"] + t["english"] if f.lower() != t["title"].lower()]
    also = f'<small>Tapped on: {html.escape(", ".join(forms))}</small>' if forms else ""
    return f'<div class="word"><dt>{html.escape(t["title"])}</dt><dd>{html.escape(t["definition"])}{also}</dd></div>'
words = "".join(f'<h3>{g} <span>{len(ids.split())}</span></h3><dl>{"".join(row(terms[i]) for i in ids.split())}</dl>' for g, ids in groups)

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sattvic onboarding and defined words</title><style>
@font-face{{font-family:G;src:url(data:font/ttf;base64,{font("EBGaramond-VariableFont_wght.ttf")});font-weight:400 800}}
@font-face{{font-family:S;src:url(data:font/ttf;base64,{font("SourceSans3-VariableFont_wght.ttf")});font-weight:200 900}}
:root{{--paper:#eee7d2;--ink:#1d3e2f;--line:#1d3e2f33;--accent:#6458f6}}
*{{box-sizing:border-box}}body{{margin:0;background:#f8f4e8;color:var(--ink);font:18px/1.55 S,sans-serif}}
main{{max-width:1080px;margin:auto;padding:48px 20px 90px}}h1,h2,h3{{font-family:G,serif;line-height:1.15;text-wrap:balance}}h1{{font-size:42px;margin:0 0 8px}}h2{{font-size:31px;margin:64px 0 10px}}
main>p,main>ul{{max-width:68ch}}nav{{display:flex;flex-wrap:wrap;gap:8px 22px;margin:18px 0}}a{{color:inherit;text-underline-offset:4px}}
table{{border-collapse:collapse;width:100%;margin:16px 0}}.scroll{{overflow-x:auto}}th,td{{text-align:left;vertical-align:top;padding:12px 16px 12px 0;border-bottom:1px solid var(--line)}}th{{font-weight:600;white-space:nowrap}}td q{{font-family:G,serif;font-size:20px;quotes:none}}
.phones{{display:flex;flex-wrap:wrap;gap:30px 26px;margin:22px 0}}figure{{margin:0;width:292px}}figcaption{{margin-top:12px;font-size:16px;line-height:1.4}}
.phone{{height:632px;border-radius:40px;background:var(--paper);border:1px solid var(--line);padding:50px 24px 18px;display:flex;flex-direction:column;align-items:center;text-align:center;color:var(--ink);--btn:var(--paper)}}
.phone.dark{{background:linear-gradient(#10221e,#0d2b33);color:var(--paper);--btn:#10221e}}
.feather{{width:66px;height:66px;background:url({icon("LightIcon.png")}) center/contain no-repeat;flex:none;margin-bottom:10px}}.dark .feather{{background-image:url({icon("DarkIcon.png")})}}
.phone h3{{font-size:25px;font-weight:600;margin:0 0 12px}}.phone p,.term i{{text-wrap:balance}}.phone p{{font:18px/1.4 G,serif;margin:0 0 11px}}.phone .sub{{font:14px/1.4 S;opacity:.8}}
.term{{margin-top:6px}}.term b{{display:block;font:700 20px G,serif}}.term i{{display:block;font:italic 14px/1.55 S;opacity:.8;margin-top:5px}}
.trio p{{margin-bottom:15px}}.trio b{{display:block;font-size:21px}}.gap{{flex:1}}.wheel{{width:42px;flex:none;margin:12px 0 26px;fill:none;stroke:currentColor;stroke-width:1.1;opacity:.45}}
.btn{{width:100%;background:currentColor;border-radius:15px;padding:13px;font-size:0;flex:none}}.btn{{position:relative;height:46px}}.dots{{display:flex;gap:7px;margin-top:14px}}.dots span{{width:7px;height:7px;border-radius:9px;background:currentColor;opacity:.3}}.dots .on{{opacity:1}}
.btn::after{{content:attr(data-t);position:absolute;inset:0;display:grid;place-items:center;font:600 15px S;color:var(--btn)}}
#words h3{{font-size:23px;margin:34px 0 4px}}#words h3 span{{font:16px S;opacity:.6}}dl{{margin:0;columns:2 380px;column-gap:44px}}.word{{break-inside:avoid;padding:11px 0;border-bottom:1px solid var(--line)}}dt{{font:600 20px G,serif}}dd{{margin:0}}small{{display:block;opacity:.68;font-size:15px}}
</style></head><body><main>
<h1>Onboarding and defined words</h1>
<nav><a href="#changed">What changed</a><a href="#gita">Explaining the Gita</a><a href="#words">Defined words</a></nav>

<h2 id="changed">What changed</h2>
<div class="scroll"><table><tr><th>First version<br>Sept 2025</th><td><b>Sattva (n.)</b><br><q>The quality of truth, purity, and goodness; the principle of harmony and clarity in Indian philosophy.</q></td></tr>
<tr><th>Renamed<br>July 2026</th><td><b>Sattvic (adj.)</b><br><q>Of the nature of sattva — truth, purity, and goodness; living in harmony and clarity, as taught in the Gita.</q></td></tr>
<tr><th>Now<br>Dec 26, 2026</th><td><b>Sattvic (adj.)</b><br><q>Full of truth, purity, and goodness; living in harmony and clarity, as taught in the Gita.</q></td></tr></table></div>
<p><b>“Weekly lessons and personalized guidance”</b> has been there since the first version, unchanged. It feels out of place because it lists features between a promise and a definition. The next page is also already titled “New lessons every week”. It can go.</p>

<h2 id="gita">Explaining the Gita</h2>
<p><b>Suggestion: add a page, using A.</b> The first page keeps the title and the definition, and the new second page tells the story. A says why Arjuna is afraid, which is the part people recognize: his own family is on the other side.</p>
<div class="phones">{phone(NOW, "<b>Page 1 now</b>")}{phone(WELCOME, "<b>Page 1, simplified</b><br>For use with A, B or C", dots=4)}</div>
<div class="phones">{phone(story["A"], "<b>A. The story</b> (suggested)<br>Who, why he is afraid, and what the Gita is", "Continue", 4, 1)}{phone(story["B"], "<b>B. Shortest</b><br>Closest to how you said it", "Continue", 4, 1)}{phone(story["C"], "<b>C. Three lines</b><br>Easiest to skim", "Continue", 4, 1)}</div>
<div class="phones">{phone(ONE, "<b>D. No new page</b><br>The story takes the place of the tagline. It is fuller, but one tap shorter.")}{phone(story["A"], "<b>A in dark mode</b>", "Continue", 4, 1, True)}</div>
<p>I wrote “God in human form” for “avatar”: it means the same here, needs no explaining, and matches the card people see when they tap one of Krishna’s names.</p>

<h2 id="words" style="margin-bottom:0">Defined words</h2><section id="list">
<p>These {len(terms)} entries are the words with a dotted line under them. Tapping one shows this text. Where a verse uses another form of a word, the card is titled with the form that was tapped.</p>{words}</section>
</main></body></html>'''
page = page.replace("#words h3", "#list h3")
import re
page = re.sub(r'<div class="btn">(.*?)</div>', r'<div class="btn" data-t="\1"></div>', page)
(HERE / "index.html").write_text(page)
print(len(page) // 1024, "KB", len(terms), "words")
