"""The calculations inside the experiments of sims-o.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-o.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE14,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i),st=(a,b,s)=>N(0,Math.round((b-a)/s)).map(i=>+(a+i*s).toFixed(4));
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
o.goals={chain:[any("chain",0,[{n:30,p:.95,c:1}]),any("chain",1,[{n:20}]),any("chain",2,[{p:.6,c:1}])],doubt:[any("doubt",0,st(.8,.99,.01).map(t=>({t}))),any("doubt",1,[{w:9}]),any("doubt",2,[{b:3},{b:4}])],shuffle:[any("shuffle",0,st(20,100,5).map(m=>({m,t:1}))),any("shuffle",1,[{m:80,k:.4}]),any("shuffle",2,[{m:100,k:.4}])],late:[any("late",0,[{d:30,s:.04}]),any("late",1,[{d:0,s:.5,l:120}]),any("late",2,[{d:120,s:.5,l:10}])],pixels:[any("pixels",0,[{x:30,f:200,l:.3}]),any("pixels",1,st(20,100,5).flatMap(x=>st(.15,.8,.05).map(l=>({x,l})))),any("pixels",2,[{x:200,f:20,l:.8}])]};
o.ch=[];for(const a of [[10,.95,0],[20,.9,.5],[40,.6,1],[1,.99,.3]]){const v=S.chain(...a,3);o.ch.push([a,v.one,v.all,v.work,v.need,v.good,v.R]);}o.cmany=(()=>{let g=0;for(let s=1;s<=400;s++)g+=S.chain(12,.9,.5,s).good;return g/9600;})();
o.db=[];for(const a of [[.3,1,1],[.8,4,1],[.9,9,3],[.99,0,1]]){const v=S.doubt(...a,2);o.db.push([a,v.Q,v.ans,v.right,v.pts,v.best,v.bv,v.sure]);}o.dbig=[1,3,9].map(w=>[w,S.doubt(.3,w,1,5,60000).best]);
o.sh=[];for(const a of [[1,0,0,0],[10,.2,.1,0],[60,0,.1,1],[100,.4,.05,1]]){const v=S.shuffle(...a,4);o.sh.push([a,v.T,v.end,v.fast,v.wait,v.extra]);}
o.sp=[0,1].map(t=>{let a=0;for(let s=1;s<=200;s++)a+=S.shuffle(100,0,.03,t,s).end/200;return a;});
o.la=[];for(const a of [[5,.2,40],[0,.5,120],[120,.5,10]]){const v=S.late(...a,3);o.la.push([a,v.E,v.gone,v.in,v.by,v.after]);}o.lb=(()=>{const v=S.late(30,1,40,2,60000);return v.in;})();
o.px=[];for(const a of [[5,60,.45],[30,60,.45],[70,40,.3],[200,20,.15]]){const v=S.pixels(...a,3);o.px.push([a,Array.from(v.M),v.P,v.on,v.seen,v.found,v.mix,v.wrong]);}
for(const k in T){let w=0;for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.press=[];for(const k in T)for(const x of [{},{n:10,c:.5},{t:.3},{t:.8,w:5},{m:50},{x:60}]){const a=P(k,x);if(!T[k].ctl.concat(T[k].ck||[]).some(c=>c[0] in x)&&Object.keys(x).length)continue;const r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}],ex=[{}];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));for(const b of ex)for(const c of ex)V.push({...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-o runs",False); return
    o=json.loads(p.stdout); ok("o: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("o: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for (n,p_,c),one,al,work,need,good,R_ in o["ch"]:
        s,w,q=0.,0.,1.                                     # by going through the tries one after the other
        for k in range(4): s+=q*p_; w+=q; q*=(1-p_)*c
        ok(f"chain {n} {p_} {c}",abs(s-one)<1e-12 and abs(s**n-al)<1e-12 and abs(w*(1.2 if c else 1)-work)<1e-12 and abs(need**n-.9)<1e-9 and good==sum(max(l)<2 for l in R_) and all(all(v==3 for v in l[l.index(2)+1:]) for l in R_ if 2 in l))
    ok("chain: many rows agree with the formula",abs(o["cmany"]-(.9*sum(.05**k for k in range(4)))**12)<.02,o["cmany"])
    for (t_,w,b),Q,ans,right,pts,best,bv,sure in o["db"]:
        S=np.array([q[0] for q in Q]); K=np.array([q[1] for q in Q]); C=np.array([q[2] for q in Q]); A=S>=t_; f=lambda x:np.where(K,1,-w)[S>=x].sum()/len(S); L=[f(x/100) for x in range(30,100)]
        ok(f"doubt {t_} {w} {b}",np.allclose(S,C**b/(C**b+(1-C)**b)) and abs(A.mean()-ans)<1e-12 and (right is None or abs(K[A].mean()-right)<1e-12) and abs(f(t_)-pts)<1e-9 and abs(max(L)-bv)<1e-9 and abs(f(best)-bv)<1e-9 and (sure is None or abs(K[S>=.9].mean()-sure)<1e-12))
    for w,b in o["dbig"]: ok(f"doubt: the best line is at w/(1+w), {w}",abs(b-w/(1+w))<.05,b)
    for (m,k,s,tw),T_,end,fast,wait,extra in o["sh"]:
        t_=np.array([x[0] for x in T_]); W=np.full(m,(1-k)/m)*60; W[0]+=k*60; sl=np.array([x[1] for x in T_]); ok(f"shuffle {m} {k}",abs(t_.max()-end)<1e-9 and abs(60/end-fast)<1e-9 and abs(1-t_.sum()/m/end-wait)<1e-9 and (tw or np.all((t_/W/np.where(sl,8,1)>.949)&(t_/W/np.where(sl,8,1)<1.051))) and (not tw or abs(W[sl].sum()/60-extra)<1e-9))
    ok("shuffle: a second try saves more than half",o["sp"][1]<.5*o["sp"][0],o["sp"])
    for (d,s,l),E,gone,in_,by,after in o["la"]:
        a,b=np.array([e[0] for e in E]),np.array([e[1] for e in E]); L=b>(a//60+1)*60+d; ok(f"late {d} {s} {l}",L.sum()==gone and abs(1-L.mean()-in_)<1e-12 and [int(((a//60)==k).sum()) for k in range(5)]==[x[0] for x in by] and sum(x[1] for x in by)==len(E)-gone and after==60+d and np.all(b>=a))
    ok("late: agrees with the integral",abs(o["lb"]-(1-40/60*(math.exp(-30/40)-math.exp(-90/40))))<.006,o["lb"])
    for (x,f,l),M,P,on,seen,found,mix,wrong in o["px"]:
        M=np.array(M).reshape(120,120); k=x//5; D=np.zeros((120,120),bool); mx=0
        for i in range(0,120,k):
            for j in range(0,120,k): b=M[i:i+k,j:j+k]; s=b.mean(); r,q=.25-.21*s,.30+.18*s; D[i:i+k,j:j+k]=(q-r)/(q+r)>l; mx+=b.size*(.02<s<.98)
        ok(f"pixels {x} {f}",abs(M.mean()-on)<1e-12 and abs(D.mean()-seen)<1e-12 and abs((D&(M>0)).sum()/M.sum()-found)<1e-12 and abs(mx/14400-mix)<1e-12 and abs((D!=(M>0)).mean()-wrong)<1e-12 and sum(p[2]*p[3] for p in P)==14400)
    ok("o is fast enough",max(o["ms"].values())<400,o["ms"]); ok("o: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("o: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"o: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
