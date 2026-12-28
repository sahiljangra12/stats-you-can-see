"""The calculations inside the experiments of sims-e.js against independent ones. Run by maths.py, or alone."""
import json,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-e.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE4,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i);
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={slope:[any("slope",0,[{h:10}]),any("slope",1,N(0,70).map(i=>({f:"wave",t:i*.05}))),any("slope",2,[{f:"corner",h:6,back:1}])],quartet:[any("quartet",0,N(-60,0).map(d=>({s:"2",i:3,dy:d/10}))),any("quartet",1,[{s:"3",i:8,dy:-8}]),any("quartet",2,N(1,11).map(i=>({i,dy:6})))],wreck:[any("wreck",0,[{n:60}]),any("wreck",1,N(1,60).map(n=>({n}))),any("wreck",2,[{w:"rows",n:35,q:100,s:1}])],robot:[any("robot",0,[{k:330}]),any("robot",1,N(1,60).map(seed=>({seed,k:330,e:30}))),any("robot",2,N(1,200).map(seed=>({seed,k:330,r:"ahead"})))],lightclock:[any("lightclock",0,N(80,90).map(v=>({v}))),any("lightclock",1,[{v:14}]),any("lightclock",2,[{y:60,v:99}])]};
o.slope=[];for(const f of ["stone","wave","corner"])for(const t of [0,.5,1.3,2,3.5])for(const h of [0,4,12])for(const back of [0,1]){const v=T.slope.calc(P("slope",{f,t,h,back}));o.slope.push([f,t,h,back,v.q,isFinite(v.d)?v.d:null]);}
o.five=S.ANS.map(([x,y])=>[x,y,S.five(x,y)]);o.dives=[];for(const w of ["learn","rows","stay"])for(const n of [0,1,7,40])for(const see of [.1,.7,1])for(const s of [1,2.5]){const v=S.dives(w,n,see,s);o.dives.push([w,n,see,s,v.p,v.k,v.found]);}
o.maze=N(1,150).map(s=>{const O=S.mazeE(9,0,s),w=["right","left"].map(r=>S.walk(O,9,r,40,400));return [O,w.map(v=>[v.ok,v.way])];});o.rings=[10,30].map(e=>N(1,300).filter(s=>S.walk(S.mazeE(9,e,s),9,"right",40,400).ok).length);o.ends=N(1,300).every(s=>["right","left","ahead"].every(r=>{const v=S.walk(S.mazeE(9,s%40,s),9,r,40,400);return (v.ok||v.loop)&&v.way.length<332;}));
o.g=N(0,99).map(v=>S.gam(v/100));
o.reads=[];for(const k in T){const V=[{}];(T[k].seg?.o||[]).forEach(([s])=>V.push({[T[k].seg.id]:s}));T[k].ctl.forEach(c=>V.push({[c[0]]:c[2]},{[c[0]]:c[3]}));for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-e runs",False); return
    o=json.loads(p.stdout); ok("e: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("e: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    C=dict(stone=(lambda t:4.9*t*t,lambda t:9.8*t),wave=(lambda t:40+30*np.sin(1.5*t),lambda t:45*np.cos(1.5*t)),corner=(lambda t:30*abs(t-2),lambda t:None if t==2 else 30*np.sign(t-2)))
    for f,t_,h,b,q_,d in o["slope"]: H=2.**-h*(-1 if b else 1); w=C[f][1](t_); ok(f"slope {f} {t_} {h} {b}",abs(q_-(C[f][0](t_+H)-C[f][0](t_))/H)<1e-6 and (d is None if w is None else abs(d-w)<1e-9),(q_,d,w))
    for i,(x,y,v) in enumerate(o["five"]): k,c=np.polyfit(x,y,1); ok(f"quartet {i}",np.allclose([v["mx"],v["my"],v["sy"],v["r"],v["k"],v["c"],v["med"]],[np.mean(x),np.mean(y),np.std(y,ddof=1),np.corrcoef(x,y)[0,1],k,c,np.median(y)]) and round(v["my"],2)==7.5 and round(v["r"],2)==.82,v)
    for w,n,see,s,pp,k,found in o["dives"]:
        Y,X=np.mgrid[0:8,0:8]; P=np.exp(-((X-5)**2+(Y-2)**2)/(2*s*s)).ravel(); P/=P.sum(); c=np.bincount(k,minlength=64) if k else np.zeros(64); L=P*(1-see)**c   # all at once, not dive by dive
        ok(f"dives {w} {n} {see} {s}",len(k)==n and np.allclose(pp,L/L.sum()) and abs(found-(1-L.sum()))<1e-9 and (w!="rows" or k==list(range(n))) and (w!="stay" or set(k)<={21}),found)
    for i,(O,W) in enumerate(o["maze"]):
        ok(f"maze {i} is a tree",sum(bin(v).count("1") for v in O)==160,O)
        for good,way in W: ok(f"maze {i} hand",good and all(O[a]>>[9,1,-9,-1].index(b-a)&1 for a,b in zip(way,way[1:])),way[-3:])
    ok("rings make it fail",300>o["rings"][0]>o["rings"][1],o["rings"]); ok("every walk ends",o["ends"])
    for v,g in enumerate(o["g"]): ok(f"light clock {v}",abs(g*g-1-(v/100*g)**2)<1e-9 and g>=1)
    for k,v,r,w in o["reads"]: ok(f"e: {k} {v} reads well",not any(x in json.dumps([r,w]) for x in ("NaN","undefined","Infinity","null","–")),(r,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:300])
    run(ok); print(B)
