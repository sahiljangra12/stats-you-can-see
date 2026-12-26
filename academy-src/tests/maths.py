"""The calculations inside the experiments (JavaScript) against NumPy and statsmodels."""
import json,pathlib,subprocess,sys,tempfile
import numpy as np,statsmodels.api as sm
R=pathlib.Path(__file__).resolve().parents[2]; n=0; bad=0
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,i)
# sim.js imports the page frame, which needs a browser. For this test the frame is replaced by empty functions.
t=pathlib.Path(tempfile.mkdtemp()); s=(R/"academy/assets/sim.js").read_text(); i=s.index("/* ---------- calculations")
(t/"sim.mjs").write_text(f'import {{rng}} from "./stats.mjs";const $$=()=>[],fmt=(v,d)=>v.toFixed(d),pct=v=>v,Viz=0,el=0,ic=0,toast=0,copy=0,mark=0;\n'+s[i:].replace("const SIMS=","export const SIMS=")); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
(t/"store.mjs").write_text((R/"academy/assets/store.js").read_text())
r=np.random.default_rng(0); M=r.uniform(-2,2,(300,4)).round(2).tolist()+[[1,0,0,1],[2,0,0,2],[1,1,0,1],[0,-1,1,0],[.8,.1,.2,.9],[0,0,0,0],[2,1,1,2],[1,0,0,-1]]; SF=r.normal(0,8,(60,8)).tolist()
WD=[[s,float(b),float(a),float(c),int(k),int(q)] for s in("fork","pipe","collider") for b,a,c,k,q in zip(r.uniform(-1,1,12).round(1),r.uniform(-2,2,12).round(1),r.uniform(-2,2,12).round(1),r.integers(50,2000,12),r.integers(1,9999,12))]
(t/"go.mjs").write_text('''import * as S from "./sim.mjs";import fs from "fs";const I=JSON.parse(fs.readFileSync(0));const o={};o.eig=I.M.map(m=>S.eig(...m));o.sm=I.SF.map(S.softmax);
o.w=I.WD.map(w=>{const d=S.world(...w);return {d,a:S.ols(d.Y,d.X),h:S.ols(d.Y,d.X,d.Z),ta:S.theory(w[0],w[1],w[2],w[3],false),th:S.theory(w[0],w[1],w[2],w[3],true)};});
o.big=["fork","pipe","collider"].map(s=>{const d=S.world(s,.5,1,1,200000,11);return [S.ols(d.Y,d.X).b[1],S.ols(d.Y,d.X,d.Z).b[1],S.theory(s,.5,1,1,false),S.theory(s,.5,1,1,true)];});
const T=S.SIMS,G=(k,x)=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);T[k].ck.forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;D.seed=5;Object.assign(D,x);return D;},g=(k,i,x)=>{const p=G(k,x);return !!T[k].goals[i][1](p,T[k].calc(p));};
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goal=[g("eigen",0,{t:63}),g("eigen",0,{t:63,show:1}),g("eigen",0,{t:30}),g("eigen",0,{m:"",a:1,b:0,c:0,d:1}),g("eigen",1,{m:"",a:1,b:-1,c:1,d:1}),g("eigen",1,{m:"rot",a:0,b:-1,c:1,d:0}),g("eigen",2,{m:"",a:1,b:1,c:1,d:1}),g("eigen",2,{m:"",a:0,b:0,c:0,d:0}),g("dag",0,{b:-.5,a:1,c:2}),g("dag",0,{b:.5}),g("dag",1,{s:"collider",b:0,z:1}),g("dag",1,{s:"collider",b:0,z:0}),g("dag",2,{s:"pipe",b:0,z:1}),g("dag",2,{s:"pipe",b:.5,z:0}),g("attention",0,{x:2.4,y:0}),g("attention",1,{x:0,y:0}),g("attention",2,{s:0,k:5}),g("attention",2,{s:1,k:5})];
globalThis.localStorage=(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),key:i=>[...m.keys()][i],get length(){return m.size;}};})();globalThis.dispatchEvent=()=>{};globalThis.CustomEvent=class{};globalThis.Event=class{};
const A=await import("./store.mjs"),D=864e5;let now=0;const due=[];for(let i=0;i<6;i++){A.answer("q",true,now);const b=A.get("boxes",{}).q;due.push((b.due-now)/D);now=b.due;}A.answer("q",false,now);o.box=[due,A.get("boxes",{}).q.due-now,A.due(now),A.due(now-1)];
console.log(JSON.stringify(o));''')
o=json.loads(subprocess.run(["node","go.mjs"],cwd=t,input=json.dumps(dict(M=M,SF=SF,WD=WD)),capture_output=True,text=True,check=True).stdout)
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
print(f"{n-bad} of {n} calculations correct"); sys.exit(bool(bad))
