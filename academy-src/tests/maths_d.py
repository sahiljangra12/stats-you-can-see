"""The calculations inside the experiments of sims-d.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile
from itertools import product
from math import comb,perm
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-d.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"d.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./d.mjs";const T=S.MORE3,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={cards:[any("cards",0,[{c0:1,c3:1}]),any("cards",1,N(1,16).map(w=>({w,c3:1}))),any("cards",2,[{r:"iff",c0:1,c1:1,c2:1,c3:1}])],squares:[any("squares",0,[{n:10}]),any("squares",1,N(2,20).map(n=>({n,s:"all"}))),any("squares",2,[{n:20,s:"even"}])],arrows:[any("arrows",0,[{m:1}]),any("arrows",1,[{a:5,b:3,m:1}]),any("arrows",2,[{a:7,b:6}])],birthday:[any("birthday",0,N(2,80).map(n=>({n}))),any("birthday",1,N(1,60).map(seed=>({n:30,seed}))),any("birthday",2,[{n:75}])],grid:[any("grid",0,[{m:"",a:0,c:0}]),any("grid",1,[{a:2}]),any("grid",2,[{a:-1,d:-1}])]};
o.cards=["if","iff"].map(r=>N(0,15).map(i=>S.cardTest(r,[i&1,i&2,i&4,i&8])));o.share=N(2,80).map(n=>S.share(n,365));
o.sum=["odd","all","even"].map(s=>N(1,20).map(n=>{const v=T.squares.calc(P("squares",{s,n}));return [v.t,v.form,v.sq];}));o.fn=[];for(const a of N(1,7))for(const b of N(1,7)){const v=T.arrows.calc(P("arrows",{a,b,seed:a*9+b}));o.fn.push([a,b,v.f,v.one,v.onto,v.all,v.ones]);}
let hit=0;for(let s=1;s<=4000;s++)hit+=S.sharedDays(S.party(23,365,s)).length>0;o.hit=hit/4000;const p=P("grid",{a:.8,b:-.6,c:.6,d:.8});T.grid.press(p);o.twice=[p.a,p.b,p.c,p.d];
o.reads=[];for(const k in T){const V=[{}];(T[k].seg?.o||[]).forEach(([s])=>V.push({[T[k].seg.id]:s}));T[k].ctl.forEach(c=>V.push({[c[0]]:c[2]},{[c[0]]:c[3]}));for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-d runs",False); return
    o=json.loads(p.stdout); ok("d: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("d: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    W=list(product("47","47","AK","AK")); rule=dict(zip(("if","iff"),(lambda l,n:l=="A" and n=="7",lambda l,n:(l=="A")!=(n=="4"))))
    for r,L in zip(("if","iff"),o["cards"]):
        br=lambda w:[rule[r]("A",w[0]),rule[r]("K",w[1]),rule[r](w[2],"4"),rule[r](w[3],"7")]; B=[br(w) for w in W if any(br(w))]
        for i,v in enumerate(L): ok(f"cards {r} {i}",v==dict(bad=len(B),seen=sum(any(b and i>>j&1 for j,b in enumerate(x)) for x in B)),v)
    for n,v in enumerate(o["share"],2): ok(f"birthday {n}",abs(v-(1-perm(365,n)/365**n))<1e-12)
    ok("birthday by playing",abs(o["hit"]-(1-perm(365,23)/365**23))<.03,o["hit"])
    for f,L in zip((lambda n:2*n-1,lambda n:n,lambda n:2*n),o["sum"]):
        for n,(s,form,sq) in enumerate(L,1): v=sum(f(i) for i in range(1,n+1)); ok(f"stones {n}",s==v==form and sq==(int(v**.5+1e-9)**2==v),(s,form,v))
    for a,b,f,one,onto,al,ones in o["fn"]: ok(f"arrows {a} {b}",len(f)==a and all(0<=v<b for v in f) and one==(len(set(f))==a) and onto==(set(f)==set(range(b))) and al==b**a and ones==perm(b,a),(f,al,ones))
    ok("moving twice",all(abs(x-y)<.051 for x,y in zip(o["twice"],(.28,-.96,.96,.28))),o["twice"])
    for k,v,r,w in o["reads"]: ok(f"d: {k} {v} reads well",not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:300])
    run(ok); print(B)
