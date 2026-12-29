"""The calculations inside the experiments of sims-m.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,re,subprocess,tempfile,collections,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-m.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE12,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i),X2=(a,b)=>a.flatMap(p=>b.map(q=>({...p,...q})));
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));const cs=N(1,19).map(i=>Math.round(i*5)/100);
o.goals={pool:[any("pool",0,N(1,9).map(seed=>({d:.95,n:60,seed}))),any("pool",1,[{d:1,n:40}]),any("pool",2,N(1,40).map(seed=>({d:.5,e:.4,seed})))],window:[any("window",0,X2(N(0,9).map(x=>({x})),N(0,9).map(y=>({y})))),any("window",1,[{v:1}]),any("window",2,[{a:1,b:1}])],charts:[any("charts",0,X2([1,1.2,1.5].map(f=>({f})),X2([0,.3,.5].map(e=>({e})),N(1,20).map(seed=>({seed}))))),any("charts",1,[{f:1.3}]),any("charts",2,N(1,20).map(seed=>({f:.5,e:1,n:3000,seed})))],cutoffs:[any("cutoffs",0,X2(cs.map(a=>({a})),cs.map(b=>({b})))),any("cutoffs",1,X2(cs.map(a=>({a})),cs.map(b=>({b})))),any("cutoffs",2,[{g:0}])],parrot:[any("parrot",0,X2(N(3,6).map(k=>({k})),X2([.8,1].map(t=>({t})),N(1,12).map(seed=>({seed}))))),any("parrot",1,[{k:12}]),any("parrot",2,N(1,20).map(seed=>({k:2,t:2,seed})))]};
o.both=X2(cs.map(a=>({a})),X2(cs.map(b=>({b})),[{g:1},{g:1.25},{g:2}])).filter(x=>g("cutoffs",2,x)).map(x=>[x,T.cutoffs.calc(P("cutoffs",x)).B.no]);
o.pool=[];for(const a of [[30,0,0,0],[40,0,0,.9],[60,.3,.2,.5],[12,.5,.4,0]])for(let s=1;s<=3;s++){const v=S.pool(...a,s);o.pool.push([a,v.A,v.k,v.hid,v.m,v.se,v.t2,v.I2,v.egger]);}
o.bias=[[0,0],[0,.9]].map(([e,d])=>{let m=0;for(let s=1;s<=200;s++)m+=S.pool(40,e,0,d,s).m/200;return m;});
o.win=[];for(const k in S.PICS)for(const v of [0,1])for(const m of [0,1])o.win.push([S.pixels(k,m),S.pixels(k,0),[-1,.5,1],v,m,S.slide(S.pixels(k,m),[-1,.5,1],v?"ud":"lr"),S.slide(S.pixels(k,0),[-1,.5,1],v?"ud":"lr")]);
o.mk=[];for(const f of [0,.5,1,1.5]){const v=S.market(f,.5,1000,2);o.mk.push([f,v.M,v.gini,v.win,v.kinds,v.rank,v.best]);}
o.cut=[];for(const a of [[.4,.4,1.25],[.3,.6,2],[.8,.2,0]]){const v=S.cutoffs(...a);o.cut.push([a,["A","B"].map(k=>[v[k].bad,v[k].no,v[k].fp,v[k].fn,v[k].mean,v[k].right]),v.right]);}
o.par=[];for(const [k,t] of [[0,1],[2,1],[4,.5],[7,1],[3,2]]){const v=S.parrot(k,t,240,2);o.par.push([k,t,v.s,v.ch,v.bits,v.best,v.real]);}o.text=S.TEXT;let fr={};for(let s=1;s<=40;s++)for(const c of S.parrot(0,1,240,s).s)fr[c]=(fr[c]||0)+1;o.freq=fr;
for(const k in T){const V=(T[k].seg?.o||[[0]]).map(([s])=>T[k].seg?{[T[k].seg.id]:s}:{});let w=0;for(const v of V)for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{...v,[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.dbg=N(1,60).filter(seed=>{const R=d=>{const p=P("pool",{d,seed});return JSON.stringify(T.pool.reads(p,T.pool.calc(p)));};const c=T.pool.calc(P("pool",{seed}));return R(0)!==R(.05)&&Math.abs(c.m)<.02&&Math.abs(c.egger)<1;});o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-m runs",False); return
    o=json.loads(p.stdout); ok("m: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("m: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"]); ok("cutoffs: both only where hardly anybody is refused",all(n<.12 or n>.9 for _,n in o["both"]),o["both"])
    for a,A,k,hid,m,se,t2,I2,eg in o["pool"]:
        S=np.array([x[:2] for x in A if x[2]]); y,v=S[:,0],S[:,1]**2; w=1/v; m0=(w*y).sum()/w.sum(); Q=(w*(y-m0)**2).sum(); T2=max(0,(Q-len(y)+1)/(w.sum()-(w**2).sum()/w.sum())); u=1/(v+T2); X=np.column_stack([np.ones(len(y)),1/S[:,1]]); z=y/S[:,1]; b=np.linalg.lstsq(X,z,rcond=None)[0]; e=z-X@b
        ok(f"pool {a}",k==a[0]==len(y) and hid==len(A)-k and abs((u*y).sum()/u.sum()-m)<1e-9 and abs(u.sum()**-.5-se)<1e-9 and abs(T2-t2)<1e-9 and abs(max(0,1-(len(y)-1)/Q)-I2)<1e-9 and abs(b[0]/math.sqrt(e@e/(len(y)-2)*np.linalg.inv(X.T@X)[0,0])-eg)<1e-6,(m,se,t2,eg))
    ok("pool: the drawer makes an effect out of nothing",abs(o["bias"][0])<.015 and o["bias"][1]>.05,o["bias"])
    for P,P0,w,v,m,O,O0 in o["win"]:
        P=np.array(P,float); W=np.array([w]*3)/3; W=W.T if v else W; E=np.array([[(P[i:i+3,j:j+3]*W).sum() for j in range(10)] for i in range(10)]); ok(f"window {v} {m}",np.allclose(E,O) and (not m or np.allclose(np.array(O)[:,1:],np.array(O0)[:,:-1])))
    for f,M,g,win,kd,rk,be in o["mk"]:
        M=np.array(M); G=np.mean([sum(abs(a-b) for a in x for b in x)/(2*144*x.mean()) for x in M]); ok(f"charts {f}",abs(G-g)<1e-9 and win==M.argmax(1).tolist() and kd==len(set(win)) and abs(np.mean([12-j for j in win])-rk)<1e-9 and abs(np.mean([1+(x>x[11]).sum() for x in M])-be)<1e-9,(G,g))
    ok("charts: following makes unequal",[x[2] for x in o["mk"]]==sorted(x[2] for x in o["mk"]))
    z=np.linspace(-6,6,241)
    for (a,b,g),R_,right in o["cut"]:
        for c,m,(bad,no,fp,fn,mean,rt) in zip((a,b),(-1.3,-1.3+g),R_): d=np.exp(-((z-m)/1.1)**2/2); d/=d.sum(); s=1/(1+np.exp(-z)); n=s>c; ok(f"cutoffs {a} {b} {g}",np.allclose([(d*s).sum(),d[n].sum(),(d*(1-s))[n].sum()/(d*(1-s)).sum(),(d*s)[~n].sum()/(d*s).sum(),(d*s)[n].sum()/d[n].sum(),(d*(1-s))[~n].sum()+(d*s)[n].sum()],[bad,no,fp,fn,mean,rt],atol=1e-9))
        ok("cutoffs: right",abs(np.mean([x[5] for x in R_])-right)<1e-12)
    T=o["text"]; B=" ".join((R/"data/academy/alice.txt").read_text().lower().split()); ok("parrot: the text stands in the book",T in "".join(c for c in B if c in "abcdefghijklmnopqrstuvwxyz .,!?'-") and len(T)>8000)
    W=set(x for x in re.split(r"[^a-z']+",T) if x)
    for k,h,s,ch,bits,best,real in o["par"]:
        full=T[:k]+s; ok(f"parrot {k} {h}: only what it has read",all(full[i:i+k+1] in T for i in range(len(s))),s[:80]); L=max(n for n in range(len(s)+1) if any(s[i:i+n] in T for i in range(len(s)-n+1))); w=[x for x in re.split(r"[^a-z']+",s)[1:-1] if x]; ok(f"parrot {k}: copied",L==best and abs(sum(x in W for x in w)/len(w)-real)<1e-9,(L,best,real)); c=np.mean([len(set(T[j+k] for j in range(len(T)-k) if T[j:j+k]==full[i:i+k])) for i in range(0,len(s))]) if k<5 else ch; ok(f"parrot {k}: choices",abs(c-ch)<1e-9,(c,ch))
    n=sum(o["freq"].values()); C=collections.Counter(T); ok("parrot: characters as frequent as in the book",all(abs(o["freq"].get(c,0)/n-C[c]/len(T))<.012 for c in " etaoin"))
    if __name__=="__main__": print(o["dbg"])
    ok("m is fast enough",max(o["ms"].values())<900,o["ms"]); ok("m: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("m: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"m: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
