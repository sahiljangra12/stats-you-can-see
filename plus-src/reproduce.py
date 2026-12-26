"""One complete reproduction: Table 1 of Bertrand and Mullainathan (2004), as far as the open file allows. The printed numbers are from the published article, the others are calculated from data/episode-26/cv.csv."""
import pathlib,math
import pandas as pd,numpy as np
R=pathlib.Path(__file__).resolve().parents[1]
PRINT={"All CVs":(9.65,6.45,2435,2435,1.50,3.20,"0.0000"),"Women’s names":(9.89,6.63,1860,1886,1.49,3.26,"0.0003"),"Men’s names":(8.87,5.83,575,549,1.52,3.04,"0.0513")}
def row(x):
    a=x[x.name_sounds=="white"].callback; b=x[x.name_sounds=="black"].callback; n,m=len(a),len(b); p=(a.sum()+b.sum())/(n+m); g=a.mean()-b.mean(); z=g/math.sqrt(p*(1-p)*(1/n+1/m)); se=math.sqrt(a.mean()*(1-a.mean())/n+b.mean()*(1-b.mean())/m)
    return dict(a=100*a.mean(),b=100*b.mean(),n=n,m=m,r=a.mean()/b.mean(),g=100*g,p=math.erfc(abs(z)/math.sqrt(2)),lo=100*(g-1.959964*se),hi=100*(g+1.959964*se))
def calc():
    d=pd.read_csv(R/"data/episode-26/cv.csv"); O={"All CVs":row(d),"Women’s names":row(d[d.gender=="woman"]),"Men’s names":row(d[d.gender=="man"])}
    for k,r in O.items():
        q=PRINT[k]; assert (round(r["a"],2),round(r["b"],2),r["n"],r["m"],round(r["r"],2),round(r["g"],2),f'{r["p"]:.4f}')==(*q[:6],q[6]),(k,r)
    import statsmodels.formula.api as smf; d["w"]=(d.name_sounds=="white")*1; f=smf.ols("callback ~ w + years + honors + email + C(gender)",d).fit(cov_type="HC1"); hon={k:row(d[d.honors==k])["g"] for k in(0,1)}
    return O,dict(adj=100*f.params["w"],lo=100*f.conf_int().loc["w",0],hi=100*f.conf_int().loc["w",1],hon=hon,nh=int((d.honors==1).sum()))
def body(h,d,esc):
    O,A=calc(); c=lambda v,k=2:f"{v:.{k}f}"
    t="".join(f'<tr><th scope="row">{k}</th><td>{q[0]:.2f} / {q[1]:.2f}</td><td>{c(O[k]["a"])} / {c(O[k]["b"])}</td><td>{q[4]:.2f}</td><td>{c(O[k]["r"])}</td><td>{q[5]:.2f}</td><td>{c(O[k]["g"])}</td><td>{q[6]}</td><td>{O[k]["p"]:.4f}</td><td><span class="stt on">Same</span></td></tr>' for k,q in PRINT.items())
    a=O["All CVs"]
    py='''import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("cv.csv")
def table(x):
    g = x.groupby("name_sounds")["callback"].agg(["sum", "count", "mean"])
    w, b = g.loc["white"], g.loc["black"]
    p = g["sum"].sum() / g["count"].sum()
    z = (w["mean"] - b["mean"]) / np.sqrt(p * (1 - p) * (1 / w["count"] + 1 / b["count"]))
    return 100 * w["mean"], 100 * b["mean"], w["mean"] / b["mean"], 2 * stats.norm.sf(abs(z))
print(table(d))
print(d.groupby("gender").apply(table, include_groups=False))'''
    return f'''<header class="ph wrap"><p class="crumb"><a href="{{up}}research/">Research</a></p><h1>Reproduce a paper</h1><p class="lead">In 2001 and 2002, two economists sent 4,870 invented CVs to real employers. The only thing drawn by lot was the name. Recalculate their main table and see whether it holds.</p></header>
<div class="wrap dp rp"><section class="note"><h2>What this page is</h2><p><b>A partial reproduction:</b> the same data, the same method, our own calculation. We compare three of the seven rows of Table 1. The other four need the city and the type of job, which our open file does not contain.</p></section>
<section><h2>The paper</h2><p>Bertrand M, Mullainathan S (2004). <a href="https://doi.org/10.1257/0002828042002561">Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination</a>. <i>American Economic Review</i> 94(4), 991–1013. An earlier version is free to read as <a href="https://www.nber.org/papers/w9873">NBER Working Paper 9873</a>.</p>
<dl class="rp-d"><div><dt>Question</dt><dd>Do employers treat equal applications differently because of the name?</dd></div><div><dt>Design</dt><dd>A field experiment. Chance gave each CV a name that sounds typically white or typically African American, so every other difference is luck.</dd></div><div><dt>Outcome</dt><dd>Did the employer call back?</dd></div><div><dt>Data</dt><dd>4,870 CVs, from the open file of OpenIntro (GPL-3). <a href="{{up}}data/episode-26/cv.csv" download>Download the CSV</a></dd></div><div><dt>Method</dt><dd>Two shares and a test of equal proportions.</dd></div></dl></section>
<section class="rp-q"><h2>First your guess</h2><p>Of 100 CVs with a typically white name, 9.65 received a call. How many of 100 with a typically African American name?</p><label class="sl-r" for="rp-g"><span>Your guess</span><output for="rp-g">9.0</output><input type="range" id="rp-g" min="2" max="12" step="0.1" value="9"></label><p class="row" style="margin-top:14px"><button type="button" class="btn pri" id="rp-run">Calculate from the 4,870 rows</button></p><div id="rp-out" role="status"></div></section>
<section id="rp-table"><h2>Printed and recalculated</h2><div class="tws" tabindex="0" role="region" aria-label="Comparison with Table 1"><table><caption>Calls per 100 CVs, white names / African American names</caption><thead><tr><th scope="col">Group</th><th scope="col">Calls, printed</th><th scope="col">Calls, ours</th><th scope="col">Ratio, printed</th><th scope="col">Ours</th><th scope="col">Gap, printed</th><th scope="col">Ours</th><th scope="col">p, printed</th><th scope="col">Ours</th><th scope="col">Result</th></tr></thead><tbody>{t}</tbody></table></div><p>All 21 printed values that our file can check are the same after rounding. For all CVs, the 95% interval of the gap runs from {c(a["lo"],1)} to {c(a["hi"],1)} points.</p><div class="dp-f" tabindex="0">{d(r"z=\frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)\left(\frac1{n_1}+\frac1{n_2}\right)}}")}</div><p class="t2">In words: the gap between the two shares, divided by how far luck alone would typically move it.</p></section>
<section><h2>Does it survive other choices?</h2><p>Shuffle the names 2,000 times. This breaks every real link and shows which gaps luck alone can make.</p><p class="row"><button type="button" class="btn" id="rp-shuf">Shuffle 2,000 times</button></p><canvas id="rp-cv" role="img" aria-label="Gaps that luck alone creates. Press the button to calculate them." hidden></canvas><p id="rp-sh" role="status"></p>
<ul><li><b>With other columns held still</b> (experience, honours, e-mail address, gender): the gap is {c(A["adj"])} points, 95% interval {c(A["lo"],1)} to {c(A["hi"],1)}. It hardly moves, as expected after a lottery.</li><li><b>CVs with honours</b> ({A["nh"]} of 4,870): gap {c(A["hon"][1],1)} points. Without honours: {c(A["hon"][0],1)} points. The first number rests on few CVs. We looked after seeing the data, so it is an idea, not a finding.</li></ul></section>
<section><h2>A critical look</h2><ul><li><b>Rows are not independent.</b> Most employers received four CVs. Our file does not say which belong together, so our p-values, like the printed ones, ignore this.</li><li><b>A call is not a job.</b> The study ends at the telephone.</li><li><b>Names carry more than one message.</b> They may also suggest social class. The authors discuss this. The file alone cannot settle it.</li><li><b>Even good tables contain slips.</b> For Boston the article prints 11.63 and 7.76, and a gap of 4.05. The two shares give 3.87. The version of 2003 had other shares, whose gap was 4.05. The old number may simply have stayed in the table. The conclusion does not change.</li><li><b>Two cities, newspapers, 2001 and 2002.</b> The result is not automatically true elsewhere or today.</li></ul></section>
<section><h2>Four words that are often mixed up</h2><dl class="rp-d"><div><dt>Reproduction</dt><dd>Same data, same method. Do we get the same numbers? This page does it.</dd></div><div><dt>Replication</dt><dd>New data, same question. Does the finding appear again?</dd></div><div><dt>Robustness</dt><dd>Same data, other reasonable choices. Does the conclusion hold?</dd></div><div><dt>Extension</dt><dd>A new question that builds on the study.</dd></div></dl></section>
<section><h2>Do it yourself</h2><p>Download the file, put it beside this script and run it.</p><pre tabindex="0" id="rp-py">{esc(py)}</pre><p class="row"><button type="button" class="btn sm" data-copy="#rp-py">Copy</button><a class="btn sm" href="{{up}}research/callbacks/">Continue in the Research Lab</a><a class="btn sm" href="{{up}}episodes/26/index.html">Episode 26: the method for yes and no</a></p></section></div>'''
