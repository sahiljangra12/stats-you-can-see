"""The calculations inside the experiments of sims-i.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-i.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng,normCdf} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE8,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={hunt:[any("hunt",0,[{m:4}]),any("hunt",1,N(1,9).map(seed=>({m:3,t:10,n:200,r:"share",seed}))),any("hunt",2,N(1,5).map(seed=>({m:2,t:10,n:400,r:"strict",seed})))],locks:[any("locks",0,[{w:"coin",n:600}]),any("locks",1,N(1,4).map(seed=>({w:"coin",v:1,b:1,seed}))),any("locks",2,N(1,4).map(seed=>({w:"coin",v:1,b:1,n:1000,e:2,seed})))],stranger:[any("stranger",0,[{k:40,t:5,l:1}]),any("stranger",1,[{k:2,q:1,t:3,m:1},{k:2,q:1,t:3,o:1}]),any("stranger",2,[{k:60,q:1,t:5,m:4}])],neighbours:[any("neighbours",0,N(1,5).map(seed=>({k:0,seed}))),any("neighbours",1,N(1,5).map(seed=>({k:5,n:4,seed}))),any("neighbours",2,N(1,5).map(seed=>({k:3,n:3,s:1,seed})))],bits:[any("bits",0,[{a:50,c:50,r:50,s:50}]),any("bits",1,[{a:100,c:0,r:0,s:0}]),any("bits",2,[{b:"desert",a:0,c:0,r:50,s:50}])]};
o.hunt=[];for(const [m,sh,n,r] of [[1000,0,50,"none"],[1000,10,175,"none"],[1000,10,175,"share"],[1000,10,175,"strict"],[200,50,30,"share"],[20,0,50,"none"]])for(let s=1;s<=12;s++){const v=S.hunt(m,sh,n,r,s);o.hunt.push([m,sh,n,r,v.found,v.bad,v.miss,v.T,v.none,s<4?v.I.map(x=>[x.z,x.hit?1:0,x.p]):0]);}
o.locks=[[1,1,1,200,0],[1,0,1,200,0],[1,1,0,200,0],[0,1,1,200,0],[0,0,0,200,4],[1,1,1,1000,2]].map(a=>{const v=S.locks(...a,3,1500);return [a,v.d,v.ill,v.wins/1500,v.P.reduce((s,x)=>s+x.g,0)/1500,Math.sqrt(v.P.reduce((s,x)=>s+(x.d-v.d)**2,0)/1500)];});
o.str=[];for(const a of [[20,3,3,4,0,0],[60,5,5,0,0,0],[40,3,5,3,1,0],[40,3,5,3,1,1],[1,20,10,2,0,1]]){const v=S.stranger(...a,1);let b=0,al=0;for(let s=1;s<=3000;s++){const w=S.stranger(...a,s).B.filter(d=>d<a[2]).length;b+=w/3000;al+=(w===0)/3000;}o.str.push([a,v.run,v.same,v.broken,b,al]);}
o.learn=[];for(const [k,n,s] of [[1,100,0],[15,200,0],[25,400,0],[999,100,0],[9,200,1]])for(let e=1;e<=3;e++){const v=S.learn(k,n,s,e);o.learn.push([k,n,s,v.k,v.old,v.neu,v.P.map(p=>[p.x,p.y,p.c?1:0]),v.G.map(Number)]);}
const t0=performance.now();S.learn(999,400,0,2);o.ms=performance.now()-t0;const t1=performance.now();S.locks(true,1,1,1000,2);o.ms2=performance.now()-t1;
o.bits=[];for(const w of [[50,25,15,10],[1,1,1,1],[100,1,1,1],[1,1,50,50]])for(const b of ["true","equal","desert"])o.bits.push([w,b,S.bits(w,b)]);
o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-i runs",False); return
    o=json.loads(p.stdout); ok("i: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("i: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    from scipy.stats import norm
    G={}
    for m,sh,n,r,f,b,miss,T,none,I in o["hunt"]:
        G.setdefault((m,sh,n,r),[]).append((f,b,miss)); ok(f"hunt counts {m} {r}",T==round(m*sh/100) and 0<=b<=f and miss==T-f+b)
        if I:
            z,h,p=np.array(I).T; e=2*norm.sf(z); ok("hunt: p-values",np.allclose(e,p,atol=2e-7)); s=np.sort(e); k=np.flatnonzero(s<=.05*np.arange(1,m+1)/m); want=e<.05 if r=="none" else e<.05/m if r=="strict" else (e<=s[k.max()]+1e-12 if k.size else np.zeros(m,bool)); ok(f"hunt: the rule {r}",(want==(h==1)).all(),(want.sum(),h.sum()))
    A={k:np.mean(v,0) for k,v in G.items()}; pw=lambda n,c:norm.sf(c-.4/(2/n)**.5)+norm.cdf(-c-.4/(2/n)**.5)
    ok("hunt: one in twenty",abs(A[1000,0,50,"none"][1]-50)<7,A); ok("hunt: power",abs(1-A[1000,10,175,"none"][2]/100-pw(175,1.96))<.03 and abs(1-A[1000,10,175,"strict"][2]/100-pw(175,norm.isf(.000025)))<.06,A); ok("hunt: the share stays small",A[1000,10,175,"share"][1]/A[1000,10,175,"share"][0]<.08 and A[1000,10,175,"strict"][1]<.3,A)
    L={tuple(a[:3]+[a[4]]):(d,i,w,g,s) for a,d,i,w,g,s in o["locks"]}; rg=np.random.default_rng(1); il=rg.normal(size=4_000_000); u=il+.7*rg.normal(size=il.size)<0; di=il[u].mean()-il[~u].mean(); keep=~((il>.8)&(rg.random(il.size)<.6)); dk=il[keep].mean()
    ok("locks: all closed, no bias",abs(L[1,1,1,0][0])<.12 and abs(L[1,1,1,0][2]-.025)<.015,L); ok("locks: no envelope",abs(L[1,0,1,0][1]-dk)<.02 and abs(L[1,0,1,0][0]+6*dk)<.15,(L[1,0,1,0],dk)); ok("locks: no blindfold adds 3",abs(L[1,1,0,0][0]-3)<.12,L[1,1,0,0]); ok("locks: the doctor",abs(L[0,1,1,0][1]-di)<.02 and abs(L[0,1,1,0][0]+6*di)<.15 and abs(L[0,0,0,4][0]-(7-6*di))<.15,(L,di)); ok("locks: the fences have the right width",all(abs(v[3]/1.96/v[4]-1)<.07 for v in L.values()),L); ok("locks: power",abs(L[1,1,1,2][2]-norm.cdf(2/(8.485*(4/1000)**.5)-1.96))<.04,L[1,1,1,2])
    for (k,q,t,m,l,c),run_,same,br,b,al in o["str"]: y=.001 if l else q/100; e=(1-y)**(k*t); ok(f"stranger {k} {q} {t}",abs(run_-e)<1e-12 and abs(same-e*(1 if c else .9**m))<1e-12 and abs(br-k*(1-(1-y)**t))<1e-9 and abs(b-br)<.12+.02*br and abs(al-e)<.035,(run_,al,br,b))
    from scipy.spatial.distance import cdist
    X=np.array([[(i+.5)/36*2-1,(j+.5)/26*2-1] for j in range(26) for i in range(36)])
    for k,n,s,kk,old,neu,P,Gd in o["learn"]:
        P=np.array(P); f=lambda Q:P[np.argsort(cdist(Q,P[:,:2]),1)[:,:kk],2].mean(1)>.5; g=f(X); ok(f"neighbours map {k} {n}",kk==min(k,n) and (g==(np.array(Gd)==1)).all()); ok(f"neighbours shares {k} {n} {s}",abs(old-(f(P[:,:2])==(P[:,2]==1)).mean())<1e-9 and abs(neu-(.15+.7*(g==(X[:,1]>.45*np.sin(3*(X[:,0]-s)))).mean()))<1e-9,(old,neu)); (k==1) and ok("one neighbour knows all by heart",old==1)
    ok("neighbours is fast",o["ms"]<700 and o["ms2"]<500,(o["ms"],o["ms2"]))
    for w,b,v in o["bits"]:
        p=np.array(w)/sum(w); q=dict(true=p,equal=np.full(4,.25),desert=np.array([.9,.08,.015,.005]))[b]; H=-(p*np.log2(p)).sum(); D=(p*np.log2(p/q)).sum(); ok(f"bits {w} {b}",abs(v["H"]-H)<1e-9 and abs(v["kl"]-max(0,D))<1e-9 and abs(v["X"]-H-D)<1e-9 and np.allclose(v["L"],-np.log2(q)),v)
    ok("i: every button changes the readings",all(b for _,b in o["press"]),o["press"])
    for k,v,r,w in o["reads"]: ok(f"i: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null","–")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
