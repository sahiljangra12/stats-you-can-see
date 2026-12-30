"""One calculated figure for each lesson. Drawn once for the PDF (Latin Modern) and once for the page, where the colours follow the light or dark look."""
import io,re,itertools as it,pathlib,numpy as np,scipy.stats as st,matplotlib as mpl
mpl.use("Agg"); import matplotlib.pyplot as plt; from matplotlib import font_manager as fm
for f in ("lmsans10-regular","lmsans10-bold"):
    p=pathlib.Path(f"/usr/share/texmf/fonts/opentype/public/lm/{f}.otf"); p.exists() and fm.fontManager.addfont(p)
INK,MUT,GRID,B,C,G,Y="#1b1b1f","#6b6b73","#d9d9de","#0a62d0","#d2452d","#14804a","#a86a00"
VAR={INK:"--nk",MUT:"--nm",GRID:"--nl",B:"--nb",C:"--nc",G:"--ng",Y:"--ny"}
F={}; fig=lambda k,w=6.3,h=2.7,n=1,**a:(lambda f:F.__setitem__(k,(f,w,h,n,a)) or f)
def bare(a,x=None,y=None,yt=False):
    a.spines[["top","right"]].set_visible(False); a.spines[["left","bottom"]].set_color(MUT); a.tick_params(colors=MUT,length=3)
    if not yt: a.spines["left"].set_visible(False); a.set_yticks([])
    if x: a.set_xlabel(x,color=INK)
    if y: a.set_ylabel(y,color=INK)
R=lambda s:np.random.default_rng(s)
import pathlib as _pl
DATA=_pl.Path(__file__).resolve().parents[1]/"data/academy"
@fig("1")
def _(a):
    r=R(3); pop=r.gamma(4,2.5,100000); big=pop[r.random(100000)<np.clip(pop/22,0,1)]; mu=pop.mean()
    x=[r.choice(big,2000).mean() for _ in range(200)]; y=[r.choice(pop,50).mean() for _ in range(200)]
    for v,h,c,t in((x,1,C,"2,000 whoever was easy to reach"),(y,0,B,"50 chosen at random")): a.scatter(v,h+r.uniform(-.16,.16,200),s=9,c=c,alpha=.55,lw=0); a.text(min(v) if h==0 else max(v),h+.3,t,color=c,ha="left" if h==0 else "right",weight="bold")
    a.axvline(mu,color=INK,lw=1.4); a.text(mu-.12,1.42,"truth",ha="right",color=INK); a.set_ylim(-.4,1.65); bare(a,"mean of the sample")
@fig("2")
def _(a):
    x=np.linspace(.01,160,600); d=st.lognorm(.65,scale=35); a.fill_between(x,d.pdf(x),color=B,alpha=.16,lw=0); a.plot(x,d.pdf(x),color=B,lw=2); m,q=d.mean(),d.median(); t=d.pdf(x).max()
    a.vlines(q,0,t*1.02,color=G,lw=2); a.vlines(m,0,t*.86,color=C,lw=2); a.text(q-2,t*1.05,f"median {q:.0f}",color=G,ha="center",weight="bold"); a.text(m+2,t*.82,f"mean {m:.0f}",color=C,weight="bold"); a.set_ylim(0,t*1.17); bare(a,"household income, thousand a year")
@fig("3")
def _(a):
    x=np.linspace(12,48,500)
    for s,c,l,y in((2,B,"line A, SD 2 minutes",.17),(6,C,"line B, SD 6 minutes",.05)): d=st.norm(30,s); a.plot(x,d.pdf(x),color=c,lw=2); k=abs(x-30)<=s; a.fill_between(x[k],d.pdf(x[k]),color=c,alpha=.18,lw=0); a.text(30+s*1.25,y,l,color=c,weight="bold")
    a.set_ylim(0); bare(a,"minutes of the journey")
@fig("4",h=2.0)
def _(a):
    x=[4,6,7,9,10,12,13,15,48]; a.add_patch(plt.Rectangle((6.5,-.3),7.5,.6,fc=B,alpha=.2,lw=0)); a.add_patch(plt.Rectangle((6.5,-.3),7.5,.6,fill=False,ec=B,lw=1.8)); a.plot([10,10],[-.3,.3],color=B,lw=3); a.plot([4,6.5],[0,0],color=B,lw=1.8); a.plot([14,15],[0,0],color=B,lw=1.8)
    a.scatter(x[:-1],[-.62]*8,s=16,c=MUT,lw=0); a.scatter([48],[0],s=48,c=C,lw=0); a.axvline(25.25,color=C,ls=(0,(4,3)),lw=1.3); a.text(25.9,.52,"fence 25.25",color=C); a.text(47,.3,"48: ask what happened",color=C,ha="right",weight="bold"); a.text(10,.42,"median 10",color=B,ha="center",weight="bold"); a.set_ylim(-.9,.8); a.set_xlim(0,51); bare(a,"minutes of waiting")
@fig("5")
def _(a):
    n=np.arange(1,61); p=1-np.cumprod((365-n+1)/365); a.plot(n,p,color=B,lw=2.2); a.plot([23,23,0],[0,p[22],p[22]],color=C,lw=1.2,ls=(0,(4,3))); a.scatter([23],[p[22]],s=36,c=C,zorder=5); a.text(24.5,p[22]-.06,f"23 people: {p[22]:.3f}",color=C,weight="bold"); a.set_xlim(0,60); a.set_ylim(0,1.02); bare(a,"people in the room","chance of a shared birthday",True)
@fig("6")
def _(a):
    x=np.logspace(-3,-.3,300); f=lambda b:.9*b/(.9*b+.05*(1-b)); a.plot(x*100,f(x)*100,color=B,lw=2.2)
    for b,o in((.001,(1.25,3)),(.01,(1.2,-3)),(.1,(1.15,-7)),(.2,(1.12,-9))): a.scatter([b*100],[f(b)*100],s=34,c=C,zorder=5); a.text(b*100*o[0],f(b)*100+o[1],f"{f(b)*100:.0f}%",color=C,weight="bold")
    a.set_xscale("log"); a.set_xticks([.1,1,10,50],["0.1%","1%","10%","50%"]); a.minorticks_off(); a.set_ylim(0,104); bare(a,"how common the condition is (recall 90%, false alarms 5%)","positives that are real, %",True)
@fig("7")
def _(a):
    r=R(11); u=r.random(20000); g=np.where(u<.01,100,np.where(u<.06,5,0))-2; n=np.arange(1,20001); a.axhline(0,color=GRID,lw=1); a.plot(n,np.cumsum(g)/n,color=B,lw=1.5); a.axhline(-.75,color=C,lw=1.4,ls=(0,(4,3))); a.text(1.2,-.62,"expected: -0.75",color=C,weight="bold"); a.set_xscale("log"); a.set_xlim(1,20000); a.set_ylim(-2.2,1.6); a.set_xticks([1,10,100,1000,10000],["1","10","100","1,000","10,000"]); a.minorticks_off(); bare(a,"tickets bought","mean gain per ticket",True)
@fig("8")
def _(a):
    k=np.arange(0,11); a.bar(k,st.poisson.pmf(k,3),color=B,width=.72,alpha=.35,label="Poisson, rate 3"); a.scatter(k,st.binom.pmf(k,100,.03),color=C,s=26,zorder=4,label="binomial, 100 tries, p = 0.03",lw=0); a.set_xticks(k); a.legend(frameon=False,labelcolor=INK); bare(a,"calls in one hour","probability",True)
@fig("9")
def _(a):
    x=np.linspace(-3.9,3.9,500); d=st.norm.pdf(x)
    for z,o in((3,.14),(2,.2),(1,.3)): k=abs(x)<=z; a.fill_between(x[k],d[k],color=B,alpha=o,lw=0)
    a.plot(x,d,color=B,lw=2)
    for z,t,y in((1,"68%",.2),(2,"95%",.045),(3,"99.7%",.006)): a.annotate("",(z,y),(-z,y),arrowprops=dict(arrowstyle="<->",color=INK,lw=1)); a.text(0,y+.012,t,ha="center",color=INK,weight="bold")
    a.set_ylim(0,.42); a.set_xticks(range(-3,4)); bare(a,"z, in standard deviations from the mean")
@fig("10")
def _(a):
    n=np.arange(1,5001); r=R(5)
    for i in range(5): a.plot(n,np.cumsum(r.random(5000)<.5)/n,lw=1.2,color=B,alpha=.45+.1*i)
    for s in(1,-1): a.plot(n,.5+s/np.sqrt(n),color=C,lw=1.3,ls=(0,(4,3)))
    a.set_xscale("log"); a.set_xlim(1,5000); a.set_ylim(0,1); a.set_xticks([1,10,100,1000],["1","10","100","1,000"]); a.minorticks_off(); bare(a,"tosses","share of heads",True)
@fig("11",n=4,h=2.1)
def _(A):
    r=R(2)
    for a,k,t in zip(A,(1,2,10,50),("single values","means of 2","means of 10","means of 50")): v=r.exponential(1,(40000,k)).mean(1); a.hist(v,bins=np.linspace(0,4,56),color=C if k==1 else B,alpha=.65,density=True); a.set_title(t,color=INK,fontsize=9.5); bare(a); a.set_xticks([0,1,2,3,4])
@fig("12",h=3)
def _(a):
    r=R(7); t=st.t.ppf(.975,24); m=0
    for i in range(50): x=r.normal(50,10,25); s=x.std(ddof=1)/5*t; o=abs(x.mean()-50)>s; m+=o; a.plot([i,i],[x.mean()-s,x.mean()+s],color=C if o else B,lw=2.2 if o else 1.3,alpha=1 if o else .7); a.scatter([i],[x.mean()],s=9,c=C if o else B,zorder=4,lw=0)
    a.axhline(50,color=INK,lw=1); a.set_title(f"{m} of 50 miss the truth",color=C,fontsize=10,loc="right"); a.set_xticks([]); bare(a,"fifty samples of 25","interval for the mean",True)
@fig("13")
def _(a):
    x=np.linspace(-6,6,600); a.plot(x,st.norm.pdf(x),color=B,lw=2,label="normal"); a.plot(x,st.t.pdf(x,3),color=C,lw=2,label="t with 3 degrees of freedom")
    for s in(1,-1): k=s*x>3; a.fill_between(x[k],st.t.pdf(x[k],3),color=C,alpha=.3,lw=0)
    a.legend(frameon=False,labelcolor=INK,loc="upper left"); a.text(3.1,.06,f"beyond ±3:\nt {200*st.t.sf(3,3):.1f}%, normal {200*st.norm.sf(3):.1f}%",color=INK); a.set_ylim(0); a.set_xlim(-6,6); bare(a,"standardised distance from the mean")
@fig("14")
def _(a):
    r=R(4); d=np.round(r.lognormal(2.3,.7,40),1); m=np.median(r.choice(d,(10000,40)),axis=1); lo,hi=np.percentile(m,[2.5,97.5]); a.hist(m,bins=45,color=B,alpha=.55)
    for v in(lo,hi): a.axvline(v,color=C,lw=1.5,ls=(0,(4,3)))
    a.axvline(np.median(d),color=INK,lw=1.5); a.set_title(f"median {np.median(d):.1f}, interval {lo:.1f} to {hi:.1f} minutes",color=INK,fontsize=10,loc="left"); bare(a,"median of the resample, minutes")
@fig("15")
def _(a):
    k=np.arange(11); p=st.binom.pmf(k,10,.5); a.bar(k,p,color=[C if i>=9 else B for i in k],width=.78,alpha=.75); a.text(9.5,.03,"9 or 10 hits\np = 0.011",color=C,ha="center",weight="bold"); a.set_xticks(k); bare(a,"hits in 10 guesses","probability",True)
@fig("16",h=2.2)
def _(a):
    r=R(8); t=st.t.ppf(.975,39)
    for y,m,c,n in((1,24,B,"new soil"),(0,20,C,"old soil")):
        x=r.normal(0,1,40); x=m+6*(x-x.mean())/x.std(ddof=1); a.scatter(x,y+r.uniform(-.13,.13,40),s=13,c=c,alpha=.4,lw=0); s=6/40**.5*t; a.plot([m-s,m+s],[y+.27]*2,color=c,lw=3.5); a.scatter([m],[y+.27],s=44,c=c,zorder=5,lw=0); a.text(m+s+.6,y+.21,f"{n}, mean {m} cm",color=c,weight="bold")
    a.set_ylim(-.35,1.6); bare(a,"height of the plant, cm")
@fig("17")
def _(a):
    x=np.linspace(-3.6,6.6,600); d=2.8; a.plot(x,st.norm.pdf(x),color=MUT,lw=1.8); a.plot(x,st.norm.pdf(x,d),color=B,lw=2); k=x>=1.96; a.fill_between(x[k],st.norm.pdf(x[k],d),color=B,alpha=.25,lw=0); a.fill_between(x[k],st.norm.pdf(x[k]),color=C,alpha=.75,lw=0); a.axvline(1.96,color=INK,lw=1.2,ls=(0,(4,3)))
    a.text(-1.5,.33,"no effect",color=MUT,ha="right",weight="bold"); a.text(4.2,.33,"real effect",color=B,weight="bold"); a.text(3.1,.13,f"power {st.norm.sf(1.96-d):.0%}",color=INK,ha="center",weight="bold"); a.set_ylim(0,.43); bare(a,"difference divided by its standard error")
@fig("18")
def _(a):
    p=np.linspace(.02,.98,500); f=lambda k,n:k*np.log(p/.7)+(n-k)*np.log((1-p)/.3); a.plot(p,f(7,10),color=B,lw=2,label="7 of 10"); a.plot(p,f(70,100),color=C,lw=2,label="70 of 100"); a.axvline(.7,color=INK,lw=1,ls=(0,(4,3))); a.set_ylim(-8,.6); a.legend(frameon=False,labelcolor=INK,loc="upper left"); bare(a,"possible value of p","log-likelihood below the top",True)
@fig("19")
def _(a):
    p=np.linspace(0,1,500)
    for (u,v),c,t,x,y in(((2,2),MUT,"before",.12,1.75),((10,4),B,"after 8 of 10",.43,3.1),((82,22),C,"after 80 of 100",.52,8.2)): a.plot(p,st.beta.pdf(p,u,v),color=c,lw=2); a.fill_between(p,st.beta.pdf(p,u,v),color=c,alpha=.1,lw=0); a.text(x,y,t,color=c,weight="bold")
    a.set_ylim(0); a.set_xlim(0,1); bare(a,"share of people for whom it works")
@fig("20",n=4,h=1.95)
def _(A):
    r=R(12)
    for a,q in zip(A,(.95,.5,-.8,None)):
        x=r.normal(size=150)
        if q is None: x=r.uniform(-2,2,150); y=x**2+r.normal(0,.3,150)
        else: y=q*x+(1-q*q)**.5*r.normal(size=150)
        a.scatter(x,y,s=8,c=C if q is None else B,alpha=.6,lw=0); a.set_title(f"r = {np.corrcoef(x,y)[0,1]:.2f}".replace("-","−"),color=INK,fontsize=10); bare(a); a.set_xticks([])
@fig("21")
def _(a):
    x=np.arange(1,6); y=np.array([3,5,6,8,8]); f=2.1+1.3*x; a.plot([.6,5.4],[2.1+1.3*.6,2.1+1.3*5.4],color=B,lw=2); a.vlines(x,np.minimum(y,f),np.maximum(y,f),color=C,lw=2); a.scatter(x,y,s=42,c=INK,zorder=5,lw=0); a.text(3.88,7.75,"residual 0.7",color=C,ha="right",weight="bold"); a.text(1.25,2.9,"y = 2.1 + 1.3 x",color=B,weight="bold"); a.set_xticks(x); a.set_ylim(1.5,9.6); bare(a,"days of rain","umbrellas sold",True)
@fig("22")
def _(a):
    r=R(9); X=[];Y=[]
    for g,c,m,l in((0,B,2.5,"group 1"),(1,C,6,"group 2")): x=r.normal(m,.9,60); y=2+5*g*1.0-.7*(x-m)+r.normal(0,.5,60)+0; a.scatter(x,y,s=13,c=c,alpha=.55,lw=0); b,k=np.polyfit(x,y,1); u=np.array([x.min(),x.max()]); a.plot(u,k+b*u,color=c,lw=2); a.text(x.max()+.1,k+b*x.max(),l,color=c,weight="bold",va="center"); X+=[*x];Y+=[*y]
    b,k=np.polyfit(X,Y,1); u=np.array([.5,8]); a.plot(u,k+b*u,color=INK,lw=1.6,ls=(0,(5,3))); a.text(8,k+b*8+.35,"all points together",color=INK,ha="right"); bare(a,"x","y",True)
@fig("23",n=3,h=2.1)
def _(A):
    r=R(6); x=np.sort(r.uniform(0,10,110)); e=r.normal(size=110)
    for a,y,t,c in zip(A,(e,.16*(x-5)**2-1.3+.5*e,e*(.15+.22*x)),("good: only noise","a curve was missed","the scatter grows"),(G,C,C)): a.axhline(0,color=INK,lw=1); a.scatter(x,y,s=10,c=c,alpha=.65,lw=0); a.set_title(t,color=c,fontsize=10,weight="bold"); a.set_ylim(-5.4,5.4); bare(a,"predicted value")
@fig("24")
def _(a):
    r=R(21); f=lambda x:np.sin(2.2*x)+.4*x; D=range(1,13); tr=[]; te=[]; X=np.linspace(-1.9,1.9,300)
    for _ in range(300):
        x=np.sort(r.uniform(-2,2,25)); y=f(x)+r.normal(0,.35,25); P=[np.polynomial.Polynomial.fit(x,y,d,domain=[-2,2]) for d in D]; tr.append([np.mean((p(x)-y)**2) for p in P]); te.append([np.mean((p(X)-f(X))**2)+.1225 for p in P])
    tr,te=np.median(tr,0),np.median(te,0); b=int(np.argmin(te)); a.plot(D,tr,color=B,lw=2,marker="o",ms=4); a.plot(D,te,color=C,lw=2,marker="o",ms=4); a.set_ylim(0,1.25); a.axvline(b+1,color=INK,lw=1,ls=(0,(4,3))); a.text(b+1.15,1.12,f"best on new data: degree {b+1}",color=INK); a.text(12.15,tr[-1],"training",color=B,weight="bold",va="center"); a.text(10.8,te[10]+.04,"new data",color=C,weight="bold",ha="right"); a.set_xticks(list(D)); a.set_xlim(.7,13.4); bare(a,"degree of the curve","mean squared error",True)
@fig("25",n=2,h=2.4)
def _(A):
    S=np.array([4,-3,2,1.2,-.8,.4]); L=np.linspace(0,9,300); cs=[B,C,G,Y,MUT,INK]
    for a,t,g in((A[0],"ridge",lambda s:s/(1+L)),(A[1],"lasso",lambda s:np.sign(s)*np.maximum(abs(s)-L/2,0))): [a.plot(L,g(s),color=c,lw=1.9) for s,c in zip(S,cs)]; a.axhline(0,color=GRID,lw=1,zorder=0); a.set_title(t,color=INK,weight="bold",fontsize=10); bare(a,"penalty λ","coefficient" if t=="ridge" else None,True)
@fig("26")
def _(a):
    f=lambda x:1/(1+np.exp(3-.2*x)); x=np.linspace(0,36,300); a.plot(x,f(x),color=B,lw=2.2)
    for u,v in((10,15),(25,30)): a.plot([u,v,v],[f(u),f(u),f(v)],color=C,lw=1.5); a.text(v+.5,(f(u)+f(v))/2-.03,f"+{100*(f(v)-f(u)):.0f} points",color=C,weight="bold"); a.scatter([u,v],[f(u),f(v)],s=26,c=C,zorder=5,lw=0)
    a.set_ylim(0,1.03); a.set_xlim(0,36); bare(a,"hours of practice","probability of passing",True)
@fig("27",n=2,h=2.5)
def _(A):
    x=np.linspace(-3.5,5.5,500); a,b=A; t=1.2; a.fill_between(x,st.norm.pdf(x),color=MUT,alpha=.3,lw=0); a.fill_between(x,st.norm.pdf(x,2),color=B,alpha=.35,lw=0); a.axvline(t,color=C,lw=2); a.text(t+.1,.43,"threshold",color=C,weight="bold"); a.text(-1.3,.34,"others",color=MUT,ha="right",weight="bold"); a.text(3.2,.3,"real cases",color=B,weight="bold"); a.set_ylim(0,.48); bare(a,"score")
    f,r=st.norm.sf(x),st.norm.sf(x,2); b.plot(f,r,color=B,lw=2.2); b.plot([0,1],[0,1],color=GRID,lw=1.2); b.scatter([st.norm.sf(t)],[st.norm.sf(t,2)],s=46,c=C,zorder=5,lw=0); b.text(.17,.7,f"recall {st.norm.sf(t,2):.0%}, false alarms {st.norm.sf(t):.0%}",color=C,fontsize=9); b.text(.52,.2,f"AUC {st.norm.cdf(2/2**.5):.2f}",color=B,weight="bold"); b.set_xlim(-.02,1); b.set_ylim(0,1.03); bare(b,"false alarm rate","recall",True)
@fig("28")
def _(a):
    x=np.linspace(0,6,200); l=np.exp(.5+.3*x); k=np.arange(0,7); m=np.exp(.5+.3*k); a.plot(x,l,color=B,lw=2.2); a.vlines(k,st.poisson.ppf(.025,m),st.poisson.ppf(.975,m),color=B,lw=7,alpha=.22); a.scatter(k,m,s=30,c=B,zorder=4,lw=0); r=R(1); [a.scatter(i+r.uniform(-.13,.13,7),r.poisson(v,7),s=11,c=C,alpha=.7,lw=0,zorder=3) for i,v in zip(k,m)]; a.set_ylim(-.4); bare(a,"lanes","accidents per year",True)
@fig("29")
def _(a):
    for e,c,t in((.01,MUT,"0.01: too small"),(.1,B,"0.1: good"),(.27,C,"0.27: too large")):
        w=.5;L=[]
        for _ in range(13): L.append((2*w-3)**2); w-=e*2*(2*w-3)*2
        a.plot(range(13),L,color=c,lw=2,marker="o",ms=3.5,label=t)
    a.set_ylim(-.3,16); a.legend(frameon=False,labelcolor=INK,title="learning rate",loc="center right"); a.set_xticks(range(0,13,2)); bare(a,"step","loss",True)
@fig("eigen",w=6.3,h=3.3)
def _(a):
    M=np.array([[4,1],[2,3]])/5
    for t in np.arange(0,2*np.pi,np.pi/12): v=np.array([np.cos(t),np.sin(t)]); w=M@v; a.plot([0,v[0]],[0,v[1]],color=GRID,lw=1.4); a.annotate("",w,(0,0),arrowprops=dict(arrowstyle="-|>",color=B,lw=1,alpha=.55,shrinkA=0,shrinkB=0,mutation_scale=8))
    for d,c,l,p in(((1,1),C,"λ = 5",(1.02,.98)),((1,-2),G,"λ = 2",(.62,-1.12))): u=np.array(d)/np.hypot(*d)*1.42; a.plot([-u[0],u[0]],[-u[1],u[1]],color=c,lw=2.4); a.text(*p,l,color=c,weight="bold",ha="left",va="center" if c==G else "top")
    a.set_aspect("equal"); a.set_xlim(-2.6,2.6); a.set_ylim(-1.35,1.35); a.axis("off")
@fig("causal",n=3,h=1.9)
def _(A):
    P=dict(X=(.12,.2),Y=(.88,.2),Z=(.5,.82))
    for a,t,z,E,c,n in zip(A,("common cause","step on the way","common effect"),"CMK",(("ZX","ZY"),("XZ","ZY"),("XZ","YZ")),(B,B,C),("adjust: path closes","adjust: path closes","adjust: path opens")):
        for u,v in E: p,q=np.array(P[u]),np.array(P[v]); d=(q-p)/np.hypot(*(q-p)); a.annotate("",q-d*.12,p+d*.12,arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.6,mutation_scale=13,shrinkA=0,shrinkB=0))
        for k,(x,y) in P.items(): a.scatter([x],[y],s=430,color=c if k=="Z" else MUT,alpha=.22,lw=0); a.text(x,y-.005,z if k=="Z" else k,ha="center",va="center",weight="bold",color=c if k=="Z" else INK,fontsize=11)
        a.set_title(t,color=INK,fontsize=10,weight="bold"); a.text(.5,-.1,n,ha="center",color=c,fontsize=9.5); a.set_xlim(-.05,1.05); a.set_ylim(-.18,1.02); a.axis("off")
@fig("attention")
def _(a):
    s=np.array([2,0,2.]); f=lambda z:np.exp(z)/np.exp(z).sum()
    for i,(z,c,t) in enumerate(((s,MUT,"not scaled"),(s/2**.5,B,"divided by √2"),(10*s,C,"ten times as large"))):
        v=f(z); x=np.arange(3)+(i-1)*.27; a.bar(x,v,.25,color=c,alpha=.75,label=t); [a.text(p,q+.012,f"{q:.2f}",ha="center",color=c,fontsize=9) for p,q in zip(x,v)]
    a.set_xticks(range(3),["word 1","word 2","word 3"]); a.set_ylim(0,.68); a.legend(frameon=False,labelcolor=INK,ncol=3,loc="upper center"); bare(a,None,"share of attention",True)
@fig("survival")
def _(a):
    t=[0,2,2,4,4,7,7,10.6]; s=[1,1,.875,.875,.5833,.5833,.4375,.4375]; a.plot(t,s,color=B,lw=2.4); a.plot([3],[.875],marker="|",ms=13,mew=2,color=C); a.plot([10],[.4375],marker="|",ms=13,mew=2,color=C); a.axhline(.5,color=GRID,lw=1,ls="--"); a.plot([7],[.5],"o",color=C,ms=6)
    for x,y,q in((2.15,.94,"0.875"),(4.15,.73,"0.583"),(8,.38,"0.438")): a.text(x,y,q,color=INK,va="center")
    a.text(7.15,.55,"median: 7",color=C,weight="bold",va="center"); a.set_ylim(0,1.05); a.set_xlim(0,10.8); bare(a,"months","still running",True)
@fig("sql")
def _(a):
    K=dict(A=B,B=C); Lf=[("A","€50"),("A","€30"),("B","€20")]; Rt=["A","B","B"]; ly=[2.5,1.5,.5]
    for i,(k,m) in enumerate(Lf):
        for j,q in enumerate(Rt):
            if k==q: x=np.linspace(0,1,40); e=x*x*(3-2*x); a.plot(1.25+x*2.5,ly[i]+(ly[j]-ly[i])*e,color=K[k],lw=2.2)
    for i,(k,m) in enumerate(Lf): a.text(.62,ly[i],f"{k}, {m}",ha="center",va="center",color=INK,weight="bold",bbox=dict(boxstyle="round,pad=.45",fc="none",ec=K[k],lw=1.6))
    for j,q in enumerate(Rt): a.text(4.3,ly[j],q,ha="center",va="center",color=INK,weight="bold",bbox=dict(boxstyle="round,pad=.45",fc="none",ec=K[q],lw=1.6))
    a.text(.62,3.15,"orders",ha="center",color=MUT); a.text(4.3,3.15,"payments",ha="center",color=MUT); a.text(6.9,3.15,"result: 4 lines",ha="center",color=MUT)
    for y,(k,m) in zip((2.6,1.9,1.2,.5),(("A","€50"),("A","€30"),("B","€20"),("B","€20"))): a.text(6.9,y,f"{k}, {m}",ha="center",va="center",color=K[k],weight="bold")
    a.set_xlim(0,8); a.set_ylim(0,3.4); a.axis("off")
@fig("clustering",h=1.8)
def _(a):
    a.axhline(0,color=GRID,lw=1.4)
    X=[2,4,10,12,14]; S=[.8,.75]; g=lambda x:[2,4] if x<7 else [10,12,14]
    for x in X:
        o=[v for v in g(x) if v!=x]; n=[v for v in X if v not in g(x)]; p=np.mean([abs(v-x) for v in o]); q=np.mean([abs(v-x) for v in n]); a.scatter([x],[0],s=90,color=B if x<7 else C,zorder=3,lw=0); a.text(x,-.5,f"{(q-p)/max(p,q):.2f}",ha="center",va="center",color=MUT); a.text(x,.42,str(x),ha="center",va="center",color=INK,weight="bold")
    for m,c in((3,B),(12,C)): a.plot([m],[.92],marker="v",ms=9,color=c); a.text(m+.25,.95,f"centre {m}",color=c,weight="bold",va="center")
    a.set_xlim(.8,15.6); a.set_ylim(-.8,1.25); a.axis("off")
@fig("database")
def _(a):
    s=np.logspace(-7.3,0,200); a.plot(s,3+np.maximum(1,s*2e7),color=C,lw=2.3); a.plot(s,np.full_like(s,4e5),color=B,lw=2.3); a.set_xscale("log"); a.set_yscale("log"); a.axvline(.02,color=GRID,lw=1.2,ls="--"); a.text(.026,2.4e1,"2%",color=MUT); a.text(3e-5,6e1,"with the index",color=C,weight="bold",ha="left"); a.text(1e-7,8e5,"reading everything",color=B,weight="bold",ha="left"); a.set_xticks([1e-6,1e-4,1e-2,1],["0.0001%","0.01%","1%","100%"]); a.set_yticks([1e1,1e3,1e5,1e7],["10","1,000","100,000","10 million"]); a.minorticks_off(); bare(a,"share of the rows that you want","pages read",True)
@fig("health")
def _(a):
    D=[("vaccine",33,200745,B),("salt water",115,201229,C),("refused",121,338778,MUT)]
    for i,(t,k,n,c) in enumerate(D): p=k/n*1e5; e=1.96*k**.5/n*1e5; a.bar([i],[p],.6,color=c,alpha=.78); a.plot([i,i],[p-e,p+e],color=INK,lw=1.6); a.text(i+.07,p+e+1.5,f"{p:.1f}",color=INK,weight="bold",ha="center",va="bottom")
    a.set_xticks(range(3),[d[0] for d in D]); a.set_ylim(0,80); a.set_xlim(-.6,2.6); bare(a,None,"cases for each 100,000",True)
@fig("fool")
def _(a):
    k=np.arange(1,41); a.plot(k,100*(1-.95**k),color=B,lw=2.4); a.scatter([20,24],[100*(1-.95**20),36],s=46,color=[B,C],zorder=4,lw=0); a.text(19.4,69,"20 tries: 64%",ha="right",color=B,weight="bold"); a.text(25,34,"24 linked ways: 36%",color=C,weight="bold",va="center"); a.axhline(5,color=GRID,lw=1.2,ls="--"); a.text(40,7,"one planned test: 5%",ha="right",color=MUT); a.set_ylim(0,100); a.set_xlim(0,41); bare(a,"tries","chance of a false alarm, %",True)
D=pathlib.Path(__file__).resolve().parents[1]/"data/academy"
@fig("svd")
def _(a):
    P=np.loadtxt(D/"picture.csv",delimiter=","); Q=P+25*np.random.default_rng(3).normal(0,1,P.shape); s=np.linalg.svd(P)[1]; q=np.linalg.svd(Q)[1]; k=np.arange(1,97); L=25*(96**.5+144**.5); n=int((q>L).sum()); assert n==14
    a.plot(k,s,color=B,lw=2.2); a.plot(k,q,color=C,lw=2.2); a.axhline(L,color=MUT,lw=1.2,ls="--"); a.text(95,L*1.25,"pure noise ends here",color=MUT,ha="right"); a.text(60,150,"the picture",color=B,weight="bold",ha="right",va="top"); a.text(46,900,"with noise",color=C,weight="bold"); a.set_yscale("log"); a.set_ylim(20,30000); a.set_yticks([100,1000,10000],["100","1,000","10,000"]); a.minorticks_off(); bare(a,"layer","strength",True)
@fig("montecarlo",h=3.0)
def _(a):
    y=np.array([28,8,-3,7,-1,1,18,12.]); s=np.array([15,10,16,11,9,11,10,18.]); m=[11.7,8.0,6.2,7.8,5.1,6.2,10.8,8.6]; i=np.arange(8)
    a.axvline(8.0,color=GRID,lw=1.3); a.hlines(-i-.16,y-s,y+s,color=MUT,lw=1); a.scatter(y,-i-.16,s=30,facecolors="none",edgecolors=MUT,lw=1.4,zorder=3); a.scatter(m,-i+.16,s=42,color=C,lw=0,zorder=4); a.set_yticks(-i,[f"school {c}" for c in "ABCDEFGH"]); a.text(12.9,.36,"together",color=C,weight="bold",va="center"); a.text(44,-.16,"alone",color=MUT,va="center"); a.set_xlim(-22,52); a.set_ylim(-7.6,.8); bare(a,"effect of the coaching in points",None,True); a.spines["left"].set_visible(False); a.tick_params(axis="y",length=0)
@fig("beforeafter")
def _(a):
    import csv,collections; r=collections.defaultdict(list)
    for x in csv.DictReader(open(D/"donors.csv")): r[x["state"]].append((int(x["quarter"]),float(x["signed_up"])*100))
    M={k:[v for _,v in sorted(v)] for k,v in r.items()}; d={k:np.mean(v[3:])-np.mean(v[:3]) for k,v in M.items()}; e=sorted((d[k]-np.mean([d[j] for j in d if j!=k]),k) for k in d); assert abs(dict((k,v) for v,k in e)["California"]+2.25)<.01
    a.axvline(0,color=GRID,lw=1.3); a.scatter([v for v,_ in e],[0]*27,s=70,color=[C if k=="California" else B for _,k in e],alpha=.7,lw=0,zorder=3)
    for k,h,q in(("California",.55,"center"),("New Hampshire",-.55,"center"),("Michigan",.55,"center")): v=[v for v,j in e if j==k][0]; a.text(v,h,k,ha=q,va="center",color=C if k=="California" else INK,weight="bold" if k=="California" else "normal")
    a.set_ylim(-1,1); a.set_xlim(-6.5,14); bare(a,"difference in differences, in points")
F["beforeafter"]=(F["beforeafter"][0],6.3,1.7)+F["beforeafter"][3:]
@fig("machinenumbers")
def _(a):
    n=np.logspace(1,7,50); a.plot(n,.0005*n,color=C,lw=2.4); a.plot(n,.001/12**.5*n**.5,color=B,lw=2.4); a.scatter([1.288e6],[644],color=C,s=46,zorder=4,lw=0); a.text(8e5,760,"our index: 644 points",color=C,ha="right",weight="bold",va="bottom"); a.text(1e6,.6,"rounded",color=B,weight="bold",ha="center",va="bottom"); a.text(1e3,.9,"cut off",color=C,weight="bold",ha="center",va="bottom"); a.set_xscale("log"); a.set_yscale("log"); a.set_xticks([1e1,1e3,1e5,1e7],["10","1,000","100,000","10 million"]); a.set_yticks([1e-2,1,1e2],["0.01","1","100"]); a.set_ylim(5e-4,2e4); a.minorticks_off(); bare(a,"steps","error in points",True)
@fig("forests")
def _(a):
    import contextlib,io as _io,os
    o=os.getcwd(); ns={}; os.chdir(D)
    try:
        with contextlib.redirect_stdout(_io.StringIO()): [exec(compile((D.parents[1]/f"academy-src/content/code/d5_{i}.py").read_text(),"d5","exec"),ns) for i in(1,2)]
    finally: os.chdir(o)
    v=np.cumsum(ns["votes"],axis=0); k=np.arange(1,61); e=[100*ns["wrong"](v[i]/(i+1)) for i in range(60)]; one=100*ns["wrong"](ns["ask"](ns["one"],ns["X"][ns["test"]])); a.axhline(one,color=C,lw=1.5,ls="--"); a.text(60,one+.12,"one careful tree",color=C,ha="right",weight="bold"); a.plot(k,e,color=B,lw=2.3); a.text(30,min(e[20:])-.32,"careless trees that vote",color=B,weight="bold",ha="center",va="top"); a.set_xlim(0,61); a.set_ylim(min(e)-1,max(max(e),one)+.6); bare(a,"trees","error on new mails, %",True)
@fig("embeddings")
def _(a):
    k=[2,5,10,20,50]; v=[16,69,86,81,71]; a.plot(range(5),v,color=B,lw=2.3,marker="o",ms=7); [a.text(i,y+4,f"{y}%",ha="center",color=B,weight="bold") for i,y in enumerate(v)]
    for y,t in((8,"luck"),(63,"raw counts")): a.axhline(y,color=GRID,lw=1.2,ls="--"); a.text(4.45 if y<9 else .35,y+2,t,color=MUT,ha="right" if y<9 else "center")
    a.set_xticks(range(5),k); a.set_ylim(0,100); a.set_xlim(-.4,4.5); bare(a,"directions kept","nearest word from the same group, %",True)
@fig("privacy")
def _(a):
    t=["sex","age","age, sex","age, sex,\nstatus","state, age,\nsex","all four"]; v=[0,1,8,29,82,90]
    a.bar(range(6),v,.62,color=[B]*4+[C]*2,alpha=.8); [a.text(i,y+2,f"{y}%",ha="center",color=INK,weight="bold") for i,y in enumerate(v)]; a.set_xticks(range(6),t); a.set_ylim(0,104); bare(a,None,"alone in the sample, %",True)
@fig("climate")
def _(a):
    import csv; c=list(csv.DictReader(open(D/"climate.csv"))); g=lambda k:np.array([float(x[k]) for x in c]); y=g("year"); o=g("temperature")
    def run(f,l):
        T=0;R=[]
        for v in f-f[:30].mean(): T+=(v-l*T)/8; R.append(T)
        return np.array(R)-np.mean(R[:30])
    n=run(g("sun")+g("volcanoes"),.35); b=run(g("sun")+g("volcanoes")+g("human"),1.95); a.plot(y,o,color=MUT,lw=1.1,alpha=.8); a.plot(y,b,color=C,lw=2.3); a.plot(y,n,color=B,lw=2.3); a.text(2020.5,b[-1],"everything",color=C,weight="bold",va="center"); a.text(2020.5,n[-1],"Sun and\nvolcanoes",color=B,weight="bold",va="center"); a.text(1972,.98,"measured",color=MUT,ha="center"); a.set_xlim(1880,2045); a.set_xticks([1880,1920,1960,2000]); bare(a,None,"degrees above 1880 to 1909",True)
@fig("theories")
def _(a):
    P=["Mercury","Venus","Earth"]; M=[42.98,8.62,3.84]; H=[42.98,16.83,10.351]; E=[42.98,8.62,3.84]; x=np.arange(3)
    for d,v,c,t in((-.25,M,MUT,"measured"),(0,E,B,"Einstein"),(.25,H,C,"Hall, adjusted to Mercury")): a.bar(x+d,v,.23,color=c,alpha=.82,label=t); [a.text(i+d,q+.9,f"{q:.1f}",ha="center",color=INK,fontsize=8.5) for i,q in enumerate(v)]
    a.legend(frameon=False,loc="upper right",labelcolor=INK); a.set_xticks(x,P); a.set_ylim(0,50); bare(a,None,"seconds of arc a century",True)
def draw(k,web):
    f,w,h,n,_=F[k]
    if web and n<3 and k!="eigen": w,h=5.1,h*1.06
    mpl.rcParams.update({"font.family":["Inter"] if web else ["Latin Modern Sans","DejaVu Sans"],"font.size":10+web,"axes.labelsize":10+web,"xtick.labelsize":9+web,"ytick.labelsize":9+web,"legend.fontsize":9.5+web,"svg.fonttype":"none","svg.hashsalt":k,"axes.unicode_minus":True,"figure.facecolor":"none","axes.facecolor":"none","savefig.facecolor":"none","pdf.fonttype":3})
    g,a=plt.subplots(1,n,figsize=(w,h),layout="constrained"); f(a); return g
def pdf(k,p): g=draw(k,0); g.savefig(p,metadata=dict(CreationDate=None,Creator=None,Producer=None)); plt.close(g)
def svg(k,alt=""):
    g=draw(k,1); b=io.StringIO(); g.savefig(b,format="svg",metadata=dict(Date=None,Creator=None)); plt.close(g); s=b.getvalue(); s=s[s.index("<svg"):]
    s=re.sub(r"<metadata>.*?</metadata>|<style.*?</style>|<!--.*?-->|<\?xml.*?\?>","",s,flags=re.S)
    for c,v in VAR.items(): s=s.replace(c,f"var({v})")
    s=re.sub(r'\bid="([^"]+)"',lambda m:f'id="n{k}-{m[1]}"',s); s=re.sub(r'(xlink:href="#|url\(#)',lambda m:m[1]+f"n{k}-",s); s=re.sub(r"'Inter'[^;\"]*","var(--fnt,inherit)",s)
    s=re.sub(r'(\d+\.\d\d)\d+',r'\1',s); s=re.sub(r"\n\s*"," ",s); s=re.sub(r'<svg[^>]*viewBox="([^"]+)"[^>]*>',lambda m:f'<svg viewBox="{m[1]}" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="{alt}">',s,count=1); return s.strip()
@fig("logic",h=2.3)
def _(a):
    W=[w for w in it.product("47","47","AK","AK") if w[0]=="7" or w[3]=="A"]; assert len(W)==12; Q=[(i,j) for i in range(4) for j in range(i+1,4)]; n=lambda T:sum((0 in T and w[0]=="7") or (3 in T and w[3]=="A") for w in W); D=sorted((n(T)," and ".join("AK47"[i] for i in T)) for T in Q)
    a.barh(range(6),[d[0] for d in D],.62,color=[C if d[0]==12 else B for d in D],alpha=.8); [a.text(d[0]+.15,i,str(d[0]),va="center",color=INK,weight="bold") for i,d in enumerate(D)]; a.set_yticks(range(6),[d[1] for d in D]); a.set_xlim(0,13); bare(a,"broken worlds noticed, of 12",None,True)
@fig("proof")
def _(a):
    from math import comb; n=np.arange(1,8); p=[1+comb(int(k),2)+comb(int(k),4) for k in n]; assert p==[1,2,4,8,16,31,57]
    a.plot(n,2.**(n-1),color=MUT,lw=1.6,ls="--"); a.plot(n,p,color=B,lw=2.2,marker="o",ms=6); [a.text(k+.10,v-3.2,str(v),color=C if k>5 else INK,weight="bold",va="center") for k,v in zip(n,p) if k>3]; a.text(6.25,42,"doubling",color=MUT,ha="right",va="bottom"); a.set_ylim(0,68); a.set_xlim(.8,7.5); bare(a,"points on the circle","pieces",True)
@fig("functions",h=2.9)
def _(a):
    from math import gcd; no={}; i=0
    for s in range(2,14):
        for t in range(1,s):
            if gcd(t,s-t)==1: i+=1; no[(t,s-t)]=i
    assert no[(3,7)]==29
    for t in range(1,6):
        for b in range(1,9): r=gcd(t,b)>1; a.text(b,-t,f"{t}/{b}",color=GRID if r else INK,ha="center",va="center",fontsize=11); None if r else a.text(b+.24,-t+.26,str(no[(t,b)]),color=C,ha="left",va="center",fontsize=7.5,weight="bold")
    for s in range(3,7): a.plot([s-1-.26,1+.26],[-1-.26,-(s-1)+.26],color=B,lw=1,alpha=.45,zorder=0)
    a.set_xlim(.5,8.8); a.set_ylim(-5.5,-.4); a.axis("off")
@fig("counting")
def _(a):
    n=np.arange(1,81); p=np.array([1-np.prod([(365-i)/365 for i in range(k)]) for k in n])*100; a.plot(n,p,color=B,lw=2.4); a.axhline(50,color=GRID,lw=1.2,ls="--"); a.scatter([23,57],[p[22],p[56]],s=46,color=C,zorder=4,lw=0); a.text(24.5,44,f"23 people: {p[22]:.1f}%",color=C,weight="bold"); a.text(57,89,f"57 people: {p[56]:.0f}%",color=C,weight="bold",ha="center"); a.set_ylim(0,104); a.set_xlim(0,81); bare(a,"people in the room","chance of a shared birthday, %",True)
@fig("matrices")
def _(a):
    A=np.array([[1,.2,.3],[.5,.5,.5],[2,.1,.2]]); q=np.linalg.solve(A,[4.1,6,4.1]); M=A.copy(); M[2]=A[0]+A[1]+[0,0,.01]; c=np.arange(6); P=np.array([np.linalg.solve(M,M@q+[0,0,v/100]) for v in c])
    for j,(t,k) in enumerate((("flour",MUT),("sugar",B),("butter",C))): a.plot(c,P[:,j],color=k,lw=2.3,marker="o",ms=4.5); a.text(5.12,P[-1,j],f"{t} {P[-1,j]:.2f}".replace("-","−"),color=k,weight="bold",va="center")
    a.axhline(0,color=GRID,lw=1.2); a.set_xlim(-.1,6.1); bare(a,"cents too much on the third bill","price per kilo",True)
@fig("calculus")
def _(a):
    s=np.array([0,1.89,2.88,3.78,4.64,5.47,6.29,7.10,7.92,8.75,9.58]); d=np.diff(s); v=10/d; lo,hi=10/(d+.01),10/(d-.01); x=np.arange(5,100,10); assert round(v.max(),2)==12.35
    a.bar(x,v,8.6,color=[C if i==6 else B for i in range(10)],alpha=.8); a.vlines(x,lo,hi,color=INK,lw=1.8); [a.text(q,1.0,f"{w:.2f}",color="#ffffff",ha="center",fontsize=8,weight="bold") for q,w in zip(x,v)]; a.axhline(100/9.58,color=MUT,lw=1.3,ls="--"); a.text(3,100/9.58+.35,"whole race 10.44",color=MUT); a.set_xticks(range(0,101,10)); a.set_ylim(0,13.9); a.set_xlim(-1,101); bare(a,"metres","speed, m/s",True)
@fig("looking")
def _(a):
    import csv; YY="#a86a00"; L=list(csv.DictReader(open(pathlib.Path(__file__).resolve().parents[1]/"data/python/gapminder.csv"))); Y=sorted({int(r["year"]) for r in L}); g=lambda c:[float(r["life_expectancy"]) for r in sorted(L,key=lambda r:int(r["year"])) if r["country"]==c]
    M=[np.mean([float(r["life_expectancy"]) for r in L if int(r["year"])==y]) for y in Y]; a.plot(Y,M,color=INK,lw=2.8); a.text(2008,M[-1],"mean of 142",va="center",weight="bold",color=INK)
    for c,k in(("Rwanda",C),("Cambodia",YY),("Zimbabwe",B)): a.plot(Y,g(c),color=k,lw=2); a.text(2008,g(c)[-1]+(1 if c=="Rwanda" else -.6 if c=="Zimbabwe" else 0),c,color=k,va="center",weight="bold")
    a.set_xlim(1951,2019); a.set_xticks(range(1955,2006,10)); a.set_ylim(20,70); bare(a,None,"life expectancy, years",True)
@fig("bayes")
def _(a):
    p=np.logspace(-4,-.02,200); q=p/(p+.05*(1-p)); a.semilogx(p*100,q*100,color=B,lw=2.5)
    for v,t in((.001,"1 in 1,000"),(.01,"1 in 100"),(.1,"1 in 10")): w=v/(v+.05*(1-v))*100; a.scatter([v*100],[w],s=44,color=C,zorder=4,lw=0); a.text(v*82,w+5,f"{t}: {w:.0f}%",color=C,weight="bold",ha="right")
    a.set_xticks([.01,.1,1,10,100],["0.01%","0.1%","1%","10%","100%"]); a.minorticks_off(); a.set_ylim(0,103); bare(a,"ill before the test","ill after a positive test, %",True)
@fig("steps",h=2.15)
def _(a):
    n=np.logspace(0,6,200); a.loglog(n,n,color=C,lw=2.4); a.loglog(n,np.maximum(1,np.ceil(np.log2(n+1))),color=B,lw=2.4); a.text(1.6e4,5e4,"one after the other",color=C,ha="right",weight="bold"); a.text(1.3e6,20,"20",color=B,va="center",weight="bold"); a.text(6e4,4.4,"by halves",color=B,weight="bold",ha="center"); a.text(1.3e6,1e6,"1,000,000",color=C,va="center",weight="bold")
    a.set_xlim(1,1.6e7); a.set_xticks([1,100,1e4,1e6],["1","100","10,000","1,000,000"]); a.set_yticks([1,100,1e4,1e6],["1","100","10,000","1,000,000"]); a.minorticks_off(); bare(a,"numbers in the row","questions at most",True)
@fig("ground",h=1.65)
def _(a):
    g=lambda v:1/np.sqrt(1-v*v); t=1917/(.9952*299.792458)/2.197; w=[563*np.exp(-t),563*np.exp(-t/((g(.9952)+g(.989))/2)),412]; assert [round(v) for v in w]==[30,399,412]
    a.barh([2,1,0],w,.6,color=[MUT,B,C],alpha=.85); [a.text(v+6,y,f"{v:.0f}",va="center",weight="bold",color=INK) for v,y in zip(w,(2,1,0))]; a.set_yticks([2,1,0],["one time for all","slow clocks","counted"]); a.set_xlim(0,470); bare(a,"muons in an hour near the sea",None,True)
@fig("shapes",h=2.3)
def _(a):
    from math import exp,factorial
    k=np.arange(6); n=[109,65,22,3,1,0]; e=[200*exp(-.61)*.61**i/factorial(i) for i in k]; assert round(e[0],1)==108.7; a.bar(k,n,.66,color=B,alpha=.8); a.plot(k,e,color=C,lw=1.2,ls=":"); a.scatter(k,e,s=44,color=C,zorder=4,lw=0); [a.text(i+.12,v+5,str(v),color=INK,weight="bold",ha="left") for i,v in zip(k,n)]; a.set_ylim(0,122); a.set_xlim(-.5,5.5); bare(a,"deaths in one corps in one year","corps-years",True)
@fig("downhill",h=2.4)
def _(a):
    H=np.array([[2.,1],[1,6]]); f=lambda p:.5*p@H@p; R_=np.linspace(.005,.345,300); V=[]
    for r in R_:
        p=np.array([2.,1])
        for _ in range(50): p=p-r*H@p
        V.append(max(f(p),1e-13))
    b=2/np.linalg.eigvalsh(H)[1]; assert round(b,2)==.32; a.semilogy(R_,V,color=B,lw=2.5); a.axhline(9,color=MUT,lw=1.2,ls="--"); a.text(.005,22,"height at the start",color=MUT); a.axvline(b,color=C,lw=1.6); a.text(b-.004,1e3,"border 0.32",color=C,ha="right",weight="bold"); a.set_ylim(1e-13,1e6); a.set_yticks([1e-12,1e-6,1],["$10^{-12}$","$10^{-6}$","1"]); a.minorticks_off(); bare(a,"step size","height after 50 steps",True)
@fig("science",h=2.6)
def _(a):
    Y=[1841,1842,1843,1844,1845,1846]; f=[237/3036,518/3287,274/3060,260/3157,241/3492,459/4010]; s=[86/2442,202/2659,164/2739,68/2956,66/3241,105/3754]
    a.axvspan(1847.37,1848.5,color=GRID,alpha=.45,lw=0); a.text(1847.9,17.2,"washing",ha="center",color=INK)
    a.plot(Y,np.array(f)*100,color=C,lw=2.4,marker="o",ms=5); a.plot(Y,np.array(s)*100,color=B,lw=2.4,marker="o",ms=5); a.plot([1846,1848],[f[-1]*100,45/3556*100],color=C,lw=1.6,ls=":"); a.plot([1846,1848],[s[-1]*100,1.33],color=B,lw=1.6,ls=":"); a.scatter([1848],[45/3556*100],s=40,color=C,zorder=5,lw=0); a.scatter([1848],[1.33],s=70,facecolors="none",edgecolors=B,lw=1.6,zorder=6)
    a.text(1843.4,10.4,"first clinic",color=C,weight="bold"); a.text(1844.1,3.9,"second clinic",color=B,weight="bold"); a.set_ylim(0,18.5); a.set_xlim(1840.6,1848.6); a.set_xticks([1841,1843,1845,1848]); bare(a,None,"mothers who died, %",True)
@fig("doubt",h=2.3)
def _(a):
    d=np.arange(1,10); n=[68,37,29,19,24,16,9,9,7]; e=218*np.log10(1+1/d); a.bar(d,n,.68,color=B,alpha=.8); a.plot(d,e,color=C,lw=1.2,ls=":"); a.scatter(d,e,s=40,color=C,zorder=4,lw=0); a.set_xticks(d); a.set_ylim(0,75); bare(a,"first digit","countries and areas",True)
@fig("project",h=2.3)
def _(a):
    r=np.random.default_rng(5); day=np.arange(730); w=day%7; q=(100+np.array([0,-8,-5,0,15,45,-20])[w]+.02*day+r.normal(0,12,730)).round(); o=day<550; X=np.column_stack([w==k for k in range(7)]+[day]).astype(float); m=X@np.linalg.lstsq(X[o],q[o],rcond=None)[0]
    x=np.arange(-15,36); y=[(4*np.minimum(m[~o]+k,q[~o])-(m[~o]+k)).mean() for k in x]; assert round(y[15],1)==331.5 and round(y[23],1)==334.2; a.plot(x,y,color=B,lw=2.5); a.scatter([0,8],[y[15],y[23]],s=46,color=[MUT,C],zorder=4,lw=0); a.text(-1,y[15]+1.2,"the forecast: 331.5",ha="right",color=MUT); a.text(9,y[23]+1.6,"eight more: 334.2",color=C,weight="bold"); a.set_ylim(306,340); a.set_xlim(-15,35); bare(a,"loaves beyond the forecast","earned per day",True)
@fig("bell",h=2.25)
def _(a):
    r=np.random.default_rng(3); n=np.exp(r.normal(np.log(25000),1.4,3000)).astype(int); c=r.poisson(n*1e-3); q=c/n*1e4; x=np.logspace(2.7,6.2,200); s=2*np.sqrt(10/ (x*1e-4)/10)*1.0
    s=2*10/np.sqrt(x*1e-3); a.scatter(n,np.minimum(q,38),s=4,color=B,alpha=.35,lw=0); a.semilogx(x,10+s,color=C,lw=1.8); a.semilogx(x,np.where(10-s>0,10-s,np.nan),color=C,lw=1.8); a.axhline(10,color=INK,lw=1.1,ls="--"); a.set_xlim(500,1.6e6); a.set_ylim(-1,39); a.set_xticks([1e3,1e4,1e5,1e6],["1,000","10,000","100,000","1,000,000"]); a.minorticks_off(); a.text(1.3e6,12,"the truth: 10",ha="right",color=INK); bare(a,"people in the county","cases per 100,000 and year",True)
@fig("hypothesis",h=2.4)
def _(a):
    D=[("numbers",41,42,4,49),("words",14,14,0,12),("adding",29,31,3,31),("seen / not seen",50,56,2,35)]
    for i,(t,p,n,q,m) in enumerate(D):
        for dx,k,z,c in((-.19,p,n,B),(.19,q,m,C)): v=100*k/z; a.bar(i+dx,max(v,.8),.35,color=c,alpha=.85); a.text(i+dx,v+2.5,f"{k}/{z}",ha="center",color=c,weight="bold")
    a.set_xticks(range(4),[d[0] for d in D]); a.set_ylim(0,138); a.text(3.6,128,"knows, or is seen",color=B,ha="right",weight="bold"); a.text(3.6,115,"does not, or is hidden",color=C,ha="right",weight="bold"); a.set_xlim(-.6,3.65); bare(a,None,"right answers, %",True)
@fig("cleaning",h=1.9)
def _(a):
    import csv; L=[(float(r["population"]),r["gdp_per_person"]) for r in csv.DictReader(open(pathlib.Path(__file__).resolve().parents[1]/"data/python/countries_2022.csv"))]; r=np.random.default_rng(1); W=[p for p,g in L if g],[p for p,g in L if not g]; assert [len(w) for w in W]==[164,54]
    for y,w,c,t in((1,W[0],B,"income known: 164"),(0,W[1],C,"income missing: 54")): a.scatter(w,y+r.uniform(-.2,.2,len(w)),s=15,color=c,alpha=.55,lw=0); a.plot([np.median(w)]*2,[y-.3,y+.3],color=INK,lw=2.2); a.text(1.3e3,y+.30,t,color=c,weight="bold")
    a.set_xscale("log"); a.set_xticks([1e4,1e6,1e8],["10,000","1 million","100 million"]); a.minorticks_off(); a.set_xlim(1.1e3,2.2e9); a.set_ylim(-.45,1.6); bare(a,"people in the country. The strokes mark the middle")
@fig("ideas",h=2.1)
def _(a):
    T=[.78,.99,1.07,1.77,1.95,2.58,3.58]; f=lambda g:1 if sum(g>t for t in T)%2==0 else -1; r=np.random.default_rng(6); x=np.linspace(-38,38,305); p=np.array([f(abs(v)/11) for v in x]); m=p+r.normal(0,.9,305); k=np.ones(5)/5
    a.plot(x[2:-2],np.convolve(m,k,"valid"),color=B,lw=1.2); a.step(x,p,color=C,lw=2,where="mid"); a.axvline(0,color=MUT,lw=1.2,ls="--"); a.text(.6,2.25,"ridge",color=MUT); a.set_ylim(-2.3,2.7); a.set_yticks([-1,1],["reversed","as today"]); bare(a,"km from the ridge",None,True); a.set_xlim(-38,38)
@fig("once",h=2.1)
def _(a):
    n=np.arange(0,61); a.plot(n,n,color=C,lw=2.6); a.plot(n[1:],np.ones(60),color=B,lw=2.6); a.text(41,47,"one big table",color=C,weight="bold",ha="right"); a.text(59,5,"a table of customers: always 1",color=B,weight="bold",ha="right"); a.set_xlim(0,61); a.set_ylim(0,62); bare(a,"orders of this customer","cells to be changed",True)
@fig("chance",h=2.3)
def _(a):
    n=np.linspace(3,300,300)
    for d,c,x in((.2,C,250),(.5,Y,62),(.8,B,12)): y=st.norm.cdf(d*np.sqrt(n/2)-1.96); a.plot(n,100*y,color=c,lw=2.4); a.text(*((76,64) if d==.5 else (x,100*np.interp(x,n,y)+4) if d<.5 else (29,66)),f"effect {d}" if d!=.8 else "",color=c,weight="bold",ha="left" if d==.5 else "right")
    a.annotate("effect 0.8",(24,79),(9,107),color=B,weight="bold",va="bottom"); a.axhline(80,color=MUT,lw=1,ls="--"); a.set_xlim(0,300); a.set_ylim(0,120); a.set_yticks([0,20,40,60,80,100]); bare(a,"people in each group","power, %",True)
@fig("envelope",h=2.2)
def _(a):
    r=R(3); D={}
    for k in("coin","doc"):
        v=[]
        for _ in range(1000): i=r.normal(size=60); g=r.random(60)<.5 if k=="coin" else i+r.normal(0,.7,60)<0; v.append(i[g].mean()-i[~g].mean())
        D[k]=v
    b=np.linspace(-2.2,1,65); a.hist(D["coin"],b,color=B,alpha=.75); a.hist(D["doc"],b,color=C,alpha=.75); a.axvline(0,color=INK,lw=1.4); a.text(.62,60,"the coin",color=B,weight="bold",ha="center"); a.text(-1.95,60,"the doctor",color=C,weight="bold",ha="center"); bare(a,"treated group: less ill (left) or more ill (right) from the start")
@fig("workbench",h=2.2)
def _(a):
    t=np.linspace(0,10,200)
    for k,c,x in((5,B,6),(20,Y,2.2),(60,C,.0)): a.plot(t,100*.97**(k*t),color=c,lw=2.4); a.text(x+.15 if k<60 else .72,100*.97**(k*x)+3 if k<60 else 4,f"{k} packages" if k<60 else "",color=c,weight="bold"); k==60 and a.text(.12,3,"60",color=c,weight="bold")
    a.set_xlim(0,10); a.set_ylim(0,103); bare(a,"years","still runs, %",True)
@fig("examples",h=2.3)
def _(a):
    r=R(4); f=lambda x:.45*np.sin(3*x); K=[1,3,5,9,15,25,45,75,125,175]; Z=np.zeros((2,len(K))); m=16
    for _ in range(m):
        P=r.uniform(-1,1,(200,2)); t=P[:,1]>f(P[:,0]); y=np.where(r.random(200)<.15,~t,t); Q=r.uniform(-1,1,(600,2)); q=Q[:,1]>f(Q[:,0])
        for j,(U,V) in enumerate(((P,y),(Q,q))):
            o=np.argsort(((U[:,None]-P[None])**2).sum(2),1)
            for i,k in enumerate(K): h=(y[o[:,:k]].mean(1)>.5)==V; Z[j,i]+=(h.mean() if j==0 else .15+.7*h.mean())/m
    a.axhline(85,color=MUT,lw=1,ls="--"); a.text(170,86.5,"best possible",color=MUT,ha="right"); a.plot(K,100*Z[0],color=C,lw=2.4,marker="o",ms=4); a.plot(K,100*Z[1],color=B,lw=2.4,marker="o",ms=4); a.text(1.6,97,"old cases",color=C,weight="bold"); a.text(1.15,69,"new cases",color=B,weight="bold"); a.set_xscale("log"); a.set_xticks([1,5,15,45,125],["1","5","15","45","125"]); a.minorticks_off(); a.set_ylim(60,103); bare(a,"neighbours that are asked","right, %",True)
@fig("surprise",h=2.4)
def _(a):
    n=dict(zip("abcdefghijklmnopqrstuvwxyz",[17027,3238,5472,7836,27684,4574,3534,12133,13188,136,1666,8273,5170,14184,16743,3720,385,12668,15132,20645,5496,2010,5349,704,3868,175])); M=dict(zip(n,".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..".split())); L=sorted(n,key=lambda c:-n[c]); T=[sum(1 if x=="." else 3 for x in M[c])+len(M[c])+2 for c in L]; S=sum(n.values())
    a.bar(range(26),[100*n[c]/S for c in L],.7,color=B,alpha=.75); a.scatter(range(26),T,s=26,color=C,zorder=3); a.set_xticks(range(26),L); a.text(10.6,4.4,"share of the letter, %",color=B,weight="bold"); a.text(3.8,14.6,"length of its sign",color=C,weight="bold"); a.set_ylim(0,19); bare(a,None,None,True); a.set_xlim(-.7,25.7)
@fig("likelihood",h=2.3)
def _(a):
    N=np.arange(420,3001,4)
    for n,k,c,x in((80,8,C,(2350,-1.05)),(320,32,B,(1690,-4.4))): L=st.hypergeom.logpmf(k,N,100,n); a.plot(N,L-st.hypergeom.logpmf(k,np.arange(420,3001),100,n).max(),color=c,lw=2.4); a.text(*x,f"{k} of {n} marked",color=c,weight="bold",ha="center" if n==80 else "left")
    a.axhline(-1.92,color=MUT,lw=1,ls="--"); a.set_ylim(-6,.5); a.set_xlim(420,3000); a.set_xticks([500,1000,1500,2000,2500,3000],["500","1,000","1,500","2,000","2,500","3,000"]); bare(a,"fish in the lake","below the top",True)
@fig("counterfactual",h=2.2)
def _(a):
    r=R(5); D={}
    for k in("lot","keen"):
        v=[]
        for _ in range(1000): y=r.normal(20,4,100); g=r.random(100).argsort()<50 if k=="lot" else (-(y+r.normal(0,4,100))).argsort().argsort()<50; v.append((y[g]+2).mean()-y[~g].mean())
        D[k]=v
    b=np.linspace(-1.5,10,75); a.hist(D["lot"],b,color=B,alpha=.75); a.hist(D["keen"],b,color=C,alpha=.75); a.axvline(2,color=INK,lw=1.4); a.set_ylim(0,112); a.text(1.8,101,"truth",ha="right",color=INK); a.text(4.0,60,"by lot",color=B,weight="bold",ha="center"); a.text(8.6,60,"the keen",color=C,weight="bold",ha="center"); bare(a,"difference that one sees")
@fig("testing",h=2.2)
def _(a):
    n=np.logspace(0,4,200)
    for q,c,x,t in((.1,B,1.15,"1 of 10"),(.01,Y,22,"1 of 100"),(.001,C,115,"1 of 1,000")): a.plot(n,100*(1-(1-q)**n),color=c,lw=2.4); a.text(x,48,t,color=c,weight="bold")
    a.set_xscale("log"); a.set_xticks([1,10,100,1000,10000],["1","10","100","1,000","10,000"]); a.minorticks_off(); a.set_xlim(1,1e4); a.set_ylim(0,104); bare(a,"random tests","found, %",True)
@fig("winner",h=2.3)
def _(a):
    r=R(2); M=[1,2,3,5,10,20,40,100,200]
    for n,c,t,y in((100,C,"100 test cases",61.6),(1000,B,"1,000 test cases",55.0)): V=[100*r.binomial(n,.5,(3000,m)).max(1).mean()/n for m in M]; a.plot(M,V,color=c,lw=2.4,marker="o",ms=4); a.text(190 if n==1000 else 60,y if n==1000 else 63.1,t,color=c,weight="bold",ha="right")
    a.axhline(50,color=MUT,lw=1,ls="--"); a.set_xscale("log"); a.set_xticks([1,3,10,40,200],["1","3","10","40","200"]); a.minorticks_off(); a.set_ylim(49,66); bare(a,"settings that were tried","score of the best, %",True)
@fig("backprop",h=2.2)
def _(a):
    x=np.linspace(-4,4,401); s=1/(1+np.exp(-x)); a.plot(x,s*(1-s),color=B,lw=2.4); a.plot(x,1-np.tanh(x)**2,color=C,lw=2.4); a.plot(x,np.where(x>0,1,0),color=G,lw=2.4); a.text(-2.9,.17,"sigmoid",color=B,weight="bold",ha="center"); a.text(-1.25,.62,"tanh",color=C,weight="bold",ha="center"); a.text(2.4,.88,"ReLU",color=G,weight="bold",ha="center"); a.set_ylim(-.03,1.1); a.set_xlim(-4,4); bare(a,"sum that enters the cell","slope",True)
@fig("shrinkage",h=2.4)
def _(a):
    P=lambda v:np.vander(v,10,increasing=True); x=np.linspace(-1,1,15); n=np.linspace(-.95,.95,39); S=np.logspace(-4,2,60); Z=[]
    for s in S: D=s*np.eye(10); D[0,0]=0; H=P(n)@np.linalg.solve(P(x).T@P(x)+D,P(x).T); Z.append((((H@np.sin(3*x)-np.sin(3*n))**2).mean(),.16*(H**2).sum(1).mean()))
    Z=np.array(Z); a.semilogx(S,Z[:,0],color=B,lw=2.2); a.semilogx(S,Z[:,1],color=C,lw=2.2); a.semilogx(S,Z.sum(1),color=INK,lw=2.6); k=Z.sum(1).argmin(); a.scatter([S[k]],[Z.sum(1)[k]],s=40,color=INK,zorder=4); a.set_ylim(0,.2); a.set_xlim(1e-4,30); a.set_xticks([1e-4,1e-2,1,10],["0.0001","0.01","1","10"]); a.minorticks_off(); a.text(1.5e-4,.052,"scatter",color=C,weight="bold"); a.text(.0011,.012,"bias, squared",color=B,weight="bold"); a.text(.55,.166,"together",color=INK,weight="bold",ha="right"); bare(a,"price for large weights","mean squared error",True)
@fig("twins",h=2.2)
def _(a):
    r=R(2); n=3000; g=r.normal(45,12,n); d=r.exponential(10,n); p=1/(1+np.exp(-(-3+.04*(g-45)+.16*d))); t=r.random(n)<p; b=np.linspace(0,1,31); a.hist(p[~t],b,color=B,alpha=.75); a.hist(p[t],b,color=C,alpha=.75); a.set_yscale("log"); a.set_ylim(1,1500); a.set_yticks([1,10,100,1000],["1","10","100","1,000"]); a.minorticks_off(); a.text(.27,620,"not helped",color=B,weight="bold"); a.text(.98,300,"helped",color=C,weight="bold",ha="right"); a.set_xlim(0,1); bare(a,"score: chance of being helped","people",True)
@fig("growth",h=2.7)
def _(a):
    n=np.logspace(0,6,200)
    for y,c,t,p in((np.log2(n),B,"halving",(2e4,1.7)),(n,G,"one by one",(6e4,6e3)),(n*np.log2(np.maximum(n,1.01)),Y,"good sorting",(5e5,6e7)),(n*n,C,"each with each",(1.2e3,2.6e8)),(2.**np.minimum(n,60),INK,"all selections",(50,3e11))): a.loglog(n,np.maximum(y,.5),color=c,lw=2.3); a.text(*p,t,color=c,weight="bold",ha="right" if t in("good sorting","each with each") else "left")
    a.set_ylim(1,1e13); a.set_xlim(1,1e6); a.set_xticks([1,100,1e4,1e6],["1","100","10,000","1 million"]); a.set_yticks([1,1e6,1e12],["1","1 million","1 million million"]); a.minorticks_off(); bare(a,"things","steps",True)
@fig("seventy",w=4.4,h=3.3)
def _(a):
    r=R(4); z=r.normal(-.6,1.3,60000); p=1/(1+np.exp(-z)); y=r.random(60000)<p; q=1/(1+np.exp(-2.5*z)); a.plot([0,100],[0,100],color=MUT,lw=1.2,ls="--")
    for v,c in((p,B),(q,C)): k=np.minimum((v*10).astype(int),9); a.plot([100*v[k==i].mean() for i in range(10)],[100*y[k==i].mean() for i in range(10)],color=c,lw=2.2,marker="o",ms=5)
    a.set_xlim(0,100); a.set_ylim(0,100); a.text(74,92,"honest",color=B,weight="bold",ha="right"); a.text(97,58,"loud",color=C,weight="bold",ha="right"); bare(a,"said, %","it rained, %",True)
@fig("search",h=2.2)
def _(a):
    L=[1,2,4,8,16,20,39,62,116,152,286,396,748,1024,1893,2512,4485,5638,9529,10878,16993,17110,23952,20224,24047,15578,14560,6274,3910,760,221,2]; assert sum(L)==181440; a.bar(range(32),L,.8,color=B,alpha=.85); a.set_yticks([0,10000,20000],["0","10,000","20,000"]); a.set_xlim(-.7,31.7); bare(a,"moves from the solution","positions",True)
@fig("sharks",w=4.6,h=3.0)
def _(a):
    f=lambda x,y:np.array([x*(1-.1*y),y*(.02*x-.6)])
    for w,c in(("e",C),("r",B)):
        v=np.array([45.,14.]); P=[v]
        for _ in range(620 if w=="e" else 200):
            if w=="e": v=v+.05*f(*v)
            else: k=f(*v); l=f(*(v+.025*k)); m=f(*(v+.025*l)); n=f(*(v+.05*m)); v=v+.05/6*(k+2*l+2*m+n)
            P.append(v)
        P=np.array(P); a.plot(P[:,0],P[:,1],color=c,lw=2.4 if w=="r" else 1.3)
    a.scatter([30],[10],s=36,color=INK,zorder=4); a.text(32,10,"at rest",color=INK,va="center"); a.text(66,21.5,"simple steps",color=C,weight="bold"); a.text(31,12.6,"the true loop",color=B,weight="bold",ha="center"); a.set_xlim(0,95); a.set_ylim(0,25); bare(a,"fish","sharks",True)
@fig("nile",h=2.3)
def _(a):
    d=np.genfromtxt(DATA/"nile.csv",delimiter=",",skip_header=1); t,v=d.T; a.plot(t,v,color=B,lw=1.6,marker="o",ms=2.6); k=t<=1898
    for s in(k,~k): a.plot([t[s][0],t[s][-1]],[v[s].mean()]*2,color=INK,lw=2.6); a.text(t[s][-1]+(1.5 if s[0] else 1),v[s].mean(),f"{v[s].mean():,.0f}",color=INK,weight="bold",va="center")
    a.set_ylim(400,1450); a.set_xlim(1869,1977); a.set_yticks([500,1000],["500","1,000"]); bare(a,"year","100 million m³",True)
@fig("pipes",h=2.5)
def _(a):
    r=R(5); x=100*(r.random(700)+r.random(700))/2; y=30+.25*x+6*(x>=60)+10*(r.random(700)+r.random(700)-1); g=x>=60; a.scatter(x[~g],y[~g],s=6,color=B,alpha=.45,lw=0); a.scatter(x[g],y[g],s=6,color=C,alpha=.45,lw=0); a.axvline(60,color=MUT,lw=1.2,ls="--")
    for s,q in(((x<60)&(x>45),(45,60)),(g&(x<75),(60,75))): p=np.polyfit(x[s],y[s],1); a.plot(q,np.polyval(p,q),color=INK,lw=3)
    a.set_xlim(5,97); a.text(58.5,64,"without",color=B,weight="bold",ha="right"); a.text(61.5,64,"with a scholarship",color=C,weight="bold"); a.set_ylim(25,68); bare(a,"points","result",True)
@fig("street",w=4.2,h=3.2)
def _(a):
    r=R(3); X=np.vstack([r.normal((-1.6,-.8),.55,(14,2)),r.normal((1.6,.9),.55,(14,2))]); y=np.repeat([-1,1],14); best=(0,)
    for q in np.linspace(0,np.pi,7201): u=np.array([np.cos(q),np.sin(q)]); p=X@u; w=p[y>0].min()-p[y<0].max(); best=max(best,(w,q),key=lambda v:v[0])
    w,q=best; u=np.array([np.cos(q),np.sin(q)]); p=X@u; lo,hi=p[y<0].max(),p[y>0].min(); m=(lo+hi)/2; n=np.array([-u[1],u[0]]); L=np.linspace(-6,6,2)[:,None]
    for c,s in((lo,"--"),(hi,"--"),(m,"-")): Z=c*u+L*n; a.plot(Z[:,0],Z[:,1],color=INK if s=="-" else MUT,lw=2 if s=="-" else 1.3,ls=s)
    a.fill(*np.vstack([lo*u+L*n,(hi*u+L*n)[::-1]]).T,color=Y,alpha=.14,lw=0); a.scatter(*X[y<0].T,s=26,color=B,zorder=3); a.scatter(*X[y>0].T,s=26,color=C,zorder=3); k=np.minimum(abs(p-lo),abs(p-hi)).argsort()[:3]; a.scatter(*X[k].T,s=110,facecolors="none",edgecolors=INK,lw=1.6,zorder=4); a.set_xlim(-3.3,3.3); a.set_ylim(-2.3,2.4); a.set_aspect("equal"); a.axis("off")
@fig("shadows",w=4.8,h=3.0)
def _(a):
    d=np.genfromtxt(DATA/"wines.csv",delimiter=",",skip_header=1); g,X=d[:,0],d[:,1:]; Z=(X-X.mean(0))/X.std(0); v,w=np.linalg.eigh(np.cov(Z.T)); w=w[:,::-1][:,:2]; w=w*np.sign(w[abs(w).argmax(0),[0,1]]); P=Z@w
    for k,c,t,q in((1,B,"kind 1",(3.6,3.3)),(2,G,"kind 2",(-1.6,-3.9)),(3,C,"kind 3",(-3.4,3.5))): a.scatter(*P[g==k].T,s=16,color=c,alpha=.85,lw=0); a.text(*q,t,color=c,weight="bold",ha="center")
    a.set_ylim(-4.4,4.2); bare(a,"first shadow, 36% of the spread","second, 19%",True)
@fig("studies",h=2.7)
def _(a):
    import csv; D=[(float(q["latitude"]),*(float(q[k]) for k in("ill_vaccine","well_vaccine","ill_without","well_without"))) for q in csv.DictReader(open(DATA/"bcg.csv"))]
    L=np.array([(l,(i/(i+w))/(j/(j+v)),1/i-1/(i+w)+1/j-1/(j+v)) for l,i,w,j,v in D]); a.set_yscale("log"); a.axhline(1,color=MUT,lw=1.2,ls="--"); a.scatter(L[:,0],L[:,1],s=14+9/L[:,2]**.75,color=B,alpha=.55,lw=0); y=np.log(L[:,1]); w=1/(L[:,2]+.14); X=np.c_[np.ones(13),L[:,0]]; b=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@y); q=np.array([12,56]); a.plot(q,np.exp(b[0]+b[1]*q),color=C,lw=2.6); a.set_yticks([.25,.5,1,1.5],["0.25","0.5","1","1.5"]); a.minorticks_off(); a.set_xlim(8,60); a.set_ylim(.16,2); a.text(59,1.06,"no effect",color=MUT,ha="right"); a.text(22,.185,"below: the vaccine protects",color=INK); bare(a,"degrees from the equator","risk with : without",True)
@fig("window",w=5.4,h=2.5)
def _(a):
    d=np.genfromtxt(DATA/"digits.csv",delimiter=",",skip_header=1)[10,1:].reshape(8,8)/16; h=np.array([[(d[i:i+3,j+2]-d[i:i+3,j]).sum() for j in range(6)] for i in range(6)])
    for i in range(8):
        for j in range(8): a.add_patch(plt.Rectangle((j,7-i),.94,.94,color=str(1-.92*d[i,j]*.9-.04),lw=0))
    for i in range(6):
        for j in range(6): v=h[i,j]/abs(h).max(); a.add_patch(plt.Rectangle((11+j*8/6,8-(i+1)*8/6),1.27,1.27,color=C if v>0 else B,alpha=.06+.92*abs(v),lw=0))
    a.add_patch(plt.Rectangle((1,4),2.95,2.95,fill=False,ec=Y,lw=2.6)); a.text(9.5,4,"→",ha="center",va="center",fontsize=18,color=INK); a.text(4,-.8,"the picture",ha="center"); a.text(15,-.8,"what the window answers",ha="center"); a.set_xlim(-.2,19.3); a.set_ylim(-1.3,8.2); a.set_aspect("equal"); a.axis("off")
@fig("forecasts",h=2.4)
def _(a):
    y=np.genfromtxt(DATA/"co2.csv",delimiter=",",skip_header=1)[:,2]; n=len(y); H=[1,3,6,12,18,24,36,48,60]; ly=lambda s,h:y[s-1-(-h)%12]
    def cu(s,h): m=np.arange(s-120,s); f=lambda t:np.column_stack([np.ones_like(t,float),(t-s)/12]+[g(2*np.pi*k*t/12) for k in(1,2) for g in(np.sin,np.cos)]); return (f(np.array([s+h-1]))@np.linalg.lstsq(f(m),y[m],rcond=None)[0])[0]
    for f,c,t,p in((ly,B,"as last year",(43,6.6)),(lambda s,h:ly(s,h)+-(-h//12)*(y[s-12:s].mean()-y[s-24:s-12].mean()),C,"plus growth",(49,2.75)),(cu,INK,"line and wave",(60,.45))): a.plot(H,[np.mean([abs(f(s,h)-y[s+h-1]) for s in range(240,n-60,3)]) for h in H],color=c,lw=2.3,marker="o",ms=4); a.text(*p,t,color=c,weight="bold",ha="right")
    a.set_xlim(0,62); a.set_ylim(0,8.2); a.set_xticks([1,12,24,36,48,60]); bare(a,"months ahead","mean miss",True)
@fig("world",h=3.0)
def _(a):
    r=R(12); n=60000; b=np.linspace(0,1,41)
    for k,(t,l) in enumerate((("town A",-1.6),("town B",-.4))):
        z=r.random(n)+r.random(n)+r.random(n)-1.5; p=1/(1+np.exp(-(l+2.2*z))); bad=r.random(n)<p; g=np.histogram(p[~bad],b)[0]/n; w=np.histogram(p[bad],b)[0]/n; o=(1-k)*.105; x=b[:-1]; no=x>=.4-1e-9
        a.bar(x,g,.0235,bottom=o,align="edge",color=[C if q else B for q in no]); a.bar(x,w,.0235,bottom=o+g,align="edge",color=[C if q else B for q in no],alpha=.25); a.plot([0,1],[o,o],color=INK,lw=1); a.text(.98,o+.07,t,weight="bold",ha="right")
    a.plot([.4,.4],[0,.2],color=INK,lw=2,ls="--"); a.text(.415,.186,"refused",color=C,weight="bold"); a.set_yticks([]); a.set_xticks([0,.2,.4,.6,.8,1],["0%","20%","40%","60%","80%","100%"]); a.set_xlim(0,1); a.set_ylim(0,.2); a.text(.98,.150,"dark: would have paid",color=MUT,ha="right"); a.spines[["top","right","left"]].set_visible(False); a.set_xlabel("score: chance of not paying back")
@fig("nextword",h=2.4)
def _(a):
    k=[0,1,2,3,5,7]; a.plot(k,[4.21,3.35,2.54,1.90,1.15,.65],color=B,lw=2.4,marker="o",ms=5); a.plot(k,[4.27,3.35,2.59,2.14,2.09,2.31],color=C,lw=2.4,marker="o",ms=5); a.text(7.12,.65,"in the book",color=B,weight="bold",va="center"); a.text(7.12,2.31,"new pages",color=C,weight="bold",va="center"); a.set_xlim(-.2,8.4); a.set_ylim(0,4.7); a.set_xticks(k); bare(a,"characters it looks back","bits a character",True)
def _less(c,k):
    """runs the programs 1 to k of a lesson, for a figure"""
    import io,contextlib,os,tempfile; o=os.getcwd(); ns={}; w=tempfile.mkdtemp(); [os.symlink(p,w+"/"+p.name) for p in [*DATA.iterdir(),DATA.parent/"r/penguins.csv",DATA.parent/"episode-1/diamonds.csv",DATA.parent/"python/gapminder.csv",DATA.parent/"episode-26/orings.csv",DATA.parent/"episode-28/fish.csv"]]; os.chdir(w)
    try:
        with contextlib.redirect_stdout(io.StringIO()): [exec(compile((DATA.parents[1]/f"academy-src/content/code/{c}_{q}.py").read_text(),c,"exec"),ns) for q in range(1,k+1)]
    finally: os.chdir(o)
    return ns
@fig("robust",h=2.5)
def _(a):
    V=sorted((e,abs(e/t),g) for g,_,_,e,t in _less("r11",1)["R"]); a.axhline(0,color=MUT,lw=1.2,ls="--")
    for i,(e,s,g) in enumerate(V): c=B if g=="drawn by lot" else C; a.plot([i,i],[e-1.96*s,e+1.96*s],color=c,lw=1.6,alpha=.55); a.scatter([i],[e],s=20,color=c,zorder=3)
    a.set_xticks([]); a.set_yticks([-2000,0,2000,4000],["−2,000","0","2,000","4,000"]); a.text(29.4,-1700,"compared with a survey",color=C,weight="bold",ha="right"); a.text(0,3500,"compared with those not drawn by lot",color=B,weight="bold"); bare(a,"thirty ways, sorted by result","dollars a year",True)
@fig("adapt",h=2.3)
def _(a):
    n=_less("a7",3); w=n["big"]; K=[2,3,4,5,6,8]; f=lambda c:[100*n["right"](n["X"],[n["rough"](w[0],b,c),w[1],n["rough"](w[2],b,c),w[3]]) for b in K]; a.plot(K,f(False),color=C,lw=2.4,marker="o",ms=5); a.plot(K,f(True),color=B,lw=2.4,marker="o",ms=5); a.text(2.35,40,"one scale for all",color=C,weight="bold"); a.text(3.2,78,"one for each column",color=B,weight="bold"); a.set_ylim(0,104); a.set_xticks(K); a.set_yticks([0,50,100]); bare(a,"bits for each number","right, %",True)
@fig("trying",w=4.2,h=3.3)
def _(a):
    n=_less("a9",3); x=n["S"][0]*n["g"](500); P=[x]
    for s,z in zip(n["S"],n["S"][1:]): x=x+(z/s-1)*(x-n["clean"](x,s,.05)); P.append(x)
    for q,c,s in((0,MUT,5),(25,B,6),(59,C,8)): a.scatter(*P[q].T,s=s,color=c,lw=0,alpha=.35 if q==0 else .75)
    a.set_xlim(-3.4,3.4); a.set_ylim(-2.7,2.7); a.set_aspect("equal"); a.axis("off")
@fig("speed",h=2.4)
def _(a):
    h=np.arange(1,65); f=lambda s,t:1/(s+(1-s)/h+t*(h-1)); a.plot(h,f(0,0),color=MUT,lw=2); a.plot(h,f(.05,0),color=B,lw=2.6); a.plot(h,f(.05,.002),color=C,lw=2.6); a.set_ylim(0,24); a.set_xlim(1,64); a.text(25,21.5,"all can be shared",color=MUT,weight="bold"); a.text(63,16.6,"5% cannot",color=B,weight="bold",ha="right"); a.text(63,2.6,"and they talk",color=C,weight="bold",ha="right"); a.set_xticks([1,16,32,48,64]); bare(a,"hands","times as fast",True)
@fig("people",h=2.5)
def _(a):
    n=_less("p6",2); z=np.linspace(30,400,200); a.scatter(n["size"],n["gain"],s=13,color=B,alpha=.7,lw=0); T=list(n["top"](n["gain"])); a.scatter(n["size"][T],n["gain"][T],s=17,color=C,lw=0)
    for q in(-1,1): a.plot(z,q*1.96*np.sqrt(2/z),color=INK,lw=1.6)
    a.axhline(0,color=MUT,lw=1,ls="--"); a.set_xlim(20,405); a.text(400,.62,"the 30 best of the list",color=C,weight="bold",ha="right"); bare(a,"pupils in the school","gain",True)
@fig("tools",h=2.4)
def _(a):
    n=np.arange(1,41); g=lambda c:(.95*sum((.05*c)**k for k in range(4)))**n*100; [a.plot(n,g(c),color=q,lw=2.6) for c,q in((0,C),(.5,Y),(.9,B))]; a.text(4,18,"nobody looks",color=C,weight="bold"); a.text(24,70,"half are noticed",color=Y,weight="bold"); a.text(39.5,88,"90% are noticed",color=B,weight="bold",ha="right"); a.set_ylim(0,104); a.set_xlim(1,40); bare(a,"steps in the task","tasks that go right, %",True)
@fig("trust",h=2.4)
def _(a):
    n=_less("a10",2); s,k=n["sure"],n["ok"]; x=np.linspace(0,.995,200); f=lambda w:[(k&(s>=c)).mean()-w*(~k&(s>=c)).mean() for c in x]; a.plot(x*100,f(0),color=B,lw=2.6); a.plot(x*100,f(4),color=C,lw=2.6); a.text(4,.96,"a wrong answer costs nothing",color=B,weight="bold"); a.text(4,.67,"it costs 4 points",color=C,weight="bold"); a.set_ylim(.5,1.05); a.set_xlim(0,100); bare(a,"answers only if so certain, %","points a question",True)
@fig("cluster",h=2.3)
def _(a):
    m=np.logspace(0,3,200); a.fill_between(m,(1-.99**m)*100,color=B,alpha=.14); a.plot(m,(1-.99**m)*100,color=B,lw=2.8); a.set_xscale("log"); a.set_xticks([1,10,100,1000],["1","10","100","1,000"]); a.scatter([100],[63.4],s=46,color=C,zorder=4); a.text(88,68,"100 machines: 63%",color=C,weight="bold",ha="right"); a.set_ylim(0,104); a.set_xlim(1,1000); bare(a,"machines","at least one is slow, %",True)
@fig("stream",h=2.3)
def _(a):
    n=_less("e6",2); d=n["comes"]-(n["when"]//60+1)*60; w=np.arange(0,601,5); a.plot(w,[(d<=q).mean()*100 for q in w],color=B,lw=2.8); a.axhline(100,color=MUT,lw=1.2,ls="--"); a.set_ylim(93,100.5); a.set_xlim(0,600); a.text(590,99.15,"one in a thousand is still missing",color=C,weight="bold",ha="right"); bare(a,"seconds of waiting","messages counted, %",True)
@fig("land",w=6.2,h=2.6)
def _(a):
    import pandas as pd; d=pd.read_csv(DATA/"corn.csv"); d=d[d.year==1999]; a.scatter(d.east,d.north,c=d.corn,cmap="YlGn",vmin=35,vmax=85,s=9,lw=0); a.set_aspect("equal"); a.axis("off")
@fig("software",h=2.2)
def _(a):
    x=np.array([2,3,5,5,8,9,13,21,34,55.]); R=[("R, Excel INC","linear"),("SPSS","weibull"),("Stata, SAS","averaged_inverted_cdf"),("SQL","inverted_cdf"),("recommended 1996","median_unbiased")]; a.scatter(x,[5]*10,s=26,color=INK,zorder=3); a.axhline(5,color=MUT,lw=1)
    for i,(n,m) in enumerate(R): v=np.quantile(x,.75,method=m); a.plot([v,v],[4-i-.3,4-i+.3],color=[B,C,Y,B,C][i],lw=4); a.text(v+1.2,4-i-.12,f"{n}: {v:.1f}",fontsize=8.5)
    a.set_yticks([]); a.set_xlim(0,57); a.set_ylim(-.6,5.5); bare(a,"","",False)
@fig("storage",h=2.0)
def _(a):
    n=_less("e3",2); v=[sum(n["size"].values()),n["size"]["cut"]+n["size"]["price"],n["small"]["cut"][0]+n["small"]["price"][0]]; a.barh([2,1,0],[q/1000 for q in v],color=[C,Y,B],height=.62); [a.text(q/1000+12,2-i,f"{q:,}",va="center",weight="bold") for i,q in enumerate(v)]; a.set_yticks([2,1,0],["rows","columns","columns, packed"]); a.set_xlim(0,1100); bare(a,"thousand bytes to read","",False)
@fig("containers",h=2.4)
def _(a):
    r=np.linspace(0,.955,300); a.plot(r*100,r/(1-r),color=B,lw=2.8); a.scatter([50,90,95],[1,9,19],s=40,color=C,zorder=4); [a.text(p-2,w+.5,s,color=C,weight="bold",ha="right") for p,w,s in((50,1,"once"),(90,9,"9 times"),(95,19,"19 times"))]; a.set_xlim(0,100); a.set_ylim(0,21); bare(a,"busy, %","wait / work",True)
@fig("policy",h=2.4)
def _(a):
    E=_less("p4",2)["E"]; a.bar(range(27),E.values,color=[C if s=="California" else B for s in E.index],width=.72); a.axhline(0,color=INK,lw=1); i=list(E.index).index("California"); a.annotate("California",(i,E.iloc[i]),(i+2.6,-4.4),color=C,weight="bold",arrowprops=dict(arrowstyle="-",color=C)); a.set_xticks([]); bare(a,"27 states","points",True)
@fig("answering",h=2.4)
def _(a):
    from math import comb; g=range(1,26,2); a.plot(g,[100*sum(comb(n,k)*.65**k*.35**(n-k) for k in range(n//2+1,n+1)) for n in g],color=B,lw=2.6,marker="o",ms=4)
    def j(n):
        S={0:1.}
        for _ in range(n):
            Z={}
            for l,q in S.items():
                for d,u in((1,.65),(-1,.35)): u=(1. if (d>0)==(l>0) else 0.) if abs(l)>=2 else u; Z[l+d]=Z.get(l+d,0)+q*u
            S=Z
        return 100*sum(q for l,q in S.items() if l>0)
    a.plot(g,[j(n) for n in g],color=C,lw=2.6,marker="o",ms=4); a.text(12,95,"all write first",color=B,weight="bold",ha="right"); a.text(25,72,"they join in",color=C,weight="bold",ha="right"); a.set_ylim(60,100); a.set_xlim(0,26); bare(a,"people","right, %",True)
@fig("writing",h=2.4)
def _(a):
    n=_less("r12",2); K=[1,2,3,4,6,9,12,20,30]; v=[]
    for k in K: p,q=n["committee"](k,.25),n["committee"](k,.25); v.append(100*(p&q).sum()/p.sum())
    a.plot(K,v,color=B,lw=2.6,marker="o",ms=4); a.scatter([3],[51],s=60,color=C,zorder=5); a.text(3.8,44,"2014: 51%",color=C,weight="bold"); a.axhline(25,color=MUT,lw=1.2,ls="--"); a.text(30,27,"lots",color=MUT,weight="bold",ha="right"); a.set_ylim(15,100); a.set_xlim(0,31); bare(a,"reviewers for each paper","agree, %",True)
@fig("objects",h=2.2)
def _(a):
    n=_less("c5",3); v=[100*np.mean([n["reach"](n["build"]("everybody uses everybody",k=k,seed=s)).mean() for s in range(8)]) for k in (1,2,3,4)]; a.bar([1,2,3,4],v,color=[B,C,C,C],width=.6); [a.text(i+1,q+3,f"{q:.0f}%",ha="center",weight="bold") for i,q in enumerate(v)]; a.set_xticks([1,2,3,4]); a.set_ylim(0,112); bare(a,"arrows for each part","reached, %",True)
@fig("pipelines",h=2.3)
def _(a):
    n=_less("e4",1); P=n["night"](70); br=180
    for k,(s,e) in P.items():
        if s<br: a.barh(2,min(e,br)-s-2,left=s,color=C if k==4 else B,height=.5); a.text((s+min(e,br))/2,2,str(k),ha="center",va="center",color="white",weight="bold",fontsize=8)
    for y,d in((1,()),(0,(1,2,3))):
        for k,(s,e) in n["night"](br,d).items(): a.barh(y,e-s-2,left=s,color=Y if k<4 else "#4fb286",height=.5); a.text((s+e)/2,y,str(k) if e-s>9 else "",ha="center",va="center",color="white",weight="bold",fontsize=8)
    a.axvline(360,color=INK,lw=1.6,ls="--"); a.set_yticks([2,1,0],["until 3:00","all again","what is missing"]); a.set_xticks([60,120,180,240,300,360,420],["1:00","2:00","3:00","4:00","5:00","6:00","7:00"]); bare(a,"","",False)
@fig("failure",h=2.4)
def _(a):
    n=_less("e9",2); f=lambda **k:n["storm"](5,lambda k_:0,T=120,**k)[0]; a.plot(f(),color=C,lw=2.4); a.plot(f(limit=200),color=B,lw=2.4); a.axhline(120,color=INK,lw=1.3,ls="--"); a.set_xlim(0,119); a.set_ylim(0,690); a.text(118,490,"all ask again",color=C,weight="bold",ha="right"); a.text(118,165,"the server says no in time",color=B,weight="bold",ha="right"); bare(a,"seconds","requests",True)
@fig("genes",h=2.05)
def _(a):
    n=_less("p3",2); K=[1,2,5,10,20,50,100,500,2308]; r=np.random.default_rng(7); X,y,L,T,G=n["X"],n["y"],n["learn"],n["test"],n["G"]; f=lambda g:(n["nearest"](X[L],y[L],X[T],g)==y[T]).sum(); a.plot(K,[f(G[:k]) for k in K],color=B,lw=2.6,marker="o",ms=4); a.plot(K,[np.mean([f(np.argsort(r.random(2308))[:k]) for _ in range(100)]) for k in K],color=C,lw=2.6,marker="o",ms=4); a.set_xscale("log"); a.set_xticks([1,10,100,1000],["1","10","100","1,000"]); a.set_ylim(0,21.5); a.text(14,20.2,"the best ones",color=B,weight="bold",ha="right"); a.text(30,8.6,"drawn by lot",color=C,weight="bold"); bare(a,"genes","right, of 20",True)
@fig("regression",h=2.1)
def _(a):
    n=_less("s8",2); d=n["rings"]; t=np.linspace(28,84,200); X=np.column_stack([np.ones(200),t]); e=X@n["bent"]; s=1.96*np.sqrt(np.einsum("ij,jk,ik->i",X,n["V"],X)); f=lambda q:100/(1+np.exp(-q)); a.fill_between(t,f(e-s),f(e+s),color=MUT,alpha=.18,lw=0); a.plot(t,f(e),color=B,lw=2.8); a.plot(t,100*(X@n["straight"]),color=C,lw=2,ls="--"); a.scatter(d.temp_f,100*d.damage,s=26,color=INK,zorder=4,alpha=.75,lw=0); a.axvline(31,color=Y,lw=1.8); a.text(32,8,"31 °F",color=Y,weight="bold"); a.set_ylim(-22,185); a.set_xlim(28,84); a.text(45,150,"straight: 175%",color=C,weight="bold"); a.text(45,68,"bent",color=B,weight="bold"); a.set_yticks([0,50,100,150]); bare(a,"temperature at the start, °F","damage, %",True)
@fig("production",h=2.05)
def _(a):
    n=_less("e10",2); y=n["year"]; f=lambda p,g=0:y(p,g)[0]; w=np.arange(1,53); a.plot(w,f(lambda *_:False),color=C,lw=2.4); a.plot(w,f(lambda *_:True),color=Y,lw=2.2); a.plot(w,f(lambda w,o,s:o>1.25*s,1),color=B,lw=2.6); a.text(24,7.2,"nobody looks",color=C,weight="bold",ha="right"); a.text(51,8.6,"every week",color=Y,weight="bold",ha="right"); a.text(3,.35,"when needed, and tested",color=B,weight="bold"); a.set_ylim(0,14.5); a.set_xlim(1,52); bare(a,"weeks","minutes off",True)
@fig("sample",h=2.3)
def _(a):
    r=np.random.default_rng(5); q=.61*.3/(.61*.3+.39*.5)
    for x0,n,p in((0,1000,.61),(1,100000,q)):
        k=np.sort(r.binomial(n,p,40)/n) if 0 else r.binomial(n,p,40)/n; g=1.96*np.sqrt(k*(1-k)/n)
        for i in range(40): c=B if abs(k[i]-.61)<=g[i] else C; X=x0*45+i; a.plot([X,X],[100*(k[i]-g[i]),100*(k[i]+g[i])],color=c,lw=1.5); a.scatter([X],[100*k[i]],s=9,color=c,lw=0)
    a.axhline(61,color=INK,lw=1.2,ls="--"); a.set_xticks([19.5,64.5],["1,000 drawn by lot","100,000 who answered"]); a.set_ylim(45,69); a.text(85.5,62,"the truth",ha="right",color=INK); bare(a,None,"in favour, %",True)
@fig("watching",h=2.1)
def _(a):
    s,o=np.array([33,250,196,136,32]),np.array([55,293,190,71,13]); v=s/o/(s[0]/o[0]); se=np.sqrt(1/s+1/o+1/s[0]+1/o[0]); se[0]=0
    for i in range(5): a.plot([i,i],[v[i]*np.exp(-1.96*se[i]),v[i]*np.exp(1.96*se[i])],color=B,lw=2.2,alpha=.5); a.scatter([i],[v[i]],s=42,color=B,zorder=3); a.text(i+.09,v[i]*1.03,f"{v[i]:.1f}",color=B,weight="bold")
    a.axhline(1,color=INK,lw=1,ls="--"); a.set_yscale("log"); a.set_yticks([1,2,4,8],["1","2","4","8"]); a.minorticks_off(); a.set_ylim(.7,11); a.set_xticks(range(5),["1 to 4","5 to 14","15 to 24","25 to 49","50 or more"]); bare(a,"cigarettes a day","odds ratio",True)
@fig("leaks",h=2.1)
def _(a):
    P=[10,30,100,300,1000,3000]; r=np.random.default_rng(1); A=[];M=[]
    for p in P:
        x=y=0
        for _ in range(30):
            X=r.normal(size=(60,p)); t=np.arange(60)%2; f=np.arange(60)//2%5; top=np.argsort(-abs(X[t==1].mean(0)-X[t==0].mean(0)))[:10]; Z=X[:,top]; g=lambda tr,te:((te-Z[tr&(t==1)].mean(0))**2).sum(1)<((te-Z[tr&(t==0)].mean(0))**2).sum(1)
            x+=np.mean([v for k in range(5) for v in(g(f!=k,Z[f==k])==t[f==k])]); y+=np.mean(g(np.ones(60,bool),r.normal(size=(200,len(top))))==(np.arange(200)%2))
        A.append(100*x/30); M.append(100*y/30)
    a.plot(P,A,"-o",color=B,lw=2.4,ms=5); a.plot(P,M,"-o",color=C,lw=2.4,ms=5); a.set_xscale("log"); a.set_xticks(P,[f"{p:,}" for p in P]); a.minorticks_off(); a.set_ylim(40,100); a.text(3000,A[-1]-11,"in the test",color=B,ha="right",weight="bold"); a.text(3000,M[-1]+4,"on Monday",color=C,ha="right",weight="bold"); bare(a,"columns of noise to choose from","right, %",True)
@fig("charts",h=2.1)
def _(a):
    for x0,s in((0,0),(4,48)):
        for i,(v,c) in enumerate(((50,B),(54,C))): h=(v-s)/(54-s); a.bar(x0+i*1.1,h,.85,color=c,alpha=.85); a.text(x0+i*1.1,h+.03,str(v),ha="center",weight="bold",color=c)
        a.plot([x0-.6,x0+1.7],[0,0],color=INK,lw=1); a.text(x0+.55,-.16,f"from {s}",ha="center",color=INK)
    a.plot([8,8],[0,1],color=MUT,lw=1); [ (a.plot([7.92,8],[ (v-48)/8]*2,color=MUT,lw=1),a.text(7.85,(v-48)/8-.03,str(v),ha="right",color=MUT)) for v in(48,50,52,54,56)]; a.plot([8.5,9.6],[.25,.75],color=MUT,lw=1); a.scatter([8.5,9.6],[.25,.75],s=60,color=[B,C],zorder=3); a.text(9.05,-.16,"window 48 to 56",ha="center",color=INK); a.set_xlim(-.8,10.3); a.set_ylim(-.2,1.15); a.axis("off")
@fig("optimum",h=2.3)
def _(a):
    x=np.linspace(0,14,400); y=np.maximum.reduce([(18-3*x)/2,(12-x)/3,7-x,0*x]); a.fill_between(x,y,11,color=B,alpha=.13,lw=0); a.plot(x,y,color=B,lw=2.4); a.plot([0,8.25],[5.5,0],color=C,lw=2); a.scatter([0,4,4.5,12],[9,3,2.5,0],s=26,color=B,zorder=3,clip_on=False); a.scatter([4.5],[2.5],s=75,color=C,zorder=4); a.text(4.85,2.75,"4.5 bread, 2.5 beans",color=C,weight="bold"); a.text(1,2.2,"cost 16.5",color=C); a.text(9,6.5,"covers all needs",color=B); a.set_xlim(0,14); a.set_ylim(0,11); bare(a,"bread","beans",True)
