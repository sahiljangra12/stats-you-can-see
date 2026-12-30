"""The calculations inside the experiments of sims-p.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-p.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE15,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i),se=N(1,12).map(seed=>({seed}));
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={quartile:[any("quartile",0,[{n:60,p:.5},{n:59,p:.5}]),any("quartile",1,[{n:8,p:.9,o:200},{n:10,p:.95,o:200}]),any("quartile",2,[{n:9,p:.5}])],shelf:[any("shelf",0,[{c:3,k:1}]),any("shelf",1,[{c:1,r:32}]),any("shelf",2,[{c:16,r:4,k:1}])],queue:[any("queue",0,se.map(x=>({l:80,m:200,s:20,...x})).concat(se.map(x=>({l:100,m:160,s:20,...x})))),any("queue",1,se.map(x=>({l:19,m:100,s:2,...x})).concat(se.map(x=>({l:9,m:200,s:2,...x})))),any("queue",2,[{l:1,m:20,s:20}])],market:[any("market",0,se.map(x=>({k:300,...x}))),any("market",1,se.map(x=>({k:60,...x}))),any("market",2,se.map(x=>({k:100,d:500,s:1,...x})))],meeting:[any("meeting",0,[{n:25,p:.7,w:1}]),any("meeting",1,[{p:.55,f:1}]),any("meeting",2,[{n:25,f:1}])]};
o.qu=[];for(const [n,p,x] of [[8,.25,20],[9,.5,0],[10,.9,100],[60,.35,0],[3,.05,50],[3,.95,50],[20,.25,0]]){const v=S.quartile(n,p,x,3);o.qu.push([n,p,v.X,v.V]);}
o.sh=[];for(const a of [[2,32,0,0],[2,32,1,0],[16,1,1,0],[5,7,0,1],[5,7,1,0],[5,7,1,1]]){const v=S.shelf(...a,2);o.sh.push([a,Array.from(v.need),Array.from(v.read),v.got,v.waste,v.jumps]);}
o.qe=[];for(const a of [[5,100,1],[16,100,2],[72,100,8]]){const v=S.queue(...a,4,200000);o.qe.push([a,v.busy,v.mean,v.bad]);}o.qs=(()=>{const v=S.queue(30,100,2,4,1500);return [v.busy,v.L[1499]];})();
o.mk=[];for(const a of [[5,100,0],[50,250,1]]){const v=S.market(...a,3);o.mk.push([a,v.P.map(p=>p.c),v.b,v.one,v.two,v.t,v.avg]);}o.sk=(()=>{let a=0;for(let s=1;s<=60;s++)a+=S.market(1,250,1,s).one/60;return a;})();
o.me=[];for(const a of [[9,.65,.5,1],[25,.65,1,1],[3,.8,.3,1]]){const v=S.meeting(...a,3,60000);o.me.push([a,v.good,v.first,v.uni,v.uw]);}o.mf=(()=>{const v=S.meeting(9,.65,1,0,5,60000);return [v.good,v.uni,v.uw,v.R];})();
for(const k in T){let w=0;for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.press=[];for(const k in T)for(const x of [{},{k:1,c:16,r:1},{n:20},{s:3},{k:100}]){const a=P(k,x);if(!Object.keys(x).every(q=>T[k].ctl.concat(T[k].ck||[]).some(c=>c[0]===q)))continue;const r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,x,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}],ex=[{}];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));for(const b of ex)for(const c of ex)V.push({...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-p runs",False); return
    o=json.loads(p.stdout); ok("p: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("p: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for n,p_,X,V in o["qu"]: W=[float(np.quantile(X,p_,method=m)) for m in ("linear","weibull","averaged_inverted_cdf","inverted_cdf","median_unbiased")]; ok(f"quartile {n} {p_}",np.allclose(W,V,atol=1e-6),(W,V))
    for (c,r,k,s),need,read,got,waste,jumps in o["sh"]:
        A,B=np.array(need).reshape(32,16),np.array(read).reshape(32,16); f=lambda M:(M.T if k else M).ravel().reshape(-1,8); b=f(A).any(1); ok(f"shelf {c} {r} {k} {s}",A.sum()==c*r and np.array_equal(f(B).all(1),b) and np.array_equal(f(B).any(1),b) and got==8*b.sum() and abs(waste-(1-c*r/got))<1e-12 and jumps==int((np.diff(np.r_[0,b.astype(int)])==1).sum()))
    for (l,m,s),busy,mean,bad in o["qe"]:
        a=l*m/1000; rho=a/s; C=a**s/math.factorial(s)/(1-rho); C/=sum(a**k/math.factorial(k) for k in range(s))+C; w=C*m/(s-a); ok(f"queue {l} {m} {s}: Erlang",abs(busy-rho)<1e-12 and abs(mean/w-1)<.09,(mean,w))
    ok("queue: it grows if too much comes in",o["qs"][0]==1.5 and o["qs"][1]>300,o["qs"])
    for (k,d,s),C,b,one,two,tt,avg in o["mk"]:
        C=np.array(C); G=C[:,1:]/C[:,:-1]-1; F=C[:,d]-1; g=G[b,:d]; ok(f"market {k} {d}",int(F.argmax())==b and abs(F[b]-one)<1e-9 and abs(C[b,-1]/C[b,d]-1-two)<1e-9 and abs(g.mean()/g.std(ddof=1)*d**.5-tt)<1e-6 and abs(F.mean()-avg)<1e-9 and np.allclose(abs(G),abs(G[0])))
    ok("market: 57% right is worth a lot",abs(o["sk"]-(math.exp(250*.14*.00866)-1))<.08,o["sk"])
    for (n,p_,f,w),good,first,uni,uw in o["me"]:
        e=sum(math.comb(n,k)*p_**k*(1-p_)**(n-k) for k in range(n//2+1,n+1)); ok(f"meeting {n} {p_}",abs(good-e)<.006 and good==first and abs(uni-p_**n-(1-p_)**n)<.004 and abs(uw-(1-p_)**n)<.003,(good,e))
    # exact: everybody joins in as soon as the lead is two. The lead walks 0, +-1, +-2 and then stays
    S={0:1.}; pw=0; 
    for j in range(9):
        Z={}
        for l,q in S.items():
            for d,u in ((1,.65),(-1,.35)):
                if abs(l)>=2: u=1. if (d>0)==(l>0) else 0.
                Z[l+d]=Z.get(l+d,0)+q*u
        S=Z
    ok("meeting: exact with joining in",abs(o["mf"][0]-sum(q for l,q in S.items() if l>0))<.006 and abs(o["mf"][1]-.65**2-.35**2)<.006 and abs(o["mf"][2]-.35**2)<.005,(o["mf"][:3],S)); ok("meeting: the row agrees with its mark",all((sum(v[0] for v in l)>4.5)==g for l,g in o["mf"][3]))
    ok("p is fast enough",max(o["ms"].values())<400,o["ms"]); ok("p: every button changes the readings",all(b for *_,b in o["press"]),o["press"]); ok("p: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"p: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:500])
    run(ok); print(B)
