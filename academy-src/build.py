"""Builds the Academy. Run after redesign/build.py:  python3 academy-src/build.py
Pages go to academy/. It uses the frame of redesign/shell.py and never writes into episodes/, learn/, data/ or assets/."""
import sys,re,json,pathlib,hashlib,subprocess,contextlib,io,shutil,html,datetime
R=pathlib.Path(__file__).resolve().parents[1]; S=R/"academy-src"
for p in (R/"redesign",S/"content"): sys.path.insert(0,str(p))
sys.path.append(str(R/"redesign/content"))
import shell as H; from shell import esc,ic
import curriculum as CU,books as BK,papers as PA,concepts as CO,datasets as DS,labs as LB,lessons as LE,quiz as QZ,svg as G
H.ver(); H.FIND.clear(); H.PAGES.clear()
E=CU.EPISODES; EI={e["id"]:e for e in E}; SC=CU.SCHOOLS; BI={b["n"]:b for b in BK.BOOKS}; DI={d["s"]:d for d in DS.D}
SIM=dict(eigen=("Arrows that do not turn","Change a matrix, turn an arrow, and find the directions that survive.","m6",["eigenvector","linear-transformation"]),dag=("When controlling makes things worse","Three causal shapes, one true effect. Decide whether to hold the third thing constant.","r7",["causal-graph","collider-bias","backdoor-adjustment"]),attention=("How a word decides where to look","Turn the question of one word and watch its shares move over the sentence.","a5",["attention","softmax"]),survival=("Stories without an end","Close a study early and see which way of counting still tells the truth.","s11",["kaplan-meier"]),join=("Rows that multiply","Join orders with payments, and find out how three orders become nine.","c3",["sql-join"]),kmeans=("Groups on demand","Ask for groups, step by step, in data that have three, one or none that it can see.","d7",["silhouette"]),btree=("Four signs, one drawer","Find one row in ten billion, and find out when the index only gets in the way.","e2",["b-tree"]),trial=("What the coin is for","Decide who gets a treatment, and see what the comparison makes of it.","p2",["number-needed-to-treat"]),paths=("The garden of good reasons","Study nothing at all, allow yourself a few more looks, and count the discoveries.","t3",["forking-paths"]),svd=("A picture in layers","Keep the strong layers, throw away the weak ones, and repair a noisy picture by leaving things out.","m7",["singular-value-decomposition"]),walk=("The traveller and the islands","Walk over twenty islands without knowing how many people there are, and find the right shares all the same.","s10",["monte-carlo","markov-chain-monte-carlo"]),did=("Subtract twice","Give two places a trend, an effect and an accident, and see which comparison notices.","r10",["difference-in-differences"]),digits=("Half of the last place","Store an index a million times, rounded or cut off, and watch it melt.","c6",["floating-point"]),forest=("Let the trees vote","Grow one careful tree or sixty careless ones over the same points.","d5",["random-forest"]),words=("Who lives next to bread?","Walk through 102 words that a machine has placed by their company.","a4",["pointwise-mutual-information","embedding"]),coin=("The coin that keeps a secret","Ask people something awkward, let a coin answer for some of them, and still find the true share.","e7",["differential-privacy"]),earth=("Which world is ours?","Switch causes on and off and see which small Earth follows the measurements.","p1",["radiative-forcing"]),theory=("Save Mercury","Repair Newton with a hidden planet or another power, and see what it costs elsewhere.","t4",["falsifiability"]),glm=("One line, three answers","Bend a straight line for a price, a yes or no and a count, and balance what is left over.","s8",["softmax"]),cards=("Which cards must be turned?","Four cards, one rule and sixteen possible worlds. Find the choice that nothing escapes.","m1",["contrapositive"]),squares=("Stones that must be a square","Add odd numbers as angles of stones and see why no case has to be checked.","m2",["mathematical-induction"]),arrows=("One arrow each","Draw arrows from people to seats. When can you walk them backwards?","m3",["bijection"]),birthday=("A room full of birthdays","Fill a room and see how quickly two people share a day.","m4",["binomial-coefficient"]),grid=("Move two arrows, move everything","Pull the two unit arrows and watch the grid and the cat follow.","m5",["linear-transformation"]),slope=("Two photos, closer and closer","Let two points on a curve move together and see where the slope between them comes to rest.","m8",["derivative"]),quartet=("Four strangers, one report","Move a single point and see which numbers notice, and which picture does.","s1",["leverage"]),wreck=("Dive, find nothing, learn","Search a sea of squares for a wreck and watch the map change after every empty dive.","s2",["likelihood-ratio"]),robot=("Teach a robot the way","Give a robot one rule and a maze, and find the maze in which the rule fails.","c1",["loop-invariant"]),lightclock=("A clock made of light","Let a clock fly past and see how much longer its tick lasts.","t1",[]))
CODE={"m6_1":[],"m6_2":[],"m6_3":["m6_2"],"r7_1":[],"r7_2":[],"r7_3":["r7_2"],"a5_1":[],"a5_2":["a5_1"],"a5_3":["a5_1"],"s11_1":[],"s11_2":["s11_1"],"s11_3":["s11_1"],"c3_1":[],"c3_2":["c3_1"],"c3_3":["c3_1"],"d7_1":[],"d7_2":["d7_1"],"d7_3":["d7_1"],"e2_1":[],"e2_2":[],"e2_3":["e2_2"],"p2_1":[],"p2_2":["p2_1"],"p2_3":["p2_1"],"t3_1":[],"t3_2":["t3_1"],"t3_3":["t3_2"],"m7_1":[],"m7_2":["m7_1"],"m7_3":["m7_2"],"s10_1":[],"s10_2":["s10_1"],"s10_3":["s10_2"],"r10_1":[],"r10_2":["r10_1"],"r10_3":["r10_2"],"c6_1":[],"c6_2":["c6_1"],"c6_3":["c6_2"],"d5_1":[],"d5_2":["d5_1"],"d5_3":["d5_2"],"a4_1":[],"a4_2":["a4_1"],"a4_3":["a4_2"],"e7_1":[],"e7_2":["e7_1"],"e7_3":["e7_2"],"p1_1":[],"p1_2":["p1_1"],"p1_3":["p1_2"],"t4_1":[],"t4_2":["t4_1"],"t4_3":["t4_2"],"s8_1":[],"s8_2":["s8_1"],"s8_3":["s8_1"],"m1_1":[],"m1_2":["m1_1"],"m1_3":["m1_2"],"m2_1":[],"m2_2":["m2_1"],"m2_3":["m2_2"],"m3_1":[],"m3_2":["m3_1"],"m3_3":["m3_2"],"m4_1":[],"m4_2":["m4_1"],"m4_3":["m4_2"],"m5_1":[],"m5_2":["m5_1"],"m5_3":["m5_2"],"m8_1":[],"m8_2":["m8_1"],"m8_3":["m8_2"],"s1_1":[],"s1_2":["s1_1"],"s1_3":[],"s2_1":[],"s2_2":["s2_1"],"s2_3":["s2_2"],"c1_1":[],"c1_2":["c1_1"],"c1_3":["c1_2"],"t1_1":[],"t1_2":["t1_1"],"t1_3":["t1_2"]}
SRC={k:(S/f"content/code/{k}.py").read_text() for k in CODE}
FILES={d["here"].split("/")[1]:d["here"] for d in DS.D if d["here"]}
# where a topic of the brief already has a page
TOPIC={"Single-variable calculus":"c:derivative","Exploratory data analysis":"c:leverage","Computational thinking":"c:loop-invariant","First-principles reasoning":"c:square-cube-law","Mathematical logic":"c:contrapositive","Mathematical reasoning and proofs":"c:mathematical-induction","Sets, functions and relations":"c:bijection","Discrete mathematics":"c:binomial-coefficient","Singular value decomposition":"c:singular-value-decomposition","Monte Carlo methods":"c:monte-carlo","Markov chain Monte Carlo":"c:markov-chain-monte-carlo","Hierarchical models":"c:partial-pooling","Bayesian inference":"r:bayes-theorem","Difference-in-differences":"c:difference-in-differences","Numerical computing":"c:floating-point","Random forests":"c:random-forest","Natural language processing":"c:pointwise-mutual-information","Privacy":"c:differential-privacy","Climate science":"c:radiative-forcing","Falsifiability":"c:falsifiability","Eigenvalues and eigenvectors":"c:eigenvector","Linear transformations":"c:linear-transformation","Principal component analysis":"c:pca","Causal directed acyclic graphs":"c:causal-graph","Potential outcomes":"c:potential-outcomes","Selection bias":"c:collider-bias","Causal identification":"c:backdoor-adjustment","Attention mechanisms":"c:attention","Embeddings":"c:embedding","Conditional probability":"r:conditional-probability","Bayes’ theorem":"r:bayes-theorem","Expectation, variance and covariance":"c:covariance-matrix","Law of large numbers":"r:law-of-large-numbers","Central limit theorem":"r:central-limit-theorem","Sampling theory":"r:random-sampling","Confidence intervals":"r:confidence-interval","Hypothesis testing":"r:p-value","Statistical power":"r:power","Multiple testing":"r:multiple-testing","Linear regression":"r:linear-regression","Logistic regression":"r:logistic-regression","Regularization":"r:ridge-lasso","Missing data":"r:missing-data","Confounding":"r:confounder","Randomized controlled trials":"r:randomisation","Clustering":"r:k-means","Survival analysis":"c:kaplan-meier","SQL":"c:sql-join","Database internals":"c:b-tree","Biostatistics":"c:number-needed-to-treat","Evidence-based reasoning":"c:forking-paths","Decision trees":"r:decision-tree","Cross-validation":"r:cross-validation","Neural networks":"r:neural-network","Gradient descent":"r:gradient-descent","Nonparametric statistics":"r:mann-whitney-test"}
REF={p.name for p in (R/"resources").iterdir() if p.is_dir()}
rt={x["s"]:x["t"] for x in __import__("entries").E}
def link(k,up="{up}"): a,s=k.split(":"); return (f"{up}academy/concepts/{s}/",CO.IDX[s]["t"]) if a=="c" else (f"{up}resources/{s}/",rt[s])
plural=lambda n,a,b=None:f"{n} {a if n==1 else (b or a+'s')}"
# ------------------------------------------------ TeX
_T={}
def tex(t,d=False): _T.setdefault((t,d),len(_T)); return f"\x01{_T[(t,d)]}\x02"
def dollars(s): return re.sub(r"\$([^$]+)\$",lambda m:tex(m[1]),s)
def settle():
    k=list(_T); out=json.loads(subprocess.run(["node",str(R/"redesign/tex.mjs")],input=json.dumps([[t,d] for t,d in k]),capture_output=True,text=True,check=True).stdout)
    for p,_ in H.PAGES:
        f=R/p; s=f.read_text(encoding="utf-8")
        if "\x01" in s: f.write_text(re.sub("\x01(\\d+)\x02",lambda m:out[int(m[1])],s),encoding="utf-8")
# ------------------------------------------------ code: outputs come from a real run, never typed
def outputs():
    f=S/"data/outputs.json"; old=json.loads(f.read_text()) if f.exists() else {}; new={}
    for g in sorted({k.split("_")[0] for k in CODE},key=list(CU.WRITTEN).index):
        ks=[k for k in CODE if k.startswith(g+"_")]; hh=hashlib.sha256("".join(SRC[k] for k in ks).encode()).hexdigest()
        if all(old.get(k,{}).get("sha")==hh for k in ks): new.update({k:old[k] for k in ks}); continue
        import os; cwd=os.getcwd(); tmp=pathlib.Path("/tmp/academy-run"); tmp.mkdir(exist_ok=True); [shutil.copy(R/"data"/p,tmp/n) for n,p in FILES.items()]; os.chdir(tmp); ns={"__name__":"__main__"}
        for k in ks:
            b=io.StringIO()
            with contextlib.redirect_stdout(b): exec(compile(SRC[k],k+".py","exec"),ns)
            new[k]=dict(sha=hh,out=b.getvalue())
        os.chdir(cwd)
    f.write_text(json.dumps(new,ensure_ascii=False,indent=1)); return new
OUT=outputs()
def code(k,t):
    return f'''<div class="run" data-k="{k}" data-needs="{",".join(CODE[k])}"><div class="rh"><b>{esc(t)}</b><span class="push"></span><button class="btn sm" data-r>Run</button><button class="icb" data-c aria-label="Copy the code" title="Copy the code">{ic("copy")}</button><button class="icb" data-z aria-label="Put the original code back" title="Original code">{ic("reset")}</button></div><textarea spellcheck="false" aria-label="Code: {esc(t)}">{esc(SRC[k].rstrip())}</textarea><div class="ro"><p class="small"><span data-s role="status">Output from our own run. Press Run to calculate it again in your browser.</span></p><pre tabindex="0" data-o>{esc(OUT[k]["out"].rstrip())}</pre></div></div>'''
# ------------------------------------------------ blocks inside lessons
def blocks(s):
    def one(m):
        k,_,b=m[1].partition(":")
        if k=="sim": return sim(b)
        if k=="dag": return G.dag(b)
        if k=="code": a,t=b.split("||"); return code(a,t)
        if k=="eq": a,t=b.split("||"); return f'<div class="eq2">{tex(a,True)}<p><b>In words:</b> {t}</p></div>'
        if k=="sym": return '<table class="sym"><tbody>'+"".join(f'<tr><td>{tex(a.strip())}</td><td>{d}</td></tr>' for a,d in (l.split("||") for l in b.strip().split("\n")))+"</tbody></table>"
        if k=="mis": return '<dl class="mis">'+"".join(f"<div><dt>{a.strip()}</dt><dd>{d}</dd></div>" for a,d in (l.split("||") for l in b.strip().split("\n")))+"</dl>"
        if k=="ex": a,t=b.split("||"); return f'<details class="ex"><summary>{a}</summary><p>{t}</p></details>'
        if k=="table":
            c,*r=b.split("||"); r=[x.split("|") for x in r]; return f'<div class="tw" tabindex="0" role="region" aria-label="{c}"><table><caption>{c}</caption><thead><tr>'+"".join(f'<th scope="col">{x}</th>' for x in r[0])+"</tr></thead><tbody>"+"".join("<tr>"+f'<th scope="row">{x[0]}</th>'+"".join(f"<td>{y}</td>" for y in x[1:])+"</tr>" for x in r[1:])+"</tbody></table></div>"
        raise SystemExit("unknown block "+k)
    s=re.sub(r"\[\[(.*?)\]\](?!\])",one,s,flags=re.S); assert not re.search(r"\[\[[a-z]+:",s),"unfilled block"
    return dollars(s)
def sim(k): t,d,ep,_=SIM[k]; return f'<section class="sim" data-sim="{k}" aria-label="Experiment: {t}"><noscript><p class="note">This experiment calculates in your browser and needs JavaScript.</p></noscript></section>'
# ------------------------------------------------ frame
NAV=[("","Learn","learn"),("explore/","Explore","explore"),("build/","Build","build"),("research/","Research","research"),("journey/","My Journey","journey")]
V=hashlib.md5(b"".join(p.read_bytes() for p in sorted((R/"academy/assets").glob("*.*")))).hexdigest()[:8]
KT='<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css">'; CM='<link rel="stylesheet" href="{up}assets/vendor/codemirror/codemirror.css">'
def page(path,title,desc,body,sec,js=(),kt=False,cm=False,noindex=False,find=None,cls=""):
    n="".join(f'<a href="{{up}}academy/{u}"{" aria-current=true" if k==sec else ""}>{t}</a>' for u,t,k in NAV)
    b=f'<nav class="acn noprint" aria-label="Academy"><div class="wrap"><a class="acb" href="{{up}}academy/">Academy</a>{n}</div></nav>{body}'
    m="".join(f'<script type="module" src="{{up}}academy/assets/{j}?v={V}"></script>' for j in js)
    H.page("academy/"+path,title if "Datawise" in title else title+" | Datawise Academy",desc,b+("<script src=\"{up}assets/vendor/codemirror/codemirror.min.js\"></script>" if cm else "")+m,"academy",(),head=f'<link rel="stylesheet" href="{{up}}academy/assets/academy.css?v={V}">'+(KT if kt else "")+(CM if cm else ""),noindex=noindex,find=find,cls="ac "+cls)
def ph(t,l,crumb="",x=""): return f'<header class="ph wrap">{f"<p class=crumb>{crumb}</p>" if crumb else ""}<h1>{t}</h1><p class="lead">{l}</p>{x}</header>'
def eplink(i,up="{up}"): e=EI[i]; return f'{up}academy/episodes/{e["slug"]}/' if e["slug"] else f'{up}academy/schools/{SC[e["school"]][0]}/#{i}'
def status(e): return '<span class="stt on">Lesson ready</span>' if e["status"]=="lesson" else '<span class="stt">Planned</span>'
READY=[e for e in E if e["status"]=="lesson"]; NOTE=f'{len(READY)} of {len(E)} lessons are ready. The others are planned, and the plan is public.'
_sh=[b["t"].split(":")[0] for b in BK.BOOKS]
def short(b): s=b["t"].split(":")[0]; return b["t"] if _sh.count(s)>1 else s
def bref(n): b=BI[n]; return f'<a href="{{up}}academy/library/#b{n}">{esc(short(b))}</a>, {esc(b["a"][0].split()[-1])}{" and others" if len(b["a"])>1 else ""}'
import pages; pages.build(sys.modules[__name__])
settle()
# search index and sitemap of the whole site: our own entries are replaced, all others stay as they are
f=R/"sl/json/find.json"; L=[o for o in json.loads(f.read_text()) if not o["u"].startswith("academy/")]; f.write_text(json.dumps(L+H.FIND,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
f=R/"sitemap.xml"; s=re.sub(r"<url><loc>[^<]*/academy/[^<]*</loc></url>","",f.read_text()); f.write_text(s.replace("</urlset>","".join(f'<url><loc>{H.URL}{p.replace("index.html","")}</loc></url>' for p,n in H.PAGES if not n)+"</urlset>"))
print(len(H.PAGES),"Academy pages built,",len(H.FIND),"search entries")
