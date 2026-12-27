"""Pages that were added on 26 December 2026: clarifications ("Deeper"), the correction register, the mistakes laboratory, learning paths, the dataset register, the reproduction of a paper, and the shared file for Data AI Studio. Called by redesign/build.py. Nothing here changes an episode."""
import re,json,hashlib,csv,html,pathlib,sys,subprocess
S=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(S))
import deep,mistakes as MI,recipes as RC,paths as PT
import shell as H
from shell import R,page,esc,ph,ic
DATE="2026-12-26"; DAY="26 December 2026"; STUDIO="https://sahiljangra12.github.io/data-ai-studio/"; REPO="https://github.com/sahiljangra12/stats-you-can-see"
RES=json.loads((S/"results.json").read_text()); T=[]
KIND={"fix":("Correction","The lesson says something that is not quite right."),"when":("Condition","True, but only under conditions that the lesson does not name."),"more":("Going further","A useful addition for a deeper look.")}
def h(s):
    o=[]
    for i,p in enumerate(re.split(r"(?<!\\)\$",s)):
        if i%2: T.append([p,False]); o.append(f"\0{len(T)-1}\0")
        else: o.append(re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",esc(p)))
    return "".join(o)
def d(e): T.append([e,True]); return f"\0{len(T)-1}\0"
def settle(paths):
    K=json.loads(subprocess.run(["node",str(R/"redesign/tex.mjs")],input=json.dumps(T),capture_output=True,text=True,check=True).stdout)
    for p in paths:
        f=R/p; s=f.read_text(encoding="utf-8")
        if "\1" in s or "\0" in s: f.write_text(re.sub("[\0\1](\\d+)[\0\1]",lambda m:K[int(m[1])],s),encoding="utf-8")
SR={**deep.SRC,**MI.SRC}
def ref(k,li=True):
    a,t,j,y,u=SR[k]; l=("https://doi.org/"+u) if u.startswith("10.") else u
    return f'{esc(a)} ({y}). <a href="{l}">{esc(t)}</a>. <i>{esc(j)}</i>.'
KT='<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css">'
def css(): return '<link rel="stylesheet" href="{up}sl/css/plus.css?v=%s">'%H.VER
def item(n,i,x,lv="h3"):
    k,t,says,cl,fx,src=x
    return f'''<article class="dp-i {k}" id="e{n}-{i+1}"><p class="dp-k">{KIND[k][0]}</p><{lv}>{h(t)}</{lv}>{f'<p class="dp-s"><b>In the lesson:</b> {h(says)}</p>' if says else ""}<p>{h(cl)}</p>{f'<div class="dp-f" tabindex="0">{d(fx)}</div>' if fx else ""}{'<p class="dp-r"><b>Source:</b> '+" ".join(ref(s) for s in src)+"</p>" if src else ""}</article>'''
def deeper(n):
    return f'''<section class="nt-p dp" id="nt-deeper" aria-label="Deeper"><p class="nt-k">Episode {n} <span>Clarifications</span></p><h2 class="nt-t">A closer look</h2><p class="dp-n">These notes were added on {DAY}. The original lesson was not changed. They were written and checked for Datawise, with the sources named below. Nobody outside the project has reviewed them yet.</p>{"".join(item(n,i,x) for i,x in enumerate(deep.D[n]))}<p class="dp-e"><a href="{{up}}about/corrections/#episode-{n}">All corrections and sources</a> <a href="{REPO}/issues/new">Report a mistake</a></p></section>'''
# ------------------------------------------------------------ the shared file for Data AI Studio
# files that belong to an Academy lesson and not to the 29 episodes, whose page data/index.html stays as it is
ACADEMY={"academy/remission.csv":dict(name="Weeks until leukaemia came back",used="Academy, Missing data and survival",src="Freireich et al., 1963, and Gehan, 1965, from the R package MASS",lic="GPL-2 or GPL-3",url="https://vincentarelbundock.github.io/Rdatasets/doc/MASS/gehan.html",v=dict(pair=("Number of the pair. In each pair one patient had the drug and one the placebo",""),weeks=("Time until the illness came back, or until the patient was last seen well","weeks"),ended=("1: the illness came back. 0: still well when last seen",""),treatment=("6-MP (6-mercaptopurine) or placebo","")))}
def sources():
    s=(R/"data/index.html").read_text(); D={}
    for r in re.findall(r"<tr>(.*?)</tr>",s,re.S):
        c=re.findall(r"<td[^>]*>(.*?)</td>",r,re.S); f=re.search(r'href="((?:episode-\d+|python|r)/[^"]+\.csv)"',r)
        if not f or len(c)<4: continue
        tx=lambda x:html.unescape(re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",x))).strip(); u=re.search(r'href="(http[^"]+)"',r); nm=tx(c[0].split("<br")[0]); src=re.search(r"<a [^>]*>(.*?)</a>",c[2],re.S); rest=tx(c[2][src.end():] if src else c[2])
        D[f[1]]=dict(name=nm,used=tx(c[1]),src=tx(src[1]) if src else tx(c[2]),lic=rest,url=u and u[1])
    D.update({f:{k:v for k,v in x.items() if k!="v"} for f,x in ACADEMY.items()})
    return D
def profile(f):
    p=R/"data"/f; b=p.read_bytes(); r=list(csv.reader(b.decode("utf-8-sig").splitlines())); hd,rows=r[0],r[1:]; V=[]
    for i,c in enumerate(hd):
        x=[q[i] if i<len(q) else "" for q in rows]; miss=sum(v in("","NA") for v in x); y=[v for v in x if v not in("","NA")]
        try: z=[float(v) for v in y]; t="number"; rg=[min(z),max(z)] if z else []
        except ValueError: t="text"; rg=[]
        V.append(dict(name=c,type=t,missing=miss,distinct=len(set(y)),**(dict(range=rg) if rg else {})))
    return dict(rows=len(rows),cols=V,missing=sum(v["missing"] for v in V),dup=len(rows)-len(set(map(tuple,rows))),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def fences(n):
    c=RC.REC[n]; f=pathlib.Path(c["f"]).stem; cols=c["v"]
    import openpyxl.utils as ou
    hd=(R/"data"/c["f"]).read_text().split("\n")[0].strip().split(","); N=PR[c["f"]]["rows"]; K={k:f"{ou.get_column_letter(i+1)}2:{ou.get_column_letter(i+1)}{N+1}" for i,k in enumerate(hd)}
    xl=[re.sub(r"\{(\w+)\}",lambda m:K[m[1]],x) for x in c["xl"] if x]
    text=[k for k in hd if next(v for v in PR[c["f"]]["cols"] if v["name"]==k)["type"]=="text"]
    sp="GET DATA /TYPE=TXT /FILE='%s.csv' /DELIMITERS=',' /QUALIFIER='\"' /FIRSTCASE=2\n /VARIABLES=%s.\n"%(f," ".join(f"{k} {'A40' if k in text else 'F12.4'}" for k in hd))
    return dict(python="import numpy as np\nimport pandas as pd\n"+c["py"],r=c["r"],excel=xl,sql=c["sql"],stata=f'import delimited "{f}.csv", clear\n'+c["stata"],spss=sp+c["spss"])
PR={}
def manifest(C):
    D=sources(); O=[]
    for n,c in RC.REC.items():
        e=C["BY"][n]; f=c["f"]; PR[f]=profile(f); s=D[f]; r=RES[str(n)]
        assert [v["name"] for v in PR[f]["cols"]]==[*c["v"]] or set(v["name"] for v in PR[f]["cols"])==set(c["v"]),(n,[v["name"] for v in PR[f]["cols"]],[*c["v"]])
        O.append(dict(id=f"ep-{n}",n=n,title=e["t"],concept=c["con"],level=e["lv"],prerequisites=e["on"],lesson=f"episodes/{n}/index.html",notes=f"notes/{C['SLUG'][n]}/",tool=f"playground/{c['tool']}/",
            dataset=dict(id=pathlib.Path(f).stem,path="data/"+f,name=s["name"],source=s["src"],url=s["url"],licence=s["lic"],kind="simulated" if c.get("sim") else "observed",domain=c["dom"],unit=c["unit"],population=c["pop"],rows=PR[f]["rows"],bytes=PR[f]["bytes"],missing=PR[f]["missing"],duplicates=PR[f]["dup"],sha256=PR[f]["sha256"],version=DATE,variables=[dict(name=k,meaning=m,type=t,unit=u,missing=next(v["missing"] for v in PR[f]["cols"] if v["name"]==k)) for k,(m,t,u) in c["v"].items()]),
            question=c["q"],method=dict(kind=c["kind"],name=c["m"],why=c["why"],assumptions=c["ass"],limits=c["lim"],confounders=c["conf"]),roles={k:c[k] for k in("y","x2","xs","g","w","hit","a","b","at","lab","neg","cat") if k in c},
            formulas=[dict(tex=a,words=b) for a,b in c["fx"]],predict=dict(q=c["pre"][0],options=c["pre"][1],answer=c["pre"][2]),
            expected=[dict(label=l,value=v,digits=g,tolerance=t) for (l,_,g),v,t in zip(c["x"],r["v"],c.get("tol") or [0]*9)],
            code=fences(n),output=dict(python=r["out"],r=r.get("r",""),sql=r.get("sql","")),verified=sorted(r["ran"]),clarifications=[x[1] for x in deep.D[n]]))
    M=dict(spec="datawise-integration",version="1.0.0",updated=DATE,origin="https://sahiljangra12.github.io",base="/stats-you-can-see/",studio="/data-ai-studio/",software=RES["software"],notes="Expected results come from a real run of the Python code. verified lists the programs in which the code was run and gave the same results. SPSS code marked pspp was run without errors in PSPP, a free program that understands part of the SPSS syntax. SPSS itself and Stata were not available.",episodes=O)
    t=json.dumps(M,ensure_ascii=False,separators=(",",":")); (R/"integration").mkdir(exist_ok=True); (R/"integration/datawise-v1.json").write_text(t,encoding="utf-8")
    # a very small list for the lessons, so that they need not load the large file
    (R/"sl/json/practice.json").write_text(json.dumps({o["n"]:dict(q=o["question"],m=o["method"]["name"],d=o["dataset"]["name"],f=o["dataset"]["path"],r=o["dataset"]["rows"],s=o["dataset"]["source"],l=o["dataset"]["licence"],k=o["dataset"]["kind"],c=o["concept"]) for o in O},ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    return M
# ------------------------------------------------------------ pages
def p_mistakes(C):
    A=[]
    for i,m in enumerate(MI.M):
        btn=lambda o:"".join(f'<button type="button" class="opt">{h(x)}</button>' for x in o)
        sl="".join(f'<label class="sl-r" for="{m["s"]}-{a}"><span>{esc(l)}</span><output for="{m["s"]}-{a}">{v}</output><input type="range" id="{m["s"]}-{a}" name="{a}" min="{lo}" max="{hi}" step="{st}" value="{v}"></label>' for a,l,lo,hi,st,v in m["ctl"])
        eps=", ".join(f'<a href="{{up}}episodes/{n}/index.html">Episode {n}: {esc(C["BY"][n]["t"])}</a>' for n in m["ep"])
        rnd="" if m["s"] in("p-is-not","significant-important","accuracy") else '<button type="button" class="btn sm" data-new>Draw again</button>'
        A.append(f'''<article class="mi" id="{m["s"]}" data-mis="{m["s"]}"><p class="nt-k">Mistake {i+1} of {len(MI.M)}</p><h2>“{esc(m["c"])}”</h2>
<p class="mi-p">{h(m["q"])}</p><div class="opts three mi-q" data-a="{m["a"]}" role="group" aria-label="Your prediction">{btn(m["o"])}</div>
<div class="mi-lab" hidden><p class="mi-v" role="status"></p><div class="mi-g"><div><canvas role="img" tabindex="0"></canvas><p class="mi-k"></p></div><div class="mi-c">{sl}<div class="row">{rnd}<button type="button" class="btn sm quiet" data-reset>Reset</button></div><div class="mi-o"></div></div></div><p class="mi-s" aria-live="polite"></p>
<div class="mi-e"><section><h3>Why</h3><p>{h(m["why"])}</p><div class="dp-f" tabindex="0">{d(m["tex"])}</div></section><section><h3>In real research</h3><p>{h(m["real"])}</p>{"".join(f'<p class="dp-r"><b>Source:</b> {ref(s)}</p>' for s in m.get("src",[]))}</section></div>
<h3>Now use it</h3><p class="mi-p">{h(m["tq"])}</p><div class="opts three mi-t" data-a="{m["ta"]}" role="group" aria-label="Your answer">{btn(m["to"])}</div><p class="mi-w" role="status" hidden>{h(m["tw"])}</p>
<p class="mi-l">{eps}<button type="button" class="btn sm quiet" data-again>Start again</button></p></div></article>''')
        H.FIND.append(dict(t=m["c"],d="Common mistake: predict, try it, and see why it is wrong",u=f'mistakes/#{m["s"]}',k="Mistake",w=re.sub(r"[$*\\]"," ",m["why"])[:160]))
    toc="".join(f'<li><a href="#{m["s"]}">{esc(m["c"])}</a></li>' for m in MI.M)
    body=ph("Twelve sentences that sound right","Each of them is wrong. Make a prediction, run the experiment and see where the sentence breaks.","",f'<details class="dp-toc"><summary>All twelve</summary><ol>{toc}</ol></details>')+f'<div class="wrap mi-all">{"".join(A)}<p class="t2">All pictures are calculated in your browser from simulated data, with a fixed random seed. The numbers in the paragraphs “In real research” come from the open files of the lessons or from the source that is named.</p></div>'
    page("mistakes/index.html","The mistakes laboratory","Twelve common mistakes in statistics. Predict, experiment, understand the reason and test yourself.",body,"play",("mistakes.js",),head=KT+css(),find=("The mistakes laboratory","Twelve common mistakes as experiments","Page","misconceptions errors wrong fallacy laboratory"))
def p_corrections(C):
    N=sum(len(v) for v in deep.D.values()); F=sum(x[0]=="fix" for v in deep.D.values() for x in v); W=sum(x[0]=="when" for v in deep.D.values() for x in v)
    s="".join(f'<section class="dp-ep" id="episode-{n}"><h2><a href="{{up}}episodes/{n}/index.html">Episode {n}: {esc(C["BY"][n]["t"])}</a></h2>{"".join(item(n,i,x) for i,x in enumerate(deep.D[n]))}</section>' for n in sorted(deep.D))
    used=sorted({k for v in deep.D.values() for x in v for k in x[5]}|set(MI.SRC),key=lambda k:SR[k][0])
    log="".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in ((DAY,f"First full check of all 29 episodes by the project itself. {N} notes added: {F} corrections, {W} conditions, {N-F-W} additions."),(DAY,"Every number in these notes was recalculated in Python. Every DOI was compared with the title and year at Crossref.")))
    body=ph("Corrections and clarifications","The original lessons stay as they are. What needs a correction, a condition or a deeper look stands here, with date and source.","{}".format('<a href="{up}about/">About</a>'))+f'''<div class="wrap dp dp-all"><div class="note"><h2 style="font-size:1.2rem;margin-bottom:8px">Status</h2><p>{N} notes for 29 episodes. Checked by the project, not by outside experts. If you find a mistake, please <a href="{REPO}/issues/new">report it</a>. We add the correction here with its date.</p></div><ul class="dp-leg">{"".join(f"<li><b>{a}:</b> {b}</li>" for a,b in KIND.values())}</ul>{s}<section id="sources"><h2>Sources</h2><ol class="dp-src">{"".join(f"<li>{ref(k)}</li>" for k in used)}</ol><p class="t2">The sources support the notes. Their authors have no connection with Datawise.</p></section><section><h2>History</h2><div class="tws" tabindex="0" role="region" aria-label="History"><table><tbody>{log}</tbody></table></div></section></div>'''
    page("about/corrections/index.html","Corrections and clarifications","The public register of corrections, conditions and sources for the 29 episodes, with dates and review status.",body,"",(),head=KT+css(),find=("Corrections and clarifications","Register with dates and sources","Page","errata mistakes references sources review academic"))
    for n in deep.D:
        for i,x in enumerate(deep.D[n]): H.FIND.append(dict(t=re.sub(r"[$*]","",x[1]),d=f'Clarification for episode {n}',u=f"about/corrections/#e{n}-{i+1}",k="Clarification",w=re.sub(r"[$*\\{}]"," ",x[3])[:140]))
def p_paths(C):
    js={k:dict(t=t,e=e,x=x) for k,(t,e,x) in PT.P.items()}
    for _,_,x in PT.P.values():
        for _,u,_,_ in x: assert (R/u.split("#")[0]).exists() or u.startswith(("mistakes","research/")),u
    (R/"sl/json/paths.json").write_text(json.dumps(dict(p=js,why=PT.WHY),ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    fb="".join(f"<h2>{esc(t)}</h2><ol>"+"".join(f'<li><a href="{{up}}episodes/{n}/index.html">{esc(C["BY"][n]["t"])}</a>: {esc(PT.WHY[n])}</li>' for n in e)+"</ol>" for t,e,_ in PT.P.values())
    body=ph("Find your path","Choose an aim. You get an order for the lessons and a reason for each one. Nothing is locked, and you can change or remove the path at any time.",'<a href="{up}my-learning/">My Learning</a>')+f'<div class="wrap pa" id="paths"><noscript>{fb}</noscript></div>'
    page("my-learning/paths/index.html","Learning paths","Thirteen optional learning paths through the 29 episodes, with a reason for every lesson. Stored only in your browser.",body,"me",("paths.js",),head=css(),find=("Learning paths","13 aims, an order and a reason for each lesson","Page","pathway roadmap plan goal course order"))
    for k,(t,_,_) in PT.P.items(): H.FIND.append(dict(t="Path: "+t,d="An order of lessons with reasons",u=f"my-learning/paths/#{k}",k="Path",w=""))
def p_data(C,M):
    D=sources(); rec={o["dataset"]["path"][5:]:o for o in M["episodes"]}; import research
    lab={x["f"]:x for x in research.D}; rows=[]; J=[]
    for f,s in D.items():
        p=PR.get(f) or profile(f); r=rec.get(f); q=lab.get(f); V=(r and {v["name"]:(v["meaning"],v["unit"]) for v in r["dataset"]["variables"]}) or (q and {k:(a,u) for k,(a,t,u) in q["v"].items()}) or (f in ACADEMY and ACADEMY[f]["v"]) or {}
        sim="simulated" in s["src"].lower() or "simulated" in s["name"].lower() or f=="episode-12/credit.csv"
        vt="".join(f'<tr><td><code>{esc(v["name"])}</code></td><td>{esc(V[v["name"]][0]) if v["name"] in V else "<span class=t2>see the source</span>"}</td><td>{esc(V[v["name"]][1]) if v["name"] in V else ""}</td><td>{v["type"]}</td><td>{v["missing"] or "none"}</td></tr>' for v in p["cols"])
        ex=(f'<p><b>One row is</b> {esc(r["dataset"]["unit"])}. {esc(r["dataset"]["population"])}</p><p><b>A question for these data:</b> {esc(r["question"])}</p><p><b>Limits:</b> {esc(" ".join(x if x.endswith(".") else x+"." for x in r["method"]["limits"]))}</p>' if r else f'<p><b>One row is</b> {esc(q["unit"])}. {esc(q["time"])}, {esc(q["pop"])}.</p><p><b>Questions:</b> {esc(" ".join(q["ideas"]))}</p><p><b>Limits:</b> {esc(" ".join(q["lim"]))}</p>' if q else "")
        go=(f'<button type="button" class="btn sm" data-studio="{r["n"]}">Analyse in Data AI Studio</button>' if r else "")+(f'<a class="btn sm" href="{{up}}research/{q["s"]}/">Open in the Research Lab</a>' if q else "")
        rows.append(f'''<details class="ds" id="{f[:-4].replace("/","-")}" data-t="{esc((s["name"]+" "+s["src"]+" "+s["used"]+" "+" ".join(v["name"] for v in p["cols"])+" "+(r["dataset"]["domain"] if r else q["area"] if q else "")).lower())}"><summary><b>{esc(s["name"])}</b><span>{p["rows"]:,} rows, {len(p["cols"])} columns</span><i class="{"sim" if sim else "obs"}">{"Simulated" if sim else "Observed"}</i></summary><div>{ex}<div class="tws" tabindex="0" role="region" aria-label="Variables of {esc(s["name"])}"><table><thead><tr><th scope="col">Variable</th><th scope="col">Meaning</th><th scope="col">Unit</th><th scope="col">Type</th><th scope="col">Missing</th></tr></thead><tbody>{vt}</tbody></table></div><dl><div><dt>Source</dt><dd><a href="{esc(s["url"] or "")}">{esc(s["src"])}</a></dd></div><div><dt>Licence</dt><dd>{esc(s["lic"])}</dd></div><div><dt>Used in</dt><dd>{esc(s["used"])}</dd></div><div><dt>Repeated rows</dt><dd>{p["dup"] or "none"}</dd></div><div><dt>Version</dt><dd>checked {DATE}, SHA-256 <code>{p["sha256"][:16]}…</code></dd></div></dl><p class="row"><a class="btn sm" href="{{up}}data/{f}" download>Download CSV</a>{go}</p></div></details>''')
        J.append(dict(id=f[:-4],file="data/"+f,name=s["name"],source=s["src"],url=s["url"],licence=s["lic"],used=s["used"],kind="simulated" if sim else "observed",version=DATE,**p))
    (R/"data-register.json").unlink(missing_ok=True); (R/"integration/datasets-v1.json").write_text(json.dumps(dict(version="1.0.0",updated=DATE,datasets=J),ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    body=ph("Dataset register",f"{len(J)} open datasets of the lessons, with source, licence, variables, gaps and a checksum. Types, gaps and checksums are counted from the files, not typed.",'<a href="{up}research/">Research</a>')+f'<div class="wrap dsr"><div class="bar2"><label class="fld q"><span>Search</span><input type="search" id="ds-q" placeholder="Try “health” or “price”" autocomplete="off"></label></div><p class="t2" id="ds-n" role="status">{len(J)} datasets</p>{"".join(rows)}<p class="t2"><a href="{{up}}integration/datasets-v1.json">The register as a file (JSON)</a></p></div>'
    page("research/datasets/index.html","Dataset register",f"{len(J)} open datasets with source, licence, variables, missing values and checksums.",body,"research",("register.js",),head=css(),find=("Dataset register","Source, licence, variables and gaps of every dataset","Page","data library csv download licence metadata codebook"))
    for j in J: H.FIND.append(dict(t=j["name"],d=f'Dataset, {j["rows"]:,} rows. {j["source"]}',u="research/datasets/#"+j["id"].replace("/","-"),k="Dataset",w=" ".join(v["name"] for v in j["cols"])))
    return J
def p_reproduce(C):
    import reproduce as RP; b=RP.body(h,d,esc)
    page("research/reproduce/index.html","Reproduce a paper: names on job applications","Recalculate the main table of a well-known field experiment from its open data, compare with the printed numbers and test how robust they are.",b,"research",("reproduce.js",),head=KT+css(),find=("Reproduce a paper","Names on job applications, Bertrand and Mullainathan 2004","Research","replication reproduction robustness callback discrimination resume cv"))
def pages(C,slugs):
    C["SLUG"]=slugs; n0=len(H.PAGES); M=manifest(C); p_mistakes(C); p_corrections(C); p_paths(C); p_data(C,M); p_reproduce(C); settle([p for p,_ in H.PAGES[n0:]]+[f"notes/{n}/index.html" for n in deep.D]); return M
