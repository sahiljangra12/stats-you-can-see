"""Pages of the notes and practice sheets: notes/ and one page for each lesson. Called by redesign/build.py. sl/js/notes.js shows the same content inside the lessons."""
import re,json,subprocess
from common import R,N,KIND,lessons,mix,check
import shell as H
from shell import page,esc,ph
T=[]
def h(s):
    o=[]
    for i,p in enumerate(re.split(r"(?<!\\)\$",s)):
        if i%2: T.append([p,False]); o.append(f"\0{len(T)-1}\0")
        else: o.append(re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",esc(p)))
    return "".join(o)
def d(e): T.append([e,True]); return f"\0{len(T)-1}\0"
def say(x): return "" if re.sub(r"\$.*?\$","",x).strip() else f' aria-label="{esc(re.sub(r"[{}$]","",re.sub(r"[a-z]+begin|mathbf","",x.replace("-","minus ",1) if x.startswith("$-") else x)).replace(chr(92),""))}"'
def fill(s,K): return re.sub("\0(\\d+)\0",lambda m:K[int(m[1])],s)
def notes(l):
    n=N[l["id"]]; svg=(R/"notes-src/fig"/f'{l["id"]}.svg').read_text().replace('aria-label=""',f'aria-label="{esc(re.sub(r"[$*]","",n["cap"]))}"')
    wide=" gw" if l["id"] in ("11","20","23","causal") else ""
    return f'''<section class="nt-p" id="nt-notes" aria-label="Notes"><p class="nt-k">{l["no"]} <span>{l["ch"]}</span></p><h2 class="nt-t">{esc(l["t"])}</h2><p class="nt-i">{h(n["big"])}</p>
<h3>Key terms</h3><dl>{"".join(f"<div><dt>{h(a)}</dt><dd>{h(b)}</dd></div>" for a,b in n["defs"])}</dl>
<h3>Formulas</h3>{"".join(f'<figure class="nt-f"><div tabindex="0">{d(e)}</div><figcaption>{h(w)}</figcaption></figure>' for e,w in n["eqs"])}
<h3>The picture</h3><figure class="nt-g{wide}"><div tabindex="0">{svg}</div><figcaption>{h(n["cap"])}</figcaption></figure>
<h3>Worked example</h3><p class="nt-x">{h(n["ex"])}</p>
<h3>When you may use it</h3><ul>{"".join(f"<li>{h(x)}</li>" for x in n["use"])}</ul>
<h3>Common mistakes</h3><ul class="nt-m">{"".join(f"<li><i>{h(a)}</i> {h(b)}</li>" for a,b in n["bad"])}</ul></section>'''
def practice(l):
    n=N[l["id"]]; i=l["id"]; k=0; o=[]
    for key,name in KIND:
        q0=[]
        for j,q in enumerate(n[key]):
            k+=1; g=f"nt{i}-{k}"; t=f'<b class="n">{k}</b><span>{h(q[0])}</span>'
            if key in("mcq","tf"):
                O,a=mix(i,j,q[1],q[2]) if key=="mcq" else (["True","False"],0 if q[1] else 1)
                q0.append(f'<fieldset class="nt-q" data-k="{k}" data-a="{a}"><legend>{t}</legend><div class="nt-o{" two" if key=="tf" else ""}">'+"".join(f'<label><input type="radio" name="{g}" value="{m}"{say(x)}><span>{h(x)}</span></label>' for m,x in enumerate(O))+f'</div><p class="nt-w" role="status" hidden>{h(q[3] if key=="mcq" else q[2])}</p></fieldset>')
            else:
                q0.append(f'<div class="nt-q" data-k="{k}"><p class="nt-l" id="{g}">{t}</p><textarea aria-labelledby="{g}" rows="{3 if key=="calc" else 5}" placeholder="{"Your calculation" if key=="calc" else "Your answer in a few sentences"}"></textarea><details><summary>{"Show the solution" if key=="calc" else "Compare with a good answer"}</summary>'+(f"<p>{h(q[1])}</p>" if key=="calc" else '<p>There is no single right text. Tick what your answer contains:</p>'+"".join(f'<label class="nt-c"><input type="checkbox"><span>{h(x.strip().rstrip("."))}</span></label>' for x in re.split(r";\s*",q[1])))+"</details></div>")
        o.append(f"<h3>{name}</h3>"+"".join(q0))
    return f'''<section class="nt-p" id="nt-practice" aria-label="Practice sheet" data-id="{i}"><p class="nt-k">{l["no"]} <span>Practice sheet</span></p><h2 class="nt-t">{esc(l["t"])}</h2><p class="nt-s"><span role="status" data-s>8 questions with a right answer, 2 calculations, 2 open questions.</span><button class="btn sm quiet" type="button" data-r hidden>Start again</button></p>{"".join(o)}</section>'''
def pages(js,plus=None):
    b=check()
    if b: raise SystemExit("\n".join(b))
    L=lessons(); W=[notes(l)+practice(l)+(plus.deeper(int(l["id"])).replace("\0","\1") if plus and l["id"].isdigit() else "") for l in L]
    K=json.loads(subprocess.run(["node",str(R/"redesign/tex.mjs")],input=json.dumps(T),capture_output=True,text=True,check=True).stdout)
    hd='<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css"><link rel="stylesheet" href="{up}sl/css/notes.css?v=%s">'%H.VER
    for l,w in zip(L,W):
        page(f'notes/{l["slug"]}/index.html',f'Notes and practice: {l["t"]}',f'Notes with formulas, a figure and a worked example, and a practice sheet with 12 mixed questions and answers: {l["t"]}.',f'<div class="wrap nt-wrap"><p class="crumb"><a href="{{up}}notes/">Notes and practice</a></p><h1 class="vh">Notes and practice: {esc(l["t"])}</h1><div class="nt-bar noprint" data-nt="{l["slug"]}"{" data-dp" if plus and l["id"].isdigit() else ""} data-solo></div><article class="nt">{fill(w,K)}</article><p class="row noprint"><a class="btn" href="{{up}}{l["u"]}">Open the lesson</a></p></div>',"learn",("notes.js",),head=hd+(plus.css() if plus else ""),find=("Notes: "+l["t"],"Formulas, figure, worked example and practice sheet","Notes",l["ch"]+" pdf formula sheet practice questions mcq"))
    G={}
    for l in L: G.setdefault(l["ch"],[]).append(l)
    body=ph("Notes and practice","For every lesson: two pages of notes with formulas, a calculated figure and a worked example, and a practice sheet with 12 mixed questions and answers.","",'<div class="row" style="margin-top:22px"><a class="btn pri" href="{up}notes/datawise-notes.pdf" download>All notes, PDF</a><a class="btn" href="{up}notes/datawise-practice.pdf" download>All practice sheets, PDF</a></div>')+'<div class="wrap nt-list">'+"".join(f'<section><h2>{c}</h2><ul>'+"".join(f'<li><a class="t" href="{{up}}notes/{l["slug"]}/"><small>{l["no"]}</small><b>{esc(l["t"])}</b></a><span><a href="{{up}}notes/{l["slug"]}/notes.pdf" download aria-label="Notes as PDF: {esc(l["t"])}">Notes</a><a href="{{up}}notes/{l["slug"]}/practice.pdf" download aria-label="Practice sheet as PDF: {esc(l["t"])}">Practice</a></span></li>' for l in x)+"</ul></section>" for c,x in G.items())+"</div>"
    page("notes/index.html","Notes and practice sheets","Notes with formulas and figures and a mixed practice sheet for all lessons of Datawise, on screen and as PDF.",body,"learn",(),head='<link rel="stylesheet" href="{up}sl/css/notes.css?v=%s">'%H.VER,find=("Notes and practice","PDF notes and practice sheets for every lesson","Page","notes pdf worksheet formula sheet mcq true false"))
