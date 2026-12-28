"""The calculations inside the experiments of sims-f.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-f.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE5,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={machines:[any("machines",0,N(2,60).map(n=>({n}))),any("machines",1,[{m:"multiply",n:60,s:50}]),any("machines",2,[{m:"count",n:40,s:5},{m:"count",n:50,s:5},{m:"count",n:60,s:5}])],downhill:[any("downhill",0,[{e:.5,n:8}]),any("downhill",1,[{k:"valley",e:.5,n:60}]),any("downhill",2,[{k:"two",e:.1,n:60}])],problems:[any("problems",0,[{w:50,l:12}]),any("problems",1,N(0,20).map(w=>({w:w*5}))),any("problems",2,[{w:0,l:12}])],firstdigit:[any("firstdigit",0,[{f:10},{f:15},{f:20}]),any("firstdigit",1,[{d:"height"}]),any("firstdigit",2,N(1,9).map(seed=>({f:100,smart:1,seed})))],bakery:[any("bakery",0,[{g:"model",x:8}]),any("bakery",1,N(-20,0).map(x=>({g:"model",x,r:1.4}))),any("bakery",2,N(0,40).map(x=>({g:"week",x})))]};
o.make=[["add",1,20],["add",30,50],["multiply",40,30],["multiply",60,50],["count",40,5],["count",20,50],["wait",1,10],["wait",20,25]].map(([m,n,s])=>[m,n,s,S.sumup(S.make(m,n,s,7,40000))]);
const R0=S.make("wait",3,20,2,500);o.sum=[R0,S.sumup(R0)];
o.land=[];for(const k in S.LAND)for(const x of [-2.4,.3,1.7])for(const y of [-1.2,.8])o.land.push([k,x,y,S.LAND[k].f(x,y),S.LAND[k].g(x,y)]);
o.roll=[];for(const k of ["bowl","valley"])for(const e of [.02,.2,.5])for(const n of [1,7,30]){const v=S.roll(k,2.4,1.6,e,n);o.roll.push([k,e,n,v.W[v.W.length-1],v.out,v.W.length]);}
o.two=N(-28,28).map(i=>{const v=S.roll("two",i/10,1.6,.05,400);return [i/10,v.W[400][0]];});
o.career=[0,.5,1].map(w=>[1,12].map(l=>{const v=S.career(w,l);return [v.mine,v.best,v.pick,v.first];}));
o.table=[["pop",0,0],["pop",1,0],["pop",1,1],["height",0,0],["two",0,0],["pop",.3,0]].map(([d,f,s])=>{const v=S.table(d,f,s,3);return [d,f,s,v.c,v.k,v.dist];});o.pop=S.POP;o.law=N(1,400).filter(s=>S.table("pop",1,1,s).dist>15.51).length;
o.guess=["mean","week","model"].map(k=>S.guess(k));const T0=S.till("model",0,4);o.D=T0.D;o.till=[];for(const k of ["mean","week","model"])for(const x of [-10,0,8,30])for(const r of [1.4,4]){const v=S.till(k,x,r);o.till.push([k,x,r,v.e,v.out,v.bin,v.top]);}o.err=o.guess.map(G=>G.reduce((a,v,i)=>a+Math.abs(v-T0.D[i]),0)/G.length);o.at=T.bakery.calc(P("bakery",{g:"model"})).at;
o.reads=[];for(const k in T){const V=[{}];(T[k].seg?.o||[]).forEach(([s])=>V.push({[T[k].seg.id]:s}));T[k].ctl.forEach(c=>V.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>V.push({[c[0]]:1}));for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-f runs",False); return
    o=json.loads(p.stdout); ok("f: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("f: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for m,n,s,v in o["make"]:
        q=s/100; M,V=dict(add=(0,n*s*s/3),multiply=(1,(1+q*q/3)**n-1),count=(n*q,n*q*(1-q)),wait=(n/q,n*(1-q)/q/q))[m]; heavy=m=="multiply"; ok(f"machine {m} {n} {s}",abs(v["m"]-M)<6*(V/4e4)**.5+1e-9 and (heavy and V>5 or abs(v["v"]/V-1)<(.6 if heavy else .06)),(v,M,V))
    x,v=o["sum"]; ok("mean, median, spread",np.allclose([v["m"],v["v"],v["med"],v["in2"]],[np.mean(x),np.var(x),np.median(x),np.mean(np.abs(np.array(x)-np.mean(x))<=2*np.std(x))]))
    f=dict(bowl=lambda x,y:x*x+y*y,valley=lambda x,y:.12*x*x+3*y*y,two=lambda x,y:.125*(x*x-4)**2+.35*x+y*y+.72)
    for k,x,y,a,g in o["land"]: h=1e-5; ok(f"landscape {k} {x} {y}",abs(a-f[k](x,y))<1e-9 and np.allclose(g,[(f[k](x+h,y)-f[k](x-h,y))/2/h,(f[k](x,y+h)-f[k](x,y-h))/2/h],atol=1e-6) and a>=-.02,(a,g))
    for k,e,n,q,gone,l in o["roll"]: c=(2,2) if k=="bowl" else (.24,6); w=(2.4*(1-e*c[0])**n,1.6*(1-e*c[1])**n); ok(f"way {k} {e} {n}",(gone and max(map(abs,w))>50) or np.allclose(q,w,atol=1e-9),(q,w))
    a=np.array(o["two"]); r=np.roots([.5,0,-2,.35]).real; ok("two hollows",all(min(abs(b-q) for q in (r.min(),r.max()))<1e-3 for b in a[:,1]) and f["two"](r.min(),0)<f["two"](r.max(),0),r)
    c=o["career"]; m=[[z[0]/z[1] for z in y] for y in c]; ok("both beat one",m[1][0]>max(m[0][0],m[2][0]) and m[1][1]>max(m[0][1],m[2][1]) and m[1][1]>m[1][0] and all(z<=1 for y in m for z in y),m)
    for w,y in zip((0,.5,1),c):
        for z in y: s=[w*np.log(q["V"])+(1-w)*np.log(q["C"]) for q in z[3]]; ok(f"choice {w}",int(np.argmax(s))==z[2])
    import pandas as pd; P=pd.read_csv(R/"data/python/countries_2022.csv").population.dropna(); D=[int(f"{v:e}"[0]) for v in P]; ok("the populations are the real ones",list(map(int,o["pop"]))==D); E=np.log10(1+1/np.arange(1,10))*218
    for d,q,s,n,k,z in o["table"]: ok(f"digits {d} {q} {s}",sum(n)==218 and abs(z-((np.array(n)-E)**2/E).sum())<1e-9 and (q or k==0) and (d!="pop" or q or n==np.bincount(D,minlength=10)[1:].tolist()),(n,z))
    ok("a forger who knows the law looks honest",8<=o["law"]<=36,o["law"])
    D=np.array(o["D"]); G=[np.array(v) for v in o["guess"]]; ok("bakery: 26 weeks, the model errs least",len(D)==182 and o["err"][2]<o["err"][1]<o["err"][0],o["err"]); ok("a week ago",np.array_equal(G[1][7:],D[:-7])); ok("the right surplus",4<=o["at"]<=12,o["at"])
    for k,x,r,e,u,b,top in o["till"]: q=np.maximum(0,np.floor(G[["mean","week","model"].index(k)]+x+.5)); ok(f"till {k} {x} {r}",np.allclose([e,u,b,top],[(r*np.minimum(q,D)-q).mean(),(D>q).mean(),np.maximum(0,q-D).mean(),((r-1)*D).mean()]),(e,u,b))
    for k,v,r,w in o["reads"]: ok(f"f: {k} {v} reads well",not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null","–")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:300])
    run(ok); print(B)
