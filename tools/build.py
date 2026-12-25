"""Builds every page of the site from the content in tools/. Run: python3 tools/build.py"""
import json,os,re,html,pathlib
import pandas as pd
import tracks as T
from episode1 import EP1
R=pathlib.Path(__file__).resolve().parent.parent; esc=lambda s:html.escape(s,quote=True)
def page(path,title,desc,body,cur="",scripts=(),head="",cls=""):
    up="../"*path.count("/"); nav=[("index.html#episodes","Episodes","ep"),("learn/python/index.html","Python","py"),("learn/r/index.html","R","r"),("learn/excel/index.html","Excel","xl"),("data/index.html","Data","data")]
    body=body.replace("{up}",up); url="https://sahiljangra12.github.io/stats-you-can-see/"+path.replace("index.html","")
    o=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="https://sahiljangra12.github.io/stats-you-can-see/assets/img/share.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffffff"><link rel="icon" href="{up}assets/img/icon.svg" type="image/svg+xml"><link rel="preload" href="{up}assets/fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{up}assets/css/site.css">{head.replace("{up}",up)}</head><body class="{cls}"><a class="skip" href="#main">Skip to the lesson</a><header class="top"><div class="wrap"><a class="brand" href="{up}index.html">Stats You Can See</a><nav aria-label="Main" id="nav">{"".join(f'<a href="{up}{h}"{" aria-current=page" if k==cur else ""}>{n}</a>' for h,n,k in nav)}</nav><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button></div></header><main id="main">{body}</main><footer><div class="wrap"><img src="{up}assets/img/sahil-lab.png" alt="Sahil Lab" width="150" height="49" loading="lazy"><p style="margin:0">Free to use and learn from. <a href="{up}data/index.html">Data and credits</a></p><p style="margin:0"><a href="https://www.instagram.com/research.sahil/">@research.sahil</a> · <a href="https://github.com/sahiljangra12/stats-you-can-see">GitHub</a></p></div></footer>{"".join(f'<script defer src="{up}assets/{s}"></script>' for s in scripts)}<script defer src="{up}assets/js/site.js"></script></body></html>'''
    if path=="404.html": o=re.sub(r'(href|src)="(assets|index|learn|data)',r'\1="https://sahiljangra12.github.io/stats-you-can-see/\2',o)
    p=R/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(o,encoding="utf-8")
CODE=("vendor/codemirror/codemirror.min.js","js/runner.js"); CMH='<link rel="stylesheet" href="{up}assets/vendor/codemirror/codemirror.css">'; KTH='<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css">'; KT=("vendor/katex/katex.min.js","vendor/katex/auto-render.min.js")
def lab(lang,code,files="",check="",sol=""):
    return f'<div class="lab" data-lang="{lang}" data-files="{files}" data-check="{esc(check)}" data-solution="{esc(sol)}"><textarea spellcheck="false" aria-label="{lang} code">\n{esc(code)}</textarea></div>'
def film(src,poster,vtt): return f'<div class="film"><video controls playsinline preload="none" poster="{poster}"><source src="{src}" type="video/mp4"><track kind="captions" src="{vtt}" srclang="en" label="English"></video></div>'
# ---------- home
def home():
    k=0; P=""
    for i,(n,eps) in enumerate(T.EPISODES):
        li=""
        for t,d in eps:
            k+=1; live=k==1; li+=f'<li class="{"live" if live else ""}"><span class="n">{k}</span><span class="t">{f"<a href=episodes/1/index.html>{t}</a>" if live else t}<span class="d">{d}</span></span><span class="s">{"<a class=\'btn small\' href=episodes/1/index.html>Start</a>" if live else "In the making"}</span></li>'
        P+=f'<div class="part"><h3>{n}</h3><ol>{li}</ol></div>'
    S=[("Watch","a short film"),("Understand","daily life, and data to sample"),("Formula","built from pictures"),("Ask","good questions of data"),("Research","a real study"),("Code","Python, R or Excel"),("Check","eight questions")]
    body=f'''<section class="hero"><img src="assets/img/hero.jpg" srcset="assets/img/hero-900.jpg 900w,assets/img/hero.jpg 2000w" sizes="100vw" alt="Unemployed men queue outside a soup kitchen in Chicago, 1931" fetchpriority="high"><div class="wrap"><h1>Stats You Can See</h1><p>Learn statistics from true stories and real data, starting from zero. Free, for everyone.</p><div class="row"><a class="btn light" href="episodes/1/index.html">Start Episode 1</a><a class="btn" href="#intro">Watch the introduction</a></div></div></section>
<section class="band" id="intro"><div class="wrap"><h2>Your day already runs on statistics</h2><p class="lead">A rain forecast. A map that says 24 minutes. A 4.6-star restaurant. This two-minute film shows what the series will teach you.</p>{film("assets/video/introduction.mp4","assets/img/introduction.jpg","assets/video/introduction.vtt")}</div></section>
<section class="band wash"><div class="wrap"><h2>Every lesson has seven steps</h2><p class="lead">The question comes first. The formula comes only after you have seen why it is needed.</p><ol class="steps7">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a,b in S)}</ol></div></section>
<section class="band" id="episodes"><div class="wrap"><h2>29 episodes, from zero to neural networks</h2><p class="lead">Episode 1 is ready. Each new one is added here when it is finished.</p><div class="parts">{P}</div></div></section>
<section class="band wash" id="learn"><div class="wrap"><h2>Learn the tools</h2><p class="lead">Never written code? Start here. Each course has 12 short lessons, its own real data, and a task that checks your answer. Nothing to install.</p><div class="tools"><a class="tool" href="learn/python/index.html"><h3>Python</h3><p>Life expectancy and income in 142 countries.</p><pre>latest.groupby("continent")
  ["life_expectancy"].mean()</pre></a><a class="tool" href="learn/r/index.html"><h3>R</h3><p>344 penguins and 176 years of temperature.</p><pre>aggregate(body_mass_g ~ species,
  data = penguins, FUN = mean)</pre></a><a class="tool" href="learn/excel/index.html"><h3>Excel</h3><p>Energy and carbon in 12 large countries.</p><pre>=AVERAGEIF(B2:B13,
  "Asia", E2:E13)</pre></a></div></div></section>'''
    page("index.html","Stats You Can See: learn statistics from zero","Free statistics lessons with films, real data, and Python, R and Excel you can run in your browser.",body)
# ---------- tracks
def rail(items): return "<ol>"+"".join(f'<li><a href="#{i}" data-name="{esc(n)}"><i>{k+1}</i><span>{n}</span></a></li>' for k,(i,n) in enumerate(items))+"</ol>"
def nextprev(j,n,last): 
    a=f'<a class="btn ghost" href="#lesson-{j}">Previous</a>' if j>0 else "<span></span>"; b=f'<a class="btn" href="#lesson-{j+2}">Next lesson</a>' if j<n-1 else last; return f'<div class="nextprev">{a}{b}</div>'
def track(key,name,cur,lessons,intro,sect,scripts,head,last,extra=""):
    items=[(f"lesson-{i+1}",l[0]) for i,l in enumerate(lessons)]
    body=f'<div class="lesson" data-track="{key}"><nav class="rail" aria-label="Lessons">{rail(items)}</nav><div><header class="lhead"><h1>{name}</h1><p class="lead">{intro}</p>{extra}</header>'
    for i,l in enumerate(lessons): body+=f'<section class="tl step" id="lesson-{i+1}"><p class="eyebrow">Lesson {i+1} of {len(lessons)}</p><h2>{l[0]}</h2>{sect(l)}{nextprev(i,len(lessons),last)}</section>'
    page(f"learn/{key}/index.html",f"{name}: 12 free lessons",re.sub("<.*?>","",intro),body+"</div></div>",cur,scripts,head)
def coding(lang):
    def f(l):
        t,w,code,files,task,start,check,sol=l; return f'{w}{lab(lang,code,files)}<h3>Your turn</h3><p class="task">{task}</p>{lab(lang,start,files,check,sol)}'
    return f
def xl_rows():
    d=pd.read_csv(R/"data/episode-1/countries_2022.csv").set_index("country"); o=[]
    for c in ["India","China","United States","Indonesia","Pakistan","Nigeria","Brazil","Mexico","Japan","Egypt","Germany","Kenya"]: r=d.loc[c]; o.append((c,r.continent,round(r.population/1e6,1),round(float(r.renewable_electricity_pct),1),round(float(r.co2_per_person),2)))
    return o
def xl_sect(l):
    t,w,task,spec=l; return f'{w}<p class="task">{task}</p><div class="grid-lab"><script type="application/json">{json.dumps(spec,ensure_ascii=False).replace("</","<\\/")}</script></div>'
def data_page():
    S=[("Football matches","episode-1/football_matches.csv","50,093 rows","Episode 1, film","International football results from 1872, Mart Jürisoo","https://github.com/martj42/international_results","CC0"),
    ("Countries in 2022","episode-1/countries_2022.csv","218 rows","Episode 1, research; Python and Excel courses","Our World in Data: CO₂, energy and COVID datasets (Global Carbon Project, Energy Institute, Ember, Maddison Project)","https://github.com/owid/co2-data","CC BY 4.0"),
    ("Health survey, Vietnam 1997","episode-1/vietnam_health.csv","27,765 rows","Episode 1, Python","World Bank Living Standards Survey, from the R package Ecdat","https://vincentarelbundock.github.io/Rdatasets/doc/Ecdat/VietNamI.html","GPL"),
    ("Diamond prices","episode-1/diamonds.csv","53,940 rows","Episode 1, R","The ggplot2 package","https://ggplot2.tidyverse.org/reference/diamonds.html","MIT"),
    ("Large US companies","episode-1/companies.csv","495 rows","Episode 1, Excel","SEC EDGAR company filings and Wikipedia’s list of S&amp;P 500 companies, collected by DataHub","https://github.com/datasets/s-and-p-500-companies-financials","CC BY-SA 4.0"),
    ("Life and income, 1952–2007","python/gapminder.csv","1,704 rows","Python course","Gapminder, shared by Plotly","https://www.gapminder.org/data/","CC BY 4.0"),
    ("Palmer penguins","r/penguins.csv","344 rows","R course","Horst, Hill and Gorman; Palmer Station LTER","https://allisonhorst.github.io/palmerpenguins/","CC0"),
    ("Global temperature","r/global_temperature.csv","176 rows","R course","HadCRUT5, Met Office, collected by DataHub. © British Crown Copyright","https://www.metoffice.gov.uk/hadobs/hadcrut5/","OGL v3 / CC BY 4.0")]
    rows="".join(f'<tr><td><b>{n}</b><br>{k}</td><td>{u}</td><td><a href="{l}">{s}</a><br>{c}</td><td><a class="btn small ghost" href="{f}" download>Download</a></td></tr>' for n,f,k,u,s,l,c in S)
    body=f'''<div class="wrap"><header class="lhead"><h1>Data and credits</h1><p class="lead">Every number in the lessons comes from these open files. Download them and check our work.</p></header><div class="table" tabindex="0"><table><thead><tr><th>Dataset</th><th>Used in</th><th>Source and licence</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>What we changed</h2><p>We removed rows with no result, kept the columns we need, gave them plain names, and joined tables by country code. The global temperature file stops at 2025, the last complete year. The S&amp;P 500 is a trademark of S&amp;P Dow Jones Indices, which has no link with this site.</p>
<h2>Pictures</h2><p>Episode 1 and the front page use archive photographs from the Library of Congress (FSA/OWI, Harris &amp; Ewing), the U.S. National Archives, the Smithsonian National Postal Museum and Bell Telephone Magazine, through Wikimedia Commons, with Derrick Coetzee / NERSC (CC0) and Oldlinestate (public domain). They show the period, not the offices of the Digest or Gallup. In the introduction: Ji Soo Song (night market) and webhishek (Mumbai), both <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; other photographs there are CC0, through Unsplash and Wikimedia Commons. All were adapted. The Earth in the introduction uses textures by Solar System Scope, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Music and narration were made by computer for this series.</p>
<h2>Software</h2><p>Python runs through Pyodide and R through webR, both inside your own browser. Your code is not sent to us. Formulas are drawn by KaTeX and the code boxes use CodeMirror.</p><div style="height:60px"></div></div>'''
    page("data/index.html","Data and credits: Stats You Can See","Open datasets, sources and licences used in the lessons.",body,"data")
if __name__=="__main__":
    home(); data_page()
    track("python","Python for data science","py",T.PY,"Twelve short lessons, from your first line to a small research project. Press Run in any box. It runs in your browser, so you can’t break anything.",coding("python"),CODE,CMH,'<a class="btn" href="../r/index.html">Next: try R</a>')
    track("r","R for data science","r",T.RL,"Twelve short lessons in the language built for statistics. Press Run in any box. It runs in your browser, so you can’t break anything.",coding("r"),CODE,CMH,'<a class="btn" href="../excel/index.html">Next: try Excel</a>')
    X=T.excel(xl_rows()); track("excel","Excel for data science","xl",X,"Twelve short lessons in a practice sheet that works like Excel and Google Sheets. Type a formula in the yellow cells.",xl_sect,("js/formula.js","js/grid.js"),"",'<a class="btn" href="../../episodes/1/index.html">Go to Episode 1</a>','<p><a class="btn small ghost" href="excel-practice.xlsx" download>Download the practice workbook</a></p>')
    EP1(page,lab,film,rail,CODE+KT+("js/episode1.js",),CMH+KTH)
    (R/".nojekyll").write_text(""); page("404.html","Page not found","This page does not exist.",'<div class="wrap" style="min-height:60vh;padding-top:90px"><h1>This page isn’t here</h1><p class="lead">It may have moved.</p><a class="btn" href="https://sahiljangra12.github.io/stats-you-can-see/">Go to the start</a></div>')
    print("built")
