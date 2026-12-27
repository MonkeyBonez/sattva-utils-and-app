#!/usr/bin/env python3
"""Build the interactive review page for the next set of trial lessons.

Reads drafts/v4/trial/next_set.json and writes drafts/v4/trial/next_set_review.html.
Choices autosave in the browser; Export downloads the feedback as JSON.
"""

import json
from pathlib import Path

from v4_trial_page import INPUT, TRIAL, expand

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Gita lessons: set 3</title><style>
body{margin:0;background:#f7f5ef;color:#263d35;font:16px/1.6 system-ui,sans-serif}
main{max-width:760px;margin:auto;padding:28px 20px 80px}
h1{font:28px/1.3 Georgia,serif;margin:0}
.bar{position:sticky;top:0;background:#f7f5ef;border-bottom:1px solid #d4d6c9;padding:10px 0;display:flex;gap:14px;align-items:center;z-index:1}
.bar span{flex:1}
.item{padding:26px 0;border-bottom:1px solid #dedfd4}
.ref{font-size:13px;font-weight:700;color:#5a6a62}
.tag{margin-left:8px;padding:2px 9px;border-radius:12px;background:#f7e6c6;color:#744a10;font-weight:500}
.verses{color:#55625b;font:15px/1.7 Georgia,serif;margin:6px 0 12px}
.verses b{font:11px system-ui,sans-serif;margin-right:4px}
.lesson{font:23px/1.4 Georgia,serif;color:#1f3a2f;margin:0}
.note{font-size:14px;background:#eceee3;border-radius:8px;padding:9px 12px;margin:10px 0 0}
details{font-size:14px;color:#5a6a62}summary{cursor:pointer}
.around{color:#7b867f;margin:4px 0}
.old{font-size:14px;color:#5a6a62;margin:8px 0 0}
.choices{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 10px}
button{font:inherit;font-size:15px;padding:7px 15px;border:1px solid #9aa89f;border-radius:8px;background:#fff;color:#263d35;cursor:pointer}
button[aria-pressed=true],#export{background:#355d48;border-color:#355d48;color:#fff}
textarea{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:8px 10px;border:1px solid #c3c9bd;border-radius:8px;background:#fff;color:inherit}
:focus-visible{outline:3px solid #c98a2b;outline-offset:2px}
</style></head><body><main><h1>Gita lessons: set 3</h1>
<p>The four you wanted context for come first, then the ones you haven't rated, then five we could bring back. Your answers save in this browser as you go.</p>
<div class="bar"><span id="progress" role="status"></span><button id="export">Export feedback</button></div>
<div id="list"></div></main><script>
const ITEMS=__DATA__,KEY='gita-lesson-feedback-set3';
let saved={};try{saved=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text)n.textContent=text;return n};
const update=()=>{try{localStorage.setItem(KEY,JSON.stringify(saved))}catch(e){}
  document.getElementById('progress').textContent=ITEMS.filter(i=>saved[i.reference]?.choice).length+' of '+ITEMS.length+' rated'};
for(const item of ITEMS){
  const state=saved[item.reference]??={choice:'',notes:''},box=el('section','item');
  const ref=el('div','ref',item.reference);ref.append(el('span','tag',item.tag));
  const verses=el('p','verses');
  for(const [n,text] of item.verses)verses.append(el('b','',n),text+' ');
  const more=el('details');more.open=!!item.wider;more.append(el('summary','','Verses before and after'));
  for(const part of [item.before,item.after]){if(!part.length)continue;const p=el('p','verses around');
    for(const [n,text] of part)p.append(el('b','',n),text+' ');more.append(p)}
  box.append(ref,verses,more,el('p','lesson',item.lesson));
  if(item.note)box.append(el('p','note',item.note));
  if(item.previous)box.append(el('p','old','Before: '+item.previous),el('p','old','Why: '+item.reason));
  const row=el('div','choices'),options=[['like','Like'],['unsure','Unsure'],['dislike','Dislike']];
  if(item.previous)options.push(['previous','Prefer the old line']);
  if(item.wider)options.splice(1,0,['like-wider','Like, showing '+item.wider]);
  for(const [value,label] of options){
    const b=el('button','',label);b.setAttribute('aria-pressed',state.choice===value);
    b.onclick=()=>{state.choice=state.choice===value?'':value;
      [...row.children].forEach((c,i)=>c.setAttribute('aria-pressed',options[i][0]===state.choice));update()};
    row.append(b)}
  const notes=el('textarea');notes.rows=2;notes.placeholder='Notes (optional)';notes.value=state.notes;
  notes.setAttribute('aria-label','Notes for '+item.reference);
  notes.oninput=()=>{state.notes=notes.value;update()};
  box.append(row,notes);document.getElementById('list').append(box)}
document.getElementById('export').onclick=()=>{
  const results=ITEMS.map(i=>({verse:i.verse,reference:i.reference,lesson:i.lesson,previous:i.previous,wider:i.wider,...saved[i.reference]}));
  const a=el('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({version:1,set:3,results},null,2)],{type:'application/json'}));
  a.download='gita-lesson-feedback-set3.json';a.click()};
update();
</script></body></html>"""


def main():
    items = json.loads((TRIAL / "next_set.json").read_text(encoding="utf-8"))
    for item in items:
        chapter = int(item["reference"].split(":")[0])
        text = {v["ref"]: v["text"] for v in
                json.loads((INPUT / f"ch{chapter:02d}_verses.json").read_text(encoding="utf-8"))}
        refs = list(text)
        span = expand(item["reference"])
        first, last = refs.index(span[0]), refs.index(span[-1])
        reach = 3 if item.get("wider") else 2
        parts = {"before": refs[max(0, first - reach):first], "verses": span, "after": refs[last + 1:last + 1 + reach]}
        for name, part in parts.items():
            item[name] = [[r.split(":")[1], text[r]] for r in part]
    out = TRIAL / "next_set_review.html"
    out.write_text(PAGE.replace("__DATA__", json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")),
                   encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
