"""Content checks. Every line that says FAIL blocks a release. Run after build.py:  python3 academy-src/validate.py
A pass means: complete, consistent, calculated correctly where a machine can calculate. It does not mean that a lesson is good science. That needs a person."""
import json,re,sys,pathlib,hashlib,html,urllib.parse,posixpath
import numpy as np,jsonschema
S=pathlib.Path(__file__).resolve().parent; R=S.parent; sys.path[:0]=[str(S/"content")]
import curriculum as CU,books as BK,papers as PA,concepts as CO,datasets as DS,labs as LB,lessons as LE,quiz as QZ
SC=json.loads((S/"schemas/academy.schema.json").read_text()); n=0; bad=[]
def ok(w,c,i=""):
    global n; n+=1
    if not c: bad.append(w); print("FAIL",w,str(i)[:300])
def fits(kind,o,name):
    e=list(jsonschema.Draft202012Validator({"$ref":f"#/$defs/{kind}","$defs":SC["$defs"]}).iter_errors(json.loads(json.dumps(o)))); ok(f"schema {kind} {name}",not e,e[0].message if e else "")
E={e["id"]:e for e in CU.EPISODES}; B={b["n"] for b in BK.BOOKS}
# --- structure
for k,v in CU.SCHOOLS.items(): fits("school",list(v),k)
for e in CU.EPISODES: fits("episode",e,e["id"]); [ok(f'{e["id"]} needs {p}',p in E) for p in e["pre"]]; ok(f'{e["id"]} books',set(e["books"])<=B)
for c in CO.C: fits("concept",c,c["s"])
for b in BK.BOOKS: fits("book",b,b["n"])
for k,p in PA.P.items(): fits("paper",p,k)
for d in DS.D: fits("dataset",d,d["s"]); ok(d["s"]+" lessons",set(d["eps"])<=set(E)); ok(d["s"]+" file",not d["here"] or (R/"data"/d["here"]).exists())
for w in CU.PATHWAYS: fits("pathway",w,w["id"]); ok(w["id"]+" episodes",set(w["eps"])<=set(E)); seen=[]; [ (ok(f'{w["id"]} order {i}',not [p for p in E[i]["pre"] if p in w["eps"] and p not in seen]),seen.append(i)) for i in w["eps"]]
for l in LB.L: fits("laboratory",list(l),l[0]); ok(l[0]+" data",set(l[2])<={d["s"] for d in DS.D})
for q in QZ.Q: fits("assessment",q,q["id"]); ok(q["id"]+" answer",q["a"]<len(q["o"]))
for k,l in LE.L.items(): fits("lesson",l,k); ok(k+" papers",set(l["papers"])<=set(PA.P)); ok(k+" four questions",sum(q["e"]==k for q in QZ.Q)==4)
ok("nine schools",len(CU.SCHOOLS)==9); ok("90 episodes",len(E)==90); ok("49 books",len(B)==49); ok("15 pathways",len(CU.PATHWAYS)==15); ok("12 laboratories",len(LB.L)==12)
state={}
def walk(i):
    if state.get(i)==1: return False
    if state.get(i)==2: return True
    state[i]=1; r=all(walk(p) for p in E[i]["pre"]); state[i]=2; return r
ok("no circle in the prerequisites",all(walk(i) for i in E))
br=json.loads((S/"data/brief_topics.json").read_text()); have=[t for e in CU.EPISODES for t in e["topics"]]; want=[t for v in br.values() for t in v["topics"]]
ok("every topic of the brief has one place",sorted(have)==sorted(want),set(want)^set(have)); ok("every book is used",{b for e in CU.EPISODES for b in e["books"]}==B)
ids=[p.get("doi") or p.get("arxiv") for p in PA.P.values()]; ok("no paper twice",len(ids)==len(set(ids)))
# --- numbers: concept examples and every worked number in the lessons
for c in CO.C: ok("example "+c["s"],bool(eval(c["chk"],{"np":np})))
A=np.array([[.8,.1],[.2,.9]]); P=np.linalg.matrix_power; r=lambda x,k=2:round(float(x),k); sm=lambda s:np.exp(s)/np.exp(s).sum()
F={"bikes after 1, 2, 3 days":[r((P(A,k)@[90,0])[0],1) for k in (1,2,3)]==[72,59.4,50.6],"bikes at rest":np.allclose(P(A,300)@[90,0],[30,60]),"formula for the bikes":all(np.isclose((P(A,k)@[90,0])[0],30+60*.7**k) for k in range(40)),"rest after 30 days":r(60*.7**30,3)==.001,"trace and determinant":r(np.trace(A),1)==1.7 and r(np.linalg.det(A))==.7,"exercise 2 of eigenvectors":r(.99**30)==.74,"exercise 1 of eigenvectors":np.allclose(np.linalg.eigvalsh([[2,1],[1,2]]),[1,3]),
"one direction only":np.linalg.matrix_rank(np.array([[1,1],[0,1]])-np.eye(2))==1,"quarter turn":np.allclose(np.sort_complex(np.linalg.eigvals([[0,-1],[1,0]])),[-1j,1j]),
"helicopter table":(400+100,120+2,100+900,40+27)==(500,122,1000,67) and [r(100*x,1) for x in (122/500,67/1000)]==[24.4,6.7],"helicopter corrected":[r(x,3) for x in (.3/3+.02*2/3,.4/3+.03*2/3)]==[.113,.153],"helicopter differences":r(24.4-6.7,1)==17.7 and r(100*((.4-.3)/3+(.03-.02)*2/3),1)==4.0,"fork, pipe, collider with 1, 1, 0.5":[.5+1/2,.5+1,(.5-1)/2]==[1,1.5,-.25],
"softmax of 2, 1, 0":np.allclose(sm(np.array([2.,1,0])),[.665,.245,.090],atol=5e-4),"powers of e":[r(np.exp(2),3),r(np.exp(1),3),r(np.exp([2,1,0]).sum(),3)]==[7.389,2.718,11.107],"softmax after dividing by 2":np.allclose(sm(np.array([1.,.5,0])),[.506,.307,.186],atol=5e-4),"eight times the text":8**2==64,"square root of 1024":1024**.5==32}
for k,v in F.items(): ok("number: "+k,bool(v))
O=json.loads((S/"data/outputs.json").read_text())
T={"m6_2":["164 of 218","0.963"],"r7_2":["981 births, 114","-269 g","-406 to  -131","-175 g"],"r7_3":["896 g"],"a5_3":["1024","1.12","6.97","0.0053"],"r7_1":["alone 1.00   holding Z constant 0.50","holding Z constant -0.25"]}
for k,L in T.items(): [ok(f"text quotes the output of {k}: {t}",t in O[k]["out"]) for t in L]
for g in ("m6","r7","a5"):
    ks=[k for k in O if k.startswith(g)]; h=hashlib.sha256("".join((S/f"content/code/{k}.py").read_text() for k in ks).encode()).hexdigest(); ok(g+" output belongs to the code",all(O[k]["sha"]==h for k in ks))
# --- pages
PG=sorted((R/"academy").rglob("*.html")); txt={p:p.read_text(encoding="utf-8") for p in PG}; idc={}
def ids_of(p):
    if p not in idc: idc[p]=set(re.findall(r'\sid="?([^"\s>]+)',p.read_text(encoding="utf-8")))
    return idc[p]
links=0; ext=set()
for p,s in txt.items():
    rel=p.relative_to(R).as_posix(); ok(rel+" has no leftover marks",not re.search("\x01|\x02|\\{up\\}|undefined|None</|nan<",s)); ok(rel+" has one h1",len(re.findall("<h1",s))==1)
    d=re.findall(r'\sid="([^"]+)"',s); ok(rel+" ids unique",len(d)==len(set(d)),[x for x in d if d.count(x)>1][:4])
    m=re.search(r'<meta name="description" content="(.*?)">',s); ok(rel+" description",m and 30<len(html.unescape(m[1]))<320,m and len(m[1]))
    for u in re.findall(r'(?:href|src)="?([^"\s>]+)',s):
        u=html.unescape(u)
        if re.match(r"(https?:)",u): ext.add(u); continue
        if re.match(r"(data:|mailto:|blob:|javascript:)",u): continue
        u,_,f=u.partition("#"); u=urllib.parse.unquote(u.split("?")[0]); t=posixpath.normpath(posixpath.join(posixpath.dirname(rel),u)) if u else rel; q=R/t; q=q/"index.html" if q.is_dir() else q
        links+=1; ok(f"{rel} -> {u}#{f}",q.is_file())
        if f and q.is_file() and "academy" in q.as_posix(): ok(f"{rel} -> {t}#{f}",f in ids_of(q) or ("atlas" in t and f in E))
(S/"reports").mkdir(exist_ok=True); (S/"reports/external_links.json").write_text(json.dumps(sorted(ext),indent=0))
for e in CU.EPISODES:
    if e["status"]=="lesson":
        q=R/f'academy/episodes/{e["slug"]}'; ok(e["id"]+" page exists",(q/"index.html").exists()); nb=json.loads((R/f'academy/notebooks/{e["slug"]}.ipynb').read_text()); fits("notebook",nb,e["slug"]); ok(e["id"]+" no film claimed","is not made yet" in (q/"index.html").read_text())
C=json.loads((R/"academy/data/coverage.json").read_text()); ok("counts are counted",(C["ready"],C["concepts"],C["books"],C["datasets"],C["papers"],C["topics"])==(sum(e["status"]=="lesson" for e in CU.EPISODES),len(list((R/"academy/concepts").glob("*/index.html"))),len(B),len(DS.D),len(PA.P),len(want)))
# --- security of the automation and of the pages
OKH={"sahiljangra12.github.io","github.com","www.instagram.com","schema.org"}
for p,s in txt.items():
    for u in re.findall(r'<(?:script|link|iframe|img)[^>]*(?:src|href)="(https?://[^"]+)',s): ok("outside code in "+p.name,urllib.parse.urlparse(u).hostname in OKH,u)
for w in (R/".github/workflows").glob("*.yml"):
    s=w.read_text(); [ok(f"{w.name} pinned: {u}",bool(re.search(r"@[0-9a-f]{40}$",u))) for u in re.findall(r"uses:\s*(\S+)",s)]
    ok(w.name+" limits its rights","\npermissions:" in s); ok(w.name+" has a time limit",s.count("timeout-minutes:")>=s.count("runs-on:")); ok(w.name+" does not overlap","concurrency:" in s); ok(w.name+" no risky trigger","pull_request_target" not in s and "secrets." not in s)
print(f"{n-len(bad)} of {n} content checks passed. {len(PG)} pages, {links} internal links, {len(ext)} outside addresses."); sys.exit(bool(bad))
