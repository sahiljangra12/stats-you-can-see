"""The advanced Python, R and Excel courses: learn/<tool>/advanced/. The content is in adv_python.py, adv_r.py and adv_excel.py."""
import json,re
import adv_python,adv_r,adv_excel,workbook
from resources import tex
from shell import R,page,esc,ic
import shell as H
LOGO={"python":"Python","r":"R","pandas":"pandas","numpy":"NumPy","matplotlib":"Matplotlib","scikitlearn":"scikit-learn"}
SIGN={"excel":'<path d="M3 4h14v12H3zM3 8h14M3 12h14M8 4v12"/>',"spss":'<path d="M3 16V4M3 16h14M7 16v-5M11 16V7M15 16v-7"/>',"stata":'<path d="M3 4h14v12H3zM6 8l2.500 2.500L6 13M10.500 13H14"/>',"playground":'<path d="M6 4l10 6-10 6z"/>'}
def logo(k,cls=""): return f'<span class="lg lg-{k} {cls}">'+(f'<img src="{{up}}sl/logo/{k}.svg" alt="" width="32" height="32">' if k in LOGO else f'<svg viewBox="0 0 20 20" aria-hidden="true" class="ic">{SIGN[k]}</svg>')+"</span>"
CO=[dict(k="python",n="Python",c="k6",M=adv_python,lib=["python","pandas","numpy","matplotlib","scikitlearn"],more=["SciPy","statsmodels"],
     lead="From a messy table to multiple regression, logistic models, principal components, clusters and forests. 22 lessons on real data. Everything runs in your browser."),
    dict(k="r",n="R",c="k2",M=adv_r,lib=["r"],more=["Only base R, nothing to install"],
     lead="From a messy table to multiple regression, Poisson models, principal components, clusters and simulation. 21 lessons on real data. Everything runs in your browser."),
    dict(k="excel",n="Excel",c="k5",M=adv_excel,lib=[],more=["Works in Excel 2016 or later and in LibreOffice"],
     lead="From clean text to tests, ANOVA, multiple regression with LINEST and a score from many columns. 18 lessons in the practice sheet, and a workbook for your own computer.")]
def strip(k,n,on,tot): # which level
    a=lambda i,u,t,d,m,tr:f'<a href="{{up}}learn/{k}/{u}index.html"{" aria-current=page" if i==on else ""}><small>Level {i}</small><b>{t}</b><span>{d}</span><i class="bar"><i data-bar="{tr}" data-of="{m}" style="width:0"></i></i></a>'
    return f'<nav class="lv" aria-label="Levels of the {n} course">{a(1,"","Foundations","12 lessons",12,k)}{a(2,"advanced/","Advanced",f"{tot} lessons",tot,k+"-2")}</nav>'
def lab(l,code,f,chk="",sol=""):
    return f'<div class="lab" data-lang="{l}" data-files="{esc(f)}" data-check="{esc(chk)}" data-solution="{esc(sol)}"><textarea spellcheck="false" aria-label="{"R" if l=="r" else "Python"} code">\n{esc(code)}</textarea></div>'
def pages(C):
    E=[l["eq"] for c in CO for l in c["M"].L if l.get("eq")]; KX=dict(zip(E,tex([[e,True] for e in E]))); meta={}
    for c in CO:
        L,G,k=c["M"].L,c["M"].G,c["k"]; n=len(L); nav="";sec="";g=-1; meta[k]=dict(n=n,t=[l["t"] for l in L])
        for i,l in enumerate(L,1):
            if l["g"]!=g: g=l["g"]; nav+=f'<li class="gh">{G[g]}</li>'
            nav+=f'<li><a href="#lesson-{i}" data-name="{esc(l["t"])}"><i>{i}</i><span>{l["t"]}</span></a></li>'
            eq=f'<div class="eq" tabindex="0">{KX[l["eq"]]}</div><p class="plain"><b>In words.</b> {l["say"]}</p>' if l.get("eq") else ""
            if k=="excel":
                d=json.dumps(dict(cols=l["cols"],rows=l["rows"],cells=l["c"],ask=l["a"]),ensure_ascii=False).replace("</","<\\/")
                body=f'<p class="task">{l["k"]}</p><div class="grid-lab"><script type="application/json">{d}</script></div>'
            else:
                sol=re.sub("[⟦⟧]","",l["s"]); st=re.sub("⟦.*?⟧","____",l["s"],flags=re.S)
                body=lab(k,l["c"],l["f"])+f'<p class="says"><b>What it shows.</b> {l["r"]}</p><h3>Your turn</h3><p class="task">{l["k"]} Replace each <code>____</code>.</p>'+lab(k,st,l["f"],l["v"],sol)
            pv=f'<a class="btn ghost" href="#lesson-{i-1}">Previous</a>' if i>1 else f'<a class="btn ghost" href="{{up}}learn/{k}/index.html">Level 1</a>'
            nx=f'<a class="btn" href="#lesson-{i+1}">Next lesson</a>' if i<n else '<a class="btn" href="{up}research/">Start a study</a>'
            sec+=f'<section class="tl step" id="lesson-{i}"><p class="eyebrow">Lesson {i} of {n} <span>{G[l["g"]]}</span></p><h2>{l["t"]}</h2><p>{l["p"]}</p>{eq}{body}<p class="care"><b>Take care.</b> {l["w"]}</p><div class="nextprev">{pv}{nx}</div></section>'
        chips="".join(f'<li><img src="{{up}}sl/logo/{x}.svg" alt="" width="20" height="20">{LOGO[x]}</li>' for x in c["lib"])+"".join(f"<li>{x}</li>" for x in c["more"])
        dl='<p><a class="btn small ghost" href="advanced-practice.xlsx" download>Download the workbook</a></p>' if k=="excel" else ""
        body=f'<header class="stage slim"><div class="wrap"><div class="st-t"><div class="hl">{logo(k,"big")}<h1>Advanced {c["n"]}</h1></div><p class="lead">{c["lead"]}</p><ul class="libs">{chips}</ul>{dl}</div>{strip(k,c["n"],2,n)}</div></header><div class="lesson" data-track="{k}-2"><nav class="side" aria-label="Lessons"><ol>{nav}</ol></nav><div>{sec}</div></div>'
        V=H.VER; head=f'<link rel="stylesheet" href="{{up}}assets/vendor/codemirror/codemirror.css"><link rel="stylesheet" href="{{up}}sl/css/ide.css?v={V}"><link rel="stylesheet" href="{{up}}sl/css/lesson.css?v={V}"><link rel="stylesheet" href="{{up}}assets/vendor/katex/katex.min.css">'
        js=("/assets/js/formula.js","/sl/js/formula-plus.js","/assets/js/grid.js","/assets/js/site.js") if k=="excel" else ("/assets/vendor/codemirror/codemirror.min.js","/assets/js/runner.js","/assets/js/site.js")
        page(f"learn/{k}/advanced/index.html",f"Advanced {c['n']}: multiple and multivariate analysis",c["lead"],body,"code",js+("words.js","ide.js","track.js"),head=head,cls=f"les {c['c']}",find=(f"Advanced {c['n']} course",f"{n} lessons, up to multiple and multivariate analysis","Course"," ".join(l["t"] for l in L).lower()+" multiple regression multivariate"))
        for i,l in enumerate(L,1): H.FIND.append(dict(t=l["t"]+f" ({c['n']})",d=f"Advanced {c['n']}, lesson {i}: {G[l['g']].lower()}",u=f"learn/{k}/advanced/#lesson-{i}",k="Lesson",w=""))
    workbook.build(adv_excel.L,R/"learn/excel/advanced/advanced-practice.xlsx")
    return meta
