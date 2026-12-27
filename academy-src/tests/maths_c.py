"""The calculations inside the experiments of sims-c.js against NumPy, scikit-learn and the open files. Run by maths.py, or alone."""
import json,math,pathlib,subprocess,tempfile
import numpy as np,pandas as pd
R=pathlib.Path(__file__).resolve().parents[2]; D=R/"data/academy"
def run(ok):
    t=pathlib.Path(tempfile.mkdtemp()); q=(R/"academy/assets/sims-c.js").read_text(); (t/"stats.mjs").write_text((R/"sl/js/stats.js").read_text()); (t/"sim-data.mjs").write_text((R/"academy/assets/sim-data.js").read_text())
    (t/"c.mjs").write_text('import {rng} from "./stats.mjs";import DATA from "./sim-data.mjs";const fmt=(v,d=2)=>isFinite(v)?v.toFixed(d):"–",pct=(v,d=0)=>isFinite(v)?(v*100).toFixed(d)+"%":"–";\n'+q[q.index("/* ---------- calculations"):])
    (t/"go.mjs").write_text('''import * as S from "./c.mjs";import {rng} from "./stats.mjs";const T=S.MORE2,o={},P=(k,x={})=>{const D={};T[k].ctl.forEach(c=>D[c[0]]=c[5]);(T[k].ck||[]).forEach(c=>D[c[0]]=c[2]);if(T[k].seg)D[T[k].seg.id]=T[k].seg.v;if(T[k].seed)D.seed=T[k].seed;return Object.assign(D,x);},g=(k,i,x)=>{const p=P(k,x);return !!T[k].goals[i][1](p,T[k].calc(p));},find=(k,i,L)=>L.filter(x=>g(k,i,x)).length;
o.start=Object.keys(T).map(k=>T[k].goals.map((_,i)=>g(k,i,{})));
const N=S.noisy(25,3);o.pic={A:N.A,s:N.s,k:[1,5,12,48].map(k=>[k,S.miss(S.layers(N,k),N.A),S.layers(N,k).map(r=>[...r])])};o.clean=S.noisy(0,1).A;
o.walk=["one","two","steps"].map(s=>[1,4,14].map(w=>{const v=S.wander(s,1e6,w,5);return [v.C,v.P,S.LAND[s]];}));
o.twice=S.twice(P("did",{noise:0,e:3,t:-4,x:2}),1);o.tw=[...Array(4000)].map((_,i)=>S.twice(P("did",{noise:2,e:1.5,t:6,x:0}),i+1).did);
o.store=[[3,6],[2,5],[1,4],[6,6]].map(([d,k])=>{const v=S.store(d,k,7);return [d,v.n,v.ex,v.c,v.q];});
const X=S.people(400,3),r=rng(1);o.tree={X,Y:S.people(300,8)};for(const D of [1,3,12]){const G=S.grow(X,D,r,true);o.tree["d"+D]=o.tree.Y.map(v=>S.ask(G,v));}
o.words={n:S.WL,g:S.GP,raw:S.close(true,0,3),k:[2,10,20].map(k=>S.close(false,k,3)),sc:[S.score(1,0),S.score(0,2),S.score(0,10),S.score(0,20),S.score(0,50)]};
o.coin=[[30,50],[10,20],[55,90]].map(([s,h],i)=>{const v=S.reply({s,h,n:400000},i+1),y=v.Y.filter((a,j)=>a).length,yt=v.Y.filter((a,j)=>a&&v.T[j]).length;return [s,h,v.est,yt/y,S.proves(s/100,h/100)];});
o.earth=[[1.3,1,1,1,1],[2,1,1,1,1],[.5,0,0,1,1],[1.95,1,1,1,1]].map(([l,gas,dust,vol,sun])=>{const v=S.earth({l,gas,dust,vol,sun});return [l,gas,dust,vol,sun,v,S.dip(v)];});
o.turn={e:S.PL.map(q=>S.turn({law:"einstein"},q)),h:S.PL.map(q=>S.turn({law:"power",d:15.97},q)),v:S.PL.map(q=>S.turn({law:"planet",m:1,r:.2},q)),venusToEarth:S.turn({law:"planet",m:.815,r:.72333},["Earth",1,0])};
const seeds=[...Array(60)].map((_,i)=>i+1);o.find={svd:[find("svd",0,[8,10,12,14].map(k=>({k}))),find("svd",1,[4,6,8,10].map(k=>({k,e:50}))),find("svd",2,[{k:48}])],walk:[find("walk",0,seeds.map(seed=>({seed,k:5}))),find("walk",1,seeds.map(seed=>({seed,s:"two",k:3}))),find("walk",2,seeds.map(seed=>({seed,s:"two",k:3.75,w:10})))],did:[find("did",0,seeds.map(seed=>({seed}))),find("did",1,[{x:6}]),find("did",2,seeds.map(seed=>({seed,t:0,a:45,b:45,e:5,noise:.2})))],digits:[find("digits",0,[{m:"cut",k:6}]),find("digits",1,[{m:"cut",k:6,d:6}]),find("digits",2,[{d:1,k:5},{d:1,k:5.5}])],forest:[find("forest",0,seeds.slice(0,20).map(seed=>({seed,D:12}))),find("forest",1,seeds.slice(0,8).map(seed=>({seed,n:60,own:1,D:6}))),find("forest",2,[{n:30}])],words:[find("words",0,[8,9,10,11,12,13,14].map(k=>({r:"sur",k}))),find("words",1,[1,2,3].map(k=>({r:"sur",k}))),find("words",2,S.WL.map((_,i)=>({r:"sur",i})))],coin:[find("coin",0,seeds.map(seed=>({seed,h:25,k:4.5}))),find("coin",1,seeds.map(seed=>({seed,h:10,k:1.5}))),find("coin",2,seeds.map(seed=>({seed,h:30,k:5})))],earth:[0,0,0],theory:[0,0,0]};
{const p=P("earth",{gas:1,dust:1});T.earth.press(p);o.fit=p.l;o.find.earth[0]=+g("earth",0,p);o.find.earth[2]=find("earth",2,[...Array(30)].map((_,i)=>({gas:1,dust:1,l:1.5+i*.05})));const n=P("earth");T.earth.press(n);o.fitn=n.l;o.find.earth[1]=+g("earth",1,n);const t=P("theory",{law:"planet"});T.theory.press(t);o.vulcan=[t.m,T.theory.calc(t).T];o.find.theory[0]=+g("theory",0,t);const u=P("theory",{law:"power"});T.theory.press(u);o.hall=u.d;o.find.theory[1]=+g("theory",1,u);o.find.theory[2]=+g("theory",2,{law:"einstein"});}
o.reads=[];for(const k in T){const V=[{}];(T[k].seg?.o||[]).forEach(([s])=>V.push({[T[k].seg.id]:s}));T[k].ctl.forEach(c=>V.push({[c[0]]:c[2]},{[c[0]]:c[3]}));(T[k].ck||[]).forEach(c=>V.push({[c[0]]:1-c[2]}));for(const v of V){const p=P(k,v),q=T[k].calc(p);o.reads.push([k,JSON.stringify(v),T[k].reads(p,q),T[k].why(p,q),T[k].ctl.map(c=>c[6](p[c[0]]))]);}}
console.log(JSON.stringify(o));''')
    p=subprocess.run(["node","go.mjs"],cwd=t,capture_output=True,text=True)
    if p.returncode: print(p.stderr[-1500:]); ok("sims-c runs",False); return
    o=json.loads(p.stdout)
    ok("c: no goal is reached before the reader starts",not any(sum(o["start"],[])),o["start"]); ok("c: every goal can be reached",all(min(v)>0 for v in o["find"].values()),o["find"])
    P=np.loadtxt(D/"picture.csv",delimiter=",").reshape(48,2,72,2).mean((1,3)); ok("picture",abs(np.array(o["clean"])-P).max()<=.51)
    A=np.array(o["pic"]["A"]); U,s,V=np.linalg.svd(A,full_matrices=False); ok("singular values",np.allclose(s,o["pic"]["s"],rtol=1e-9))
    for k,e,X in o["pic"]["k"]: Y=(U[:,:k]*s[:k])@V[:k]; ok(f"{k} layers",np.allclose(Y,X,atol=1e-6) and abs(e-np.sqrt((s[k:]**2).sum()/A.size))<1e-7)
    for a,s_ in zip(o["walk"],("one","two","steps")):
        for (c,p_,h),w in zip(a,(1,4,14)): ok("shares",np.allclose(p_,np.array(h)/sum(h))); ok(f"walk {s_} {w}",abs(np.array(c)-p_).sum()/2<(.6 if s_=="two" and w==1 else .012),abs(np.array(c)-p_).sum()/2)
    w=o["twice"]; ok("twice",np.allclose([w["ba"],w["side"],w["did"]],[1,28+5-45,5]),w); ok("twice is right on average",abs(np.mean(o["tw"])-1.5)<.1 and abs(np.std(o["tw"])-2)<.1,(np.mean(o["tw"]),np.std(o["tw"])))
    for d,n,e,c,q in o["store"]: ok(f"cut off {d}",abs((e-c)/(n*10**-d/2)-1)<.03,(e-c)/(n*10**-d/2)); ok(f"round {d}",abs(e-q)<5*10**-d*math.sqrt(n/12)+1e-3,(e-q))
    from sklearn.tree import DecisionTreeClassifier
    X=np.array(o["tree"]["X"]); Y=np.array(o["tree"]["Y"])
    for d in (1,3): f=DecisionTreeClassifier(max_depth=d,random_state=0).fit(X[:,:2],X[:,2]); ok(f"tree of depth {d} against scikit-learn",np.mean(np.isclose(f.predict_proba(Y[:,:2])[:,1],o["tree"][f"d{d}"],atol=1e-6))>.98)
    W=pd.read_csv(D/"words.csv",index_col="word_"); N=W.drop("ALL").iloc[:,1:].to_numpy(float); tot=W.loc["ALL"].iloc[1:].to_numpy(float); cs=lambda E,i:(E@E[i])/np.linalg.norm(E,axis=1)/np.linalg.norm(E[i])
    ok("raw words",np.allclose(cs(N,3),o["words"]["raw"],atol=2e-5)); S=np.maximum(0,np.log(np.maximum(N,1e-9)/(N.sum(1,keepdims=True)*tot/tot.sum()))); U,s,_=np.linalg.svd(S,full_matrices=False)
    for k,v in zip((2,10,20),o["words"]["k"]): ok(f"words, {k} directions",np.allclose(cs(U[:,:k]*np.sqrt(s[:k]),3),v,atol=3e-3))
    ok("score of the words as in the lesson",[round(100*x) for x in o["words"]["sc"]]==[63,16,86,81,71],o["words"]["sc"])
    for s_,h,e,t_,pr in o["coin"]: ok(f"coin {s_} {h}",abs(e-s_/100)<.012 and abs(t_-pr)<.006,(e,t_,pr))
    c=pd.read_csv(D/"climate.csv"); obs=c.temperature.to_numpy()
    for l,g_,d_,v_,s_,T_,dp in o["earth"]:
        F=(g_*(c.co2+c.other_gases)+d_*c.particles+v_*c.volcanoes+s_*c.sun).to_numpy(); F=F-F[:30].mean(); T=0;Q=[]
        for f in F: T+=(f-l*T)/8; Q.append(T)
        Q=np.array(Q); Q-=Q[:30].mean(); ok(f"earth {l}",np.allclose(Q,T_,atol=1e-9))
    ok("fit as in the lesson",abs(o["fit"]-1.95)<.051 and abs(o["fitn"]-.35)<.051,(o["fit"],o["fitn"]))
    t_=o["turn"]; ok("Einstein",np.allclose(t_["e"],[42.98,8.62,3.84],atol=.02),t_["e"]); ok("Hall",np.allclose(t_["h"],[42.98,16.83,10.35],atol=.03),t_["h"]); ok("Hall, saved by the button",abs(o["hall"]-15.97)<.02,o["hall"])
    # hidden planet: secular theory against a direct calculation of two orbits, small eccentricity, averaged over many turns
    def direct(m,r,a=.3871,e=.05,years=60):
        n=lambda x:2*np.pi/x**1.5; dt=n(r)**-1*2*np.pi/400; GM=4*np.pi**2; x=np.array([a*(1-e),0.]); v=np.array([0.,np.sqrt(GM*(1+e)/(a*(1-e)))]); L=[]; k=int(years/dt); acc=lambda x,t:-GM*x/np.dot(x,x)**1.5+GM*m*((lambda p:(p-x)/np.dot(p-x,p-x)**1.5-p/r**3)(r*np.array([np.cos(n(r)*t+1),np.sin(n(r)*t+1)]))); f=acc(x,0)
        for i in range(k):
            v=v+f*dt/2; x=x+v*dt; f=acc(x,(i+1)*dt); v=v+f*dt/2
            if i%200==0: ev=((np.dot(v,v)-GM/np.hypot(*x))*x-np.dot(x,v)*v)/GM; L.append(((i+1)*dt,np.arctan2(ev[1],ev[0])))
        L=np.array(L); return np.polyfit(L[:,0],np.unwrap(L[:,1]),1)[0]*100*180/np.pi*3600
    M=1e-4; base=direct(0,.2); got=(direct(M,.2)-base)/(M/3.003e-6); ok("hidden planet against a direct calculation",abs(got/t_["v"][0]-1)<.12,(got,t_["v"][0]))
    for k,v,r_,w_,c_ in o["reads"]: ok(f"c: {k} {v} reads well",not any(x in json.dumps([r_,w_,c_]) for x in ("NaN","undefined","Infinity","null")),(r_,w_,c_))
    for k,v,r_,w_,_ in o["reads"]:
        if v=="{}": print("  ",k,r_,"|",w_)
    print("  Vulcan",o["vulcan"],o["find"])
if __name__=="__main__":
    B=[0,0]
    def ok(w,c,i=""):
        B[0]+=1
        if not c: B[1]+=1; print("FAIL",w,str(i)[:400])
    run(ok); print(B)
