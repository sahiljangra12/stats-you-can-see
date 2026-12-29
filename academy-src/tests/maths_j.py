"""The calculations inside the experiments of sims-j.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-j.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng,normCdf} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE9,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={lake:[any("lake",0,N(4,80).map(i=>({g:i*50}))),any("lake",1,[{m:400,n:400}]),any("lake",2,N(1,6).map(seed=>({m:20,n:40,seed})))],curtain:[any("curtain",0,[{w:"strong",n:200}]),any("curtain",1,[{w:"weak",e:3,n:200}]),any("curtain",2,[1,2,3,4].map(seed=>({w:"lot",e:3,n:1000,seed})))],mutants:[any("mutants",0,[{s:1,m:1}]),any("mutants",1,[{a:5,b:6,c:18,d:65,s:1,m:1}]),any("mutants",2,N(1,3).map(seed=>({n:100,seed})))],board:[any("board",0,[{k:400,n:300}]),any("board",1,N(1,4).map(seed=>({h:"best",k:100,n:3000,seed}))),any("board",2,[{k:300,n:1000,s:3}])],blame:[any("blame",0,[{d:20}]),any("blame",1,[{d:20,f:"relu"}]),any("blame",2,[{d:20,f:"relu",w:2,k:10}])]};
o.lake=[];for(const [m,n,G] of [[100,80,600],[400,400,1000],[20,20,300],[250,60,150],[300,390,2500]])for(let s=1;s<=3;s++){const v=S.lake(m,n,G,s);o.lake.push([m,n,G,v.k,v.best,v.lo,v.hi,v.fit]);}
o.kk=N(1,4000).map(s=>S.lake(100,80,600,s).k);o.cov=N(1,1500).map(s=>{const v=S.lake(200,200,600,s);return v.lo<=S.TRUE&&v.hi>=S.TRUE?1:0;});
o.cur=[];for(const [w,e,v,n] of [["lot",3,1,1000],["strong",0,1,1000],["weak",3,2,1000],["strong",2,0,40]])for(let s=1;s<=60;s++){const x=S.curtain(w,e,v,n,s);o.cur.push([w,e,v,n,x.see,x.all,x.on,x.start,x.mt,x.mc,s<3?x.P.map(p=>[p.y0,p.y1,p.t?1:0]):0]);}
o.mut=[];for(const a of [[[3,30,40,70],0,0,0],[[3,30,40,70],1,1,0],[[5,6,18,65],1,1,0],[[5,6,17,64],0,1,0],[[3,30,40,70],0,0,100],[[0,89,17,18],1,0,30]]){const v=S.mutants(...a,3);o.mut.push([v.T.map(([a,s,d])=>[a,s?1:0,d]),v.X.map(r=>r.map(Number)),v.n,v.lines]);}
o.board=[];for(const a of [["best",50,500,0],["mix",50,500,0],["mix",200,500,0],["mix",100,1000,3],["best",20,2000,5]]){let p=0,f=0,k=0;for(let s=1;s<=40;s++){const v=S.board(...a,s);p+=v.pub/40;f+=v.fin/40;k+=v.kept/40;}o.board.push([a,p,f,k]);}
const t0=performance.now();S.board("mix",400,3000,0,2);o.ms=performance.now()-t0;const t1=performance.now();S.lake(400,20,600,2);o.ms2=performance.now()-t1;
o.blame=[];for(const f of ["sigmoid","tanh","relu"])for(const [d,w] of [[2,1],[8,1],[20,.2],[20,3],[12,1.5]]){const v=S.blame(f,d,w,0),u=S.blame(f,d,w,30);o.blame.push([f,d,w,v.B,v.share,v.E0,u.E,u.burst]);}
o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-j runs",False); return
    o=json.loads(p.stdout); ok("j: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("j: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    from scipy.stats import hypergeom
    NN=np.arange(1,12001)
    for m,n,G,k,best,lo,hi,fit in o["lake"]:
        ll=np.where(NN>=m+n-k,hypergeom.logpmf(k,np.maximum(NN,m+n-k),m,n),-np.inf); mx=ll.max(); near=NN[ll>mx-1.92]
        ok(f"lake {m} {n} {k}: top",abs(ll[best-1]-mx)<1e-8,(best,NN[ll.argmax()])); ok(f"lake {m} {n} {k}: range",abs(near[0]-lo)<=1 and abs(near[-1]-hi)<=1,(near[0],near[-1],lo,hi)); ok(f"lake {m} {n} {k}: guess",abs(fit-np.exp(ll[G-1]-mx))<1e-7,(fit,))
    kk=np.array(o["kk"]); H=hypergeom(1200,100,80); ok("lake: the net is fair",abs(kk.mean()-H.mean())<.12 and abs(kk.std()-H.std())<.12,(kk.mean(),kk.std())); ok("lake: the range holds the truth in about 95%",abs(np.mean(o["cov"])-.95)<.02,np.mean(o["cov"]))
    G={}
    for w,e,v,n,see,al,on,st,mt,mc,P in o["cur"]:
        G.setdefault(w+str(e),[]).append((see,al,on,st)); ok("curtain: seen = on the treated + start",abs(see-on-st)<1e-9)
        if P: P=np.array(P); T=P[:,2]==1; ok("curtain: means",T.sum()==n//2 and abs(P[T,1].mean()-mt)<1e-9 and abs(P[~T,0].mean()-mc)<1e-9 and abs((P[:,1]-P[:,0]).mean()-al)<1e-9)
    M={k:np.mean(v,0) for k,v in G.items()}; s=2*.7979*16/20**.5; ok("curtain: the lot is right on average",abs(M["lot3"][0]-3)<.12,M); ok("curtain: the keen",abs(M["strong0"][0]-s)<.15 and abs(M["strong0"][3]-s)<.15,(M,s)); ok("curtain: the office",abs(M["weak3"][0]-(3-s))<.15,(M,s))
    pr=lambda a,s,d,x:( (0 if x!=11 else 1) if (a<=6 if x==0 else a<5 if x==1 else a<6) else (lambda p:p-((2 if x not in(8,9) else -2 if x==8 else 1) if d==(2 if x==7 else 1) else 0))( (9 if x!=6 else 8) if (a>65 if x==5 else a>=65) else (8 if x!=4 else 9) if (((a<=18 if x==2 else a<18) and s) if x==3 else ((a<=18 if x==2 else a<18) or s)) else (12 if x!=10 else 13)))
    for T,X,n,l in o["mut"]:
        W=np.array([[pr(a,s,d,x)!=pr(a,s,d,-1) for a,s,d in T] for x in range(12)]); ok(f"mutants {len(T)}",(W==(np.array(X)==1)).all() and n==W.any(1).sum(),(W.astype(int)-np.array(X)).tolist())
    r=np.random.default_rng(1)
    for (how,K,n,s),p,f,k in o["board"]:
        a=[]
        for _ in range(60):
            q=r.random((K,n+1500))<.5+s/100; u=q[:,:n].mean(1)
            if how=="best": i=u.argmax(); a.append((u[i],q[i,n:].mean(),0))
            else: kp=u>.5; v=(2*q[kp].astype(int)-1).sum(0); h=np.where(v>0,1,np.where(v==0,.5,0)); a.append((h[:n].mean(),h[n:].mean(),kp.sum()))
        A=np.array(a); d=4*np.hypot(A.std(0)/60**.5,A.std(0)/40**.5)+.002; ok(f"board {how} {K} {n} {s}",abs(A[:,0].mean()-p)<d[0] and abs(A[:,1].mean()-f)<d[1] and abs(A[:,2].mean()-k)<max(d[2],.6),(A.mean(0),p,f,k))
    ok("board is fast",o["ms"]<900 and o["ms2"]<300,(o["ms"],o["ms2"]))
    F=dict(sigmoid=lambda z:1/(1+np.exp(-z)),tanh=np.tanh,relu=lambda z:np.maximum(0,z))
    for f,d,w,B,sh,E0,E,burst in o["blame"]:
        def err(W,b): 
            a=1.
            for i in range(d): a=F[f](W[i]*a+b[i])
            return (a-.4)**2
        W=np.full(d,w); num=[]
        if f=="relu": ok(f"blame relu {d} {w}: by hand",np.allclose(B,[2*(w**d-.4)*w**(d-1-i) for i in range(d)],rtol=1e-9)); continue
        for i in range(d): h=1e-5; b=np.zeros(d); b[i]=h; u=err(W,b); b[i]=-h; num.append((u-err(W,b))/(2*h))
        ok(f"blame {f} {d} {w}: against small steps",np.allclose(num,B,rtol=2e-3,atol=1e-8*max(1,np.abs(B).max())),(num,B)); ok(f"blame {f} {d} {w}: share",abs(sh-abs(B[0]/B[-1]))<=1e-9*max(1,sh) and abs(E0-err(W,np.zeros(d)))<=1e-9*max(1,E0)); ok("learning lowers the error or bursts",burst or E<=E0+1e-12,(f,d,w,E0,E,burst))
    ok("j: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("j: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"j: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w]) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
