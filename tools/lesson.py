"""Turns one lesson description (see lessons_a.py) into the seven-step page. Same steps for every episode."""
import html,json
esc=lambda s:html.escape(s,quote=True)
def tab(h,rows): return '<div class="table" tabindex="0"><table><thead><tr>'+"".join(f"<th>{c}</th>" for c in h)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table></div>"
def widget(w,cfg,body): return f'<div class="play dark" data-w="{w}"><script type="application/json">{json.dumps(cfg,ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script>{body}</div>'
CV=lambda label,h=320: f'<canvas role="img" aria-label="{esc(label)}" height="{h}"></canvas>'
def reads(*r): return '<div class="read">'+"".join(f'<div><b data-r="{k}">–</b><span>{t}</span></div>' for k,t in r)+"</div>"
SAY='<p class="say" role="status"></p>'
BT=lambda *b:'<div class="ctl">'+"".join(f'<button class="btn small {"light" if i==0 else "ghost"}" {a}>{t}</button>' for i,(a,t) in enumerate(b))+"</div>"
def slider(label,lo,hi,v,step=1,out="b"): return f'<div class="ctl"><label>{label} <input type="range" min="{lo}" max="{hi}" value="{v}" step="{step}"> <b {"data-v" if out=="v" else ""}>{v}</b></label></div>'
def plain(t): return f'<p class="plain"><b>In plain words:</b> {t}</p>'
def eq(t): return f'<div class="eq">$${t}$$</div>'
def sheet(cols,rows,cells,ask): return dict(cols=cols,rows=rows,cells=cells,ask=ask)
def A(cell,answer,hint,**k): return dict(cell=cell,answer=answer,hint=hint,**k)
def grid(s): return f'<div class="grid-lab tall"><script type="application/json">{json.dumps(s,ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script></div>'
def lesson(L,page,lab,film,rail,scripts,head,last):
    n=L["n"]; items=[("watch","Watch"),("understand","Understand"),("formula","Formula"),("ask","Ask"),("research","Research"),("code","Code"),("check","Check yourself")]
    J=lambda q,a,why:f'<div class="q" data-a="{a}" data-why="{esc(why)}"><p>{q}</p><div class="seg"><button data-v="yes" aria-pressed="false">It can</button><button data-v="no" aria-pressed="false">It can’t</button></div><p class="why" role="status" hidden></p></div>'
    quiz="".join(f'<fieldset data-a="{a}" data-why="{esc(w)}"><legend>{i+1}. {q}</legend>'+"".join(f'<label><input type="radio" name="q{i}" value="{j}"><span>{o}</span></label>' for j,o in enumerate(o_))+'<p class="why" role="status" hidden></p></fieldset>' for i,(q,o_,a,w) in enumerate(L["quiz"]))
    def code(lang,c):
        b=f'<p><b>{c["area"]}.</b> {c["about"]}</p>'
        for i,(h,p,s) in enumerate(c["steps"]): b+=f'<h3>{i+1}. {h}</h3>'+(f"<p>{p}</p>" if p else "")+lab(lang,s,c["file"])
        t=c["task"]; return b+(f'<p>{c["end"]}</p>' if c.get("end") else "")+f'<h3>Your turn</h3><p class="task">{t[0]}</p>{lab(lang,t[1],c["file"],t[2],t[3])}'
    x=L["xl"]; xl=f'<p><b>{x["area"]}.</b> {x["about"]}</p><p>Type in the yellow cells. The sheet below works like Excel.</p>'+"".join(f'<h3>{i+1}. {h}</h3><p class="task">{t}</p>{grid(s)}' for i,(h,t,s) in enumerate(x["steps"]))+f'<p>{x["end"]}</p><p><a class="btn small ghost" href="../../data/episode-{n}/episode-{n}-excel.xlsx" download>Download as an Excel workbook</a></p>'
    f=L["film"]; S=len(L["quiz"])
    b=f'''<div class="lesson" data-lesson="{n}"><nav class="rail" aria-label="Steps in this lesson">{rail(items)}</nav><div>
<header class="lhead"><p class="eyebrow">Episode {n}</p><h1>{L["title"]}</h1><p class="lead">{L["lead"]}</p></header>
<section class="step" id="watch"><h2>Watch the film</h2>{film(f"../../assets/video/episode-{n}.mp4",f"../../assets/img/episode-{n}.jpg",f"../../assets/video/episode-{n}.vtt")}<p style="margin-top:18px"><b>{f[0]}.</b> {f[1]} Captions are on the player.</p></section>
<section class="step" id="understand"><h2>Understand it</h2>{L["understand"]}<h3>Try it yourself</h3>{L["play"]}<h3>Try these</h3><ol>{"".join(f"<li>{t}</li>" for t in L["tries"])}</ol><div class="plain"><b>Keep this:</b> {L["keep"]}</div></section>
<section class="step" id="formula"><h2>Build the formula</h2>{L["formula"]}</section>
<section class="step" id="ask"><h2>Ask a good question</h2>{L["ask"]}<h3>From weak to strong</h3>{tab(("Weak question","Why it is weak","Strong question"),L["weak"])}<h3>Can this data answer it?</h3><p>{L["judge"][0]}</p><div class="judge">{"".join(J(*q) for q in L["judge"][1])}</div></section>
<section class="step" id="research"><h2>Do real research</h2>{L["research"]}</section>
<section class="step" id="code"><h2>Do it in code</h2><p>The same idea in three tools, each with its own real data. New to coding? Start with the <a href="../../learn/python/index.html">Python</a>, <a href="../../learn/r/index.html">R</a> or <a href="../../learn/excel/index.html">Excel</a> course.</p>
<div class="tabs" role="tablist" aria-label="Choose a tool"><button role="tab" id="t-py" aria-controls="p-py" aria-selected="true">Python</button><button role="tab" id="t-r" aria-controls="p-r" aria-selected="false">R</button><button role="tab" id="t-xl" aria-controls="p-xl" aria-selected="false">Excel</button></div>
<div id="p-py" role="tabpanel" aria-labelledby="t-py">{code("python",L["py"])}</div><div id="p-r" role="tabpanel" aria-labelledby="t-r" data-hide>{code("r",L["r"])}</div><div id="p-xl" role="tabpanel" aria-labelledby="t-xl" data-hide>{xl}</div></section>
<section class="step" id="check"><h2>Check yourself</h2><p>{["","","","","","Five","Six","Seven","Eight"][S]} questions. You can try as often as you like.</p><form class="quiz" onsubmit="return false">{quiz}</form><div class="row" style="margin-top:28px"><button class="btn" id="quizbtn">Check my answers</button><button class="btn ghost" id="quizreset">Start again</button></div><p class="lead" id="quizres" role="status" style="margin-top:18px;min-height:1.6em"></p>
<h3 style="margin-top:44px">Write one question of your own</h3><p>{L["own"][0]}</p><textarea class="own" aria-label="Your question"></textarea><ul class="checks">{"".join(f'<li><label><input type="checkbox"> {c}</label></li>' for c in L["own"][1])}</ul><p>It is saved only in this browser.</p>
<div class="plain" style="margin-top:36px"><b>The whole lesson in one line:</b> {L["line"]}</div>
<div class="nextprev"><a class="btn ghost" href="../{n-1}/index.html">Episode {n-1}</a>{f'<a class="btn" href="../{n+1}/index.html">Episode {n+1}</a>' if n<last else '<a class="btn" href="../../index.html#episodes">All episodes</a>'}</div></section></div></div>'''
    page(f"episodes/{n}/index.html",f'Episode {n}: {L["title"]}',L["desc"],b,"ep",scripts,head)
