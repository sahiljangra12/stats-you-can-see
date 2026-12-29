"""The calculations inside the experiments of sims-n.js against independent ones. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile,numpy as np
R=pathlib.Path(__file__).resolve().parents[2]
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-n.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text())
    (t/"e.mjs").write_text('import {rng} from "./stats.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./e.mjs";const T=S.MORE13,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>!!T[k].goals[i][1](P(k,x),T[k].calc(P(k,x))),any=(k,i,L)=>L.some(x=>g(k,i,x)),N=(a,b)=>[...Array(b-a+1)].map((_,i)=>a+i),X2=(a,b)=>a.flatMap(p=>b.map(q=>({...p,...q})));
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
const kb=X2(N(1,16).map(k=>({k})),N(2,16).map(b=>({b})));
o.goals={hidden:[any("hidden",0,[{g:4,i:4,p:1}]),any("hidden",1,[{g:10,i:3,p:.05},{g:10,i:2,p:.05}]),any("hidden",2,[{g:4,i:4,s:8}])],patch:[0,1,2].map(i=>any("patch",i,kb)),cliff:[any("cliff",0,[{n:300}]),any("cliff",1,N(1,10).map(seed=>({n:500,c:1,seed}))),any("cliff",2,N(1,5).map(seed=>({n:500,e:.3,seed})))],cores:[any("cores",0,[{h:64,a:.05}]),any("cores",1,[{h:40,t:.01}]),any("cores",2,[{h:64,a:.5}])],exam:[any("exam",0,N(1,20).map(seed=>({k:60,s:.5,l:-1.5,seed}))),any("exam",1,[{k:1,s:4,l:0}]),any("exam",2,N(1,20).map(seed=>({k:10,s:.5,l:-1.5,seed})))]};
o.hid=[];for(const a of [[2,2,3,.5],[8.4,16,16,1],[1.3,1,9,.4],[3,20,4,.05]]){const v=S.behind(...a);o.hid.push([a,v.bias,v.left,v.need,v.out,v.most]);}
o.C=S.CHANGE;o.pa=[];for(const [k,b] of [[1,8],[3,16],[6,3],[16,16],[16,2],[8,5]]){const v=S.patch(k,b);o.pa.push([k,b,v.M,v.err,v.numbers,v.size]);}o.sv=S.svd(S.CHANGE).S;
o.wk=[];for(const [e,n,c] of [[.1,500,0],[.1,500,1],[.1,20,0],[0,100,0]]){const v=S.walk(e,.5,n,c,3);o.wk.push([e,n,c,v.Q,v.P,v.ok,v.falls,v.steps,v.last,v.edge]);}o.cs=[];for(let y=0;y<4;y++)for(let x=0;x<10;x++)for(let m=0;m<4;m++)o.cs.push([y,x,m,...S.cstep(y,x,m)]);
o.many=[0,1].map(c=>{let e=0,l=0;for(let s=1;s<=40;s++){const v=S.walk(.1,.5,500,c,s);e+=v.edge/40;l+=v.last/40;}return [e,l];});
o.hd=[];for(const a of [[1,.1,0],[4,.1,0],[64,.05,0],[20,.05,.002],[64,0,.02]]){const v=S.hands(...a);o.hd.push([a,v.t,v.fast,v.idle,isFinite(v.most)?v.most:-1]);}
o.ex=[];for(const a of [[5,2,-.5],[60,.5,0],[1,4,1]]){const v=S.exam(...a,4);o.ex.push([a,v.T,v.A,v.rel,v.badfail,v.badpass,v.fail]);}o.big=[[5,2],[20,2],[1,4]].map(([k,s])=>{const v=S.exam(k,s,0,9,60000);return [k,s,v.rel,v.flip,v.badfail+v.badpass];});
for(const k in T){let w=0;for(const c of T[k].ctl)for(const e of [c[2],c[3]]){const a=performance.now();T[k].calc(P(k,{[c[0]]:e}));w=Math.max(w,performance.now()-a);}(o.ms??={})[k]=w;}
o.press=[];for(const k in T)for(const x of [{},{h:1},{k:16,b:16}]){const a=P(k,x),r=JSON.stringify(T[k].reads(a,T[k].calc(a)));T[k].press(a);o.press.push([k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))]);}
o.key=Object.keys(T).map(k=>{const a=P(k),c=T[k].ctl[0],r=JSON.stringify(T[k].reads(a,T[k].calc(a)));a[c[0]]+=c[4];return [k,r!==JSON.stringify(T[k].reads(a,T[k].calc(a)))];});
o.reads=[];for(const k in T){const V=[{}],ex=[{}];T[k].ctl.forEach(c=>ex.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>ex.push({[c[0]]:c[2]?0:1}));for(const b of ex)for(const c of ex)V.push({...b,...c});for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,v,T[k].reads(p,q),T[k].why(p,q)]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-n runs",False); return
    o=json.loads(p.stdout); ok("n: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("n: every goal can be reached",all(sum(o["goals"].values(),[])),o["goals"])
    for (s,g,i,p_),b,l,nd,out,most in o["hid"]:
        a=p_; c=p_/g; B=(a*i+1-a)/(c*i+1-c); ok(f"hidden {s} {g}",abs(B-b)<1e-9 and abs(s/B-l)<1e-9 and abs(c-out)<1e-12 and b<=most+1e-9 and abs(nd*nd/(2*nd-1)-s)<1e-9,(B,b,nd))
    C=np.array(o["C"]); U,S,V=np.linalg.svd(C); ok("patch: the same directions as NumPy",np.allclose(S,o["sv"],atol=1e-8))
    for k,b,M,e,n,z in o["pa"]:
        r=lambda A:np.sign(A)*np.floor(abs(A)/abs(A).max()*(2**(b-1)-1)+.5)/(2**(b-1)-1)*abs(A).max(); A_=U[:,:k]*np.sqrt(S[:k]); B_=V[:k].T*np.sqrt(S[:k]); M=np.array(M); ok(f"patch {k} {b}",abs(np.linalg.norm(M-C)/np.linalg.norm(C)-e)<1e-9 and np.linalg.matrix_rank(M,tol=1e-9)<=k and abs(np.linalg.norm(r(A_)@r(B_).T-C)/np.linalg.norm(C)-e)<2e-3+.02*(b<4) and n==32*k and z==32*k*b,(e,np.linalg.norm(r(A_)@r(B_).T-C)/np.linalg.norm(C)))
    mv=((-1,0),(0,1),(1,0),(0,-1))
    for y,x,m,a,b,pay,end in o["cs"]:
        c,d=min(3,max(0,y+mv[m][0])),min(9,max(0,x+mv[m][1])); f=c==3 and 0<d<9; ok("cliff: one step",([3,0,-100,False] if f else [c,d,-1,(c,d)==(3,9)])==[a,b,pay,end])
    for e,n,c,Q,P,good,falls,steps,last,edge in o["wk"]:
        Q=np.array(Q); ok(f"cliff {e} {n} {c}",steps==len(P)-1 and edge==sum(q[0]==2 for q in P) and all(abs(a[0]-b[0])+abs(a[1]-b[1])<=1 for a,b in zip(P,P[1:])) and (not good or P[-1]==[3,9]) and Q.max()<=0)
    # the exact values of the best path, by sweeping over all places
    W=np.zeros((4,10))
    for _ in range(100):
        for y in range(4):
            for x in range(10):
                if (y,x)==(3,9): continue
                v=[]
                for a,b in mv:
                    c,d=min(3,max(0,y+a)),min(9,max(0,x+b)); v.append(-100+W[3,0] if c==3 and 0<d<9 else -1+W[c,d])
                W[y,x]=max(v)
    Q=np.array(o["wk"][0][3]).max(1); ok("cliff: it learns the exact value of the start",W[3,0]==-11 and abs(Q[30]+11)<.05,(W[3,0],Q[30]))
    ok("cliff: the careful one keeps away and earns more",o["many"][1][0]<o["many"][0][0]-3 and o["many"][1][1]>o["many"][0][1],o["many"])
    for (h,a,c),t_,f,idle,most in o["hd"]: T=a+(1-a)/h+c*(h-1); ok(f"cores {h} {a} {c}",abs(T-t_)<1e-12 and abs(1/T-f)<1e-9 and abs(1-1/(h*T)-idle)<1e-9 and (most==-1 if a==0 else abs(1/a-most)<1e-9))
    for (k,s,l),T,A,rel,bf,bp,fail in o["ex"]: T,A=np.array(T),np.array(A); ok(f"exam {k} {s}",abs(((T>=l)&(A<l)).mean()-bf)<1e-9 and abs(((T<l)&(A>=l)).mean()-bp)<1e-9 and abs((A<l).mean()-fail)<1e-9 and abs(1/(1+s*s/k)-rel)<1e-12)
    for k,s,rel,flip,bad in o["big"]: ok(f"exam {k}: chance of the other result",abs(flip-math.acos(rel)/math.pi)<.008 and abs(bad-math.acos(rel**.5)/math.pi)<.008,(flip,math.acos(rel)/math.pi,bad))
    ok("n is fast enough",max(o["ms"].values())<900,o["ms"]); ok("n: every button changes the readings",all(b for _,b in o["press"]),o["press"]); ok("n: the arrow key changes the readings",all(b for _,b in o["key"]),o["key"])
    for k,v,r_,w in o["reads"]: ok(f"n: {k} {v} reads well",len(w)>30 and not any(x in json.dumps([r_,w],ensure_ascii=False) for x in ("NaN","undefined","Infinity","null","–")),(r_,w))
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
