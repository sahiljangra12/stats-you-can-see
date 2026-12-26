"""Builds every page of the new platform. Run: python3 redesign/build.py  (lessons.py gives episodes, courses and the data page their frame; what is inside them is copied unchanged)"""
import sys,json,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/"content"))
import shell as H, illus as I, course
from shell import R,page,ph,ic,esc
CH,EP=course.build(); BY={e["n"]:e for e in EP}; CTX=dict(CH=CH,EP=EP,BY=BY)
def js(n,o): (R/f"sl/json/{n}.json").write_text(json.dumps(o,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
import playground,research,coding,resources,learning,questions,words,lessons,advanced
js("course",dict(chapters=CH,eps=EP)); js("questions",questions.Q)
for m in (playground,research,resources): m.data(CTX,js)
words.data(js)
H.ver()
# ---------------- home
STORY=[23,26,5,6,16,8,15]
def home():
    reel="".join(f'<a href="episodes/{n}/index.html"><img src="assets/img/s/{n}-800.webp" srcset="assets/img/s/{n}-800.webp 800w,assets/img/s/{n}-1600.webp 1600w" sizes="430px" alt="" loading="lazy" width="800" height="450"><div><h3>{esc(BY[n]["film"])}</h3><p>Episode {n}: {esc(BY[n]["t"])}</p></div></a>' for n in STORY)
    chap="".join(f'<a class="k{c["n"]}" href="curriculum/#part-{c["n"]}">{I.episode([1,6,11,15,19,21,29][c["n"]-1])}<h3>{c["name"]}</h3><p>Episodes {c["eps"][0]} to {c["eps"][-1]}</p></a>' for c in CH)
    tl="".join(f'<li class="k{t["k"]}"><a href="playground/{t["s"]}/"><i></i>{esc(t["t"])}</a></li>' for t in playground.TOOLS)
    body=f'''<section class="hero" data-theme="dark"><div class="wrap hd"><div><p class="eyebrow" id="hello" hidden></p><h1>Statistics finally makes <i>sense.</i></h1></div><div><p class="lead">Discover statistics through real stories, interactive experiments, real‑world research and hands‑on coding.</p><div class="row"><a class="btn pri" id="go" href="episodes/1/index.html">Start learning</a><a class="btn" href="curriculum/">Explore the curriculum</a><a class="btn quiet" href="#mini-h">Try an experiment</a></div></div></div>
<div class="wide herov k1"><canvas id="hero" role="img" aria-label="Interactive picture. The upper curve is a population whose shape you can change. Random samples are drawn from it, and their averages pile up below into a bell shape. Select the picture, press the bracket keys to choose a dot and the arrow keys to move it."></canvas>
<div class="hud"><div class="rd"><b id="h-mu">–</b><span>true average</span></div><div class="rd"><b id="h-av">–</b><span>average of all samples</span></div><div class="rd"><b id="h-th">–</b><span>spread predicted by theory</span></div><div class="rd"><b id="h-se">–</b><span>spread we see</span></div><div class="rd"><b id="h-n">–</b><span>samples taken</span></div>
<label class="sl-r" style="flex:1 1 150px"><span>People in each sample</span><output id="h-sizev">12</output><input type="range" id="h-size" min="1" max="60" value="12"></label><div class="seg" id="h-shape" role="group" aria-label="Shape of the population"><button data-s="lop" aria-pressed="true">Lopsided</button><button data-s="two" aria-pressed="false">Two hills</button><button data-s="flat" aria-pressed="false">Flat</button></div><button class="btn sm" id="h-run">Pause</button></div></div></section>
<section class="sec"><div class="wrap"><h2 id="mini-h">Learn something in 30 seconds</h2><p class="lead" style="margin-top:14px">Make a prediction first. Being wrong is the useful part.</p><div class="tabs" id="mini-tabs" role="tablist" aria-label="Small experiments"></div><div id="mini" role="tabpanel" class="mini" style="min-height:360px"></div></div></section>
<section class="sec" style="padding-bottom:clamp(40px,6vw,80px)"><div class="wrap"><h2>Every idea begins with a true story</h2><p class="lead" style="margin-top:14px">A planet found in leftover errors. Eight cups of tea. A launch on a cold morning. Each of the 29 lessons opens with a short film.</p><p style="margin-top:22px"><button class="btn" id="intro">Watch the introduction</button></p></div><div class="reel" tabindex="0" role="region" aria-label="Films">{reel}</div></section>
<section class="sec" id="episodes"><div class="wrap"><h2>Seven chapters, one path</h2><p class="lead" style="margin-top:14px">From your first average to a neural network. Nothing is locked, so start where you like.</p><div class="chap">{chap}</div></div></section>
<section class="sec"><div class="wrap duo" style="align-items:end"><div><h2>A playground for every idea</h2><p class="lead" style="margin-top:14px">{len(playground.TOOLS)} tools with live calculations. Drag the data, repeat the experiment, export what you find.</p></div><div class="row"><a class="btn" href="playground/">Open the Playground</a></div></div><div class="wrap"><ul class="tlist">{tl}</ul></div></section>
<section class="sec"><div class="wrap duo"><div class="k6"><div style="max-width:420px">{I.draw("e20")}</div><h2 style="margin-top:18px">Think like a researcher</h2><p class="lead" style="margin:14px 0 22px">Ten open datasets and eleven guided steps, from a curious thought to an honest conclusion you can show to others.</p><a class="btn" href="research/">Start a study</a></div>
<div><pre tabindex="0" aria-label="Example of Python code and its real output">import pandas as pd

d = pd.read_csv("gapminder.csv")
new = d[d["year"] == 2007]
new.groupby("continent")["life_expectancy"].mean()

<span style="color:#fbbf4d">Africa      54.8
Americas    73.6
Asia        70.7
Europe      77.6
Oceania     80.7</span></pre><h2 style="margin-top:34px">Do it in code</h2><p class="lead" style="margin:14px 0 22px">Python and R run inside your browser. Excel works in a practice sheet. SPSS and Stata have guides with files to download.</p><a class="btn" href="coding/">Learn the tools</a></div></div></section>
<!--academy--><section class="sec"><div class="wrap duo" style="align-items:end"><div><h2>Ready for more? The Academy</h2><p class="lead" style="margin-top:14px">Nine schools go on where the films end: mathematics, causal research, machine learning and AI. The first three lessons are open, each from the idea to your own investigation.</p></div><div class="row"><a class="btn" href="academy/">Enter the Academy</a></div></div></section><!--/academy-->
<section class="sec"><div class="wrap pn" style="padding:clamp(24px,5vw,60px)"><p class="eyebrow">Question of the day</p><div id="today" style="min-height:120px"><h3>A new question every day, with an explanation.</h3><p style="margin-top:22px"><a class="btn pri" href="my-learning/challenge/">Answer it</a></p></div></div></section>'''
    page("index.html","Datawise | Statistics you can see, by Sahil Lab","Discover statistics through 29 films, interactive experiments, real research and hands-on Python, R and Excel. Free, no account.",body,"home",("home.js",),find=("Home","Front page","Page"))
def curriculum():
    sy='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+"".join(f'<symbol id="ep-{e["n"]}" viewBox="0 0 320 180">{I.episode(e["n"]).split(">",1)[1][:-6]}</symbol>' for e in EP)+"</svg>"
    sel=lambda i,n,l,o:f'<label class="fld"><span>{l}</span><select id="{i}" name="{n}">{"".join(f"<option value={v!r}>{t}</option>" for v,t in o)}</select></label>'
    fb="".join(f'<li><a href="{{up}}episodes/{e["n"]}/index.html">{e["n"]}. {esc(e["t"])}</a>, {esc(e["d"])}</li>' for e in EP)
    body=sy+ph("Your way through statistics","29 lessons in seven chapters. Each has a film, something to play with, the formula, real research, code and a check at the end.")+f'''<div class="wrap" style="padding-bottom:80px"><div class="row" style="margin-bottom:22px"><div class="seg" id="modes" role="group" aria-label="View"><button data-v="journey" aria-pressed="true">Journey</button><button data-v="cards" aria-pressed="false">Cards</button><button data-v="list" aria-pressed="false">List</button></div><div id="goalhint"></div></div>
<form id="filters" class="bar2" role="search"><label class="fld q"><span>Search</span><input type="search" name="q" placeholder="Try “outlier” or “t-test”" autocomplete="off"></label>{sel("f-topic","topic","Chapter",[("","All chapters")])}{sel("f-level","level","Difficulty",[("","Any level"),("1","First steps"),("2","Intermediate"),("3","Advanced")])}{sel("f-status","status","Status",[("","Any status"),("new","Not started"),("visited","Started"),("completed","Completed"),("mastered","Mastered"),("marked","Bookmarked")])}{sel("f-goal","goal","Your goal",[("","Any goal")])}</form>
<p class="row t2" style="min-height:44px"><span id="count" role="status">All 29 episodes</span><button class="btn quiet sm" id="clear" hidden>Clear filters</button></p><div id="view"><noscript><ol>{fb}</ol></noscript></div>
<div class="note" style="margin-top:44px"><h3 style="margin-bottom:8px">What the words mean</h3><p><b>Started:</b> you opened the episode. <b>Completed:</b> you finished its seven steps, or marked it yourself. <b>Mastered:</b> it is completed, and your latest answers to all of its revision questions in the <a href="{{up}}my-learning/challenge/">Daily challenge</a> are correct. Difficulty and goals are our own judgement. “Builds on” lists earlier episodes that the lesson itself mentions.</p></div></div>'''
    page("curriculum/index.html","Curriculum: 29 episodes","All 29 episodes of Stats You Can See as a journey, as cards or as a list, with search, filters and your own progress.",body,"learn",("curriculum.js",),find=("Curriculum","All 29 episodes, with filters and progress","Page","learn course lessons"))
    for e in EP: H.FIND.append(dict(t=f'{e["n"]}. {e["t"]}',d=e["d"]+" Film: "+e["film"],u=f'episodes/{e["n"]}/index.html',k="Episode",w=e["key"]))
home(); curriculum()
for m in (playground,research,coding,resources,learning,words,lessons,advanced): m.pages(CTX)
page("404.html","Page not found","This page does not exist.",'<div class="wrap" style="padding-block:14vh"><h1>This page is not here</h1><p class="lead" style="margin:18px 0 26px">It may have moved. Search for it, or start again from the front page.</p><div class="row"><a class="btn pri" href="{up}index.html">Front page</a><button class="btn" data-find>Search</button></div></div>',noindex=True)
p=R/"404.html"; s=p.read_text(); import re; s=re.sub(r'(href|src)="(?!http|#|data:)([^"]*)"',lambda m:f'{m[1]}="/stats-you-can-see/{m[2]}"',s).replace('data-root=""','data-root="/stats-you-can-see/"'); p.write_text(s)
js("find",H.FIND)
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{H.URL}{u}</loc></url>" for u in [p.replace("index.html","") for p,n in H.PAGES if not n])+"</urlset>")
print(len(H.PAGES),"pages built")
