"""The calculations inside the experiments of sims-k.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,collections,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-k.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE10,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={pull:[any("pull",0,N(0,13).map(k=>({k}))),any("pull",1,[{k:13}]),any("pull",2,[{k:0,n:41,s:.2}])],twin:[any("twin",0,N(1,20).map(seed=>({m:"twin",l:.4,n:600,seed}))),any("twin",1,[{m:"twin",s:3,l:.1}]),any("twin",2,N(1,20).map(seed=>({m:"twin",l:.3,n:600,h:1,seed})))],growth:[any("growth",0,[{a:"sq",n:9}]),any("growth",1,[{a:"two",n:4}]),any("growth",2,[{n:8,s:11}])],umbrella:[any("umbrella",0,N(1,6).map(seed=>({e:4,k:1,seed}))),any("umbrella",1,[{k:0,n:5000},{k:0,n:4000},{k:0,n:3000}]),any("umbrella",2,N(1,8).map(seed=>({e:3,f:1,n:5000,seed})))],puzzle:[any("puzzle",0,[{d:20,w:1}]),any("puzzle",1,[{d:28}]),any("puzzle",2,N(1,20).map(seed=>({d:22,w:4,seed})))]};
o.pull=[];for(const [k,n,s] of [[0,15,.5],[5,15,.5],[9,41,1],[13,11,.1],[3,20,.3]]){const v=S.pull(k,n,s,2),h=S.hat(n,S.PR[k]);o.pull.push([S.PR[k],n,s,v.b,v.v,v.best,v.own,v.Y,h.H,v.F[0],v.F]);}
o.twin=[];for(const a of [["all",2,3,240,0],["twin",2,3,240,0],["twin",2,.3,600,0],["twin",0,1,120,1],["twin",3,.2,300,1]])for(let s=1;s<=3;s++){const v=S.twin(...a,s);o.twin.push([a,v.P.map(p=>[p.a,p.d,p.t?1:0,p.y]),v.used,v.ok?v.eff:null,v.ok?v.bal:null]);}
o.tm=[["all",0],["twin",0],["twin",1]].map(([m,h])=>{let e=0;for(let s=1;s<=60;s++)e+=S.twin(m,2,.5,600,h,s).eff/60;return e;});
o.lg=[];for(const a of Object.keys(S.ALG))for(const n of S.NG)o.lg.push([a,n,S.lg(a,n)]);o.most=[];for(const a of ["nlog","sq","two","fac"])for(const c of [6,9,12])o.most.push([a,c,S.most(a,c)]);
o.time=[[-9,S.time(-9)],[Math.log10(.02),S.time(Math.log10(.02))],[Math.log10(1000),S.time(3)],[Math.log10(3.15576e7*37),S.time(Math.log10(3.15576e7*37))],[30,S.time(30)]];
o.umb=[];for(const a of [[1,1,5000,0,5],[2.6,1,5000,0,5],[2.6,1,5000,1,5],[1,0,5000,0,5],[4,2,3000,0,10]]){const m=[0,0,0,0,0];for(let s=1;s<=20;s++){const v=S.umbrella(...a,s);[v.ri,v.br,v.co,v.gap,v.base].forEach((x,i)=>m[i]+=x/20);}o.umb.push([a,m]);}
const {FAR,LAY}=S.dist();o.lay=LAY.map(l=>l.length);o.far=LAY.map(l=>l.slice(0,4).map(s=>s.join("")));o.idx=new Set(LAY.flat().map(S.idx)).size;
o.puz=[];for(const d of [1,8,16,24,31])for(const w of [0,.5,1,2,5])for(let s=1;s<=3;s++){const v=S.puzzle(d,w,s);o.puz.push([d,w,v.s.join(""),v.moves,v.seen,v.h0,v.hist.reduce((a,b)=>a+b,0)]);}
const t0=performance.now();S.puzzle(31,0,2);o.ms=performance.now()-t0;const t1=performance.now();S.twin("twin",2,1,600,0,2);S.pull(5,41,.5,2);o.ms2=performance.now()-t1;
o.press=[];for(const k in T){const a=P(k),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}];const sg=(T[k].seg?.o||[]).map(([s])=>({[T[k].seg.id]:s})),ex=[];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));ex.push({});for(const a of sg.length?sg:[{}])for(const b of ex)for(const c of ex)V.push({...a,...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-k runs",False); return
    o=json.loads(p.stdout); ok("k: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("k: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    X10=lambda v:np.vander(v,10,increasing=True); N=np.linspace(-1,1,41)
    def hat(n,s,at): A=X10(np.linspace(-1,1,n)); D=s*np.eye(10); D[0,0]=0; return X10(at)@np.linalg.solve(A.T@A+D,A.T)
    def bv(n,s,sd): H=hat(n,s,N); x=np.linspace(-1,1,n); return ((H@np.sin(3*x)-np.sin(3*N))**2).mean(),sd*sd*(H**2).sum(1).mean()
    for s,n,sd,b,v,best,own,Y,H,F0,F in o["pull"]:
        B,V=bv(n,s,sd); Y=np.array(Y); ok(f"pull {s} {n}: matrix",np.allclose(hat(n,s,N),H,atol=1e-6)); ok(f"pull {s} {n}: bias and scatter",abs(B-b)<1e-7 and abs(V-v)<1e-7,(B,b,V,v)); ok("pull: the best price",abs(min(sum(bv(n,q,sd)) for q in(0,1e-4,3e-4,1e-3,3e-3,.01,.03,.1,.3,1,3,10,30,100))-best)<1e-7); ok("pull: own error",abs(((hat(n,s,np.linspace(-1,1,n))@Y-Y)**2).mean()-own)<1e-7); ok("pull: the curve",np.allclose(hat(n,s,N)@Y,F0,atol=1e-6)); ok("pull: thirty studies scatter as calculated",abs(np.array(F).var(0,ddof=1).mean()/v-1)<.8,(np.array(F).var(0,ddof=1).mean(),v))
    for (m,sel,lim,n,h),P,used,eff,bal in o["twin"]:
        P=np.array(P); T,C=P[P[:,2]==1],P[P[:,2]==0]
        if m=="twin": D=np.hypot(*(T[:,None,:2]-C[None,:,:2]).transpose(2,0,1)); j=D.argmin(1); k=D.min(1)<=lim; U,V=T[k],C[j[k]]
        else: U,V=T,C
        ok(f"twin {m} {sel} {lim}",used==len(U) and (eff is None or abs(U[:,3].mean()-V[:,3].mean()-eff)<1e-9 and abs(max(abs(U[:,i].mean()-V[:,i].mean()) for i in(0,1))-bal)<1e-9),(used,len(U),eff))
    ok("twin: plain is wrong, twins are nearly right, hidden is wrong",o["tm"][0]<2 and abs(o["tm"][1]-5)<.45 and o["tm"][2]<3.5,o["tm"])
    for a,n,v in o["lg"]: n=int(n); e=dict(log=lambda:math.log10(math.log2(n)),lin=lambda:math.log10(n),nlog=lambda:math.log10(n*math.log2(n)),sq=lambda:2*math.log10(n),two=lambda:n*math.log10(2),fac=lambda:math.lgamma(n+1)/math.log(10))[a](); ok(f"growth {a} {n}",abs(v-e)<=1e-4*max(1,abs(e)),(v,e))
    for a,c,v in o["most"]: f=dict(nlog=lambda n:n*math.log2(n),sq=lambda n:n*n,two=lambda n:2.**n,fac=lambda n:float(math.factorial(int(n))))[a]; ok(f"growth: most {a} {c}",f(v)<=10**c*(1+1e-9)<f(v+1)*(1+1e-6) if a in("two","fac") else abs(f(v)/10**c-1)<1e-6,v)
    ok("growth: words for times",[x for _,x in o["time"]]==["at once","20 thousandths of a second","17 minutes","37 years","10¹² ages of the universe"],o["time"])
    r=np.random.default_rng(3); z=r.normal(size=1_000_000)
    for (e,k,n,fix,w),(ri,br,co,gap,base) in o["umb"]:
        x=-.5+k*z; q=1/(1+np.exp(-x)); y=r.random(z.size)<q; p=q if fix else 1/(1+np.exp(.5-e*k*z)); ok(f"umbrella {e} {k} {fix}",abs(((p>.5)==y).mean()-ri)<.012 and abs(((p-y)**2).mean()-br)<.008 and abs(np.where(p>1/w,1,w*y).mean()-co)<.03 and abs(y.mean()-base)<.01,(ri,br,co,base,((p>.5)==y).mean(),((p-y)**2).mean(),np.where(p>1/w,1,w*y).mean())); b=np.minimum((p*10).astype(int),9); g=sum(abs((p[b==i]-y[b==i]).sum()) for i in range(10))/z.size; ok("umbrella: gap",g-.005<gap<g+.03,(gap,g))
    G="123456780"; far={G:0}; Q=collections.deque([G])
    while Q:
        s=Q.popleft(); i=s.index("0")
        for j in [i-3]*(i>2)+[i+3]*(i<6)+[i-1]*(i%3>0)+[i+1]*(i%3<2):
            t_=list(s); t_[i],t_[j]=t_[j],t_[i]; t_="".join(t_)
            if t_ not in far: far[t_]=far[s]+1; Q.append(t_)
    cn=collections.Counter(far.values()); ok("puzzle: positions in each layer",[cn[d] for d in range(32)]==o["lay"] and sum(o["lay"])==181440==o["idx"],o["lay"]); ok("puzzle: distances",all(far[s]==d for d,l in enumerate(o["far"]) for s in l)); cum=np.cumsum([cn[d] for d in range(32)])
    for d,w,s,mv,seen,h0,tot in o["puz"]:
        man=sum(abs(i%3-(int(c)-1)%3)+abs(i//3-(int(c)-1)//3) for i,c in enumerate(s) if c!="0"); ok(f"puzzle {d} {w}",far[s]==d and h0==man<=d and mv>=d and (mv-d)%2==0 and (w>1 or mv==d) and mv<=max(1,w)*d and tot>=seen and seen<=181440,(far[s],mv,seen,h0,tot))
        if w==0: ok(f"puzzle blind {d}",d<seen<=181440,(seen,cum[d]))
    ok("puzzle is fast enough",o["ms"]<2500 and o["ms2"]<400,(o["ms"],o["ms2"]))
    ok("k: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("k: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"k: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
