"""The calculations inside the experiments of sims-g.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-g.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng,poisPmf,binomPmf,normPdf} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE6,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={funnel:[any("funnel",0,[{y:100,s:100000},{y:100,s:100000,q:50}]),any("funnel",1,[{s:1000,y:1}]),any("funnel",2,[{hot:1,s:50000,y:20}])],hans:[any("hans",0,[{k:0,n:12}]),any("hans",1,[{w:"reads",k:0}]),any("hans",2,N(2,12).map(n=>({n})))],holes:[any("holes",0,N(1,20).map(seed=>({f:"noise",seed}))),any("holes",1,N(1,9).map(seed=>({f:"line",m:70,seed}))),any("holes",2,[{f:"noise",m:60,y:2}])],drift:[any("drift",0,[{la:44,lo:31,w:57}]),any("drift",1,[{la:42,lo:30,w:60},{la:44,lo:31,w:57}]),any("drift",2,N(20,80).flatMap(w=>[20,30,40,50].map(lo=>({la:60,lo,w}))))],onefact:[any("onefact",0,[{m:1,g:35}]),any("onefact",1,[{m:1,t:"four",n:45}]),any("onefact",2,[{m:1,g:100}])]};
o.small=N(2,12).map(n=>[n,S.limit(n),S.tail(S.limit(n),n,.9)]);
o.land=[];for(const [s,y,q] of [[8000,5,10],[1000,1,10],[100000,100,50],[30000,10,20]]){const C=S.country(s,y,q,0,4);o.land.push([s,y,q,C,S.ends(C)]);}
o.big=S.country(200000,50,10,800000,4)[600];
o.holes=[];for(const why of ["luck","known","self"])for(const f of ["drop","mean","line","noise"])for(const m of [0,.4,.7]){const v=S.holes(why,m,f,5);o.holes.push([why,f,m,v.x,v.y,v.z,v.miss,v.T,v.R]);}
o.gap=[[0,0,0],[-30,42,60],[-30.6,44,57],[-30,60,60]].map(a=>[a,S.apart(...a)]);o.coast=[S.SA.length/2,S.AF.length/2];
o.shop=[[0,18,0,0],[0,18,35,1],[0,18,100,1],[1,60,50,1],[0,3,40,1],[0,60,0,1]].map(a=>[a,S.shop(...a)]);
o.reads=[];for(const k in T){const V=[{}];(T[k].seg?.o||[]).forEach(([s])=>V.push({[T[k].seg.id]:s}));T[k].ctl.forEach(c=>V.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>V.push({[c[0]]:c[2]?0:1}));for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-g runs",False); return
    o=json.loads(p.stdout); ok("g: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("g: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    from scipy.stats import binom
    for n,k,w in o["small"]: e=next(j for j in range(n+2) if binom.sf(j-1,n,.1)<=.05); ok(f"limit {n}",k==e and abs(w-binom.sf(e-1,n,.9))<1e-9,(k,e,w))
    ok("five trials are the fewest",[n for n,k,w in o["small"] if w>=.99][0]==5,o["small"])
    for s,y,q,C,E in o["land"]:
        n=np.array([c["n"] for c in C]); k=np.array([c["k"] for c in C]); r=np.array([c["r"] for c in C]); ok(f"country {s} {y}",np.allclose(r,k/n/y*1e5) and abs(k.sum()-n.sum()*q/1e5*y)<5*(n.sum()*q/1e5*y)**.5 and abs(np.log(np.median(n)/s))<.25,(k.sum(),n.sum()*q/1e5*y))
        j=np.lexsort((n,r)); ok(f"ends {s} {y}",E["lo"]==np.median(n[j[:20]]) and E["hi"]==np.median(n[j[-20:]]) and abs(E["zero"]-(k==0).mean())<1e-12 and abs(E["out"]-(abs(k-n*q/1e5*y)>2*(n*q/1e5*y)**.5).mean())<1e-9,E)
    b=o["big"]; ok("the dangerous one has three times the risk",abs(b["k"]/b["m"]-3)<.4,b)
    for why,f,m,x,y,z,miss,T_,R_ in o["holes"]:
        x,y,z,h=np.array(x),np.array(y),np.array(z),np.array(miss); st=lambda a,b:[b.mean(),b.std(),np.corrcoef(a,b)[0,1],*np.polyfit(a,b,1)]; V=lambda d:[d["m"],d["s"],d["r"],d["k"],d["c"]]
        w=st(x[~h],y[~h]) if f=="drop" else st(x,z); ok(f"holes {why} {f} {m}",h.sum()==round(m*300) and np.allclose(V(T_),st(x,y)) and np.allclose(V(R_),w) and np.allclose(z[~h],y[~h]) and (f!="mean" or not h.any() or np.allclose(z[h],y[~h].mean())) and (f!="line" or not h.any() or np.allclose(z[h],np.polyval(np.polyfit(x[~h],y[~h],1),x[h]))),(V(R_),w))
    import contextlib,io; ns={}
    with contextlib.redirect_stdout(io.StringIO()): exec((R/"academy-src/content/code/t5_1.py").read_text(),ns)
    for (lo,la,w),v in o["gap"]: g=ns["gap"](ns["turn"](ns["A"],lo,la,w) if w else ns["A"]); ok(f"coasts {lo} {la} {w}",abs(g.mean()-v["m"])<.5 and abs(g.max()-v["x"])<1,(v,g.mean()))
    ok("coasts drawn",o["coast"]==[124,171] or min(o["coast"])>100,o["coast"])
    for (four,n,g,m),v in o["shop"]: own=n//3; bad=0 if four or not m else int(own*g/100+.5); ok(f"shop {four} {n} {g}",v["own"]==own and v["wrong"]==bad and v["cells"]==(1 if four else own) and v["answers"]==(2 if 0<bad<own else 1) and v["copies"]==(0 if four else n-3),v)
    for k,v,r,w in o["reads"]: ok(f"g: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null","–")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:300])
    run(ok); print(B)
