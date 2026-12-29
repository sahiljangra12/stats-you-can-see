"""Pictures of the films shrinkage, twins, growth, seventy, search. Every number is calculated here, or is a number of the lesson."""
from films9 import *
from math import factorial,comb
def csv_(i,n):
    """as lesson(), for programs with open data sets kept outside data/academy"""
    import films2; a=films2.A_; films2.A_=R+"episode-1/"
    try: return films2.lesson(i,n)
    finally: films2.A_=a
# ------------------------------------------------------------------ shrinkage
@film("shrinkage",["Baseball: B. Efron and C. Morris, Journal of the American Statistical Association, 1975. The thirty studies are simulated.",SRC3,MU])
def _():
    n1=lesson("s9",1); d=n1["d"]; ea,pu,la=[np.asarray(n1[k],float) for k in("early","better","later")]; mean=float(n1["mean"]); assert (abs(pu-la)<abs(ea-la)).sum()==16 and round(((ea-la)**2).sum()/((pu-la)**2).sum(),1)==3.2
    r=rng(4); A1=[(-.42+r.normal(0,.05),-.36+r.normal(0,.05)) for _ in range(12)]; A2=[(q*math.cos(a),q*math.sin(a)) for a,q in zip(np.linspace(.2,6.2,12,endpoint=False),(.62,.35,.8,.45,.7,.55,.85,.4,.66,.5,.78,.58))]; m2=np.mean(A2,0); A2=[(x-m2[0],y-m2[1]) for x,y in A2]
    def two(k,t,c):
        for j,(P,co,s,t0) in enumerate(((A1,OR,"wrong in the same way",Q(c,1)+.2),(A2,BL,"scatters",Q(c,1)+2.0))):
            cx,cy=500+j*920,500; a=ramp(t,.3+.4*(1-j)); [k.dot(cx,cy,q,col,a) for q,col in((330,(.16,.17,.18)),(250,(.11,.18,.24)),(165,(.30,.12,.09)),(80,(.42,.31,.12)))]
            for i,(x,y) in enumerate(P): k.bead(cx+x*330,cy+y*330,13,INK,ramp(t,(.7+.05*i) if j==0 else (Q(c,0)-.4+.13*i)))
            z=ramp(t,t0); mx,my=np.mean(P,0); j==0 and k.arrow(cx,cy,cx+mx*300,cy+my*300,co,8,z,30); j==1 and [k.line([(cx,cy),(cx+x*330,cy+y*330)],co,3,z*.8) for x,y in P]; k.text(s,cx,945,72,co,"i",z,"c")
        k.dot(500+920,500,16,GR,ramp(t,Q(c,0)+2.2)); k.text("right on average",1420,120,56,GR,"i",ramp(t,Q(c,0)+2.2),"c")
    sh=lambda s:str(s).split()[-1]
    def april(k,t,c):
        X=lambda v:230+(v-.12)/.32*1450; a=ramp(t,.3); k.line([(200,640),(1720,640)],MUT,3,a); [k.text(f"{int(v*100)}%",X(v),710,42,MUT,"m",a,"c") for v in(.15,.2,.25,.3,.35,.4)]; st={}
        for i in range(17,-1,-1): v=round(ea[i],3); q=st.get(v,0); st[v]=q+1; hot=i==0; k.bead(X(ea[i]),605-q*58,25,mix(BL,OR,ramp(t,Q(c,0)+1.6)) if hot else BL,ramp(t,.5+.07*(17-i)))
        z=ramp(t,Q(c,0)+2.0); k.text("Roberto Clemente",1700,300,76,OR,"i",z,"r"); k.text("18 of 45",1700,400,110,OR,"s",z,"r"); k.text("18 players after 45 attempts",200,190,60,INK,"i",ramp(t,.5)); q=ramp(t,Q(c,1)+.3); k.arrow(X(.4)-50,560,X(mean)+110,560,RD,7,0,30); k.text("skill, and luck",X(.4),880,84,RD,"i",q,"c"); k.arrow(X(.4),812,X(.4),735,RD,6,q,26)
    def pull(k,t,c):
        Y=lambda v:900-(v-.14)/.28*720; X=(330,900,1470); u=ez((t-Q(c,0)-.8)/1.8); z=ramp(t,Q(c,1)+1.6,1.2); a=ramp(t,.3)
        for s,x,t0 in(("after 45 attempts",X[0],.4),("pulled",X[1],Q(c,0)+.6),("rest of the season",X[2],Q(c,1)+1.4)): k.text(s,x,150,58,INK,"i",ramp(t,t0),"c")
        k.line([(X[0]-60,Y(mean)),(X[2]+60,Y(mean))],MUT,2,a*.6,[12,12]); k.text("mean",X[2]+80,Y(mean)+12,40,MUT,"i",a)
        for i in range(18):
            co=OR if i==0 else GR if i==17 else BL; o=1 if i in(0,17) else .75; x=X[0]+(X[1]-X[0])*u; y=Y(ea[i])+(Y(pu[i])-Y(ea[i]))*u; k.line([(X[0],Y(ea[i])),(x,y)],co,4 if i in(0,17) else 2.5,a*o*.7); k.bead(X[0],Y(ea[i]),14,co,a*o); u>.02 and k.bead(x,y,14,co,a*o); z>0 and (k.line([(X[1],Y(pu[i])),(X[1]+(X[2]-X[1])*z,Y(pu[i])+(Y(la[i])-Y(pu[i]))*z)],co,2.5,.55*z,[8,8]),k.bead(X[2],Y(la[i]),14,co,o*ramp(t,Q(c,1)+2.4)))
        k.text("3 times smaller errors",960,1010,72,GR,"i",ramp(t,c.e[1]-1.8),"c")
    n2=lesson("s9",2); gx=np.linspace(-1,1,121); PWR=n2["powers"]; x15=n2["x"]; Y30=n2["Y"][:30]
    def fits(s): Am=PWR(x15); D=s*np.eye(Am.shape[1]); D[0,0]=0; return Y30@(PWR(gx)@np.linalg.solve(Am.T@Am+D,Am.T)).T
    LG=np.linspace(-5,-1.7,45); ALLF=[fits(10**g) for g in LG]; F0=fits(0)
    def thirty(k,t,c):
        X=lambda v:960+v*780; Y=lambda v:520-v*225; u=ez((t-Q(c,1)-1.2)/3.6); i=u*(len(LG)-1); j=int(i); f=i-j; Fm=ALLF[j]*(1-f)+ALLF[min(j+1,len(LG)-1)]*f
        if u<.03: w=cl(u/.03); Fm=F0*(1-w)+Fm*w
        for q in range(30): k.line([(X(a_),max(60,min(1000,Y(b_)))) for a_,b_ in zip(gx,Fm[q])],BL,3,.50*ramp(t,.5+.08*q))
        k.line([(X(a_),Y(math.sin(3*a_))) for a_ in gx],OR,7,ramp(t,1.2),[20,14]); k.text("the truth",X(.52)+20,Y(1)-160,64,OR,"i",ramp(t,1.4),"c"); k.text("30 studies",150,150,72,INK,"i",ramp(t,.6)); k.text("large weights cost something",1770,985,64,GR,"i",ramp(t,Q(c,1)+1.4),"r")
    S=np.logspace(-4,1.4,90); B2=[];V2=[]
    for s in S: H=n2["ridge"](s); B2.append(((H@np.sin(3*x15)-n2["goal"])**2).mean()); V2.append(.16*(H**2).sum(1).mean())
    B2,V2=np.array(B2),np.array(V2); T2=B2+V2; km=int(T2.argmin())
    def valley(k,t,c):
        X=lambda i:220+i/89*1400; Y=lambda v:880-min(v,.2)*3500; a=ramp(t,.3); k.line([(200,880),(1660,880)],MUT,3,a); k.text("price for large weights",1660,955,50,MUT,"i",a,"r"); k.text("error",200,150,56,INK,"i",a)
        P=lambda Z:[(X(i),Y(Z[i])) for i in range(90) if Z[i]<=.2]; k.part(P(V2),out((t-Q(c,0)-.2)/1.8),RD,6); k.text("scatter",X(4),Y(V2[4])+76,64,RD,"i",ramp(t,Q(c,0)+1.0)); k.part(P(B2),out((t-Q(c,0)-2.8)/1.8),BL,6); k.text("the same mistake",X(62)-30,Y(.13),64,BL,"i",ramp(t,Q(c,0)+4.0),"r"); k.part(P(T2),out((t-Q(c,1)+.6)/1.8),INK,8); q=ramp(t,c.e[1]-.8); k.dot(X(km),Y(T2[km]),17,GR,q); k.text("here",X(km),Y(T2[km])-50,90,GR,"i",q,"c")
    return [S_("cold",None,"target",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.8),S_("title",T_("shrinkage"),"target",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S_("two",two,gap=1.6,pre=1.4,post=2.8),S_("april",april,gap=1.4,pre=1.0,post=2.6),S_("pull",pull,gap=1.4,pre=1.2,post=3.0),S_("thirty",thirty,gap=1.4,pre=1.0,post=2.8),S_("valley",valley,gap=1.6,pre=1.0,post=2.6),S_("close",closing("Without bias is not the goal.","Close to the truth is.",300),"targetb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
S_=S
# ------------------------------------------------------------------ twins
@film("twins",["The counselling is simulated. The nine studies: National Supported Work, after LaLonde 1986, and Dehejia and Wahba 1999.",SRC3,MU])
def _():
    n1=lesson("r8",1); ag,de,hp,res,sc_,tw=[np.asarray(n1[k]) for k in("age","debt","helped","result","e","twin")]; dif=res[hp].mean()-res[~hp].mean(); dt=res[hp].mean()-res[tw].mean(); assert round(dif,1)==-11.4 and round(dt,1)==4.2
    H=np.flatnonzero(hp); N=np.flatnonzero(~hp); r=rng(7); hs=[i for i in r.permutation(H) if de[i]<36 and 24<ag[i]<74][:34]; ns=[i for i in r.permutation(N) if de[i]<36 and 15<ag[i]<78][:330]; Z=np.column_stack([ag/12,de/8]); TW={}; us=set()
    for i in hs: o=np.argsort(((Z[N]-Z[i])**2).sum(1)); j=next(int(N[q]) for q in o if int(N[q]) not in us); us.add(j); TW[i]=j
    X=lambda i:200+(ag[i]-15)/63*1330; Y=lambda i:890-de[i]/36*720
    def harm(k,t,c):
        a=ramp(t,.3); m1,m0=res[hp].mean(),res[~hp].mean(); f=lambda v:v*12
        for j,(v,s,co) in enumerate(((m0,"without",BL),(m1,"with a counsellor",OR))): t0=.6+.7*j; h=f(v)*out((t-t0)/1.0); x=330+j*480; k.rect(x,860-h,340,h,co,.92*a,10); k.text(s,x+170,930,56,INK,"i",ramp(t,t0),"c")
        k.line([(260,860),(1220,860)],MUT,3,a); k.text("how people are doing after a year",200,160,60,INK,"i",ramp(t,.5)); q=ramp(t,Q(c,0)+5.6); k.text("−11",1790,520,240,RD,"s",q,"r"); k.text("points",1790,600,60,INK,"i",q,"r"); k.text("harm?",1790,800,110,RD,"i",ramp(t,Q(c,1)+.2),"r")
    def cloud(k,a,tw_=0,o=1,rest=1):
        used=set(TW.values())
        for i in ns: k.dot(X(i),Y(i),8,BL,.62*a*rest)
        for i in hs: tw_>0 and (k.line([(X(i),Y(i)),(X(i)+(X(TW[i])-X(i))*tw_,Y(i)+(Y(TW[i])-Y(i))*tw_)],GR,4,.95),k.bead(X(TW[i]),Y(TW[i]),13,BL,tw_))
        for i in hs: k.bead(X(i),Y(i),15,OR,a)
        k.text("old",1530,965,46,MUT,"i",a,"r"); k.text("young",200,965,46,MUT,"i",a); k.text("more debt",200,130,46,MUT,"i",a)
    def who(k,t,c):
        a=ramp(t,.3); u=ramp(t,Q(c,0)-.2,1.0)
        for i in ns: k.dot(X(i),Y(i),8,BL,.62*a)
        for i in hs: k.bead(X(i),Y(i),8+7*u,mix(BL,OR,u),a)
        k.text("old",1530,965,46,MUT,"i",a,"r"); k.text("young",200,965,46,MUT,"i",a); k.text("more debt",200,130,46,MUT,"i",a); k.text("went",1820,320,84,OR,"i",u,"r"); k.text("did not",1820,430,84,BL,"i",u,"r"); q=ramp(t,Q(c,0)+2.6); md=890-de[H].mean()/36*720; mn=890-de[N].mean()/36*720; k.line([(200,md),(1530,md)],OR,4,q,[14,12]); k.line([(200,mn),(1530,mn)],BL,4,q,[14,12])
    def match(k,t,c):
        g=ramp(t,Q(c,1)-.4,.8); g2=ramp(t,Q(c,2)-.4,.8)
        if g<1: cloud(k,1-g,ez((t-Q(c,0)-1.2)/1.4)*(1-g) if g<.6 else 0,1,1-.6*ramp(t,Q(c,0)+1.0))
        if g>0 and g2<1:
            o=g*(1-g2); x=lambda v:230+v*1460; k.line([(230,560),(1690,560)],MUT,4,o); [k.text(s,x(v),640,50,MUT,"i",o,"c") for v,s in((0,"never"),(.5,"even chances"),(1,"always"))]; k.text("how likely was it?",960,230,96,INK,"i",o,"c")
            for q,i in enumerate(hs): y=sum(1 for w in hs[:q] if abs(sc_[w]-sc_[i])<.016); t0=Q(c,1)+1.4+.05*q; u=ez((t-t0)/.7); k.bead(x(sc_[i]),530-y*34-200*(1-u),14,OR,o*ramp(t,t0,.2)); 
            for q,i in enumerate(sorted(ns[:150],key=lambda i:sc_[i])): y=sum(1 for w in sorted(ns[:150],key=lambda i:sc_[i])[:q] if abs(sc_[w]-sc_[i])<.008); y<10 and k.bead(x(sc_[i]),690+y*28,10,BL,o*ramp(t,Q(c,1)+2.6+.008*q,.3))
        if g2>0: k.text("against all others",330,420,72,MUT,"i",g2); k.text("−11",1500,440,170,RD,"s",g2,"r"); q=ramp(t,Q(c,2)+.6); k.text("against twins",330,660,72,INK,"i",q); k.text("+4",1500,680,190,GR,"s",q,"r"); q=ramp(t,Q(c,2)+3.0); k.text("the truth",330,880,72,INK,"i",q); k.text("+5",1500,900,170,INK,"s",q,"r")
    n2=lesson("r8",2); db,su=n2["debt"],n2["sure"]; BN=[(0,8),(8,14),(14,25),(25,99)]; CT=[((db>=a)&(db<b)&su,(db>=a)&(db<b)&~su) for a,b in BN]; CT=[(int(a.sum()),int(b.sum())) for a,b in CT]; assert CT[0][0]==0 and CT[3][1]==0 and CT[0][1]==1687 and CT[3][0]==242
    def nobody(k,t,c):
        L=["small debts","medium","large","very large"]; f=lambda v:v**.5*13.5
        for j,(a_,b_) in enumerate(CT):
            x=200+j*400; t0=.4+.4*j; k.rect(x,840-f(a_)*out((t-t0)/.9),130,f(a_)*out((t-t0)/.9),OR,.92,8); k.rect(x+145,840-f(b_)*out((t-t0)/.9),130,f(b_)*out((t-t0)/.9),BL,.92,8); k.text(L[j],x+138,910,50,INK,"i",ramp(t,t0),"c")
            if j in(0,3): q=ramp(t,(Q(c,0)+2.4) if j==3 else (Q(c,0)+3.4)); k.text("nobody",x+(65 if j==0 else 210),805,46,RD,"i",q,"c")
        k.line([(170,840),(1720,840)],MUT,3,ramp(t,.3)); k.text("went",200,170,64,OR,"i",ramp(t,.6)); k.text("did not",380,170,64,BL,"i",ramp(t,.6)); k.rise("We do not know.",1720,1020,90,c.e[1]-1.3,t,RD,"i",al="r")
    n3=lesson("r8",3); NN=[]
    for nm,cols in(("a",n3["all_"]),("b",n3["all_"][:4]),("c",n3["all_"][:2])):
        for q,l in((1,9),(1,.05),(5,9)): NN.append(n3["study"](cols,q,l)[0])
    assert round(min(NN))==-1630 and round(max(NN))==1819
    def nine(k,t,c):
        x=lambda v:960+v*.36; a=ramp(t,.3); k.line([(250,640),(1700,640)],MUT,3,a); [(k.line([(x(v),640),(x(v),658)],MUT,3,a),k.text(f"{v:+,}".replace("-","−") if v else "0",x(v),715,44,MUT,"m",a,"c")) for v in(-1500,-750,0,750,1500)]; k.text("dollars, in the opinion of nine studies",250,860,56,MUT,"i",a); st={}
        for q,v in enumerate(NN): b=round(v/110); y=st.get(b,0); st[b]=y+1; t0=Q(c,0)+2.6+.35*q; u=ez((t-t0)/.5); k.bead(x(v),605-y*66-240*(1-u),27,OR if v>0 else RD,ramp(t,t0,.2))
        z=ramp(t,Q(c,1)+2.0); k.line([(x(1794),300),(x(1794),640)],GR,5,z,[14,10]); k.text("what the lot has shown",x(1794)-20,280,56,GR,"i",z,"r")
    return [S("cold",None,"keys",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.8),S("title",T_("twins"),"keys",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("harm",harm,gap=1.2,pre=1.0,post=2.2),S("who",who,pre=1.4,post=2.8),S("match",match,gap=1.6,pre=1.2,post=2.8),S("nobody",nobody,gap=1.4,pre=1.2,post=2.4),S("nine",nine,gap=1.2,pre=1.0,post=2.8),S("close",closing("A twin is alike in everything that was written down.","Ask what was not.",300),"keysb",(1.0,1.07,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ growth
@film("growth",["Times for a computer with a billion steps a second. A grain of rice is taken as 25 milligrams. The towns are drawn by lot.",SRC3,MU])
def _():
    n3=lesson("c4",3); P=n3["P"]; bt=None; D=n3["D"]; L12,st12=n3["remember"](12); assert st12==56331 and round(L12,1)==279.4 and factorial(11)==39916800
    def best(): 
        tour=[0]; left=set(range(1,12))
        while left: q=min(left,key=lambda j:D[tour[-1]][j]); tour.append(q); left.remove(q)
        ln=n3["length"]; go=True
        while go:
            go=False
            for i in range(1,11):
                for j in range(i+1,12):
                    nw=tour[:i]+tour[i:j+1][::-1]+tour[j+1:]
                    if ln(nw)<ln(tour)-1e-9: tour=nw; go=True
        return tour
    BT=best(); assert abs(n3["length"](BT)-L12)<1e-6
    def words(v):
        for s,n in((1e18," billion billion"),(1e15," million billion"),(1e12," thousand billion"),(1e9," billion"),(1e6," million")):
            if v>=s: q=v/s; return (f"{q:.1f}" if q<100 else f"{q:,.0f}")+n
        return f"{v:,}"
    def boardp(k,t,c):
        s=104; x0,y0=130,124; u=(t-Q(c,0)-2.0); n=0
        if t>Q(c,0)+2.0: n=min(8,int(u/.33)+1)
        if t>Q(c,1)-.6: n=min(64,8+int((t-Q(c,1)+.6)/.058))
        for q in range(64): i,j=q%8,q//8; k.rect(x0+i*s,y0+j*s,s-3,s-3,(.50,.37,.21) if (i+j)%2==0 else (.17,.10,.06),ramp(t,.2+.008*q),4)
        for q in range(n): i,j=q%8,q//8; w=min(1,q/30); k.dot(x0+i*s+s/2,y0+j*s+s/2,3+42*w**.8,(.95,.91,.80),1)
        if n: k.text("square "+str(n),1790,350,64,MUT,"i",1,"r"); z=words(2**(n-1)); q=z.split(" ",1); k.text(q[0],1790,540,190,OR,"s",1,"r"); k.text(q[1] if len(q)>1 else ("grain" if n==1 else "grains"),1790,630,72,INK,"i",1,"r")
        k.text("the harvest of centuries",1790,860,60,RD,"i",ramp(t,Q(c,1)+5.0),"r")
    def ways(k,t,c):
        F=[("halving",lambda n:math.log2(max(1,n))/6,GR),("one by one",lambda n:n/20,BL),("each with each",lambda n:n*n/60,OR),("all selections",lambda n:2**n/700,RD)]
        for j,(s,f,co) in enumerate(F):
            x0=150+j*430; a=ramp(t,.4+.35*j); k.line([(x0,800),(x0+340,800)],MUT,3,a); k.line([(x0,260),(x0,800)],MUT,3,a); pts=[(x0+n/12*340,800-f(n)*540) for n in np.linspace(1 if j==0 else 0,12,160) if f(n)<=1.0]; k.part(pts,out((t-Q(c,0)-2.2-.4*j)/2.2),co,9); k.text(s,x0+170,890,60,co,"i",a,"c")
        k.text("more things",1810,985,46,MUT,"i",ramp(t,1.6),"r"); k.text("more steps",150,215,46,MUT,"i",ramp(t,1.6))
    def halve(k,t,c):
        a=ramp(t,.3); W0=1620; x0=150; T1=Q(c,1)+1.4; u=(t-T1)/.36; n=int(cl(u,0,20)); k.text("1,000,000 names",150,190,64,INK,"i",a); k.rect(x0,290,W0,90,(.17,.18,.19),a,8); p=cl((t-Q(c,0)-1.8)/3.0); k.rect(x0,290,W0*p,90,RD,.9,8); k.text(f"{int(p*1e6):,} looks",1770,480,84,RD,"s",ramp(t,Q(c,0)+1.8),"r")
        if t>Q(c,1)-.3:
            b=ramp(t,Q(c,1)-.2); k.rect(x0,620,W0,110,(.17,.18,.19),b,8); lo,hi=0.,1.; tg=.6374
            for i in range(n): m=(lo+hi)/2; lo,hi=(m,hi) if tg>=m else (lo,m)
            f=cl(u-n) if n<20 else 0; m=(lo+hi)/2; l2,h2=(m,hi) if tg>=m else (lo,m); l,h=lo+(l2-lo)*ez(f),hi+(h2-hi)*ez(f); k.rect(x0+W0*l,620,max(5,W0*(h-l)),110,GR,b*.95,min(8,max(1,W0*(h-l)/3))); left=max(1,math.ceil(1e6/2**n)); k.text(f"{left:,} left",150,850,72,INK,"i",b); k.text(f"{n} looks" if n!=1 else "1 look",1770,870,130,GR,"s",b,"r")
    def pairs(k,t,c):
        o=1-ramp(t,Q(c,1)-.3,.7)
        for j,(n,cx,t0) in enumerate(((8,520,.4),(16,1400,Q(c,0)+1.6))):
            Pp=[(cx+300*math.cos(2*math.pi*i/n-1.57),480+300*math.sin(2*math.pi*i/n-1.57)) for i in range(n)]; q=0; m=comb(n,2)
            for i in range(n):
                for h in range(i): q+=1; k.line([Pp[i],Pp[h]],OR,2.4,.8*o*ramp(t,t0+.6+q/m*1.6,.2))
            [k.bead(x,y,18,BL,o*ramp(t,t0+.03*i)) for i,(x,y) in enumerate(Pp)]; k.text(f"{n} things",cx-60,930,64,INK,"i",o*ramp(t,t0),"r"); k.text(f"{m} pairs",cx+0,930,84,OR,"s",o*ramp(t,t0+1.4))
        if o<1:
            z=1-o; n=int(cl((t-Q(c,1)-.6)/5.2)*60); v=2.**n; s=v/1e9; w="at once" if s<.01 else f"{s:.1f} seconds" if s<60 else f"{s/60:.0f} minutes" if s<3600 else f"{s/3600:.0f} hours" if s<86400 else f"{s/86400:.0f} days" if s<3.156e7 else f"{s/3.156e7:.0f} year"+("s" if s/3.156e7>=1.5 else "")
            for i in range(60): k.dot(230+i%20*77,300+i//20*92,26,(RD if i<n else (.20,.21,.22)),z)
            k.text(f"{n} things",150,740,72,INK,"i",z); k.text(w,1770,900,170,RD,"s",z,"r"); k.text(words(int(v))+" selections",150,900,64,MUT,"i",z)
    r=rng(3); PM=[list(r.permutation(12)) for _ in range(400)]
    def tour(k,t,c):
        X=lambda i:200+P[i][0]*9.6; Y=lambda i:930-P[i][1]*7.6; T1=Q(c,1)+1.8; z=ramp(t,T1); 
        if z<1 and t>Q(c,0)+1.6: q=PM[int(t*11)%400]; k.line([(X(i),Y(i)) for i in q+[q[0]]],MUT,4,.75*(1-z))
        z>0 and k.part([(X(i),Y(i)) for i in BT+[0]],out((t-T1)/2.2),GR,9); [k.bead(X(i),Y(i),22,OR,ramp(t,.3+.08*i)) for i in range(12)]
        a=ramp(t,Q(c,0)+2.4); k.text("39,916,800",1840,330,120,RD,"s",a*(1-.6*z),"r"); k.text("round trips",1840,395,54,INK,"i",a*(1-.6*z),"r"); a=ramp(t,T1+.6); k.text("56,331",1840,670,170,GR,"s",a,"r"); k.text("steps with a good memory",1840,740,54,INK,"i",a,"r")
    return [S("cold",None,"rice",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("growth"),"rice",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("board",boardp,gap=1.8,pre=1.0,post=3.0),S("ways",ways,pre=1.8,post=2.6),S("halve",halve,gap=2.2,pre=1.0,post=3.2),S("pairs",pairs,gap=2.0,pre=1.6,post=2.8),S("tour",tour,gap=1.4,pre=1.0,post=3.0),S("close",closing("A faster computer helps a little.","A better idea helps for ever.",300),"riceb",(1.0,1.07,0,0),lambda t:.16+.48*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ seventy
@film("seventy",["The two forecasters are simulated by the program of the lesson, 5,000 days. Diamonds: the open data set of the R package ggplot2.",SRC3,MU])
def _():
    n1=lesson("d10",1); su,lo_,ra=[np.asarray(n1[k]) for k in("sure","loud","rain")]; assert round(((su>.5)==ra).mean()*100)==72==round(((lo_>.5)==ra).mean()*100); tb=n1["table"](lo_); assert round(tb[0][1]*100)==5 and round(tb[0][2]*100)==19
    def drop(k,x,y,s,co,a): k.c.new_path(); k.c.move_to(x,y-s); k.c.curve_to(x+s*.2,y-s*.45,x+s*.62,y-s*.05,x+s*.62,y+s*.28); k.c.arc(x,y+s*.28,s*.62,0,math.pi); k.c.curve_to(x-s*.62,y-s*.05,x-s*.2,y-s*.45,x,y-s); k.col(co,a); k.c.fill()
    def sun_(k,x,y,s,co,a): k.dot(x,y,s*.52,co,a); [k.line([(x+math.cos(q)*s*.72,y+math.sin(q)*s*.72),(x+math.cos(q)*s,y+math.sin(q)*s)],co,s*.13,a) for q in np.linspace(0,2*math.pi,8,endpoint=False)]
    dry=set(rng(5).permutation(100)[:30].tolist())
    def one(k,t,c):
        o=1-ramp(t,Q(c,1)+.6,.7); sun_(k,960,470,170*(1 if o>0 else 0)+.01,OR,ramp(t,Q(c,0)-.2)*o); k.text("70% rain",960,860,120,BL,"i",ramp(t,.4)*o,"c")
        for i in range(100):
            x=215+i%20*78; y=250+i//20*125; t0=Q(c,1)+1.6+.022*i; a=ramp(t,t0,.3); d=i in dry; h=ramp(t,Q(c,1)+5.0) ; (sun_(k,x,y,33,OR,a) if d else drop(k,x,y,33,BL,a*(1-.45*h)))
        k.text("100 days with “70%”",150,150,60,INK,"i",ramp(t,Q(c,1)+1.4)); q=ramp(t,Q(c,1)+5.4); k.text("30 stay dry",1770,960,110,OR,"i",q,"r")
    def chart(k,x0,p,co,a,grow,ti):
        w=640; y0=850; h_=600; k.line([(x0,y0),(x0+w,y0)],MUT,3,a); k.line([(x0,y0),(x0+w,y0-h_)],OR,4,a*.9,[14,10]); b=np.minimum((p*5).astype(int),4)
        for i in range(5): g=b==i; y=ra[g].mean(); k.rect(x0+i*w/5+10,y0-y*h_*grow,w/5-20,y*h_*grow,co,.88*a,7); s=p[g].mean(); k.line([(x0+i*w/5+4,y0-s*h_),(x0+(i+1)*w/5-4,y0-s*h_)],INK,5,a*grow)
        k.text(ti,x0,190,64,INK,"i",a); k.text("said: 0 to 100%",x0+w,915,42,MUT,"i",a,"r")
    def two(k,t,c):
        g=out((t-1.0)/1.4); chart(k,180,su,BL,ramp(t,.4),g,"the first"); chart(k,1080,lo_,BL,ramp(t,.8),g,"the second"); q=ramp(t,Q(c,0)+3.6)*(1-ramp(t,Q(c,1)-.3)); k.text("72% right",820,190,76,GR,"s",q,"r"); k.text("72% right",1720,190,76,GR,"s",q,"r")
        z=ramp(t,Q(c,1)+.6); k.rect(1080,850-.19*600-14,128,.19*600+14,RD,z,8,st=6); k.text("says 5%",1080,1010,72,INK,"i",ramp(t,Q(c,1)+1.4)); k.text("comes 19%",1330,1012,84,RD,"s",ramp(t,Q(c,1)+3.0)); k.arrow(1144,945,1144,880,RD,6,z,24)
    TT=float(lesson("d10",2)["T"]); od=np.log(lo_/(1-lo_)); assert abs(TT-2.59)<.005
    def fix(k,t,c):
        u=ez((t-Q(c,1)-1.2)/2.4); T=1+(TT-1)*u; p=1/(1+np.exp(-od/T)); x0,y0,w,h_=300,900,980,740; a=ramp(t,.3); k.line([(x0,y0),(x0+w,y0)],MUT,3,a); k.line([(x0,y0),(x0,y0-h_)],MUT,3,a); k.line([(x0,y0),(x0+w,y0-h_)],OR,4,a*.8,[14,10]); G=np.argsort(od).reshape(20,-1); pts=[(x0+p[g].mean()*w,y0-ra[g].mean()*h_) for g in G]
        k.line(pts,BL,5,a*.7); [k.bead(x,y,15,mix(RD,GR,u),ramp(t,.5+.05*i)) for i,(x,y) in enumerate(pts)]; k.text("said",x0+w,970,50,MUT,"i",a,"r"); k.text("came",x0-20,y0-h_+20,50,MUT,"i",a,"r"); q=ramp(t,Q(c,1)+.4); k.text(f"÷ {T:.2f}",1800,520,190,mix(RD,GR,u),"s",q,"r"); k.text("the log odds",1800,595,56,INK,"i",q,"r"); k.text("too extreme",1800,300,72,RD,"i",ramp(t,Q(c,0)+2.8)*cl(1-2.2*u),"r"); k.text("honest",1800,300,72,GR,"i",cl(2.2*u-1.2),"r")
    n3=csv_("d10",3); y,gu,b,q90=n3["y"],n3["guess"],n3["b"],n3["q"]; ms=np.sort(abs(y[b]-gu[b])); cu=int(np.ceil(1001*.9)); assert round(ms[cu-1])==round(q90)==2272; ii=np.linspace(0,999,150).astype(int)
    def rang(k,t,c):
        X=lambda i:170+i*9.4; Y=lambda v:830-min(v,9000)**.72*.92; a=ramp(t,.3); k.line([(150,830),(1600,830)],MUT,3,a); r=rng(2).permutation(150); so=ez((t-Q(c,0)-5.0)/1.6)
        for i in range(150): v=ms[ii[i]]; p=X(int(r[i])+(i-int(r[i]))*so); h=(830-Y(v))*ramp(t,Q(c,0)+1.4+.012*int(r[i]),.4); past=ii[i]>=cu; k.rect(p,830-h,6.6,h,mix(BL,RD,ramp(t,Q(c,0)+7.4)) if past else BL,.92,2)
        z=ramp(t,Q(c,0)+7.2); k.line([(X(135)-2,160),(X(135)-2,860)],OR,5,z,[14,10]); k.text("nine of ten",X(135)-30,240,84,OR,"i",z,"r"); k.text("so wide is the range",X(135)-30,310,50,INK,"i",z,"r"); k.text("1,000 old mistakes",150,930,60,INK,"i",ramp(t,Q(c,0)+1.4)); k.text("small ones first",1600,930,46,MUT,"i",so,"r"); k.text("any model",170,230,84,GR,"i",ramp(t,Q(c,1))); k.text("no bell curve",170,330,72,GR,"i",ramp(t,Q(c,1)+1.8))
    e,pl,sz=n3["e"],n3["plain"],n3["size"]; GRP=[pl[e[sz[e]<=.5]].mean(),pl[e[(sz[e]>.5)&(sz[e]<=1.2)]].mean(),pl[e[sz[e]>1.2]].mean()]; assert [round(v*100) for v in GRP]==[100,93,60]
    def gem(k,x,y,s,co,a): P=[(-1,-.35),(-.55,-.85),(.55,-.85),(1,-.35),(0,1)]; k.poly([(x+p*s,y+q*s) for p,q in P],co,a*.35); L=[(-1,-.35),(1,-.35)]; k.line([(x+p*s,y+q*s) for p,q in P+[P[0]]],co,4,a); k.line([(x+p*s,y+q*s) for p,q in L],co,3,a); k.line([(x-.55*s,y-.85*s),(x-.3*s,y-.35*s),(x,y+s),(x+.3*s,y-.35*s),(x+.55*s,y-.85*s)],co,3,a)
    def groups(k,t,c):
        for j,(v,s,t0) in enumerate(zip(GRP,(34,58,92),(Q(c,0)+3.6,Q(c,0)+4.4,Q(c,0)+5.6))):
            x=380+j*560; a=ramp(t,.5+.3*j); gem(k,x,330,s,INK,a); h=ramp(t,t0); co=GR if j<2 else RD
            for i in range(100): k.rect(x-190+i%10*38,480+i//10*34,32,28,mix((.22,.23,.24),co,h if i<round(v*100) else 0),a,5)
            k.text(f"{v*100:.0f}%",x,960,120,co,"s",ramp(t,t0+.5),"c")
        k.text("promised: 90%",150,170,64,OR,"i",ramp(t,.5))
    return [S("cold",None,"rainy",(1.0,1.07,0,0),(.0,.0),pre=2.4,post=2.0),S("title",T_("seventy"),"rainy",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("one",one,gap=1.0,pre=1.4,post=2.6),S("two",two,gap=1.8,pre=1.2,post=2.8),S("fix",fix,gap=1.2,pre=1.0,post=2.8),S("range",rang,gap=1.4,pre=1.0,post=2.6),S("groups",groups,pre=1.4,post=2.8),S("close",closing("Do not only ask whether it is right.","Ask whether it knows when it is not.",230),"rainyb",(1.0,1.07,0,0),lambda t:.22+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ search
@film("search",["In 1880 the puzzle had fifteen tiles. All numbers here belong to the one with eight tiles, and are calculated.",SRC3,MU])
def _():
    def prep():
        ns=lesson("a1",2); far=ns["far"]; mv=ns["moves"]; gs=ns["guess"]; cn=np.bincount(list(far.values()),minlength=32); ed=[]; LV=[[ns["GOAL"]]]; seen={ns["GOAL"]:0}; par={}
        for d in range(9):
            nx=[]
            for s in LV[-1]:
                for q in mv(s):
                    if q not in seen: seen[q]=1; par[q]=s; nx.append(q)
            LV.append(nx)
        from heapq import heappush,heappop
        def run(be,ah):
            st="867254301"; hp=[(ah*gs(st),0,st)]; best={st:0}; done=set(); H=np.zeros(80,int)
            while hp:
                _,_,s=heappop(hp)
                if s in done: continue
                done.add(s); g=best[s]; H[g]+=1
                if s==ns["GOAL"]: return g,len(done),H
                for q in mv(s):
                    if g+1<best.get(q,99): best[q]=g+1; heappush(hp,(be*(g+1)+ah*gs(q),-(g+1),q))
        return cn,LV,par,run(1,0),run(1,1),run(0,1)
    cn,LV,par,BLD,AST,GRD=keep("search10",prep); assert BLD[:2]==(31,181439) and AST[:2]==(31,6844) and GRD[:2]==(57,76) and cn.sum()==181440
    def puz(k,x,y,s,S9,a,hot=(),co=(.76,.57,.33),mvn=None):
        k.rect(x-14,y-14,3*s+28,3*s+28,(.20,.11,.06),a,14); k.rect(x-3,y-3,3*s+6,3*s+6,(.07,.05,.04),a,6)
        for i,ch in enumerate(S9):
            if ch=="0": continue
            px,py=x+i%3*s,y+i//3*s; k.rect(px+3,py+3,s-6,s-6,mix(co,RD,1 if ch in hot else 0),a,s*.08); k.text(ch,px+s/2,py+s*.71,s*.62,(.10,.06,.04),"s",a,"c")
    def swap(k,t,c):
        g=ramp(t,Q(c,1)-.3,.8); x=640-420*g; s=210-30*g; puz(k,x,220+20*g,s,"123456870",ramp(t,.3),"87" if t>Q(c,0)+.4 else ""); 
        z=ramp(t,Q(c,1)+1.2); 
        for i in range(400): h=i%20<10; k.rect(1010+i%20*38+(24 if i%20>=10 else 0),240+i//20*30,32,25,GR if h else RD,z*(.85 if h else .5),4)
        k.text("can be reached",1195,900,58,GR,"i",ramp(t,Q(c,1)+2.4),"c"); k.text("another world",1610,900,58,RD,"i",ramp(t,Q(c,1)+3.4),"c"); q=ramp(t,Q(c,1)+3.8); k.ring(1010+15*38+24+16,240+12*30+12,34,INK,6,q)
    ANG={LV[0][0]:(0.,2*math.pi)}; POS={LV[0][0]:(0,0)}
    ch={}
    for s,p in par.items(): ch.setdefault(p,[]).append(s)
    def wt(s,d=0): return sum(wt(q,d+1) for q in ch.get(s,[])) if ch.get(s) else 1
    W_={s:wt(s) for L in LV for s in L}
    for L in LV[:-1]:
        for s in L:
            a0,a1=ANG[s]; T=sum(W_[q] for q in ch.get(s,[])) or 1; a=a0
            for q in ch.get(s,[]): b=a+(a1-a0)*W_[q]/T; ANG[q]=(a,b); a=b
    R_=[0,70,130,185,238,288,334,378,418,455]
    for d,L in enumerate(LV):
        for s in L: m=sum(ANG[s])/2; POS[s]=(R_[d]*math.cos(m)*1.32,R_[d]*math.sin(m))
    def mapp(k,t,c):
        cx,cy=690,545; T=Q(c,0)+1.6; u=(t-T)/.62; 
        for d,L in enumerate(LV):
            q=ramp(t,T+.62*d)
            if q<=0: continue
            for s in L:
                x,y=POS[s]; p=par.get(s); p and k.line([(cx+POS[p][0],cy+POS[p][1]),(cx+x,cy+y)],MUT,2.2 if d<6 else 1.4,q*.6)
        for d,L in enumerate(LV):
            q=ramp(t,T+.62*d); q>0 and [k.bead(cx+POS[s][0],cy+POS[s][1],max(3.6,13-d*1.1),OR if d==0 else BL,q) for s in L]
        n=int(181440*ez((t-Q(c,1)-.6)/3.4)) if t>Q(c,1)+.6 else 0; a=ramp(t,Q(c,1)+.4); k.text(f"{n:,}",1840,470,150,INK,"s",a,"r"); k.text("places",1840,535,56,MUT,"i",a,"r"); q=ramp(t,c.e[1]-2.0); puz(k,1610,660,74,"123456870",q,"87"); k.text("not there",1840,975,64,RD,"i",q,"r"); k.text("solved",cx,cy-24,44,OR,"i",ramp(t,T)*(1-ramp(t,T+1.6)),"c")
    def hist(k,H,a,co,upto,back=True):
        X=lambda i:190+i*43; f=lambda v:math.log10(1+v)/math.log10(25000)*640; 
        for i in range(32): back and k.rect(X(i),860-f(BLD[2][i]),37,f(BLD[2][i]),(.19,.20,.21),a,4); h=f(H[i])*cl(upto-i); k.rect(X(i),860-h,37,h,co,.92*a,4)
        k.line([(180,860),(1580,860)],MUT,3,a); [k.text(str(i),X(i)+18,915,36,MUT,"m",a,"c") for i in(0,5,10,15,20,25,30)]; k.text("moves from the start (heights: logarithm)",1580,975,46,MUT,"i",a,"r")
    fr31=np.array(BLD[2][:32])
    def blind(k,t,c): u=(t-Q(c,0)-1.6)/5.2*32; hist(k,fr31,ramp(t,.3),BL,cl(u,0,32)); n=int(fr31[:int(cl(u,0,32))].sum()); q=ramp(t,Q(c,0)+1.6); k.text(f"{n:,}",1840,360,150,BL,"s",q,"r"); k.text("places looked at",1840,425,52,INK,"i",q,"r"); k.text("31 moves",1840,620,96,GR,"s",ramp(t,Q(c,0)+7.0),"r")
    def hunch(k,t,c):
        g=ramp(t,Q(c,1)-.4,.8); o=1-g; S9="867254301"; s=200
        if o>0:
            puz(k,300,240,s,S9,ramp(t,.3)*o); q=ramp(t,Q(c,0)+1.8)*o; i=S9.index("1"); x0,y0=300+i%3*s+s/2,240+i//3*s+s/2; x1,y1=300+s/2,240+s/2; k.line([(x0,y0),(x0,y1)],GR,9,q); k.arrow(x0,y1,x1+20,y1,GR,9,q,34); d=abs(i%3)+abs(i//3); k.text(f"at least {d} moves",1080,480,96,GR,"i",q); k.text("for this tile alone",1080,560,56,INK,"i",q)
        if g>0: u=(t-Q(c,1)-1.0)/4.6*32; hist(k,AST[2][:32],g,GR,cl(u,0,32)); n=int(AST[2][:int(cl(u,0,32))].sum()); k.text(f"{n:,}",1840,360,170,GR,"s",ramp(t,Q(c,1)+1.0),"r"); k.text("places looked at",1840,425,52,INK,"i",ramp(t,Q(c,1)+1.0),"r"); k.text("31 moves",1840,620,96,GR,"s",ramp(t,Q(c,1)+5.0),"r"); k.text("so far + still to go",190,170,64,INK,"i",g)
    def greedy(k,t,c):
        for j,(s,n,m,co) in enumerate((("blind",181439,31,BL),("with a hunch",6844,31,GR),("only the hunch",76,57,RD))):
            y=300+j*250; a=ramp(t,.4+.5*j if j<2 else Q(c,0)+2.0); k.text(s,150,y,72,co,"i",a); k.text(f"{n:,}",1040,y+6,110,INK,"s",a,"r"); k.text("places",1060,y,46,MUT,"i",a); w=m*8.2*out((t-(.6+.5*j if j<2 else Q(c,0)+4.2))/1.2); k.rect(1260,y-52,w,64,co,.92*a,8); k.text(f"{m} moves",1260,y+70,56,co,"i",a if j<2 else ramp(t,Q(c,0)+4.4))
    return [S("cold",None,"tiles",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("search"),"tiles",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("swap",swap,gap=1.4,pre=1.0,post=2.8),S("map",mapp,gap=1.4,pre=1.0,post=2.8),S("blind",blind,pre=1.0,post=2.8),S("hunch",hunch,gap=1.8,pre=1.0,post=3.0),S("greedy",greedy,pre=1.6,post=3.0),S("close",closing("Thinking ahead does not mean trying everything.","It means knowing where not to look.",230),"tilesb",(1.0,1.07,0,0),lambda t:.14+.48*ramp(t,.4,1.5),post=2.4)]
