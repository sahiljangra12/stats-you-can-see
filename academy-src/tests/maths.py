"""The calculations inside the experiments (JavaScript) against NumPy and statsmodels."""
import json,pathlib,subprocess,sys,tempfile
import numpy as np,statsmodels.api as sm
R=pathlib.Path(__file__).resolve().parents[2]; n=0; bad=0
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,i)
# sim.js imports the page frame, which needs a browser. For this test the frame is replaced by empty functions.
t=pathlib.Path(tempfile.mkdtemp()); s=(R/"academy/assets/sim.js").read_text(); i=s.index("/* ---------- calculations")
(t/"sim.mjs").write_text(f'import {{rng}} from "./stats.mjs";import {{MORE}} from "./sims-b.mjs";const MORE2={{}},MORE3={{}},MORE4={{}},MORE5={{}},MORE6={{}},MORE7={{}},MORE8={{}},MORE9={{}},MORE10={{}},MORE11={{}},MORE12={{}},MORE13={{}},MORE14={{}},MORE15={{}},MORE16={{}};const $$=()=>[],fmt=(v,d)=>v.toFixed(d),pct=v=>v,Viz=0,el=0,ic=0,toast=0,copy=0,mark=0;\n'+s[i:].replace("const SIMS=","export const SIMS=")); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text()); q=(R/"academy/assets/sims-b.js").read_text(); (t/"sims-b.mjs").write_text('import {rng,normCdf,tCdf} from "./stats.mjs";const fmt=(v,d)=>isFinite(v)?v.toFixed(d):"–",pct=v=>v;\n'+q[q.index("/* ---------- calculations"):])
(t/"store.mjs").write_text((R/"academy/assets/store.js").read_text())
r=np.random.default_rng(0); M=r.uniform(-2,2,(300,4)).round(2).tolist()+[[1,0,0,1],[2,0,0,2],[1,1,0,1],[0,-1,1,0],[.8,.1,.2,.9],[0,0,0,0],[2,1,1,2],[1,0,0,-1]]; SF=r.normal(0,8,(60,8)).tolist()
WD=[[s,float(b),float(a),float(c),int(k),int(q)] for s in("fork","pipe","collider") for b,a,c,k,q in zip(r.uniform(-1,1,12).round(1),r.uniform(-2,2,12).round(1),r.uniform(-2,2,12).round(1),r.integers(50,2000,12),r.integers(1,9999,12))]
KM=[]
for _ in range(60):
    k=int(r.integers(3,60)); KM.append([[int(x) for x in r.integers(1,30,k)],[bool(x) for x in r.random(k)<r.uniform(.2,1)]])
GD=[dict(n=int(n_),two=a,out=b,sub=c,conf=0,q=q) for q,(n_,a,b,c) in enumerate(((20,0,0,0),(50,1,0,0),(50,0,1,0),(80,0,0,1),(50,1,1,1),(200,1,1,1)),1)]
EX=dict(KM=KM,PR=[[[int(x) for x in r.integers(0,5,3)],[int(x) for x in r.integers(0,5,3)]] for _ in range(60)],WK=[[s,k,q] for s in("three","one","ring") for k in(2,3,5) for q in(1,2)],TR=[[10**e,m,1] for e in range(2,11) for m in(10,60,100,200,500)],FR=[[e,s,c] for e in(-30,0,30) for s in(-2,0,3) for c in(0,1)],GD=GD)
(t/"go.mjs").write_text('''import * as S from "./sim.mjs";import {rng as RNG} from "./stats.mjs";import fs from "fs";const I=JSON.parse(fs.readFileSync(0));const o={};o.eig=I.M.map(m=>S.eig(...m));o.sm=I.SF.map(S.softmax);
o.w=I.WD.map(w=>{const d=S.world(...w);return {d,a:S.ols(d.Y,d.X),h:S.ols(d.Y,d.X,d.Z),ta:S.theory(w[0],w[1],w[2],w[3],false),th:S.theory(w[0],w[1],w[2],w[3],true)};});
o.big=["fork","pipe","collider"].map(s=>{const d=S.world(s,.5,1,1,200000,11);return [S.ols(d.Y,d.X).b[1],S.ols(d.Y,d.X,d.Z).b[1],S.theory(s,.5,1,1,false),S.theory(s,.5,1,1,true)];});
const T=S.SIMS,G=(k,x)=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;Object.assign(D,x);return D;},g=(k,i,x)=>{const p=G(k,x);return !!T[k].goals[i][1](p,T[k].calc(p));};
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goal=[g("eigen",0,{t:63}),g("eigen",0,{t:63,show:1}),g("eigen",0,{t:30}),g("eigen",0,{m:"",a:1,b:0,c:0,d:1}),g("eigen",1,{m:"",a:1,b:-1,c:1,d:1}),g("eigen",1,{m:"rot",a:0,b:-1,c:1,d:0}),g("eigen",2,{m:"",a:1,b:1,c:1,d:1}),g("eigen",2,{m:"",a:0,b:0,c:0,d:0}),g("dag",0,{b:-.5,a:1,c:2}),g("dag",0,{b:.5}),g("dag",1,{s:"collider",b:0,z:1}),g("dag",1,{s:"collider",b:0,z:0}),g("dag",2,{s:"pipe",b:0,z:1}),g("dag",2,{s:"pipe",b:.5,z:0}),g("attention",0,{x:2.4,y:0}),g("attention",1,{x:0,y:0}),g("attention",2,{s:0,k:5}),g("attention",2,{s:1,k:5})];
const B=await import("./sims-b.mjs");const o2=o.b={};o2.km=I.KM.map(([t,d])=>[B.km(t,d),B.half(B.km(t,d))]);o2.pairs=I.PR.map(([a,b])=>[B.pairs(a,b,false).length,B.pairs(a,b,true).length]);
o2.walk=I.WK.map(([s,k,q])=>{const X=B.cloud(s,3),w=B.walk(X,k,q,99);return {X,...w,sil:B.outline(X,w.G,k)};});o2.tree=I.TR.map(a=>B.tree(...a));o2.far=I.FR.map(a=>B.far(...a));o2.trial=I.FR.map(([e,s,c],i)=>B.trial({e,s,coin:c,n:200000},i+1));
o2.lives=[1,2,3].map(q=>{const d=B.lives(20000,20,30,q),C=B.km(d.T.map(x=>Math.round(x*10)/10),d.D);return [B.half(C),d.D.filter(x=>!x).length/20000];});o2.garden=I.GD.map(p=>{let q=null;const base=RNG(p.q),rec=[];const R=B.garden(p,()=>{const v=base();rec.push(v);return v;});return [R,rec];});o2.al=I.GD.map(p=>B.alarms(p,1500));
o2.goal={survival:[[{m:60,f:20,n:150},{w:"km"}],[],[{w:"km",m:60,f:30,n:100}]],join:[[{o1:2,p1:4,o2:0,o3:0}],[{o1:1,p1:2,o2:1,p2:0}],[{j:"left",p1:1,p3:0}]],btree:[[{e:10,m:330,q:0}],[{e:8,m:200,q:95}],[]],trial:[[{e:0,s:-3,n:20000}],[{e:30,s:3,n:20000}],[{coin:1,e:30,n:300}]],paths:[[],[{two:1,out:1,sub:1}],[{two:1,out:1,sub:1,conf:1}]]};
o2.got=Object.fromEntries(Object.entries(o2.goal).map(([k,L])=>[k,L.map((c,i)=>c.map(x=>g(k,i,x)))]));
o2.find={btree:0,paths:0,survival:0,k0:0,k1:0,k2:0};for(let e=6;e<=10;e++)for(let m=10;m<=500;m+=10)for(let q=0;q<=100;q++)if(g("btree",2,{e,m,q}))o2.find.btree++;for(let q=1;q<200;q++){if(g("paths",0,{two:1,out:1,sub:1,seed:q}))o2.find.paths++;if(g("survival",1,{w:"km",m:20,f:24,n:100,seed:q}))o2.find.survival++;}for(let q=1;q<=60;q++){if(g("kmeans",0,{seed:q,it:99}))o2.find.k0++;if(g("kmeans",1,{seed:q,it:99,k:6}))o2.find.k1++;for(const k of [2,3,4])if(g("kmeans",2,{s:"one",seed:q,it:99,k}))o2.find.k2++;}
o2.reads=Object.keys(B.MORE).map(k=>[k,T[k].reads(G(k,{}),T[k].calc(G(k,{}))),T[k].why(G(k,{}),T[k].calc(G(k,{})))]);
o2.glm=[];for(const g of ["much","yes","many"])for(let q=1;q<=20;q++){const d=B.glmDays(g,q),b=B.glmBest(g,d);let s=[4,-3];for(let i=0;i<60;i++)s=B.glmStep(g,d,...s);o2.glm.push({g,...d,b,s});}
o2.gg=[[["glm",0,{}],["glm",0,{g:"yes",a:0,b:3,bend:0}],["glm",0,{g:"yes",a:0,b:3}],["glm",0,{g:"many",a:3,b:2,bend:0}]],[["glm",2,{b:0,a:2.46}],["glm",2,{b:.9,a:2.6}]]].map(L=>L.map(([k,i,x])=>g(k,i,x)));
o2.hand=[0,0];for(let a=-300;a<=500;a+=2)for(let b=-300;b<=300;b+=2){if(g("glm",1,{g:"many",a:a/100,b:b/100}))o2.hand[0]++;if(g("glm",1,{g:"many",a:a/100,b:b/100,help:1}))o2.hand[1]++;}
globalThis.localStorage=(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),key:i=>[...m.keys()][i],get length(){return m.size;}};})();globalThis.dispatchEvent=()=>{};globalThis.CustomEvent=class{};globalThis.Event=class{};
const A=await import("./store.mjs"),D=864e5;let now=0;const due=[];for(let i=0;i<6;i++){A.answer("q",true,now);const b=A.get("boxes",{}).q;due.push((b.due-now)/D);now=b.due;}A.answer("q",false,now);o.box=[due,A.get("boxes",{}).q.due-now,A.due(now),A.due(now-1)];
console.log(JSON.stringify(o));''')
o=json.loads(subprocess.run(["node","go.mjs"],cwd=t,input=json.dumps(dict(M=M,SF=SF,WD=WD,**EX)),capture_output=True,text=True,check=True).stdout)
for m,e in zip(M,o["eig"]):
    A=np.array(m).reshape(2,2); v=np.linalg.eigvals(A); real=np.abs(np.imag(v)).max()<1e-7; ok(f"eigenvalues real {m}",e["real"]==bool(real) or abs((A[0,0]-A[1,1])**2/4+A[0,1]*A[1,0])<1e-9)
    if e["real"]:
        ok(f"eigenvalues {m}",np.allclose(sorted(e["L"]),np.sort(np.real(v)),atol=1e-6),(e["L"],v))
        for l,x in zip(e["L"],e["V"]):
            if x: ok(f"eigenvector {m}",np.allclose(A@x,np.multiply(l,x),atol=1e-6) and abs(np.hypot(*x)-1)<1e-9)
for s,w in zip(SF,o["sm"]): e=np.exp(np.array(s)-max(s)); ok("softmax",np.allclose(e/e.sum(),w))
for w,x in zip(WD,o["w"]):
    X,Y,Z=(np.array(x["d"][k]) for k in "XYZ")
    for k,cols in (("a",[X]),("h",[X,Z])): f=sm.OLS(Y,sm.add_constant(np.column_stack(cols))).fit(); ok(f"regression {w} {k}",np.allclose(f.params,x[k]["b"],atol=1e-8) and np.allclose(f.bse,x[k]["se"],atol=1e-8))
    ok(f"theory close to data {w}",abs(x["a"]["b"][1]-x["ta"])<5*x["a"]["se"][1] and abs(x["h"]["b"][1]-x["th"])<5*x["h"]["se"][1])
for b in o["big"]: ok("200,000 people follow the formula",abs(b[0]-b[2])<.012 and abs(b[1]-b[3])<.012,b)
ok("no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"])
ok("goals",o["goal"]==[True,False,False,False,True,False,True,False,True,False,True,False,True,False,True,True,True,False],o["goal"])
ok("review after 1, 3, 7, 16, 35, 35 days, at once after a mistake",o["box"]==[[1,3,7,16,35,35],0,["q"],[]],o["box"])
# ---------- the seven experiments of sims-b.js
import scipy.stats as st
b=o["b"]
for (T_,D_),(C,h) in zip(KM,b["km"]):
    e=st.ecdf(st.CensoredData.right_censored(T_,[not x for x in D_])).sf if any(D_) else None
    if e is None: ok("curve without events",C==[[0,1,len(T_)]]); continue
    ok("Kaplan-Meier against SciPy",all(abs(e.evaluate(t)-s)<1e-9 for t,s,_ in C)); m=[t for t,s,_ in C if s<=.5+1e-12]; ok("median",(h is None and not m) or (m and h==m[0]),(h,m))
for (a,c),(x,y) in zip(EX["PR"],b["pairs"]): ok("rows of a join",x==sum(p*q for p,q in zip(a,c)) and y==sum(p*max(q,1) for p,q in zip(a,c)))
from sklearn.cluster import KMeans; from sklearn.metrics import silhouette_score
for (s_,k,q),w in zip(EX["WK"],b["walk"]):
    X=np.array(w["X"]); G=np.array(w["G"]); Z=np.array(w["M"]); ok("k-means has stopped",w["done"]); ok("k-means is a fixed point",np.allclose([X[G==j].mean(0) for j in range(k)],Z)); f=KMeans(k,init=Z,n_init=1).fit(X); ok("k-means against scikit-learn",abs(f.inertia_-w["J"])<1e-6,(f.inertia_,w["J"])); ok("silhouette",abs(silhouette_score(X,G)-w["sil"])<1e-9)
for (n_,m,_),x in zip(EX["TR"],b["tree"]):
    h=1; c=m
    while c<n_: c*=m; h+=1
    ok("levels",x["h"]==h and x["all"]==-(-n_//m) and x["idx"]==h+1)
for (e,s_,c),(a,u),T_ in zip(EX["FR"],b["far"],b["trial"]): ok(f"trial {e} {s_} {c}",abs(T_[0]/T_[1]-a)<.006 and abs(T_[2]/T_[3]-u)<.006 and T_[1]+T_[3]==200000,(T_,a,u)); ok("coin is fair",not c or abs(a/u-(1-e/100))<1e-9)
for h,c in b["lives"]: ok("half after 20 weeks",abs(h-20)<.7,h)
for p,(R_,rec) in zip(GD,b["garden"]):
    it=iter(rec); ga=lambda: (lambda u,v: (-2*np.log(1-u))**.5*np.cos(2*np.pi*v))(next(it),next(it)); Y=[];W=[]
    for i in range(2*p["n"]): a=ga(); Y.append((a,.5*a+.866*ga())); W.append(next(it)<.5)
    Y=np.array(Y); W=np.array(W); G=np.arange(2*p["n"])%2; P=[]
    for y in range(2 if p["two"] else 1):
        for who in ([np.ones(len(W),bool),W,~W] if p["sub"] else [np.ones(len(W),bool)]):
            for cut in ([0,1] if p["out"] else [0]):
                v=Y[who,y]; g_=G[who]; z=abs(v-v.mean())<1.8*v.std(ddof=1) if cut else v==v; P.append(st.ttest_ind(v[z&(g_==1)],v[z&(g_==0)]).pvalue)
    ok("p-values of all ways",len(P)==len(R_) and np.allclose(P,[x[1] for x in R_],atol=1e-6))
ok("one plan: about 5%",abs(b["al"][0]-.05)<.02,b["al"]); ok("many ways: more",b["al"][4]>.25 and b["al"][4]>b["al"][1],b["al"])
G_=b["got"]; ok("goals of the new experiments",G_["survival"][2]==[True] and G_["join"]==[[True],[True],[True]] and G_["btree"][:2]==[[True],[True]] and G_["trial"]==[[True],[True],[True]] and G_["paths"][1:]==[[True],[True]] and G_["survival"][0][0],G_); ok("every goal can be reached",all(v>0 for v in b["find"].values()),b["find"])
for x in b["glm"]:
    fam=dict(much=sm.families.Gaussian(),yes=sm.families.Binomial(),many=sm.families.Poisson())[x["g"]]; f=sm.GLM(x["y"],sm.add_constant(np.array(x["z"])),family=fam).fit(); inside=abs(f.params[0])<3 and abs(f.params[1])<2.95
    if inside: ok("best line against statsmodels "+x["g"],np.allclose(f.params,x["b"],atol=1e-6) and np.allclose(f.params,x["s"],atol=1e-6),(f.params,x["b"],x["s"]))
ok("most best lines are inside the sliders",sum(abs(x["b"][1])<2.95 for x in b["glm"])>=50); ok("goals of the regression experiment",b["gg"]==[[False,True,False,True],[True,False]] and b["hand"][0]>5 and b["hand"][1]==0,(b["gg"],b["hand"]))
for k,R_,w in b["reads"]: ok(k+" reads well",not any(x in json.dumps([R_,w]) for x in ("NaN","undefined","Infinity")),(R_,w)); print("  ",k,R_,"|",w)
import importlib.util as iu
for _f in ("maths_c.py","maths_d.py","maths_e.py","maths_f.py","maths_g.py","maths_h.py","maths_i.py","maths_j.py","maths_k.py","maths_l.py","maths_m.py","maths_n.py","maths_o.py","maths_p.py","maths_q.py"): _s=iu.spec_from_file_location("m",pathlib.Path(__file__).with_name(_f)); _m=iu.module_from_spec(_s); _s.loader.exec_module(_m); _m.run(ok)
print(f"{n-bad} of {n} calculations correct"); sys.exit(bool(bad))
