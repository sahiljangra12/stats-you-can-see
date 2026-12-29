"""The calculations inside the experiments of sims-l.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-l.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE11,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={prey:[any("prey",0,[{f:.4}]),any("prey",1,N(1,6).map(h=>({w:"rough",h}))),any("prey",2,N(0,6).map(h=>({w:"rough",h})))],river:[any("river",0,[{m:.95}]),any("river",1,[{m:.9,n:1000}]),any("river",2,[{m:0}])],threshold:[any("threshold",0,N(1,30).map(seed=>({w:8,n:4000,seed}))),any("threshold",1,[{w:60,j:0,b:12},{w:40,j:0,b:12},{w:20,j:0,b:12}]),any("threshold",2,[{c:1}])],widest:[any("widest",0,N(1,12).map(seed=>({k:"moons",g:.05,seed}))),any("widest",1,[2,3,4].flatMap(c=>N(1,20).map(seed=>({k:"moons",seed,c})))),any("widest",2,N(1,20).map(seed=>({k:"ring",g:1,c:5,seed})))],shadow:[any("shadow",0,N(0,71).flatMap(a=>N(0,18).map(b=>({a:a*5,b:b*5})))),any("shadow",1,N(0,71).flatMap(a=>N(0,18).map(b=>({a:a*5,b:b*5})))),any("shadow",2,[{u:10}])]};
o.prey=[];for(const [f,h,w] of [[0,.05,"good"],[.2,.1,"good"],[.4,.05,"rough"],[.1,.01,"rough"],[.2,.3,"rough"]]){const v=S.prey(f,h,w);o.prey.push([f,h,w,v.P.slice(0,60),v.fish,v.shark,Number.isFinite(v.grow)?v.grow:null,v.lost]);}
o.river=[];for(const [m,n] of [[0,100],[.5,100],[.8,300],[.9,1000],[.95,50]]){const v=S.river(m,n,3,2000);o.river.push([m,n,v.X,v.r1,v.worth,v.naive,v.honest]);}
o.th=[];for(const a of [[30,2000,3,8,0],[8,4000,3,8,0],[15,2000,0,12,0],[10,3000,5,0,1]])for(let s=1;s<=3;s++){const v=S.threshold(...a,s);o.th.push([a,v.P,v.est,v.se,v.used,v.lo,v.hi]);}
o.thm=[[8,3,8,0],[60,3,12,0],[10,3,0,1]].map(([w,j,b,c])=>{let e=0;for(let s=1;s<=80;s++)e+=S.threshold(w,4000,j,b,c,s).est/80;return e;});
o.svm=[];for(const [k,w,c,g] of [["two","flat",2,1],["ring","bent",2,1],["moons","bent",2,.5],["moons","bent",4,.5],["moons","flat",1,1],["moons","bent",3,.05]]){const v=S.widest(k,w,c,g,2);o.svm.push([k,w,S.COST[c],g,v.X,v.y,[...v.m.a],v.m.b,v.learned,v.m.width]);}
o.sh=[];for(const [a,b,u,s] of [[50,15,1,0],[200,70,5,0],[10,40,5,1],[355,90,.1,0]]){const v=S.shadow(a,b,u,s,4);const w=S.shadow(v.to[0],v.to[1],u,s,4);o.sh.push([a,b,u,s,v.Z,v.Q,v.keep,v.best,w.keep,v.g,v.hit]);}
const t0=performance.now();for(const k in T){const V=(T[k].seg?.o||[[0]]).map(([s])=>T[k].seg?{[T[k].seg.id]:s}:{});let w=0;for(const v of V)for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{...v,[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
{const a=P("shadow");T.shadow.press(a);const v=T.shadow.calc(a);o.bestpress=v.best-v.keep;}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-l runs",False); return
    o=json.loads(p.stdout); ok("l: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("l: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for f,h,w,P,fish,shark,grow,lost in o["prey"]:
        D=lambda v:np.array([v[0]*(1-f)-.1*v[0]*v[1],.02*v[0]*v[1]-v[1]*(.6+f)]); v=np.array([50.,15]); S=[v]
        for i in range(round(100/h)):
            if w=="rough": v=v+h*D(v)
            else: a=D(v); b=D(v+h/2*a); c=D(v+h/2*b); d=D(v+h*c); v=v+h/6*(a+2*b+2*c+d)
            if not((v>1e-9).all() and (v<1e5).all()): break
            S.append(v)
        S=np.array(S); k=max(1,math.floor(.05/h+.5)); ok(f"prey {f} {h} {w}: path",np.allclose(S[::k][:60],np.array(P)[:len(S[::k][:60])],rtol=1e-6))
        if not lost: ok("prey: means",abs(S[1:,0].mean()-fish)<1e-6*fish and abs(S[1:,1].mean()-shark)<1e-6*shark)
        if w=="good": ok("prey: Volterra",abs(fish-(.6+f)/.02)<3 and abs(shark-(1-f)/.1)<.5 and abs(grow-1)<.01,(fish,shark,grow))
    for m,n,X,r1,worth,nv,hn in o["river"]:
        X=np.array(X); z=X-X.mean(); ok(f"river {m} {n}",abs((z[1:]*z[:-1]).sum()/(z@z)-r1)<1e-9 and abs(worth-n*(1-m)/(1+m))<1e-9)
        s=(n+2*sum((n-k)*m**k for k in range(1,n)))/n/n; e=lambda c:math.erfc(c/math.sqrt(2*s)); ok(f"river {m} {n}: how often wrong",abs(e(1.96/n**.5)-nv)<.045 and abs(e(1.96/worth**.5)-hn)<.03,(e(1.96/n**.5),nv,e(1.96/worth**.5),hn))
    for (wd,n,j,b,c),P,est,se,used,lo,hi in o["th"]:
        P=np.array(P); s=abs(P[:,0]-60)<wd; x,t=P[s,0]-60,P[s,0]>=60; A=np.column_stack([np.ones(s.sum()),t,x,x*t]); y=P[s,1]; w=np.linalg.lstsq(A,y,rcond=None)[0]; e=y-A@w; ok(f"threshold {wd} {n}",abs(w[1]-est)<1e-6 and abs(math.sqrt(e@e/(s.sum()-4)*np.linalg.inv(A.T@A)[1,1])-se)<1e-6 and used==s.sum() and lo==((P[:,0]>=57)&(P[:,0]<60)).sum() and hi==((P[:,0]>=60)&(P[:,0]<63)).sum(),(w[1],est,se))
    ok("threshold: near the line right, far away and with lifting wrong",abs(o["thm"][0]-3)<.35 and abs(o["thm"][1]-3)>.8 and o["thm"][2]>3.6,o["thm"])
    for k,w,C,g,X,y,a,b,learned,width in o["svm"]:
        X,y,a=map(np.array,(X,y,a)); K=X@X.T if w=="flat" else np.exp(-((X[:,None]-X[None])**2).sum(2)/2/g/g); f=K@(a*y)+b; m=y*f; e=1e-3
        ok(f"svm {k} {w} {C}: the conditions for the best street",(a>=-1e-12).all() and (a<=C+1e-9).all() and abs(a@y)<1e-8*max(1,C) and (m[a<1e-6*C]>1-e).all() and (m[a>C*(1-1e-6)]<1+e).all() and (abs(m[(a>1e-6*C)&(a<C*(1-1e-6))]-1)<e).all(),m.min()); ok("svm: right among the learned",abs((m>0).mean()-learned)<1e-9 and abs(width-2/math.sqrt((a*y)@K@(a*y)))<1e-6*width)
    for a,b,u,s,Z,Q,keep,best,top,g,hit in o["sh"]:
        Z,Q,g=np.array(Z),np.array(Q),np.array(g); l=np.linalg.eigvalsh(Z.T@Z/150); ok(f"shadow {a} {b} {u} {s}: best",abs((l[1]+l[2])/l.sum()-best)<1e-9 and abs(top-best)<1e-9 and keep<=best+1e-12,(best,top)); ok("shadow: kept",abs((Q**2).sum()/(Z**2).sum()-keep)<1e-9 and np.allclose(np.linalg.lstsq(Z,Q,rcond=None)[0].T@np.linalg.lstsq(Z,Q,rcond=None)[0],np.eye(2),atol=1e-8))
        c=np.array([Q[g==k].mean(0) for k in range(3)]); ok("shadow: own centre",abs((((Q[:,None]-c[None])**2).sum(2).argmin(1)==g).mean()-hit)<1e-9)
    ok("shadow: the button finds the best one",o["bestpress"]<.005,o["bestpress"]); ok("l is fast enough",max(o["ms"].values())<900,o["ms"])
    ok("l: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("l: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"l: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
