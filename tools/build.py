"""Builds every page of the site from the content in tools/. Run: python3 tools/build.py"""
import json,os,re,html,pathlib
import pandas as pd
import tracks as T
from episode1 import EP1
import lesson as LS
from lesson import lesson
import lessons_a,lessons_b,lessons_c,lessons_d,lessons_e,lessons_f,lessons_g,lessons_h
LESSONS=lessons_a.L+lessons_b.L+lessons_c.L+lessons_d.L+lessons_e.L+lessons_f.L+lessons_g.L+lessons_h.L; LAST=max(l["n"] for l in LESSONS)
_k=0
for _c,_e in T.EPISODES:
    for _t,_d in _e: _k+=1; LS.CH[_k]=_c; LS.NAMES[_k]=_t
LS.FILMS.update({l["n"]:l["film"][0] for l in LESSONS})
R=pathlib.Path(__file__).resolve().parent.parent
import hashlib
VER=hashlib.md5((R/"assets/css/site.css").read_bytes()+b"".join(f.read_bytes() for f in sorted((R/"assets/js").glob("*.js")))).hexdigest()[:8]
esc=lambda s:html.escape(s,quote=True)
def page(path,title,desc,body,cur="",scripts=(),head="",cls=""):
    up="../"*path.count("/"); nav=[("index.html#episodes","Episodes","ep"),("learn/python/index.html","Python","py"),("learn/r/index.html","R","r"),("learn/excel/index.html","Excel","xl"),("data/index.html","Data","data")]
    body=body.replace("{up}",up); url="https://sahiljangra12.github.io/stats-you-can-see/"+path.replace("index.html","")
    o=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="https://sahiljangra12.github.io/stats-you-can-see/assets/img/share.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0d0c0b"><link rel="icon" href="{up}assets/img/icon.svg" type="image/svg+xml"><link rel="preload" href="{up}assets/fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{up}assets/css/site.css?v={VER}">{head.replace("{up}",up)}</head><body class="{cls}"><a class="skip" href="#main">Skip to the lesson</a><header class="top"><div class="wrap"><a class="brand" href="{up}index.html">Stats You Can See</a><nav aria-label="Main" id="nav">{"".join(f'<a href="{up}{h}"{" aria-current=page" if k==cur else ""}>{n}</a>' for h,n,k in nav)}</nav><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button></div></header><main id="main">{body}</main><footer><div class="wrap"><img src="{up}assets/img/sahil-lab.png" alt="Sahil Lab" width="150" height="49" loading="lazy"><p style="margin:0">Free to use and learn from. <a href="{up}data/index.html">Data and credits</a></p><p style="margin:0"><a href="https://www.instagram.com/research.sahil/">@research.sahil</a> · <a href="https://github.com/sahiljangra12/stats-you-can-see">GitHub</a></p></div></footer>{"".join(f'<script defer src="{up}assets/{s}?v={VER}"></script>' for s in scripts)}<script defer src="{up}assets/js/site.js"></script></body></html>'''
    if path=="404.html": o=re.sub(r'(href|src)="(assets|index|learn|data)',r'\1="https://sahiljangra12.github.io/stats-you-can-see/\2',o)
    p=R/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(o,encoding="utf-8")
CODE=("vendor/codemirror/codemirror.min.js","js/runner.js"); CMH='<link rel="stylesheet" href="{up}assets/vendor/codemirror/codemirror.css">'; KTH='<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css">'; KT=("vendor/katex/katex.min.js","vendor/katex/auto-render.min.js")
def lab(lang,code,files="",check="",sol=""):
    return f'<div class="lab" data-lang="{lang}" data-files="{files}" data-check="{esc(check)}" data-solution="{esc(sol)}"><textarea spellcheck="false" aria-label="{lang} code">\n{esc(code)}</textarea></div>'
def film(src,poster,vtt): return f'<div class="film"><button class="playbig" type="button" aria-label="Play the film"></button><video controls playsinline preload="none" poster="{poster}"><source src="{src}" type="video/mp4"><track kind="captions" src="{vtt}" srclang="en" label="English"></video></div>'
# ---------- home
SPAN={2:[6,6],3:[4,4,4],4:[3,3,3,3],5:[6,6,4,4,4],6:[4,4,4,4,4,4]}
def home():
    k=0; P=""; C=""
    for i,(n,eps) in enumerate(T.EPISODES):
        a=k+1; li=""
        for j,(t,d) in enumerate(eps):
            k+=1; w=SPAN[len(eps)][j]
            li+=f'<li class="w{w}"><a class="card" href="episodes/{k}/index.html" data-ep="{k}"><span class="im">{LS.pic(k,"",f"(max-width:760px) 132px, (max-width:1100px) 48vw, {w*100//12}vw")}<b class="ft">{LS.FILMS[k]}</b></span><span class="tx"><b><i>{k}</i>{t}</b><span>{d}</span><em class="pg" hidden></em></span></a></li>'
        C+=f'<a href="#part-{i+1}">{n}</a>'
        P+=f'<section class="chapter" id="part-{i+1}" aria-labelledby="h-{i+1}"><div class="ch"><h2 id="h-{i+1}">{n}</h2><p>Episodes {a} to {k}</p></div><ol>{li}</ol></section>'
    tool=lambda h,n,p,c,o:f'<a class="tool" href="learn/{h}/index.html"><pre aria-hidden="true">{c}<span>{o}</span></pre><h3>{n}</h3><p>{p}</p></a>'
    body=f'''<section class="opening"><video class="bg" muted loop playsinline preload="none" poster="assets/img/s/open.webp" aria-hidden="true" tabindex="-1" data-src="assets/video/open.mp4" data-phone="assets/video/open-phone.mp4"></video><div class="wrap"><h1>Stats You Can See</h1><p>Learn statistics from 29 true stories. Watch the film, play with the data, then do it yourself in Python, R or Excel. Free, from zero.</p><div class="row"><a class="btn light" id="go" href="episodes/1/index.html">Start episode 1</a><button class="btn clear" id="intro" type="button">Watch the introduction</button></div></div></section>
<div class="library" id="episodes"><nav class="chapters" aria-label="Chapters"><div class="wrap">{C}</div></nav><div class="wrap">{P}</div></div>
<section class="band" id="learn"><div class="wrap"><h2>New to coding?</h2><p class="lead">Three free courses, 12 short lessons each. They run in your browser, so there is nothing to install.</p><div class="tools">{tool("python","Python","Life expectancy and income in 142 countries.",'latest.groupby("continent")\n  ["life_expectancy"].mean()',"Africa    54.8\nAmericas  73.6\nAsia      70.7")}{tool("r","R","344 penguins and 176 years of temperature.","aggregate(body_mass_g ~ species,\n  data = penguins, FUN = mean)","Adelie     3701\nChinstrap  3733\nGentoo     5076")}{tool("excel","Excel","Energy and carbon in 12 large countries.",'=AVERAGEIF(B2:B13,\n  "Asia", E2:E13)',"@@XL")}</div></div></section>
<dialog class="cinema" aria-label="Introduction film"><button class="btn small light" type="button">Close</button>{film("assets/video/introduction.mp4","assets/img/introduction.jpg","assets/video/introduction.vtt")}</dialog>'''
    X=xl_rows(); v=[x[4] for x in X if x[1]=="Asia"]
    body=body.replace("@@XL",f"{sum(v)/len(v):.2f}\n\n ")
    page("index.html","Stats You Can See: learn statistics from zero","Free statistics lessons with 29 films, real data, and Python, R and Excel you can run in your browser.",body,cls="home")
# ---------- tracks
def rail(items): return "<ol>"+"".join(f'<li><a href="#{i}" data-name="{esc(n)}"><i>{k+1}</i><span>{n}</span></a></li>' for k,(i,n) in enumerate(items))+"</ol>"
def nextprev(j,n,last): 
    a=f'<a class="btn ghost" href="#lesson-{j}">Previous</a>' if j>0 else "<span></span>"; b=f'<a class="btn" href="#lesson-{j+2}">Next lesson</a>' if j<n-1 else last; return f'<div class="nextprev">{a}{b}</div>'
def track(key,name,cur,lessons,intro,sect,scripts,head,last,extra=""):
    items=[(f"lesson-{i+1}",l[0]) for i,l in enumerate(lessons)]
    body=f'<header class="stage slim"><div class="wrap"><div class="st-t"><h1>{name}</h1><p class="lead">{intro}</p>{extra}</div></div></header><div class="lesson" data-track="{key}"><nav class="side" aria-label="Lessons">{rail(items)}</nav><div>'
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
    ("Global temperature","r/global_temperature.csv","176 rows","R course","HadCRUT5, Met Office, collected by DataHub. © British Crown Copyright","https://www.metoffice.gov.uk/hadobs/hadcrut5/","OGL v3 / CC BY 4.0"),
    ('Wages', 'episode-2/wages.csv', '3,000 rows', 'Episode 2, Python', 'Current Population Survey, from the R package ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Wage.html', 'GPL'),
    ('Mammals', 'episode-2/mammals.csv', '83 rows', 'Episode 2, R', 'Savage and West, 2007, from the R package ggplot2', 'https://vincentarelbundock.github.io/Rdatasets/doc/ggplot2/msleep.html', 'MIT'),
    ('Islands and continents', 'episode-2/islands.csv', '48 rows', 'Episode 2, Excel', 'The World Almanac 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/islands.html', 'GPL'),
    ('Old Faithful geyser', 'episode-3/geyser.csv', '272 rows', 'Episode 3, Python', 'Härdle, 1991, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/faithful.html', 'GPL'),
    ('Nottingham temperature', 'episode-3/nottingham.csv', '240 rows', 'Episode 3, R', 'Anderson, 1976, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/nottem.html', 'GPL'),
    ('Speed of light, 1879', 'episode-3/light.csv', '100 rows', 'Episode 3, film and Excel', 'A. A. Michelson, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/morley.html', 'GPL'),
    ('Rivers', 'episode-4/rivers.csv', '141 rows', 'Episode 4, Python', 'The World Almanac 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/rivers.html', 'GPL'),
    ('Animals', 'episode-4/animals.csv', '65 rows', 'Episode 4, R', 'Weisberg, 1985; Rousseeuw and Leroy, 1987, from robustbase', 'https://vincentarelbundock.github.io/Rdatasets/doc/robustbase/Animals2.html', 'GPL'),
    ('Antarctic ozone', 'episode-4/ozone.csv', '46 rows', 'Episode 4, film and Excel', 'NASA Ozone Watch', 'https://ozonewatch.gsfc.nasa.gov/statistics/annual_data.html', 'NASA, free to use'),
    ('London births', 'episode-5/london_births.csv', '82 rows', 'Episode 5, Python', 'J. Arbuthnot, 1710, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Arbuthnot.html', 'GPL'),
    ('Weldon’s dice', 'episode-5/dice.csv', '11 rows', 'Episode 5, R', 'W. F. R. Weldon, 1894, from vcd', 'https://vincentarelbundock.github.io/Rdatasets/doc/vcd/WeldonDice.html', 'GPL'),
    ('Titanic', 'episode-5/titanic.csv', '32 rows', 'Episodes 5 and 6', 'British Board of Trade, 1912, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/Titanic.html', 'GPL'),
    ('Football results by place', 'episode-5/football_results.csv', '18 rows', 'Episode 5, research', 'Counted from the football file in this table', 'https://github.com/martj42/international_results', 'CC0'),
    ('E-mails', 'episode-6/emails.csv', '3,921 rows', 'Episode 6, Python', 'OpenIntro Statistics', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/email.html', 'GPL-3'),
    ('Glucose and diabetes', 'episode-6/glucose.csv', '200 rows', 'Episode 6, R', 'US National Institute of Diabetes, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/Pima.tr.html', 'GPL'),
    ('Hair and eye colour', 'episode-6/hair_eyes.csv', '16 rows', 'Episode 6, Excel', 'Snee, 1974, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/HairEyeColor.html', 'GPL'),
    ('Car policies', 'episode-7/car_policies.csv', '67,856 rows', 'Episode 7, Python', 'De Jong and Heller, 2008, from insuranceData', 'https://vincentarelbundock.github.io/Rdatasets/doc/insuranceData/dataCar.html', 'GPL'),
    ('Danish fires', 'episode-7/fires.csv', '2,167 rows', 'Episode 7, R', 'M. Rytgaard, Copenhagen Re, from evir', 'https://vincentarelbundock.github.io/Rdatasets/doc/evir/danish.html', 'GPL'),
    ('Motor insurance, 1973', 'episode-7/motor.csv', '16 rows', 'Episode 7, Excel', 'Baxter, Coutts and Ross, 1980, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/Insurance.html', 'GPL'),
    ('Great discoveries', 'episode-8/discoveries.csv', '100 rows', 'Episode 8, Python', 'The World Almanac 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/discoveries.html', 'GPL'),
    ('Families in Saxony', 'episode-8/families.csv', '13 rows', 'Episode 8, R', 'A. Geissler, 1889, from vcd', 'https://vincentarelbundock.github.io/Rdatasets/doc/vcd/Saxony.html', 'GPL'),
    ('Flying bombs', 'episode-8/london_squares.csv', '6 rows', 'Episode 8, film and Excel', 'R. D. Clarke, Journal of the Institute of Actuaries, 1946', 'https://en.wikipedia.org/wiki/Poisson_distribution', 'published counts'),
    ('Football goals', 'episode-8/football_goals.csv', 'counts', 'Episode 8, research', 'Counted from the football file in this table', 'https://github.com/martj42/international_results', 'CC0'),
    ('Student heights', 'episode-9/heights.csv', '1,050 rows', 'Episode 9, Python', 'Irizarry and Gill, dslabs', 'https://vincentarelbundock.github.io/Rdatasets/doc/dslabs/heights.html', 'Artistic 2.0'),
    ('Births, 2014', 'episode-9/births.csv', '1,000 rows', 'Episode 9, R', 'US birth records, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/births14.html', 'GPL-3'),
    ('Scottish soldiers', 'episode-9/soldiers.csv', '16 rows', 'Episode 9, film and Excel', 'A. Quetelet, 1846', 'https://en.wikipedia.org/wiki/Adolphe_Quetelet', 'published counts'),
    ('Bird strikes', 'episode-10/bird_strikes.csv', '9,531 rows', 'Episode 10, Python', 'US Federal Aviation Administration, 1990–1997, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/birds.html', 'GPL-3'),
    ('School survey', 'episode-10/school_survey.csv', '13,583 rows', 'Episode 10, R', 'CDC Youth Risk Behavior Surveillance System, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/yrbss.html', 'GPL-3'),
    ('Decimals of pi', 'episode-10/pi_digits.csv', '200 rows', 'Episode 10, Excel', 'Calculated for this lesson', 'https://en.wikipedia.org/wiki/Pi', 'free to use'),
    ('Goals in order of date', 'episode-10/goals_in_order.csv', '50,093 rows', 'Episode 10, research', 'Counted from the football file in this table', 'https://github.com/martj42/international_results', 'CC0'),
    ('Loans', 'episode-11/loans.csv', '10,000 rows', 'Episode 11, Python; Episode 13, research', 'Lending Club, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/loans_full_schema.html', 'GPL-3'),
    ('House prices, Ames', 'episode-11/houses.csv', '2,930 rows', 'Episode 11, R', 'Ames Assessor’s Office, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/ames.html', 'GPL-3'),
    ('Rain in 70 cities', 'episode-11/rain.csv', '70 rows', 'Episode 11, Excel', 'Statistical Abstract of the United States 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/precip.html', 'GPL'),
    ('Ten-mile race', 'episode-12/race.csv', '8,636 rows', 'Episode 12, play and Python', 'Cherry Blossom Race 2005, from mosaicData', 'https://vincentarelbundock.github.io/Rdatasets/doc/mosaicData/TenMileRace.html', 'GPL'),
    ('Credit cards', 'episode-12/credit.csv', '400 rows', 'Episode 12, R', 'A simulated teaching dataset from the R package ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Credit.html', 'GPL'),
    ('Density of the Earth', 'episode-12/earth.csv', '29 rows', 'Episode 12, film and Excel', 'H. Cavendish, 1798, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Cavendish.html', 'GPL'),
    ('Extra sleep', 'episode-13/sleep.csv', '10 rows', 'Episode 13, film and Python', 'Cushny and Peebles, 1905; Student, 1908, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/sleep.html', 'GPL'),
    ('Darwin’s corn', 'episode-13/corn.csv', '15 rows', 'Episode 13, R', 'C. Darwin, 1876, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/ZeaMays.html', 'GPL'),
    ('Shoe soles', 'episode-13/shoes.csv', '10 rows', 'Episode 13, Excel', 'Box, Hunter and Hunter, 1978, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/shoes.html', 'GPL'),
    ('Law schools', 'episode-14/law_schools.csv', '15 rows', 'Episode 14, film and Python', 'B. Efron, Annals of Statistics, 1979', 'https://doi.org/10.1214/aos/1176344552', 'published values'),
    ('Gifted children', 'episode-14/gifted.csv', '36 rows', 'Episode 14, R', 'Graybill and Iyer, 1994, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/gifted.html', 'GPL-3'),
    ('Ten cities', 'episode-14/cities.csv', '10 rows', 'Episode 14, Excel', 'W. G. Cochran, 1977, from the R package boot', 'https://vincentarelbundock.github.io/Rdatasets/doc/boot/bigcity.html', 'free to use'),
    ('Promotion files', 'episode-15/promotion.csv', '48 rows', 'Episode 15, Python', 'Rosen and Jerdee, 1974, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/gender_discrimination.html', 'GPL-3'),
    ('Yawning', 'episode-15/yawn.csv', '50 rows', 'Episode 15, R', 'MythBusters, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/yawn.html', 'GPL-3'),
    ('Cups of tea', 'episode-15/tea.csv', '5 rows', 'Episode 15, Excel', 'Counted for this lesson', 'https://en.wikipedia.org/wiki/Lady_tasting_tea', 'free to use'),
    ('Streptomycin trial, 1948', 'episode-15/tuberculosis.csv', '107 rows', 'Episode 15, research', 'Medical Research Council, from medicaldata', 'https://vincentarelbundock.github.io/Rdatasets/doc/medicaldata/strep_tb.html', 'MIT'),
    ('A film on offer', 'episode-16/dvd.csv', '150 rows', 'Episode 16, Python', 'Frederick and others, 2009, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/opportunity_cost.html', 'GPL-3'),
    ('Vitamin C and teeth', 'episode-16/teeth.csv', '60 rows', 'Episode 16, film and R', 'E. W. Crampton, 1947, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/ToothGrowth.html', 'GPL'),
    ('Plant growth', 'episode-16/plants.csv', '30 plants', 'Episode 16, Excel', 'A. J. Dobson, 1983, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/PlantGrowth.html', 'GPL'),
    ('Class size, Tennessee', 'episode-16/classes.csv', '5,748 rows', 'Episode 16, research', 'Project STAR, from Ecdat', 'https://vincentarelbundock.github.io/Rdatasets/doc/Ecdat/Star.html', 'GPL'),
    ('Polio vaccine trial, 1954', 'episode-17/polio.csv', '8 rows', 'Episode 17, film and Python', 'T. Francis Jr., 1955, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/PolioTrials.html', 'GPL'),
    ('Malaria vaccine', 'episode-17/malaria.csv', '20 rows', 'Episode 17, R', 'Lyke and others, 2017, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/malaria.html', 'GPL-3'),
    ('Diabetes medicines', 'episode-17/heart.csv', '2 rows', 'Episode 17, Excel', 'Graham and others, 2010, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/avandia.html', 'GPL-3'),
    ('Air-conditioning failures', 'episode-18/aircon.csv', '12 rows', 'Episode 18, Python', 'F. Proschan, 1963, from the R package boot', 'https://vincentarelbundock.github.io/Rdatasets/doc/boot/aircondit.html', 'free to use'),
    ('Earthquakes near Fiji', 'episode-18/quakes.csv', '1,000 rows', 'Episode 18, research and R', 'Harvard PRIM-H project, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/quakes.html', 'GPL'),
    ('Coal mine explosions', 'episode-18/coal.csv', '112 years', 'Episode 18, Excel', 'R. G. Jarrett, 1979, from the R package boot', 'https://vincentarelbundock.github.io/Rdatasets/doc/boot/coal.html', 'free to use'),
    ('Basketball shots, 2009 finals', 'episode-19/shots.csv', '133 rows', 'Episode 19, film, research and Python', 'OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/kobe_basket.html', 'GPL-3'),
    ('Blood thinner and CPR', 'episode-19/cpr.csv', '90 rows', 'Episode 19, R', 'Böttiger and others, 2001, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/cpr.html', 'GPL-3'),
    ('Honest sellers', 'episode-19/ipod.csv', '219 people', 'Episode 19, Excel', 'Minson, Ruedy and Schweitzer, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/ask.html', 'GPL-3'),
    ('Cholera in London, 1849', 'episode-20/cholera.csv', '38 rows', 'Episode 20, film, research and Python', 'W. Farr, 1852, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Cholera.html', 'GPL'),
    ('Infant deaths and income', 'episode-20/infants.csv', '101 rows', 'Episode 20, R', 'Leinhardt and Wasserman, 1979, from carData', 'https://vincentarelbundock.github.io/Rdatasets/doc/carData/Leinhardt.html', 'GPL'),
    ('Four tables, one summary', 'episode-20/anscombe.csv', '11 rows', 'Episode 20, Excel', 'F. J. Anscombe, 1973, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/anscombe.html', 'GPL'),
    ('Gift aid for students', 'episode-21/aid.csv', '50 rows', 'Episode 21, Python', 'OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/elmhurst.html', 'GPL-3'),
    ('Parents and children', 'episode-21/heights.csv', '928 rows', 'Episode 21, film, research and R', 'F. Galton, 1886, from HistData', 'https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Galton.html', 'GPL'),
    ('Stopping distances', 'episode-21/braking.csv', '50 rows', 'Episode 21, Excel', 'M. Ezekiel, 1930, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/cars.html', 'GPL'),
    ('Schools in California', 'episode-22/schools.csv', '420 rows', 'Episode 22, Python', 'Stock and Watson, from AER', 'https://vincentarelbundock.github.io/Rdatasets/doc/AER/CASchools.html', 'GPL'),
    ('Auctions of a racing game', 'episode-22/game.csv', '143 rows', 'Episode 22, R', 'OpenIntro, 2009', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/mariokart.html', 'GPL-3'),
    ('Berkeley admissions, 1973', 'episode-22/berkeley.csv', '12 rows', 'Episode 22, film and Excel', 'Bickel and others, 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/UCBAdmissions.html', 'GPL'),
    ('Scottish hill races', 'episode-23/races.csv', '35 rows', 'Episode 23, Python', 'A. C. Atkinson, 1986, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/hills.html', 'GPL'),
    ('Cherry trees', 'episode-23/trees.csv', '31 rows', 'Episode 23, R', 'Ryan and others, 1976, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/trees.html', 'GPL'),
    ('Heights and weights', 'episode-23/weights.csv', '15 rows', 'Episode 23, Excel', 'World Almanac, 1975, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/women.html', 'GPL'),
    ('Crash helmet test', 'episode-24/helmet.csv', '133 rows', 'Episode 24, Python', 'Silverman, 1985, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/mcycle.html', 'GPL'),
    ('Cars, 1970 to 1982', 'episode-24/cars.csv', '392 rows', 'Episode 24, research and R', 'StatLib, Carnegie Mellon, from ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Auto.html', 'GPL-2'),
    ('Beer and blood alcohol', 'episode-24/beer.csv', '16 rows', 'Episode 24, Excel', 'Malkevitch and Lesser, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/bac.html', 'GPL-3'),
    ('Diabetes', 'episode-25/diabetes.csv', '442 rows', 'Episode 25, film, research and Python', 'Efron and others, 2004, from scikit-learn', 'https://scikit-learn.org/stable/datasets/toy_dataset.html', 'BSD-3'),
    ('Baseball salaries, 1986', 'episode-25/baseball.csv', '263 rows', 'Episode 25, R', 'StatLib, from ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Hitters.html', 'GPL-2'),
    ('Heat of cement', 'episode-25/cement.csv', '13 rows', 'Episode 25, Excel', 'Woods and others, 1932, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/cement.html', 'GPL'),
    ('Answers to job applications', 'episode-26/cv.csv', '4,870 rows', 'Episode 26, Python', 'Bertrand and Mullainathan, 2004, OpenIntro', 'https://vincentarelbundock.github.io/Rdatasets/doc/openintro/resume.html', 'GPL-3'),
    ('Credit cards (simulated)', 'episode-26/cards.csv', '10,000 rows', 'Episode 26, R', 'James and others, from ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Default.html', 'GPL-2'),
    ('Space shuttle seals', 'episode-26/orings.csv', '23 rows', 'Episode 26, film, research and Excel', 'Dalal and others, 1989, from vcd', 'https://vincentarelbundock.github.io/Rdatasets/doc/vcd/SpaceShuttle.html', 'GPL-2'),
    ('Caravan insurance', 'episode-27/insurance.csv', '5,822 rows', 'Episode 27, Python', 'Sentient Machine Research, 2000, from ISLR', 'https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Caravan.html', 'GPL-2'),
    ('Spam at Hewlett-Packard', 'episode-27/spam.csv', '4,601 rows', 'Episode 27, R', 'Hopkins and others, 1999, from DAAG', 'https://vincentarelbundock.github.io/Rdatasets/doc/DAAG/spam7.html', 'GPL'),
    ('Cells under the microscope', 'episode-27/cells.csv', '699 samples', 'Episode 27, research and Excel', 'W. H. Wolberg, University of Wisconsin, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/biopsy.html', 'GPL'),
    ('Fish of the deep Atlantic', 'episode-28/fish.csv', '147 rows', 'Episode 28, film, research and Python', 'Bailey and others, 2009, from COUNT', 'https://vincentarelbundock.github.io/Rdatasets/doc/COUNT/fishing.html', 'GPL-2'),
    ('Articles of biochemists', 'episode-28/articles.csv', '915 rows', 'Episode 28, R', 'J. S. Long, 1990, from pscl', 'https://vincentarelbundock.github.io/Rdatasets/doc/pscl/bioChemists.html', 'GPL-2'),
    ('Damage to ships', 'episode-28/ships.csv', '34 rows', 'Episode 28, Excel', 'McCullagh and Nelder, 1983, from MASS', 'https://vincentarelbundock.github.io/Rdatasets/doc/MASS/ships.html', 'GPL'),
    ('Prussian horse kicks', 'episode-28/horses.csv', '280 rows', 'Episode 28, film and play', 'L. von Bortkiewicz, 1898, from pscl', 'https://vincentarelbundock.github.io/Rdatasets/doc/pscl/prussian.html', 'GPL-2'),
    ('Handwritten digits', 'episode-29/digits.csv', '1,797 rows', 'Episode 29, film, research and Python', 'Alpaydin and Kaynak, 1998, UCI, from scikit-learn', 'https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits', 'CC BY 4.0'),
    ('Iris', 'episode-29/iris.csv', '150 rows', 'Episode 29, R', 'E. Anderson, 1935, from R', 'https://vincentarelbundock.github.io/Rdatasets/doc/datasets/iris.html', 'GPL'),
    ('Leaves', 'episode-29/leaves.csv', '61 rows', 'Episode 29, Excel', 'King and Maindonald, 1999, from DAAG', 'https://vincentarelbundock.github.io/Rdatasets/doc/DAAG/leafshape17.html', 'GPL')]
    rows="".join(f'<tr><td><b>{n}</b><br>{k}</td><td>{u}</td><td><a href="{l}">{s}</a><br>{c}</td><td><a class="btn small ghost" href="{f}" download>Download</a></td></tr>' for n,f,k,u,s,l,c in S)
    body=f'''<header class="stage slim"><div class="wrap"><div class="st-t"><h1>Data and credits</h1><p class="lead">Every number in the lessons comes from these open files. Download them and check our work.</p></div></div></header><div class="wrap" style="padding-top:40px"><div class="table sets" tabindex="0"><table><thead><tr><th>Dataset</th><th>Used in</th><th>Source and licence</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>What we changed</h2><p>We removed rows with no result, kept the columns we need, gave them plain names, and joined tables by country code. The global temperature file stops at 2025, the last complete year. The S&amp;P 500 is a trademark of S&amp;P Dow Jones Indices, which has no link with this site.</p>
<h2>Pictures</h2><p>Episode 1 uses archive photographs from the Library of Congress (FSA/OWI, Harris &amp; Ewing), the U.S. National Archives, the Smithsonian National Postal Museum and Bell Telephone Magazine, through Wikimedia Commons, with Derrick Coetzee / NERSC (CC0) and Oldlinestate (public domain). They show the period, not the offices of the Digest or Gallup. In the introduction: Ji Soo Song (night market) and webhishek (Mumbai), both <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; other photographs there are CC0, through Unsplash and Wikimedia Commons. All were adapted. The Earth in the introduction uses textures by Solar System Scope, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. </p><p>From Episode 2 on, the scenes are 3D reconstructions made for this series. They are not photographs of the events. The ozone maps in Episode 4 are by NASA Ozone Watch. The music of these films is played on recorded instruments from the VSCO 2 Community Edition (CC0). The narration is a computer voice.</p>
<h2>Software</h2><p>Python runs through Pyodide and R through webR, both inside your own browser. Your code is not sent to us. Formulas are drawn by KaTeX and the code boxes use CodeMirror.</p><div style="height:60px"></div></div>'''
    page("data/index.html","Data and credits: Stats You Can See","Open datasets, sources and licences used in the lessons.",body,"data")
if __name__=="__main__":
    home(); data_page()
    track("python","Python for data science","py",T.PY,"Twelve short lessons, from your first line to a small research project. Press Run in any box. It runs in your browser, so you can’t break anything.",coding("python"),CODE,CMH,'<a class="btn" href="../r/index.html">Next: try R</a>')
    track("r","R for data science","r",T.RL,"Twelve short lessons in the language built for statistics. Press Run in any box. It runs in your browser, so you can’t break anything.",coding("r"),CODE,CMH,'<a class="btn" href="../excel/index.html">Next: try Excel</a>')
    X=T.excel(xl_rows()); track("excel","Excel for data science","xl",X,"Twelve short lessons in a practice sheet that works like Excel and Google Sheets. Type a formula in the yellow cells.",xl_sect,("js/formula.js","js/grid.js"),"",'<a class="btn" href="../../episodes/1/index.html">Go to Episode 1</a>','<p><a class="btn small ghost" href="excel-practice.xlsx" download>Download the practice workbook</a></p>')
    EP1(page,lab,film,rail,CODE+KT+("js/episode1.js",),CMH+KTH)
    for l in LESSONS: lesson(l,page,lab,film,rail,CODE+KT+("js/episode1.js","js/play.js","js/formula.js","js/grid.js"),CMH+KTH,LAST)
    (R/".nojekyll").write_text(""); page("404.html","Page not found","This page does not exist.",'<div class="wrap" style="min-height:60vh;padding-top:90px"><h1>This page isn’t here</h1><p class="lead">It may have moved.</p><a class="btn" href="https://sahiljangra12.github.io/stats-you-can-see/">Go to the start</a></div>')
    print("built")
