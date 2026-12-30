"""The calculations inside the experiments of sims-q.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-q.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE16,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i),se=N(1,25).map(seed=>({seed}));
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={panel:[any("panel",0,se.map(x=>({k:30,c:.95,...x}))),any("panel",1,se.map(x=>({k:1,c:.05,a:.1,...x}))),any("panel",2,se.map(x=>({k:1,c:.05,a:.1,...x})))],ripple:[any("ripple",0,se.map(x=>({r:1,...x}))),any("ripple",1,se.map(x=>({k:4,...x}))),any("ripple",2,N(1,40).map(c=>({c})))],night:[any("night",0,[{f:8,h:3,m:0,b:1}]),any("night",1,[{f:0,h:2}]),any("night",2,[{f:9,m:300}])],storm:[any("storm",0,[{n:1}]),any("storm",1,[{l:40,d:20,t:6}]),any("storm",2,[{l:118,t:6}])],pileup:[any("pileup",0,[{n:60,g:.25}]),any("pileup",1,se.map(x=>({n:6,g:.4,...x}))),any("pileup",2,se.map(x=>({n:5,e:.2,g:.2,v:0,...x})))],launch:[any("launch",0,se.map(x=>({v:8,n:2,l:0,...x}))),any("launch",1,[{v:0,n:4,b:1}]),any("launch",2,se.map(x=>({v:4,n:2,l:0,b:1,t:1,...x})))]};
o.la=[];for(const a of [[6,0,1,0,0],[8,2,3,0,0],[5,3,1,1,0],[5,3,1,1,1]]){const v=S.launch(...a,4);o.la.push([a,v.E,v.R,v.trained,v.refused,v.D.map(d=>[d.X,d.T,d.Y])]);}
o.pa=[];for(const a of [[3,.3,.25],[1,.3,.1],[12,.5,.5]]){const v=S.panel(...a,3,60000);o.pa.push([a,v.agree,v.quarrel/60000,v.out/v.nb]);}o.pp=(()=>{const v=S.panel(3,.3,.25,5);return [v.P,v.m,v.both,v.out,v.nb,v.quarrel];})();
o.ri=[];for(const a of [[40,2,5,0],[64,3,9,1],[8,1,3,0],[48,4,1,1]]){const v=S.ripple(...a,6);o.ri.push([a,v.U.map(s=>[...s]),v.hit,v.avg,v.worst,v.arrows,Array.from(v.D),v.g]);}
o.ni=[];for(let f=0;f<=9;f++)for(const h of [1,2,3])for(const b of [0,1]){const v=S.night(f,60,h,b);o.ni.push([f,h,b,v.A,v.B,v.ready,v.twice,v.broke,v.again]);}o.st=S.STEPS;
o.so=[];for(const a of [[90,10,0,0,0],[90,10,5,0,0],[90,10,5,1,0],[90,10,5,0,1],[90,10,5,1,1],[90,1,5,0,0],[60,6,2,1,0]]){const v=S.storm(...a);o.so.push([a,v.came,v.good,v.ok,v.most]);}
o.ta=[];for(const a of [[12,3,.05],[60,15,.1],[5,1,.2],[60,30,.5],[10,4,0]])o.ta.push([a,S.tail(...a)]);o.pi=[];for(const a of [[12,.05,.2,1],[60,.1,.1,0],[30,0,.3,1]]){const v=S.pileup(...a,4);o.pi.push([a,v.B,v.R,v.D,v.k,v.calls,v.wrong,v.fa,v.miss]);}
o.pm=(()=>{let a=0,b=0;const M=4000;for(let s=1;s<=M;s++){const v=S.pileup(10,.1,.3,1,s);a+=!v.hit;b+=v.wrong/20;}const v=S.pileup(10,.1,.3,1);return [a/M,b/M,v.miss,v.fa];})();
for(const k in T){let w=0;for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.press=[];for(const k in T)for(const x of [{},{l:30},{l:60},{f:0},{n:20},{k:4}]){const a=P(k,x);if(!Object.keys(x).every(q=>T[k].ctl.concat(T[k].ck||[]).some(c=>c[0]===q)))continue;if(k==="storm"&&x.n)continue;const r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,x,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}],ex=[{}];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));for(const b of ex)for(const c of ex)V.push({...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-q runs",False); return
    o=json.loads(p.stdout); ok("q: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("q: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    r=np.random.default_rng(5); M=400000
    for (k,c,a),agree,qu,out in o["pa"]:
        m=r.standard_normal(M); s=[c**.5*m+((1-c)/k)**.5*r.standard_normal(M) for _ in (0,1)]; A,B=[x>=np.quantile(x,1-a) for x in s]; top=m>=np.quantile(m,.94); ok(f"panel {k} {c} {a}",abs((A&B).sum()/A.sum()-agree)<.015 and abs((A^B).mean()-qu)<.006 and abs((~A)[top].mean()-out)<.02,((A&B).sum()/A.sum(),agree))
    P,m,both,out,nb,qu=o["pp"]; A={i for i in sorted(range(166),key=lambda i:-P[i]["x"])[:m]}; B={i for i in sorted(range(166),key=lambda i:-P[i]["y"])[:m]}; Q=set(sorted(range(166),key=lambda i:-P[i]["q"])[:nb]); ok("panel: counted again",len(A&B)==both and len(A^B)==qu and len(Q-A)==out)
    for (n,k,c,rooms),U,hit,avg,worst,arrows,D,g in o["ri"]:
        M_=np.zeros((n,n),int)
        for i,s in enumerate(U): M_[i,s]=1
        X=np.eye(n,dtype=int)
        for _ in range(n): X=((X+X@M_)>0).astype(int)
        w=X.sum(0)-1; ok(f"ripple {n} {k} {rooms}",w[c-1]==hit and abs(w.mean()-avg)<1e-9 and w.max()==worst and M_.sum()==arrows and [d>=0 for d in D]==[bool(v) for v in X[:,c-1]])
        if rooms: ok(f"ripple {n}: from outside only to the counter",all(j%g==i%g or (j<g and j%g<i%g) for i,s in enumerate(U) for j in s) and all(j<i or j<g for i,s in enumerate(U) for j in s))
    S={i+1:(m,need) for i,(_,m,need) in enumerate(o["st"])}
    for f,h,b,A,B,ready,twice,broke,again in o["ni"]:
        L=A if not f else B; e={k:x for k,_,x,*_ in L}; st={k:a for k,a,*_ in L}; done={k for k,_,_,w in A if w=="ok"} if f and b else set()
        ok(f"night {f} {h} {b}",set(e)==set(range(1,10))-done and all(e[k]-st[k]==S[k][0] and all(n in done or e[n]<=st[k] for n in S[k][1]) for k in e) and max(e.values())==ready and all(sum(st[j]<=st[k]<e[j] for j in e)<=h for k in e))
        if f: ok(f"night {f} {h} {b}: what is lost",again==broke+60 and twice==(0 if b else sum(S[k][0] for k,_,_,w in A if w=="ok")) and min(st.values())>=again)
    ok("night: one and two hands",[x[5] for x in o["ni"] if x[0]==0 and not x[2]]==[305,225,225])
    def storm(load,down,tries,slow,no,T=160):   # each request on its own, in groups of one hundredth
        z=100; Q=[]; L={}; C=[]; G=[]
        def later(t,k,n):
            if k>=tries: return
            if not slow: L.setdefault(t+1,[]).append((k+1,n)); return
            w=2**k; W=range(math.ceil(w/2),int(1.5*w)+1)
            for i in W: L.setdefault(t+1+i,[]).append((k+1,n/len(W)))
        for t in range(T):
            new=[(0,load)]+L.pop(t,[]); C.append(sum(n for _,n in new)); d={}
            for k,n in new: d[k]=d.get(k,0)+n
            for k in sorted(d):
                n=d[k]; free=max(0,200-sum(x[2] for x in Q)) if no else 1e12; a=min(n,free)
                if a>0: Q.append([t,k,a])
                if n>a: later(t,k,n-a)
            left=0 if 20<=t<20+down else 120; g=0
            while left>1e-9 and Q: x=min(left,Q[0][2]); g+=x if t-Q[0][0]<2 else 0; Q[0][2]-=x; left-=x; Q=Q if Q[0][2]>1e-9 else Q[1:]
            G.append(g); [later(t,k,n) for a,k,n in Q if a==t-1]
        return C,G
    for a,C,G,okk,most in o["so"]: c,g=storm(*a); ok(f"storm {a}",np.allclose(c,C,atol=1e-4) and np.allclose(g,G,atol=1e-4) and abs(max(c)-most)<1e-4,(max(c),most))
    E={tuple(x[0]):x[3] for x in o["so"]}; ok("storm: as in the lesson",E[90,10,5,0,0] is None and E[90,10,5,1,0] is None and 20<=E[90,10,0,0,0]<=30 and E[90,10,5,0,1]<=5 and E[90,10,5,1,1]<=5 and E[90,1,5,0,0] is not None,str(E))
    for (n,k,p_),v in o["ta"]: ok(f"tail {n} {k}",abs(v-sum(math.comb(n,i)*p_**i*(1-p_)**(n-i) for i in range(k,n+1)))<1e-9)
    for (n,e,g,v),B,R_,D,k,calls,wrong,fa,miss in o["pi"]: X=(np.array(R_)!=np.array(B)).sum(0); ok(f"pileup {n} {e}",X.tolist()==D and k==max(1,math.ceil(g*n-1e-9)) and [bool(x>=k) for x in X]==calls and wrong==sum(c for i,c in enumerate(calls) if i!=10))
    a,b,miss,fa=o["pm"]; ok("pileup: the chances are right",abs(a-miss)<.025 and abs(b-fa)<.006,o["pm"])
    for (v,n,l,b,t_),E,R_,tr,ref,D in o["la"]:
        X=np.array([d[0] for d in D]); T_=np.array([d[1] for d in D]); Y=np.array([d[2] for d in D]); m=None; ok(f"launch {v} {n} {b}{t_}: the world",abs(np.polyfit(X[40:].ravel(),T_[40:].ravel(),1)[0]-(4+.016*v*45.5))<.35 and np.array_equal(np.flatnonzero((Y!=T_).any(1)),[30] if b else []))
        good=True; rel=dict(R_)
        for w in range(52):
            if m is not None: good&=abs(abs(np.polyval(m,X[w])-T_[w]).mean()-E[w])<1e-6
            if n and (w+1)%n==0 and w-l-3>=0:
                S=[s for s in range(w-l-3,w-l+1)]
                if t_: g=np.median(Y[max(0,w-l-8):w-l+1].mean(1)); S=[s for s in S if g/2<Y[s].mean()<2*g] if w-l>=8 else S
                q=np.polyfit(X[S].ravel(),Y[S].ravel(),1)
                if rel[w]: m=q
                if t_ and w-l>=8 and m is not None: good&=not (rel[w]==0 and abs(np.polyval(q,X[S[-1]])-Y[S[-1]]).mean()<abs(np.polyval(m,X[S[-1]])-Y[S[-1]]).mean()-1e-9)
        ok(f"launch {v} {n} {b}{t_}: each week calculated again",good and tr==sum(r for _,r in R_) and tr+ref==len(R_)==(52//n if n else 0))
    ok("q is fast enough",max(o["ms"].values())<400,o["ms"]); ok("q: every button changes the readings",all(b for *_,b in o["press"]),o["press"]); ok("q: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"q: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:500])
    run(ok); print(B)
