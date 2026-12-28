"""The calculations inside the experiments of sims-h.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-h.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng,normCdf} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE7,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={poll:[any("poll",0,[{n:12,a:30}]),any("poll",1,N(1,9).map(seed=>({n:8,seed}))),any("poll",2,[{n:13,a:16,b:34}])],design:[any("design",0,[{d:"back"}]),any("design",1,[{q:200},{n:20000,q:20}]),any("design",2,[{m:1,f:1,d:"back"}])],peek:[any("peek",0,N(1,6).map(seed=>({n:40,c:7,seed}))),any("peek",1,N(1,8).map(seed=>({s:"train",c:6,seed}))),any("peek",2,N(1,4).map(seed=>({r:1,n:200,c:0,seed})))],honest:[any("honest",0,[{s:48}]),any("honest",1,[{k:"circles",b:100,w:0}]),any("honest",2,[{b:60,s:45}])],diet:[any("diet",0,[{x:4,y:3}]),any("diet",1,[{x:4.5,y:2.5}]),any("diet",2,[{x:12,y:0,c:7}])]};
o.polls=[[1000,50,50],[100,50,50],[2000000,16,34],[10,90,10],[200000,40,50]].map(([n,a,b])=>[n,a,b,S.polls(n,a,b,9,2000)]).map(([n,a,b,r])=>[n,a,b,r.q,r.g,r.hits/2000,r.worth,r.P.map(x=>x.p)]);
o.watch=[[0,1000,5e-4,5,0],[1,1000,5e-4,5,0],[1,1000,1e-4,1,1],[0,20000,.02,3,0],[1,400,.05,10,0]].map(a=>[a,S.watch(...a)]);
o.peek=[];for(const [n,p,all,real] of [[60,1000,true,0],[60,1000,false,0],[40,2000,true,0],[200,50,false,1],[200,10,true,1],[20,10,true,0]]){let a=0,b=0;for(let s=1;s<=12;s++){const v=S.peek(n,p,all,real,s);a+=v.test/12;b+=v.monday/12;}o.peek.push([n,p,all,real,a,b]);}
const t0=performance.now();S.peek(200,2000,true,0,2);o.ms=performance.now()-t0;const one=S.peek(60,200,true,1,4);o.top=[one.d,one.top];
o.seen=[["bars",54,0,1],["bars",54,48,1],["bars",54,25,1],["bars",42,45,1],["circles",100,10,1],["circles",100,10,0],["circles",70,0,1]].map(a=>[a,S.seen(...a)]);
o.plan=[];for(const c of [1,2,3,4.5,6,7,8])for(const [x,y] of [[10,8],[4.5,2.5],[2,2],[0,9]])o.plan.push([x,y,c,S.plan(x,y,2,c)]);
const w=P("diet");o.walk=[];for(let i=0;i<6;i++){T.diet.press(w);o.walk.push([w.x,w.y,S.plan(w.x,w.y,2,w.c).cost]);}
o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-h runs",False); return
    o=json.loads(p.stdout); ok("h: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("h: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for n,a,b,q,g,hits,worth,P in o["polls"]:
        e=.61*a/(.61*a+.39*b); P=np.array(P); ok(f"poll {n} {a} {b}",abs(q-e)<1e-12 and abs(g-1.96*(e*(1-e)/n)**.5)<1e-12 and abs(P.mean()-e)<5*(e*(1-e)/n/2000)**.5+1e-6 and abs(P.std()/(e*(1-e)/n)**.5-1)<.08,(P.mean(),e,P.std()))
        ok(f"poll worth {n}",abs(worth-.61*.39/(e*(1-e)/n+(e-.61)**2))<1e-6*worth,worth); h=np.mean(np.abs(P-.61)<=1.96*np.sqrt(P*(1-P)/n)); ok(f"poll hits {n}",abs(h-hits)<1e-9 and (a!=b or n<1000 or .935<h<.965),(h,hits))
    from scipy.stats import norm
    for (back,n,p0,rr,fo),v in o["watch"]:
        e=.4; p1=p0*rr
        if back: s=e*p1/(e*p1+.6*p0); h=e*(1-p1)/(e*(1-p1)+.6*(1-p0))*(.7 if fo else 1); T=[n/2*s,n/2*(1-s),n/2*h,n/2*(1-h)]
        else: T=[n*e*p1,n*.6*p0,n*e*(1-p1),n*.6*(1-p0)]
        r=T[0]*T[3]/T[1]/T[2]; se=sum(1/x for x in T)**.5; ok(f"design {back} {n} {rr}",np.allclose([v[k] for k in "abcd"],T) and abs(v["r"]/r-1)<1e-9 and abs(v["lo"]/(r*np.exp(-1.96*se))-1)<1e-9 and abs(v["pow"]-norm.cdf(abs(np.log(r))/se-1.96))<1e-6 and (fo or abs(r/(rr*(1-p0)/(1-p1))-1)<1e-9),(v,r))
    M={(n,p,a,r):(x,y) for n,p,a,r,x,y in o["peek"]}; ok("peek: noise looks good if all rows choose",M[60,1000,True,0][0]>.8 and M[40,2000,True,0][0]>.9,M); ok("peek: and is a coin on Monday",all(abs(y-.5)<.03 for k,(x,y) in M.items() if not k[3]),M); ok("peek: honest choice says coin",abs(M[60,1000,False,0][0]-.5)<.06,M); ok("peek: with a real column the test keeps its word",abs(M[200,50,False,1][0]-M[200,50,False,1][1])<.04 and M[200,10,True,1][1]>.83,M); ok("peek is fast",o["ms"]<900,o["ms"])
    d,top=o["top"]; ok("peek: the ten largest",sorted(top)==sorted(np.argsort(-np.abs(d))[:10].tolist()) and 0 in top)
    for (k,b,s,w),v in o["seen"]: z=(max(0,b-s)/(50-s)) if k=="bars" else (b/50)**(2 if w else 1); ok(f"honest {k} {b} {s}",abs(v["ratio"]-z)<1e-12 and abs(v["lie"]-(z-1)/(b/50-1))<1e-9,v)
    from scipy.optimize import linprog
    for x,y,c,v in o["plan"]:
        e=linprog([2,c],A_ub=[[-3,-2],[-1,-3],[-1,-1]],b_ub=[-18,-12,-7]); L=[n for n,(a,b,m) in dict(energy=(3,2,18),protein=(1,3,12),iron=(1,1,7)).items() if a*x+b*y<m-1e-9]; ok(f"plan {x} {y} {c}",abs(v["best"]-e.fun)<1e-7 and v["cost"]==2*x+c*y and v["lack"]==L and len(v["K"])==4,(v,e.fun))
    W=[a[2] for a in o["walk"]]; ok("the walk goes down to the best corner",all(b<=a for a,b in zip([44]+W,W)) and W[-1]==16.5 and len(set(W))==4,W); ok("h: every button changes the readings",all(b for _,b in o["press"]),o["press"])
    for k,v,r,w in o["reads"]: ok(f"h: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null","–")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:300])
    run(ok); print(B)
