"""Builds every page of the new platform. Run: python3 redesign/build.py  (lessons.py gives episodes, courses and the data page their frame; what is inside them is copied unchanged)"""
import sys,json,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/"content"))
import shell as H, illus as I, course
from shell import R,page,ph,ic,esc
CH,EP=course.build(); BY={e["n"]:e for e in EP}; CTX=dict(CH=CH,EP=EP,BY=BY)
def js(n,o): (R/f"sl/json/{n}.json").write_text(json.dumps(o,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
import playground,research,coding,resources,learning,questions,words,lessons,advanced,reels
js("course",dict(chapters=CH,eps=EP)); js("questions",questions.Q)
for m in (playground,research,resources): m.data(CTX,js)
words.data(js)
H.ver()
sys.path.append(str(R/"plus-src")); import mistakes as MI,re as _re
ND=len(set(_re.findall(r'href="((?:episode-\d+|python|r)/[^"]+\.csv)"',(R/"data/index.html").read_text())))
# ---------------- home
STORY=[23,26,5,6,16,8,15]
def home():
    reel="".join(f'<a href="episodes/{n}/index.html"><img src="assets/img/s/{n}-800.webp" srcset="assets/img/s/{n}-800.webp 800w,assets/img/s/{n}-1600.webp 1600w" sizes="430px" alt="" loading="lazy" width="800" height="450"><div><h3>{esc(BY[n]["film"])}</h3><p>Episode {n}: {esc(BY[n]["t"])}</p></div></a>' for n in STORY)
    chap="".join(f'<a class="k{c["n"]}" href="curriculum/#part-{c["n"]}">{I.episode([1,6,11,15,19,21,29][c["n"]-1])}<h3>{c["name"]}</h3><p>Episodes {c["eps"][0]} to {c["eps"][-1]}</p></a>' for c in CH)
    tl="".join(f'<li class="k{t["k"]}"><a href="playground/{t["s"]}/"><i></i>{esc(t["t"])}</a></li>' for t in playground.TOOLS)
    tl="".join(f'<a class="tc k{t["k"]}" href="playground/{t["s"]}/"><div class="il">{I.draw(t["il"])}</div><div><h3>{esc(t["t"])}</h3><p>{esc(t["d"])}</p></div></a>' for t in playground.TOOLS)
    chap="".join(f'<a class="k{c["n"]}" href="curriculum/#part-{c["n"]}"><div class="il0">{I.episode([1,6,11,15,19,21,29][c["n"]-1])}</div><h3>{c["name"]}</h3><p>Episodes {c["eps"][0]} to {c["eps"][-1]}</p></a>' for c in CH)
    sys.path.append(str(R/"academy-src/content")); import svg as AS; amap=AS.atlas(""); import curriculum as ACU; ACL=ACU.WRITTEN
    body=f'''<section class="uni" data-theme="dark" data-universe="home"><canvas role="img" aria-label="Thousands of points that form the seven chapters of statistics, one after the other."></canvas>
<div class="wrap ut"><a class="acl" href="academy/">{H.ACAD}<b>Datawise Academy</b><span>Nine schools beyond the films</span></a><p class="eyebrow" id="hello" hidden></p><h1>Statistics finally makes <i>sense.</i></h1><p class="lead">Understand statistics through real stories, interactive experiments, mathematics, code and research.</p><div class="row"><a class="sx on" id="go" href="episodes/1/index.html">Start learning</a><a class="sx" id="go2" href="mistakes/">Try an experiment</a><a class="sx" id="go3" href="curriculum/">Explore the curriculum</a></div><ul class="fx-n" aria-label="What is here"><li><b>{len(EP)}</b> episodes</li><li><b>{len(playground.TOOLS)+len(MI.M)}</b> experiments</li><li><b>{ND}</b> open datasets</li><li><b>3</b> tools that run here: Python, R, spreadsheet</li><li><b>{len(list(R.glob("academy/episodes/*/index.html")))}</b> Academy lessons</li></ul></div>
<div class="ub"><div class="wrap"><div class="ur" aria-live="off"></div><div class="us" role="group" aria-label="Chapters in the picture"></div></div></div></section>
<section class="hs"><div class="wrap hh"><h2>Every idea begins with a true story</h2><p class="lead">A planet found in leftover errors. Eight cups of tea. A launch on a cold morning.</p><p style="margin-top:8px"><button class="btn" id="intro">Watch the introduction</button></p></div><div class="shelf" data-shelf><div class="reel" tabindex="0" role="region" aria-label="Films">{reel}</div></div></section>
<section class="hs"><div class="wrap hh"><h2>Scroll and learn</h2><p class="lead">29 short films, one idea each. Swipe to the next one and test yourself at the end.</p><p style="margin-top:8px"><a class="btn pri" href="reels/">Open Reels</a></p></div><div class="shelf" data-shelf><div class="track rsh" tabindex="0" role="region" aria-label="Reels">{reels.shelf(CTX,(6,15,29,19,27,3,11,26,20,9))}</div></div></section>
<section class="hs"><div class="wrap"><div class="big dk" data-theme="dark"><h2>Reshape the crowd. The averages stay calm.</h2><p class="lead" style="margin-top:12px">Drag the upper curve into any shape you like. The averages of random samples still pile up into a bell.</p><div class="herov k1"><canvas id="hero" role="img" aria-label="Interactive picture. The upper curve is a population whose shape you can change. Random samples are drawn from it, and their averages pile up below into a bell shape. Select the picture, press the bracket keys to choose a dot and the arrow keys to move it."></canvas>
<div class="hud"><div class="rd"><b id="h-mu">–</b><span>true average</span></div><div class="rd"><b id="h-av">–</b><span>average of all samples</span></div><div class="rd"><b id="h-th">–</b><span>spread predicted by theory</span></div><div class="rd"><b id="h-se">–</b><span>spread we see</span></div><div class="rd"><b id="h-n">–</b><span>samples taken</span></div>
<label class="sl-r" style="flex:1 1 150px"><span>People in each sample</span><output id="h-sizev">12</output><input type="range" id="h-size" min="1" max="60" value="12"></label><div class="seg" id="h-shape" role="group" aria-label="Shape of the population"><button data-s="lop" aria-pressed="true">Lopsided</button><button data-s="two" aria-pressed="false">Two hills</button><button data-s="flat" aria-pressed="false">Flat</button></div><button class="btn sm" id="h-run">Pause</button></div></div></div></div></section>
<section class="hs"><div class="wrap"><div class="big"><h2 id="mini-h">Learn something in 30 seconds</h2><p class="lead" style="margin-top:12px">Make a prediction first. Being wrong is the useful part.</p><div class="tabs" id="mini-tabs" role="tablist" aria-label="Small experiments"></div><div id="mini" role="tabpanel" class="mini" style="min-height:360px"></div></div></div></section>
<section class="hs" id="episodes"><div class="wrap hh"><h2>Seven chapters, one path</h2><p class="lead">From your first average to a neural network. Nothing is locked.</p></div><div class="shelf" data-shelf><div class="track chs" style="--w:290px" tabindex="0" role="region" aria-label="Chapters">{chap}</div></div></section>
<section class="hs"><div class="wrap hh"><h2>A playground for every idea</h2><p class="lead">{len(playground.TOOLS)} tools with live calculations. Drag the data and repeat the experiment.</p></div><div class="shelf" data-shelf><div class="track" style="--w:300px" tabindex="0" role="region" aria-label="Tools of the Playground">{tl}</div></div></section>
<section class="hs"><div class="wrap bento"><div class="k6"><h2>Think like a researcher</h2><p class="t2">Ten open datasets and eleven guided steps, from a curious thought to an honest conclusion.</p><a class="btn" href="research/">Start a study</a><div class="il">{I.draw("e20")}</div></div>
<div><h2>Do it in code</h2><p class="t2">Python and R run inside your browser. Excel works in a practice sheet. SPSS and Stata have guides.</p><a class="btn" href="coding/">Learn the tools</a><pre tabindex="0" aria-label="Example of Python code and its real output">import pandas as pd

d = pd.read_csv("gapminder.csv")
new = d[d["year"] == 2007]
new.groupby("continent")["life_expectancy"].mean()

<span style="color:#fbbf4d">Africa      54.8
Americas    73.6
Asia        70.7
Europe      77.6
Oceania     80.7</span></pre></div>
<!--academy--><div class="all ac0" data-theme="dark">{amap}<h2>Ready for more? The Academy</h2><p class="t2" style="max-width:52ch">Nine schools go on where the films end: mathematics, causal research, machine learning, databases and AI. {len(ACL)} lessons are open, at least one in each school.</p><a class="btn pri" href="academy/">Enter the Academy</a></div><!--/academy-->
<div class="all"><p class="eyebrow" style="margin:0">Question of the day</p><div id="today" style="min-height:120px"><h3>A new question every day, with an explanation.</h3><p style="margin-top:22px"><a class="btn pri" href="my-learning/challenge/">Answer it</a></p></div></div></div></section>'''
    page("index.html","Datawise | Statistics you can see, by Sahil Lab","Discover statistics through 29 films, interactive experiments, real research and hands-on Python, R and Excel. Free, no account.",body,"home",("home.js","universe.js"),head='<link rel="stylesheet" href="{up}sl/css/reels.css?v=%s">'%H.VER,find=("Home","Front page","Page"))
def curriculum():
    sy='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+"".join(f'<symbol id="ep-{e["n"]}" viewBox="0 0 320 180">{I.episode(e["n"]).split(">",1)[1][:-6]}</symbol>' for e in EP)+"</svg>"
    sel=lambda i,n,l,o:f'<label class="fld"><span>{l}</span><select id="{i}" name="{n}">{"".join(f"<option value={v!r}>{t}</option>" for v,t in o)}</select></label>'
    fb="".join(f'<li><a href="{{up}}episodes/{e["n"]}/index.html">{e["n"]}. {esc(e["t"])}</a>, {esc(e["d"])}</li>' for e in EP)
    body=sy+ph("Your way through statistics","29 lessons in seven chapters. Each has a film, something to play with, the formula, real research, code and a check at the end.")+f'''<div class="wrap" style="padding-bottom:80px"><div class="row" style="margin-bottom:22px"><div class="seg" id="modes" role="group" aria-label="View"><button data-v="journey" aria-pressed="true">Journey</button><button data-v="cards" aria-pressed="false">Cards</button><button data-v="list" aria-pressed="false">List</button></div><a class="btn" href="{{up}}notes/">Notes and practice sheets</a><div id="goalhint"></div></div>
<form id="filters" class="bar2" role="search"><label class="fld q"><span>Search</span><input type="search" name="q" placeholder="Try “outlier” or “t-test”" autocomplete="off"></label>{sel("f-topic","topic","Chapter",[("","All chapters")])}{sel("f-level","level","Difficulty",[("","Any level"),("1","First steps"),("2","Intermediate"),("3","Advanced")])}{sel("f-status","status","Status",[("","Any status"),("new","Not started"),("visited","Started"),("completed","Completed"),("mastered","Mastered"),("marked","Bookmarked")])}{sel("f-goal","goal","Your goal",[("","Any goal")])}</form>
<p class="row t2" style="min-height:44px"><span id="count" role="status">All 29 episodes</span><button class="btn quiet sm" id="clear" hidden>Clear filters</button></p><div id="view"><noscript><ol>{fb}</ol></noscript></div>
<div class="note" style="margin-top:44px"><h3 style="margin-bottom:8px">What the words mean</h3><p><b>Started:</b> you opened the episode. <b>Completed:</b> you finished its seven steps, or marked it yourself. <b>Mastered:</b> it is completed, and your latest answers to all of its revision questions in the <a href="{{up}}my-learning/challenge/">Daily challenge</a> are correct. Difficulty and goals are our own judgement. “Builds on” lists earlier episodes that the lesson itself mentions.</p></div></div>'''
    page("curriculum/index.html","Curriculum: 29 episodes","All 29 episodes of Stats You Can See as a journey, as cards or as a list, with search, filters and your own progress.",body,"learn",("curriculum.js",),find=("Curriculum","All 29 episodes, with filters and progress","Page","learn course lessons"))
    for e in EP: H.FIND.append(dict(t=f'{e["n"]}. {e["t"]}',d=e["d"]+" Film: "+e["film"],u=f'episodes/{e["n"]}/index.html',k="Episode",w=e["key"]))
home(); curriculum()
for m in (playground,research,coding,resources,learning,words,lessons,advanced,reels): m.pages(CTX)
sys.path.insert(0,str(R/"notes-src")); import web; sys.path.insert(0,str(R/"plus-src")); import importlib.util as iu; _s=iu.spec_from_file_location("plus",R/"plus-src/web.py"); plus=iu.module_from_spec(_s); _s.loader.exec_module(plus); web.pages(js,plus); plus.pages(CTX,{int(l["id"]):l["slug"] for l in web.lessons() if l["id"].isdigit()})
page("404.html","Page not found","This page does not exist.",'<div class="wrap" style="padding-block:14vh"><h1>This page is not here</h1><p class="lead" style="margin:18px 0 26px">It may have moved. Search for it, or start again from the front page.</p><div class="row"><a class="btn pri" href="{up}index.html">Front page</a><button class="btn" data-find>Search</button></div></div>',noindex=True)
p=R/"404.html"; s=p.read_text(); import re; s=re.sub(r'(href|src)="(?!http|#|data:)([^"]*)"',lambda m:f'{m[1]}="/{m[2]}"',s).replace('data-root=""','data-root="/"'); p.write_text(s)
js("find",H.FIND)
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{H.URL}{u}</loc></url>" for u in [p.replace("index.html","") for p,n in H.PAGES if not n])+"</urlset>")
print(len(H.PAGES),"pages built")
