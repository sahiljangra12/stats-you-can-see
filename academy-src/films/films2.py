"""Pictures of the second nine films. Every number is calculated here from the open files, with the code of the lessons, or is a number of the lesson."""
from films import *; import io,contextlib,os,pickle
A_=R+"academy/"; SRC="/home/claude/stats-you-can-see/academy-src/content/code/"
MU="Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."
def lesson(i,n):
    """runs the code of a lesson and gives back its variables"""
    o=os.getcwd(); ns={}; os.chdir(A_)
    try:
        with contextlib.redirect_stdout(io.StringIO()): [exec(compile(open(f"{SRC}{i}_{k}.py").read(),i,"exec"),ns) for k in range(1,n+1)]
    finally: os.chdir(o)
    return ns
def keep(name,f):
    p=D/f"tx/{name}.pkl"
    if p.exists(): return pickle.loads(p.read_bytes())
    v=f(); p.write_bytes(pickle.dumps(v)); return v
def pic(k,A,x,y,w,h,a=1.,lin=False):
    """a grey table as a picture"""
    if a<=.004: return
    g=cv2.resize(np.clip(A,0,255).astype(np.uint8),(int(w),int(h)),interpolation=cv2.INTER_LINEAR if lin else cv2.INTER_NEAREST); q=cv2.cvtColor(g,cv2.COLOR_GRAY2BGRA); k.sf.flush(); z=k.im[int(y):int(y)+int(h),int(x):int(x)+int(w)]; z[:]=cv2.addWeighted(q,a,z,1-a,0) if a<.996 else q; k.sf.mark_dirty()
# ------------------------------------------------------------------ svd
@film("svd",["The picture: our own drawing from the film “Penguins and strangers”, 96 by 144 points. Noise: 25 of 255 steps of grey, simulated.","Method: singular value decomposition; best approximation by Eckart and Young, Psychometrika, 1936.",MU])
def _():
    P=np.loadtxt(A_+"picture.csv",delimiter=","); U,s,Vt=np.linalg.svd(P,full_matrices=False); L=[np.zeros_like(P)]; [L.append(L[-1]+s[i]*np.outer(U[:,i],Vt[i])) for i in range(96)]
    N=P+rng(3).normal(0,25,P.shape); un,sn,vn=np.linalg.svd(N,full_matrices=False); LN_=[np.zeros_like(P)]; [LN_.append(LN_[-1]+sn[i]*np.outer(un[:,i],vn[i])) for i in range(96)]; er=[np.sqrt(((x-P)**2).mean()) for x in LN_]; print("svd",round(er[12],1),round(er[96],1),round(20*241/P.size,2))
    def table(k,t,c):
        u=ramp(t,Q(c,1)-.3,1.8); w=1080+u*4200; h=w*2/3; fx,fy=.355,.585; x0=130+0; a=ramp(t,.3)
        cw=int(144-(144-15)*u); cw=max(15,cw); ch=max(10,round(cw*2/3)); i0=int((96-ch)*fy*1.0); j0=int((144-cw)*fx*.95); V=P[i0:i0+ch,j0:j0+cw]; pic(k,V,130,190,1140,1140*ch/cw if cw>15 else 760,a)
        if cw<=16:
            q=ramp(t,Q(c,1)+1.4); W_=1140/cw; H_=760/ch
            for i in range(ch):
                for j in range(cw): v=V[i,j]; k.text(f"{v:.0f}",130+(j+.5)*W_,190+(i+.5)*H_+9,25,(.05,.05,.05) if v>120 else (.9,.88,.84),"m",q,"c")
        k.head("A picture is a table",.3,t); x=1350; k.text("96 rows",x,330,60,INK,"s",ramp(t,Q(c,0)+1.6)); k.text("144 columns",x,410,60,INK,"s",ramp(t,Q(c,0)+2.0)); k.text("13,824",x,570,130,OR,"s",ramp(t,Q(c,0)+3.6)); k.text("numbers",x+4,625,38,MUT,"m",ramp(t,Q(c,0)+3.8)); k.rise("All of them?",x,800,76,Q(c,2)+.6,t,INK,"i")
    u1=-U[:,0] if U[:,0].sum()<0 else U[:,0]; v1=-Vt[0] if Vt[0].sum()<0 else Vt[0]
    def layer(k,t,c):
        k.head("One layer",.3,t); x,y,w,h=560,330,960,640; gc=ramp(t,Q(c,0)+2.0,1.6); gr=ramp(t,Q(c,0)+5.0,1.6); m=ramp(t,Q(c,1)+.5,2.2)
        for j in range(144): b=v1[j]/v1.max(); k.rect(x+j*w/144,y-24-90*b*gc,w/144-1,90*b*gc,(b,b,b),1)
        for i in range(96): b=u1[i]/u1.max(); k.rect(x-24-130*b*gr,y+i*h/96,130*b*gr,h/96-1,(b,b,b),1)
        A=L[1]; n=int(144*m); 
        if n>0: V=np.full_like(A,14); V[:,:n]=A[:,:n]; pic(k,V,x,y,w,h,1)
        k.text("144 numbers",x+w+30,y-60,34,MUT,"m",gc); k.text("96 numbers",x-190,y+h+50,34,MUT,"m",gr); k.text("×",x-72,y-48,70,OR,"s",m); k.rise("Bright bands, dark bands.",x+w/2,1040,54,Q(c,2)+.8,t,INK,"i",al="c")
    def stack(k,t,c):
        T=[(1,-9),(2,Q(c,0)+1.5),(3,Q(c,0)+2.5),(5,Q(c,0)+3.3),(7,Q(c,1)-.4),(10,Q(c,1)+.3),(14,Q(c,2)-.6),(20,Q(c,2)+.3)]; i=max(j for j,(n,tt) in enumerate(T) if t>tt); n,tt=T[i]; a=ramp(t,tt,.35)
        A=L[n] if i==0 or a>=1 else L[T[i-1][0]]*(1-a)+L[n]*a; pic(k,A,110,190,1230,820,ramp(t,.2)); x=1420; g=ramp(t,.4); k.head("Layer upon layer",.3,t)
        k.text(str(n),x,420,210,OR,"s",g); k.text("layer" if n==1 else "layers",x+(150 if n<10 else 230),420,48,INK,"m",g); q=n*241/P.size; k.text(f"{q:.0%} of the numbers",x,520,40,INK,"m",g); k.rect(x,560,400,14,LN,g,7); k.rect(x,560,400*q,14,OR,g,7)
        for j in range(20): b=math.log(s[j])/math.log(s[0]); k.rect(x+j*20,860-200*(b-.45)/.55,15,200*(b-.45)/.55,OR if j<n else (.32,.32,.33),g,3)
        k.text("strength of the first 20 layers",x,905,27,MUT,"m",g)
    def formula(k,t,c):
        k.head("Singular value decomposition",Q(c,0)+2,t,OR); k.rise("Every table is a pile of layers.",W/2,570,104,.6,t,INK,"i",al="c",end=Q(c,1)-.7); k.tex("svdf",W/2,310,104,ramp(t,Q(c,1)-.2,1)); 
        for i in range(4):
            u=ramp(t,Q(c,1)+.6+.8*i); x=170+i*420; lay=s[i]*np.outer(U[:,i],Vt[i]); v=127+lay*(127/np.abs(lay).max()); pic(k,v if i else L[1],x,480,330,220,u); k.text(f"loud: {s[i]:,.0f}",x,760,40,OR,"s",u)
            if i: k.text("+",x-45,612,64,INK,"s",u,"c")
        k.text("what many rows have in common",170,870,38,INK,"m",ramp(t,Q(c,2)+.8)); k.arrow(170,920,1700,920,MUT,3,ramp(t,Q(c,2)+1.2),20); k.text("small things, and dust",1750,870,38,INK,"m",ramp(t,Q(c,2)+3.6),"r")
    def noise(k,t,c):
        k.head("Repair by leaving out",.3,t); a=ramp(t,Q(c,0)+2.6,1.6); pic(k,P*(1-a)+N*a,110,210,810,540,ramp(t,.3)); u=ramp(t,Q(c,2)-.2); n=96 if t<Q(c,2)+.6 else max(12,int(96-84*ramp(t,Q(c,2)+.6,2.2))); 
        pic(k,LN_[n],1000,210,810,540,ramp(t,Q(c,1)-.2)); k.text("with noise",110,810,38,INK,"m",a); k.text("error 25",110,880,64,INK,"s",a); g=ramp(t,Q(c,1)-.1); k.text(f"{n} layers",1000,810,38,INK,"m",g); k.text(f"error {er[n]:.0f}",1000,880,64,OR if n<96 else INK,"s",g); k.rise("Closer to the truth.",1810,980,66,Q(c,3)+2.6,t,OR,"i",al="r")
    return [S("cold",None,"panes",(1.0,1.06,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("svd"),"panes",(1.06,1.10,0,0),(.05,.35),pre=5.2,post=0),S("table",table,gap=.7),S("layer",layer,gap=.6),S("stack",stack,gap=1.0,post=1.4),S("formula",formula,gap=.6),S("noise",noise,gap=.7),S("close",closing("Not every detail","is information."),"penguins",(1.1,1.0,0,0),lambda t:.2+.35*ramp(t,3.5,1.5),post=2.4)]
# ------------------------------------------------------------------ monte carlo
@film("monte-carlo",["Cards: 100,000 shuffled decks, simulated. Islands: a walk by the rule of Metropolis, simulated.","Eight schools: Rubin, Journal of Educational Statistics, 1981. History: Robert and Casella, Statistical Science, 2011.",MU])
def _():
    def sim():
        r=rng(1946); hit=[]; ex=[]
        for _ in range(50): d=np.argsort(r.random((2000,52)),1)%13; h=(d[:,1:]==d[:,:-1]).any(1); hit.append(h); ex.append(d[:3])
        return np.concatenate(hit),np.concatenate(ex)
    H_,EX=keep("cards",sim); cm=np.cumsum(H_)/np.arange(1,len(H_)+1); print("cards",cm[-1])
    NM="A 2 3 4 5 6 7 8 9 10 J Q K".split()
    def idea(k,t,c): k.text("Stanisław Ulam, 1946",110,250,60,INK,"s",ramp(t,Q(c,0)+.6),sh=True); k.rise("Do not solve it.",110,470,104,Q(c,1)+2.4,t,INK,sh=True); k.rise("Play it, and count.",110,590,104,Q(c,1)+4.0,t,OR,"i",sh=True)
    def cards(k,t,c):
        k.head("Two equal ranks, side by side?",.3,t); n=int(10**(1+4*ramp(t,Q(c,1)-.2,c.e[2]-Q(c,1)-.6))) if t>Q(c,1)-.2 else max(1,int(1+9*ramp(t,Q(c,0)+2,3))); d=EX[min(149,int(t*5) if t<Q(c,2)+2 else int((Q(c,2)+2)*5))]
        for i in range(26): e=(i and d[i]==d[i-1]) or (i<51 and d[i]==d[i+1]); x=100+i*66.5; k.rect(x,205,58,80,(.87,.84,.76) if not e else OR,ramp(t,Q(c,0)+.2),6); k.text(NM[d[i]],x+29,262,42 if d[i]!=9 else 36,(.08,.08,.09),"s",ramp(t,Q(c,0)+.2),"c")
        x0,x1,y0,y1=230,1780,890,370; X=lambda v:x0+(math.log10(v)-1)/4*(x1-x0); Y=lambda v:y0-(v-.80)/.20*(y0-y1); g=ramp(t,Q(c,1)-.4)
        for v in(.8,.85,.9,.95,1): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v:.0%}",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,(10,100,1000,10000,100000),X,g,"decks",lambda v:f"{v:,}"); I=[int(v) for v in np.unique(np.logspace(1,5,500).astype(int)) if v<=n]
        if len(I)>1 and g>0: k.line([(X(v),max(y1-20,min(y0,Y(cm[v-1])))) for v in I],OR,5,g); k.dot(X(I[-1]),max(y1-20,min(y0,Y(cm[I[-1]-1]))),11,OR,g)
        k.text("95.4%",x1,Y(.954)+110,110,INK,"s",ramp(t,Q(c,2)+3.2),"r"); k.rise("10 times as exact: 100 times the work",x1,Y(.954)+200,46,Q(c,3)+2.4,t,BL,"i",al="r")
    def isl(k,t,c): k.rise("How many here?",130,840,84,Q(c,2)+4.4,t,INK,"i",sh=True); k.rise("How many next door?",130,940,84,Q(c,2)+6.0,t,OR,"i",sh=True)
    h=np.arange(1,8); TR=h/h.sum()
    def walk_():
        r=rng(5); i=0; O=[]; C_=np.zeros(7); S_={}
        for n in range(1,50001):
            j=i+(1 if r.random()<.5 else -1)
            if 0<=j<7 and r.random()<h[j]/h[i]: i=j
            C_[i]+=1; O.append(i); 
            if n<=1000 or n%250==0: S_[n]=C_/n
        return np.array(O),{k_:v.copy() for k_,v in S_.items()}
    O_,SH=keep("walk",walk_); KS=np.array(sorted(SH))
    def walk(k,t,c):
        k.head("The diary of the traveller",.3,t); g=ramp(t,.4); base=880; X=lambda i:300+i*215; Hh=lambda v:min(470,v/.42*520); a,b,d=Q(c,2),Q(c,2)+3.2,Q(c,3)+.4
        n=1+int(12*ramp(t,Q(c,0),Q(c,2)-Q(c,0)-.4)) if t<a-.3 else int(13*(50/13)**ramp(t,a-.3,1.4)) if t<b-.6 else int(50*(20)**ramp(t,b-.6,1.6)) if t<d-.2 else int(1000*50**ramp(t,d-.2,2.2)); n=max(1,min(50000,n)); m=KS[np.searchsorted(KS,n,side="right")-1]; v=SH[int(m)]
        for i in range(7):
            k.rect(X(i)-70,base-Hh(v[i]),140,Hh(v[i]),BL,g*.85,5); y=base-Hh(TR[i]); k.line([(X(i)-86,y),(X(i)+86,y)],OR,6,g); [k.rect(X(i)-60+q%4*32,base+34+q//4*28,20,16,(.85,.62,.30),g*.9,3) for q in range(h[i])]
        i=int(O_[min(n-1,49999)]) if n<1500 else int(O_[int(t*20)%50000]); k.bead(X(i),base+8,13,INK,g); k.line([(170,base+8),(1720,base+8)],LN,2,g*.6)
        k.text(f"day {n:,}",1790,250,86,INK,"s",g,"r"); k.text("share of his days",300-70,330,32,BL,"b",g); k.text("share of the people",300-70,380,32,OR,"b",g); k.text("houses",130,base+62,26,MUT,"m",g)
        k.rise("He never learned the total.",1790,350,54,Q(c,3)+2.8,t,OR,"i",al="r")
    def bayes(k,t,c):
        k.head("Bayes’ rule",.4,t,OR); u=ramp(t,Q(c,0)+1.4,1); k.tex("bay",W/2,390,210,u*(1-.5*ramp(t,Q(c,1)+.5))); k.text("a sum over everything that is possible",W/2+110,590,40,BL,"m",ramp(t,Q(c,0)+3.2)*(1-.5*ramp(t,Q(c,1)+.5)),"c"); k.tex("alp",W/2,770,200,ramp(t,Q(c,1)+.8,1)); k.rise("The total is gone.",W/2,985,72,Q(c,1)+3.4,t,OR,"i",al="c")
    y=np.array([28,8,-3,7,-1,1,18,12.]); se=[15,10,16,11,9,11,10,18]; m=[11.7,8.0,6.2,7.8,5.1,6.2,10.8,8.6]
    def schools(k,t,c):
        k.head("Eight schools",.3,t); X=lambda v:780+v*22; g=ramp(t,.5); k.line([(X(0),250),(X(0),900)],LN,2,g); axis(k,X(-20),X(45),900,(-20,-10,0,10,20,30,40),X,g,"gain in the test, in points"); u=ramp(t,Q(c,2)-.3+0,2.0) if t>Q(c,2)-.3 else 0; u=ramp(t,Q(c,1)+1.8,2.0)
        for i in range(8):
            yy=280+i*78; a=ramp(t,.6+.1*i); hot=i in(0,2); k.text("school "+"ABCDEFGH"[i],X(-20)-40,yy+11,34,INK if hot else MUT,"b" if hot else "m",a,"r"); k.line([(X(y[i]-se[i]),yy),(X(y[i]+se[i]),yy)],MUT,3,a*(1-.65*u)); k.ring(X(y[i]),yy,13,INK,3,a*(1-.45*u)); 
            if u>0: k.dot(X(y[i]+(m[i]-y[i])*u),yy,15,OR,1)
        k.text("28",X(28),250,60,INK,"s",ramp(t,Q(c,0)+4.2),"c"); k.text("−3",X(-3)-16,410,60,INK,"s",ramp(t,Q(c,0)+7),"r"); k.text("12",X(11.7)+0,250,60,OR,"s",ramp(t,Q(c,1)+3.4),"c"); k.text("6",X(6.2),408,60,OR,"s",ramp(t,Q(c,1)+4.8),"c"); k.rise("Mostly luck.",1800,800,84,Q(c,2)+.4,t,OR,"i",al="r")
    return [S("cold",None,"solitaire",(1.0,1.06,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("monte-carlo"),"solitaire",(1.06,1.10,0,0),(.05,.35),pre=5.2,post=0),S("idea",idea,"solitaire",(1.10,1.16,0,0),(.35,.55),gap=.6,post=1.2),S("cards",cards,gap=.7),S("islands",isl,"islands",(1.0,1.07,0,0),lambda t:.0,gap=.6,post=1.2),S("walk",walk,gap=.8),S("bayes",bayes,gap=.7),S("schools",schools,gap=.7),S("close",closing("Some questions cannot be solved.","But they can be played."),"solitaire",(1.14,1.0,0,0),lambda t:.2+.4*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ before, after
@film("before-after",["Data: J. B. Kessler and A. E. Roth, NBER working paper 20378 (2014), from the R package causaldata. 27 states, six quarters.","Published version: American Economic Journal: Economic Policy, 2025. 3D scenes are drawings.",MU])
def _():
    d=pd.read_csv(A_+"donors.csv"); W_=d.pivot(index="state",columns="quarter",values="signed_up")*100; ca=W_.loc["California"].to_numpy(); ot=W_.drop("California").mean().to_numpy(); mv=lambda v:(v[:3].mean(),v[3:].mean()); (c0,c1),(o0,o1)=mv(ca),mv(ot); ch=W_.iloc[:,3:].mean(1)-W_.iloc[:,:3].mean(1); ef=sorted(((ch[s_]-ch.drop(s_).mean(),s_) for s_ in ch.index)); print("did",round(c1-c0-(o1-o0),2),len(ef))
    def before(k,t,c):
        k.head("California, before and after",.3,t); g=ramp(t,.4); base=880
        for i,(v,l,tt) in enumerate(((c0,"before",Q(c,0)+.5),(c1,"after",Q(c,0)+3.6))): u=out((t-tt)/1.2); x=330+i*380; k.rect(x,base-v*18*u,230,v*18*u,OR,.95 if i else .55,8); k.text(f"{v:.1f}%",x+115,base-v*18*u-26,84,INK,"s",u,"c"); k.text(l,x+115,base+56,36,MUT,"m",g,"c")
        k.line([(270,base),(1010,base)],MUT,2.5,g); k.rise("Almost nothing?",1120,430,84,Q(c,1)+1.2,t,INK,end=Q(c,2)); k.rise("What would have happened",1120,430,68,Q(c,2)+4.4,t,INK); k.rise("without the form?",1120,515,68,Q(c,2)+5.6,t,OR,"i"); k.text("share who signed up as donors",330,250,30,MUT,"m",g)
    def others(k,t,c):
        k.head("26 states that changed nothing",Q(c,0)+1.4,t); x0,x1,y0,y1=230,1380,900,250; X=lambda i:x0+70+i*(x1-x0-140)/5; Y=lambda v:y0-(v-20)/30*(y0-y1); g=ramp(t,.3)
        k.rect((X(2)+X(3))/2,y1,x1-(X(2)+X(3))/2,y0-y1,(1,1,1),g*.05); 
        for v in(20,30,40,50): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v}%",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        for i,l in enumerate(("Q4 2010","Q1 2011","Q2 2011","Q3 2011","Q4 2011","Q1 2012")): k.text(l,X(i),y0+42,24,MUT,"m",g,"c")
        k.text("new form in California",(X(2)+X(3))/2+16,y1+30,28,MUT,"m",g); k.part([(X(i),Y(v)) for i,v in enumerate(ca)],ramp(t,.5,1.6),OR,6); [k.dot(X(i),Y(v),9,OR,ramp(t,.6+.25*i)) for i,v in enumerate(ca)]; k.part([(X(i),Y(v)) for i,v in enumerate(ot)],ramp(t,Q(c,0)+2.2,2.0),BL,6); [k.dot(X(i),Y(v),9,BL,ramp(t,Q(c,0)+2.3+.3*i)) for i,v in enumerate(ot)]
        k.text("26 other states",1420,Y(ot[-1])+4,40,BL,"b",ramp(t,Q(c,0)+3.6)); k.text("California",1420,Y(ca[-1])+34,40,OR,"b",ramp(t,1.2)); k.text(f"+{o1-o0:.1f} points",1420,Y(ot[-1])+62,48,BL,"s",ramp(t,Q(c,2)+1.2))
        u=ramp(t,Q(c,2)+3.4,1.4); a=(X(1),Y(c0)); 
        if u>0: k.line([(X(3)-20,Y(c0+o1-o0)),(X(3)-20+(X(5)+20-X(3)+20)*u,Y(c0+o1-o0))],INK,4,.9,[16,13]); k.line([(X(3)-20,Y(c1)),(X(3)-20+(X(5)+40-X(3))*u,Y(c1))],OR,3,.8)
        v=ramp(t,Q(c,3)-.1); xx=X(4); k.arrow(xx,Y(c0+o1-o0),xx,Y(c1),INK,5,v,16); k.text("−2.25",X(4)+22,Y(33.0),110,INK,"s",v)
    def formula(k,t,c):
        k.head("Difference in differences",Q(c,2)+.2,t,OR); k.tex("didf",W/2,330,92,ramp(t,Q(c,0)-.2,1)); k.text("what stays the same in a state",W/2-60,520,46,INK,"s",ramp(t,Q(c,1)-.1),"r"); k.text("what hits every state",W/2-60,610,46,INK,"s",ramp(t,Q(c,1)+2.6),"r")
        for y,tt in((520,Q(c,1)+1.6),(610,Q(c,1)+4)): k.text("disappears",W/2+20,y,46,GR,"i",ramp(t,tt))
        u=ramp(t,Q(c,2)+3.6); X=lambda i:230+i*300; 
        for off,col,dash in((0,BL,None),(150,OR,None)): k.part([(X(0),850-off*0+off*.7),(X(1),815+off*.7),(X(2),775+off*.7),(X(2.9),745+off*.7)] if off==0 else [(X(0),955),(X(1),920),(X(2),880)],u,col,6)
        if u>.9: k.line([(X(2),880),(X(2.9),850)],OR,5,ramp(t,Q(c,2)+5.4),[14,12])
        k.text("without the change, the same movement",X(2.9)+30,858,34,INK,"m",ramp(t,Q(c,2)+6))
    def states(k,t,c):
        k.head("An effect that cannot exist",Q(c,1)-.2,t); X=lambda v:560+v*86; y=560; g=ramp(t,.5); axis(k,X(-6),X(14),720,(-5,0,5,10),X,g,"difference in differences, in points",lambda v:f"{v:+d}" if v else "0"); k.line([(X(0),330),(X(0),720)],LN,2.5,g); far=abs(dict((b,a) for a,b in ef)["California"]); 
        k.rect(X(-far),380,X(far)-X(-far),340,BL,.10*ramp(t,Q(c,2)+2.0)); pl=[]
        for i,(v,n) in enumerate(ef):
            q=0
            while any(abs(X(v)-a)<27 and b==q for a,b in pl): q+=1
            pl.append((X(v),q)); me=n=="California"; a=ramp(t,.8) if me else ramp(t,Q(c,1)+1.0+.09*i); yy=690-q*29; hot=abs(v)>=far-1e-9; col=OR if me else mix(BL,INK,.55*ramp(t,Q(c,2)+2.4)) if hot else BL; k.dot(X(v),yy,17 if me else 13,col,a*(1 if me or hot else 1-.5*ramp(t,Q(c,2)+2.4)))
            if n in("California","Michigan","New Hampshire","South Carolina","District of Columbia"): k.text(n if me else "D.C." if n[0]=="D" else n,X(v),{"California":610,"New Hampshire":640,"South Carolina":550,"Michigan":640,"District of Columbia":640}[n],36 if me else 27,OR if me else INK,"b" if me else "m",ramp(t,1.0) if me else ramp(t,Q(c,2)+2.4),"r" if me or n[:7]=="South C" else "c")
        k.text("5 of 27",1800,330,110,INK,"s",ramp(t,Q(c,2)+2.6),"r"); k.text("lie at least as far from zero",1800,385,32,MUT,"m",ramp(t,Q(c,2)+3),"r"); k.rise("It probably did not help.",W/2,930,72,Q(c,3)+.6,t,OR,"i",al="c")
    return [S("cold",None,"office",(1.0,1.07,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("before-after"),"office",(1.07,1.12,0,0),(.05,.35),pre=5.2,post=0),S("form",None,"form",(1.0,1.08,0,0),gap=.6,post=1.2),S("before",before,gap=.7),S("others",others,gap=.7,post=1.4),S("formula",formula,gap=.6),S("states",states,gap=.7),S("close",closing("After is not because.","What happened elsewhere?"),"office",(1.14,1.0,0,0),lambda t:.3+.35*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ numbers in a machine
@film("machine-numbers",["Vancouver: Toronto Star, 29 November 1983. Index 524.811 before and 1,098.892 after the correction.","The curves show an index that we made up: 1,288,000 random steps, stored with three decimals after each step.",MU])
def _():
    def sim():
        r=rng(1982); n=2800*460; dr=98.892/n; m=r.normal(dr,.02,n); m+=dr-m.mean(); cut=near=1000.; ex=1000.; O=[]
        for i,v in enumerate(m,1):
            ex+=v; cut=math.floor((cut+v)*1000)/1000; near=round(near+v,3)
            if i%4025==0: O.append((i,ex,near,cut))
        return np.array(O)
    M=keep("index",sim); print("index",M[-1])
    def index(k,t,c):
        k.head("The index of Vancouver",.3,t); x0,x1,y0,y1=230,1500,880,260; X=lambda m_:x0+m_/22*(x1-x0); Y=lambda v:y0-(v-400)/800*(y0-y1); g=ramp(t,.4)
        for v in(400,600,800,1000,1200): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v:,}",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        k.text("January 1982",X(0),y0+50,30,MUT,"m",g); k.text("November 1983",X(22),y0+50,30,MUT,"m",g,"r"); k.dot(X(0),Y(1000),13,OR,ramp(t,Q(c,0)+2)); k.text("1,000",X(0)+24,Y(1000)-24,76,INK,"s",ramp(t,Q(c,0)+2.6)); u=ramp(t,Q(c,1)-.2,2.4); xe,ye=X(22*u),Y(1000-475*u); k.line([(X(0),Y(1000)),(xe,ye)],OR,5,.9 if u else 0,[18,14]); k.dot(xe,ye,13,OR,1 if u else 0); k.text("525",X(22)+30,Y(525)+22,110,OR,"s",ramp(t,Q(c,1)+2)); k.rise("The third decimal.",X(22)+30,Y(525)-150,52,Q(c,2)+3,t,INK,"i"); k.cap("Only the first and the last value are known to us. The dashed line joins them.",g)
    def cut(k,t,c):
        k.head("Three decimals. The rest is cut off.",.3,t); r=[("1003.418","62"),("1003.402","17"),("1003.455","91"),("1003.431","08"),("1003.467","74")]; g0=Q(c,0)
        for i,(a,b) in enumerate(r):
            y=300+i*112; u=ramp(t,.5+.35*i); f=ramp(t,g0+4.6+.25*i,.9); k.text(a,560,y,92,INK,"s",u,"r"); k.text(b,574+f*30,y+f*190,92,RD,"s",u*(1-f)); 
        k.line([(567,230),(567,790)],RD,4,ramp(t,g0+3.6),[14,12]); k.text("0.0005",1050,470,150,OR,"s",ramp(t,Q(c,1)+1.2)); k.text("lost each time, on average",1056,530,36,MUT,"m",ramp(t,Q(c,1)+1.6)); [k.arrow(1740,640+26*i,1060,640+26*i,RD,5,ramp(t,Q(c,2)+.6+.12*i),18) for i in range(6)]; k.rise("Always the same way.",1050,870,72,Q(c,2)+1.4,t,INK,"i")
    def two(k,t,c):
        k.head("More than a million small steps",.3,t); x0,x1,y0,y1=230,1560,900,240; X=lambda i:x0+i/1288000*(x1-x0); Y=lambda v:y0-(v-400)/800*(y0-y1); g=ramp(t,.3)
        for v in(400,600,800,1000,1200): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v:,}",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        u=ramp(t,Q(c,1)-.6,4); n=max(2,int(len(M)*u)); w=ramp(t,Q(c,2)-.4,4); q=max(2,int(len(M)*w))
        if u>0: k.line([(X(a),Y(b)) for a,b in M[:n,[0,2]]],BL,4.5); k.dot(X(M[n-1,0]),Y(M[n-1,2]),10,BL)
        if w>0: k.line([(X(a),Y(b)) for a,b in M[:q,[0,3]]],OR,4.5); k.dot(X(M[q-1,0]),Y(M[q-1,3]),10,OR)
        k.text("rounded",1590,Y(1098)+2,38,BL,"b",ramp(t,Q(c,1)+2.4)); k.text("1,098.70",1590,Y(1098)+58,52,BL,"s",ramp(t,Q(c,1)+3)); k.text("cut off",1590,Y(455)-46,38,OR,"b",ramp(t,Q(c,2)+2)); k.text("454.73",1590,Y(455)+10,52,OR,"s",ramp(t,Q(c,2)+2.6)); v=ramp(t,Q(c,2)+3); k.line([(1540,Y(1090)),(1540,Y(465))],INK,3,v); k.text("−644",1516,Y(760)+30,110,INK,"s",v,"r"); k.cap("An index that we made up. Truth at the end: 1,098.89.",g)
    def rul(k,t,c): k.text("0.1 + 0.2",130,230,110,INK,"s",ramp(t,Q(c,2)+1.8),sh=True); k.text("= 0.30000000000000004",130,350,90,OR,"s",ramp(t,Q(c,2)+3.6),sh=True)
    def far(k,t,c):
        k.head("The further out, the wider the gaps",.3,t)
        for i,(l,s_,g_,tt) in enumerate((("near 1","0.00000000000000022 apart",26,Q(c,0)+2),("near 1,000,000,000","0.00000012 apart",90,Q(c,0)+3.4),("near 10,000,000,000,000,000","2 apart",420,Q(c,1)-.1))):
            y=350+i*210; u=ramp(t,tt,1); k.line([(180,y),(180+1560*u,y)],MUT,3,1); [k.line([(180+j*g_,y-26),(180+j*g_,y+26)],INK,3,u) for j in range(int(1560*u/g_)+1)]; k.text(l,180,y-52,42,INK,"s",u); k.text(s_,1740,y-52,36,OR if i==2 else MUT,"m",u,"r")
        a=Q(c,2); x=180+420; u=ramp(t,a+.2); z=ramp(t,a+1.2,.6)-ramp(t,a+2.2,.5); k.bead(x+210*z,770,19,OR,u); k.text("+ 1",x+210,860,60,OR,"s",ramp(t,a+.9),"c"); k.rise("Nothing happens.",1740,930,72,a+2.0,t,INK,"i",al="r")
    def rep(k,t,c): 
        u=ramp(t,Q(c,1)+1.6,1.6); v=524.811+(1098.892-524.811)*u; k.text(f"{v:,.3f}",W/2,560,230,mix(RD,GR,u) if 0 else (INK if u<1 else OR),"s",ramp(t,.4),"c",sh=True); k.text("corrected",W/2,660,46,MUT,"m",ramp(t,Q(c,1)+3),"c")
    return [S("cold",None,"exchange",(1.0,1.06,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("machine-numbers"),"exchange",(1.06,1.10,0,0),(.05,.35),pre=5.2,post=0),S("index",index,gap=.6),S("cut",cut,gap=.7),S("two",two,gap=.7),S("ruler",rul,"ruler",(1.0,1.07,0,0),gap=.6,post=1.4),S("far",far,gap=.6),S("repair",rep,gap=.6,post=1.6),S("close",closing("One small error means nothing.","A million in one direction do."),"ruler",(1.1,1.0,0,0),lambda t:.35+.3*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ forests
@film("forests",["Data: 4,601 e-mails, Hewlett-Packard Labs, 1999 (Spambase), six counts for each mail, from the R package DAAG.","Trees and errors are calculated with the code of the lesson: 1,500 mails for the test. Method: Breiman, Machine Learning, 2001.",MU])
def _():
    def sim():
        n=lesson("d5",2); v=np.array(n["votes"]); y=n["y"][n["test"]]; cu=[float(((v[:k+1].mean(0)>.5)!=y).mean()*100) for k in range(60)]; r=rng(11); 
        w=(v>.5)!=y[None]; J=r.choice([j for j in range(1500) if 0<w[:9,j].sum()],36,replace=False); J=J[np.argsort(w[:9,J].sum(0),kind="stable")]; return cu,w[:9][:,J],((v[:9].mean(0)>.5)!=y)[J]
    CU,WR,MJ=keep("forest",sim); print("forest",CU[2],CU[9],CU[59],WR.mean(),MJ.mean())
    r=rng(4); 
    def cloud(cx,cy,n,sp): a=r.random(n)*6.283; q=np.sqrt(r.random(n))*sp; return cx+q*np.cos(a)*1.25,cy+q*np.sin(a)
    n1=360; sx,sy=cloud(960,330,n1,130); isp=np.arange(n1)<round(.394*n1); do=np.zeros(n1,bool); do[:round(.394*n1*.55)]=True; do[round(.394*n1):round(.394*n1)+round(1130/4601*.12*n1)]=True; ix=np.where(do)[0]; ax,ay=np.zeros(n1),np.zeros(n1); a_=cloud(480,760,do.sum(),105); b_=cloud(1440,760,(~do).sum(),165); ax[do],ay[do]=a_; ax[~do],ay[~do]=b_
    def question(k,t,c):
        k.head("The first question",.3,t); u=[ramp(t,Q(c,0)+2.2+.0025*i,1.2) for i in range(n1)]; g=ramp(t,.3)
        [k.dot(sx[i]+(ax[i]-sx[i])*u[i],sy[i]+(ay[i]-sy[i])*u[i],8.5,OR if isp[i] else BL,g) for i in range(n1)]; q=ramp(t,Q(c,0)+.2); k.text("A dollar sign?",960,545,72,INK,"s",q,"c"); k.line([(800,575),(560,640)],MUT,3,q); k.line([(1120,575),(1330,625)],MUT,3,q); k.text("yes",620,590,38,MUT,"m",q,"r"); k.text("no",1290,590,38,MUT,"m",q)
        k.text("88% spam",480,960,76,OR,"s",ramp(t,Q(c,1)+.6),"c"); k.text("24% spam",1440,1010,76,OR,"s",ramp(t,Q(c,1)+3),"c"); k.text("spam",1640,250,34,OR,"b",g); k.text("other mail",1640,300,34,BL,"b",g); k.rise("Ask again. And again.",960,1030,52,Q(c,2)+1.2,t,INK,"i",al="c")
    def branch(k,x,y,d,w,lv,u,seed,sc,mx=6):
        """a decision tree that grows downwards, level by level"""
        q=rng(seed); a=cl(u*mx-lv)
        if a<=0: return
        for s_ in(-1,1):
            stop=lv>=2 and q.random()<.22; xx,yy=x+s_*w*(.8+.4*q.random()),y+d; k.line([(x,y),(x+(xx-x)*a,y+(yy-y)*a)],MUT,max(1.2,5*sc-lv*.6*sc),1)
            if a>=1:
                if lv+1>=mx or stop: k.dot(xx,yy,9*sc,OR if q.random()<.45 else BL)
                else: k.dot(xx,yy,5*sc,INK); branch(k,xx,yy,d*.93,w*.52,lv+1,u,int(q.integers(1e9)),sc,mx)
    def tree(k,t,c):
        u=ramp(t,.4,Q(c,1)+1.4); k.dot(700,200,9,INK,ramp(t,.3)); branch(k,700,200,118,268,0,u,21,1.); k.text("wrong",1390,330,40,MUT,"m",ramp(t,Q(c,2)+.2))
        k.text("5.5%",1390,480,150,BL,"s",ramp(t,Q(c,2)+.8)); k.text("on letters it knows",1396,535,34,MUT,"m",ramp(t,Q(c,2)+1.0)); k.text("14.9%",1390,730,150,OR,"s",ramp(t,Q(c,2)+3.6)); k.text("on new letters",1396,785,34,MUT,"m",ramp(t,Q(c,2)+3.8)); k.rise("It learned them by heart.",1330,940,54,c.e[2]-.4,t,INK,"i")
    def many(k,t,c):
        k.head("Sixty careless trees",Q(c,0)+3.4,t); k.rise("Not one better tree.",W/2,570,120,Q(c,0)+.5,t,INK,"i",al="c",end=Q(c,0)+2.7); 
        for i in range(60): x,y=150+i%12*148,225+i//12*150; a=ramp(t,Q(c,0)+3.2+.05*i,1.2); k.dot(x,y,3,INK,1 if a>0 else 0); branch(k,x,y,24,33,0,a,100+i,.42,4)
        k.text("each: its own handful of letters",150,1015,38,INK,"m",ramp(t,Q(c,1)+.4)); k.text("two clues for any question",960,1015,38,INK,"m",ramp(t,Q(c,1)+2.6))
    def vote(k,t,c):
        k.head("Let them vote",.2,t); x0,x1,y0,y1=230,1400,880,260; X=lambda i:x0+i/60*(x1-x0); Y=lambda v:y0-(v-12)/5*(y0-y1); g=ramp(t,.4)
        for v in range(12,18): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v}%",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,(1,10,20,30,40,50,60),X,g,"trees that vote"); k.line([(x0,Y(14.9)),(x1,Y(14.9))],BL,4,g,[14,12]); k.text("the careful tree",x1+30,Y(14.9)+12,36,BL,"b",g); n=1+2*ramp(t,Q(c,1)-.1,1)+7*ramp(t,Q(c,1)+2.4,1.2)+50*ramp(t,Q(c,2)-.6,2.4); P=[(X(i+1),Y(v)) for i,v in enumerate(CU)]; m=int(n); Z=P[:m]; 
        if m<60: Z=Z+[(P[m-1][0]+(P[m][0]-P[m-1][0])*(n-m),P[m-1][1]+(P[m][1]-P[m-1][1])*(n-m))]
        k.line(Z,OR,6,g); k.dot(*Z[-1],12,OR,g); k.text("13.3%",x1+30,Y(13.3)+10,110,OR,"s",ramp(t,Q(c,2)+1)); k.text("sixty that vote",x1+34,Y(13.3)+60,34,MUT,"m",ramp(t,Q(c,2)+1.3)); k.cap("Mistakes on 1,500 new mails",g)
    def why(k,t,c):
        k.head("They do not make the same mistakes",.3,t); 
        for i in range(9):
            a=ramp(t,.6+.12*i); k.text(f"tree {i+1}",290,262+i*58,29,MUT,"m",a,"r")
            for j in range(36): k.rect(320+j*39,236+i*58,33,36,RD if WR[i,j] else (.25,.26,.27),a,5)
        u=ramp(t,Q(c,1)+.6,1.4); k.text("the vote",290,855,36,OR,"b",u,"r"); [k.rect(320+j*39,820,33,50,RD if MJ[j] else GR,cl(u*36-j+1) if u else 0,5) for j in range(36)]; k.text("red: wrong. 36 mails on which at least one of the first nine trees is wrong, sorted",320,925,27,MUT,"m",ramp(t,1.2)); k.rise("A hundred copies are one tree.",W/2+60,1030,62,Q(c,2)+1.6,t,INK,"i",al="c")
    def twins(k,t,c): k.text("39%",130,270,170,INK,"s",ramp(t,Q(c,0)+3),sh=True); k.text("of the test letters have a twin",138,325,36,INK,"b",ramp(t,Q(c,0)+3.6),sh=True); k.text("15.9%",130,560,170,OR,"s",ramp(t,Q(c,1)+1.6),sh=True); k.text("wrong on letters without one",138,615,36,INK,"b",ramp(t,Q(c,1)+2),sh=True)
    return [S("cold",None,"sorting",(1.0,1.07,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("forests"),"woods",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("question",question,gap=.7,post=1.4),S("tree",tree,gap=.6,post=1.8),S("many",many,gap=.6),S("vote",vote,gap=.7),S("why",why,gap=.7,post=1.2),S("twins",twins,"sorting",(1.07,1.13,0,0),(.45,.55),gap=.6),S("close",closing("Many advisers,","wrong in different ways."),"woods",(1.1,1.0,0,0),lambda t:.15+.35*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ embeddings
@film("embeddings",["18 books in the public domain, 1611 to 1914, from the Gutenberg selection of NLTK: 2.1 million words. Neighbours within four places.","102 chosen words, 600 neighbours, 20 directions. The map is a drawing of these distances on a flat page.",MU])
def _():
    def sim():
        n=lesson("a4",2); E=n["E"]; U=E/np.linalg.norm(E,axis=1,keepdims=True); from sklearn.manifold import TSNE; Z=TSNE(2,metric="cosine",perplexity=7,random_state=3,init="random").fit_transform(U); return list(n["N"].index),list(n["group"]),Z
    WD_,GP,Z=keep("words",sim); Z=(Z-Z.min(0))/(Z.max(0)-Z.min(0)); ix={w:i for i,w in enumerate(WD_)}; gs=sorted(set(GP)-{"other"}); CO=[OR,BL,GR,(.86,.45,.36),(.78,.66,.90),(.93,.82,.45),(.45,.78,.76),(.85,.60,.72),(.65,.72,.45),(.55,.62,.90),(.80,.70,.58),(.70,.85,.90)]
    # keep words apart on the page
    XY=np.stack([150+Z[:,0]*1600,290+Z[:,1]*610],1); wd=np.array([14+15*len(w) for w in WD_])
    for _ in range(400):
        for i in range(len(XY)):
            d=XY-XY[i]; o=(np.abs(d[:,0])<(wd+wd[i])/2)&(np.abs(d[:,1])<34); o[i]=False
            for j in np.where(o)[0]: s_=1 if d[j,1]>0 or (d[j,1]==0 and j>i) else -1; XY[j,1]+=1.2*s_; XY[i,1]-=1.2*s_
    XY[:,1]=np.clip(XY[:,1],205,1030)
    def count(k,t,c):
        k.head("Count the company",.3,t); v0=1-ramp(t,Q(c,1)-.5,.5); k.text("18 books",230,480,150,INK,"s",ramp(t,Q(c,0)+.4)*v0); k.text("2,126,015 words",230,640,150,OR,"s",ramp(t,Q(c,0)+2.0)*v0); a=ramp(t,Q(c,1)-.2); s_="and did eat bread and drink wine with him all"; X=230; P=[]
        for w in s_.split(): P.append((w,X)); X+=k.wd(w,76)+24
        hot=ramp(t,Q(c,1)+2.0)
        for w,x in P: k.text(w,x,370,76,OR if w=="bread" else INK,"s",a*(1 if w=="bread" else .45+.55*hot))
        xb=[x for w,x in P if w=="bread"][0]; x9=P[8][1]+k.wd(P[8][0],76) if len(P)>8 else 1700; k.line([(P[0][1],410),(P[0][1],432),(P[7][1]+k.wd(P[7][0],76),432),(P[7][1]+k.wd(P[7][0],76),410)],BL,3,hot)
        V=(("the",221),("and",293),("eat",104),("drink",19),("white",0),("lord",9)); 
        for i,(w,n) in enumerate(V):
            x=560+i*200; hh=(w in("eat","drink","lord")); tt={"eat":Q(c,2)+1.4,"drink":Q(c,2)+3.8,"lord":Q(c,2)+5.4}.get(w,Q(c,2)+6.4); u=ramp(t,tt); k.text(w,x,610,40,MUT,"m",ramp(t,Q(c,2)),"c"); k.text(str(n),x,700,72,INK if hh else MUT,"s",u,"c")
        k.text("bread",230,700,76,OR,"s",ramp(t,Q(c,2)-.1)); k.line([(200,640),(1700,640)],LN,2,ramp(t,Q(c,2))); k.rise("A row of numbers is a place.",W/2,900,80,Q(c,3)+2.4,t,OR,"i",al="c")
    def the(k,t,c):
        k.head("By plain counting",.3,t); 
        for i,(w,v) in enumerate((("wine",.94),("oil",.93),("gold",.92),("sheep",.92))): y=330+i*90; u=ramp(t,Q(c,0)+1+.3*i); k.text("bread",190,y,60,OR,"s",u*(1-.6*ramp(t,Q(c,2)))); k.text(w,430,y,60,INK,"s",u*(1-.6*ramp(t,Q(c,2)))); k.rect(640,y-34,440*v,26,MUT,u*(1-.6*ramp(t,Q(c,2))),6); k.text(f"{v:.2f}",1100,y,44,MUT,"s",u*(1-.6*ramp(t,Q(c,2))))
        z=1+.3*math.sin(t*1.4); u=ramp(t,Q(c,1)-.1)*(1-ramp(t,Q(c,2)-.2)); k.text("the",1310,470,190,RD,"s",u); k.text("and",1480,620,190,RD,"s",ramp(t,Q(c,1)+.7)*(1-ramp(t,Q(c,2)-.2))); k.tex("ppmi",W/2+120,820,210,ramp(t,Q(c,2)+2.6,1)); k.rise("How surprising?",1310,520,92,Q(c,2)+3.2,t,OR,"i")
    H_=((("bread","wine","meat","corn"),0),(("whale","boat","ship","harpoon"),1),(("morning","evening"),2),(("sister","mother","brother"),2))
    def mp(k,t,c):
        k.head("102 words",.3,t); act={}; tm=[(H_[0][0],Q(c,0)+1.4,Q(c,1)-.1),(H_[1][0],Q(c,1)-.1,Q(c,2)-.1),(H_[2][0],Q(c,2)-.1,Q(c,2)+2.0),(H_[3][0],Q(c,2)+2.0,Q(c,3)-.2)]; dim=0
        for ws,a,b in tm:
            v=pulse(t,a,b,.45); dim=max(dim,v); [act.__setitem__(w,max(act.get(w,0),v)) for w in ws]
            if v>0: q=[XY[ix[w]] for w in ws]; [k.line([(q[0][0],q[0][1]-9),(p[0],p[1]-9)],OR,3,.55*v) for p in q[1:]]
        for i,w in enumerate(WD_): a=ramp(t,.4+.02*i); h=act.get(w,0); col=CO[gs.index(GP[i])%len(CO)] if GP[i]!="other" else MUT; k.text(w,XY[i,0],XY[i,1],30+5*h,mix(col,(1,1,1),h*.8),"m" if h<.5 else "b",a*(1-.62*dim*(1-h)),"c")
        k.rise("Nobody told the machine.",1810,150,60,Q(c,3)+.6,t,OR,"i",al="r")
    def score(k,t,c):
        k.head("Does the neighbour belong to the group?",.3,t); g=ramp(t,.4)
        for i,(l,v,col,tt) in enumerate((("luck",8,MUT,Q(c,1)+.4),("plain counts",63,BL,Q(c,1)+4.2),("surprise, ten numbers",86,OR,Q(c,1)+5.4))): y=360+i*190; u=out((t-tt)/1.2); k.text(l,230,y-22,40,INK,"m",ramp(t,tt-.2)); k.rect(230,y,1300,64,LN,g*.4,10); k.rect(230,y,1300*v/100*u,64,col,1 if u>0 else 0,10); k.text(f"{v}%",1560,y+58,92,col if i else INK,"s",u)
        k.cap("94 words in twelve groups that were written down before: family, food, colours, animals and others",g)
    def bank(k,t,c): k.rise("hill, mountain, sea",130,230,90,Q(c,1)+1.0,t,INK,"i",sh=True,end=Q(c,2)-.1); k.rise("money?",130,230,90,Q(c,2)+3.2,t,OR,"i",sh=True,end=Q(c,3)-.1)
    return [S("cold",None,"books",(1.0,1.06,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("embeddings"),"books",(1.06,1.10,0,0),(.05,.35),pre=5.2,post=0),S("count",count,gap=.6),S("the",the,gap=.6,post=1.4),S("map",mp,gap=.8,post=1.4),S("score",score,gap=.6),S("bank",bank,"village",(1.0,1.09,0,0),gap=.6,post=1.2),S("close",closing("You shall know a word","by its company."),"village",(1.12,1.0,0,0),lambda t:.25+.35*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ privacy
@film("privacy",["500 people from the US census of 2000, without names, from the R package openintro. The two lists are made up.","Sweeney, k-anonymity, 2002. Warner, Randomized Response, 1965. Dwork and others, Calibrating Noise to Sensitivity, 2006.",MU])
def _():
    d=pd.read_csv(A_+"census.csv"); lone=lambda q:(d.groupby(q)[q[0]].transform("size")==1).to_numpy(); L0=[lone(["age"]),lone(["age","sex"]),lone(["state","age","sex"])]; print("lone",[round(x.mean(),3) for x in L0]); L1=[L0[0],L0[1]|L0[0],L0[2]|L0[1]]
    A=[("—","12.04.51","m","02135"),("—","30.11.38","f","02140"),("—","14.03.4x","m","0214x"),("—","08.07.60","f","02139")]; B=[("Robert L.","02.02.47","m","02141"),("The governor","14.03.4x","m","0214x"),("Anna K.","30.11.39","f","02140"),("Paul S.","21.09.55","m","02139")]
    def lists(k,t,c):
        def tab(x,y,T,h,a,hot):
            k.text(h,x,y-70,48,INK,"s",a); [k.text(l,x+q,y-18,26,MUT,"m",a) for l,q in(("name",0),("born",310),("sex",500),("postal",610))]
            for i,r_ in enumerate(T):
                yy=y+20+i*82; me=r_[1]=="14.03.4x"; k.rect(x-22,yy,800,66,OR if me and hot>0 else (.2,.2,.21),a*(.25+.55*hot if me else .55),8)
                if r_[0]=="—": k.rect(x,yy+14,230,38,(0,0,0),a,4)
                else: k.text(r_[0],x,yy+45,34,INK,"m",a)
                [k.text(v,x+q,yy+45,34,INK,"m",a) for v,q in zip(r_[1:],(310,510,610))]
        hot=ramp(t,Q(c,2)+1.8); u=ramp(t,Q(c,2),1.6); tab(110,330,A,"The hospital, without names",ramp(t,.4),hot); tab(1040,330,B,"Voters, twenty dollars",ramp(t,Q(c,0)+2.4),hot)
        k.line([(888,330+20+2*82+33),(1018,330+20+82+33)],OR,5,hot); [k.rect(420+q,250,5,440,BL,0) for q in(0,)]; w=ramp(t,Q(c,1)+1); [k.line([(x+300,305),(x+300,700),(x+745,700),(x+745,305)],BL,3,w*.8) for x in(110,1040)]
        k.rise("His record had a name again.",W/2,880,84,Q(c,3)+.3,t,OR,"i",al="c"); k.cap("Made-up lists. The real story: William Weld, governor of Massachusetts.",ramp(t,1))
    o=rng(2).permutation(500)
    def crowd(k,t,c):
        k.head("500 people from a census",.3,t); T=[Q(c,1)+.6,Q(c,1)+4.0,Q(c,2)+1.6]
        for i in range(500):
            x,y=170+i%25*42,250+i//25*37; j=o[i]; h=max((ramp(t,tt+.8*(i%25)/25,.4) if l[j] else 0) for l,tt in zip(L1,T)); k.dot(x,y,12.5,mix((.36,.38,.41),OR,h),ramp(t,.4+.001*i))
        for i,(l,v,tt) in enumerate((("age","1%",T[0]),("age, sex","8%",T[1]),("age, sex, state","82%",T[2]))): y=370+i*210; u=ramp(t,tt); nx=[T[1],T[2],1e9][i]; f=1-.6*ramp(t,nx); k.text(v,1330,y,150 if i==2 else 110,OR if i==2 else INK,"s",u*f); k.text(l,1336,y+52,38,MUT,"m",u*f)
        k.text("the only one of their kind",1336,250,32,OR,"b",ramp(t,T[0]))
    def cn(k,x,y,r_,a,s_="",w=1.):
        k.c.save(); k.c.translate(x,y); k.c.scale(max(.03,abs(w)),1); k.dot(0,0,r_,(.80,.62,.30),a); k.dot(0,0,r_*.88,(.92,.74,.40),a); k.ring(0,0,r_*.78,(.72,.54,.24),3,a); k.text(s_,0,r_*.33,r_*.95,(.35,.24,.08),"s",a,"c"); k.c.restore()
    def coin(k,t,c):
        k.rise("Have you ever … ?",W/2,330,120,.5,t,INK,"i",al="c"); u=ramp(t,Q(c,1)+3.0); w=math.cos((t-Q(c,1)-3)*7*(1-ramp(t,c.e[1]-.3,1))) if u else 1; cn(k,W/2,640,120,u,"H" if w>0 else "T",w); k.text("Stanley Warner, 1965",W/2,860,44,MUT,"m",ramp(t,Q(c,1)+1.0),"c")
    def ans(k,t,c):
        k.head("The coin and the truth",.3,t); q=ramp(t,.3); cn(k,260,520,88,q,"?"); a=ramp(t,Q(c,0)-.1); b=ramp(t,Q(c,0)+2.2); k.line([(360,480),(560,340)],MUT,4,a); k.line([(360,560),(560,700)],MUT,4,b); cn(k,630,320,62,a,"H"); cn(k,630,720,62,b,"T"); k.text("tell the truth",730,335,60,INK,"s",a); d_=ramp(t,Q(c,0)+4); [k.line([(700,720),(860,720+s_*85)],MUT,3,d_) for s_ in(-1,1)]; cn(k,910,630,42,d_,"H"); cn(k,910,810,42,d_,"T"); k.text("say yes",975,645,52,OR,"s",d_); k.text("say no",975,825,52,BL,"s",d_)
        k.text("½",440,370,44,MUT,"m",a); k.text("½",440,700,44,MUT,"m",b); k.text("¼ of all, for no reason",975,697,32,OR,"m",ramp(t,Q(c,2)+3.2)); x=1430; z=Q(c,3)-.2; k.text("40% said yes",x,330,52,INK,"s",ramp(t,z)); k.text("− 25% by the coin",x,410,52,OR,"s",ramp(t,z+.7)); k.text("× 2",x,490,52,INK,"s",ramp(t,z+1.5)); k.line([(x,525),(x+430,525)],MUT,3,ramp(t,z+2.2)); k.text("30%",x,650,130,OR,"s",ramp(t,z+2.6)); k.text("the true share",x+4,700,34,MUT,"m",ramp(t,z+2.8)); k.rise("Your yes proves nothing.",W/2,990,66,Q(c,1)+.3,t,INK,"i",al="c")
    r=rng(9); LAP=np.cumsum(r.laplace(0,2,1000)+r.laplace(0,2,1000))/np.arange(1,1001)+1
    def budget(k,t,c):
        k.head("Differential privacy",Q(c,0)+.6,t,OR); k.tex("eps",W/2,330,190,ramp(t,Q(c,0)+2.4,1)); x0,x1,y0=260,1700,900; X=lambda n:x0+math.log10(n)/3*(x1-x0); Y=lambda v:y0-160-(v-.5)*62; g=ramp(t,Q(c,1)-.2); axis(k,x0,x1,y0,(1,10,100,1000),X,g,"times the same question was asked",lambda v:f"{v:,}"); [k.line([(x0,Y(v)),(x1,Y(v))],LN,2,g,[10,10]) for v in(0,1)]; k.text("married",x1+16,Y(1)+4,30,OR,"b",g); k.text("not",x1+16,Y(0)+16,30,MUT,"m",g)
        u=1000**ramp(t,Q(c,2)-.6,3.6); I=[i for i in np.unique(np.logspace(0,3,260).astype(int)) if i<=u]; P=[(X(i),max(480,min(y0-6,Y(LAP[i-1])))) for i in I]
        if g>0: k.line(P,OR,5,g); k.dot(*P[-1],11,OR,g)
        k.rise("The secret is out.",x1,Y(1)-150,66,Q(c,2)+3.6,t,INK,"i",al="r")
    return [S("cold",None,"record",(1.0,1.07,0,0),pre=1.2,post=1.4,gap=.6),S("title",T_("privacy"),"crowd",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("lists",lists,gap=.7),S("crowd",crowd,gap=.8),S("coin",coin,gap=.6,post=.6),S("answer",ans,gap=.7,post=1.6),S("budget",budget,gap=.7,post=1.4),S("close",closing("A name is not what gives you away.","It is being the only one."),"crowd",(1.12,1.0,0,0),lambda t:.3+.35*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ climate
@film("climate",["Temperature: NASA GISTEMP, against the mean of 1880 to 1909. Pushes: forcing of the IPCC report of 2021 (C. Smith, repository ar6).","The model has one equation and one fitted number. Height pattern: Santer and others, PNAS, 2013. 3D scenes are drawings.",MU])
def _():
    d=pd.read_csv(A_+"climate.csv"); yr=d.year.to_numpy(); obs=d.temperature.to_numpy()
    def run(f,l):
        f=f-f[:30].mean(); T=0; o=[]
        for v in f: T+=(v-l*T)/8; o.append(T)
        return np.array(o)-np.mean(o[:30])
    na=(d.sun+d.volcanoes).to_numpy(); al=na+d.human.to_numpy(); Tn,Ta,Tp=run(na,.35),run(al,1.95),run(al,2.0); print("climate",Tn[-10:].mean(),Ta[-10:].mean(),Tp[-10:].mean(),obs[-10:].mean())
    x0,x1,y0,y1=210,1560,880,240; X=lambda y:x0+(y-1880)/140*(x1-x0); Y=lambda v:y0-(v+.45)/1.85*(y0-y1)
    def frame(k,t,g,u=1,hide=None):
        for v in(0,.5,1.0): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(f"{v:.1f}°" if v else "0°",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,range(1880,2021,20),X,g)
        P=[(X(a),Y(b)) for a,b in zip(yr,obs)]; n=int(len(P)*u); k.line(P[:n],(.62,.61,.58),2,g*.6); [k.dot(*p,4.2,(.78,.76,.72),g*(1 if hide is None or q<=hide else 0)) for p,q in zip(P[:n],yr[:n])] if hide is None else None
    def draw(k,T,u,col,a=1,w=6): 
        n=max(2,int(140*u)); 
        if u>0: k.line([(X(p),Y(q)) for p,q in zip(yr[:n],T[:n])],col,w,a); k.dot(X(yr[n-1]),Y(T[n-1]),10,col,a)
    def suspects(k,t,c):
        for i,(n,tt) in enumerate((("the Sun",1.6),("volcanoes",2.6),("gases",3.7),("dust",6.6))): k.text(n,(235,730,1215,1695)[i],1035,46,INK,"s",ramp(t,Q(c,0)+tt),"c",sh=True)
    def eq(k,t,c):
        k.head("A small Earth",.3,t,OR); k.tex("ebm",560,430,190,ramp(t,Q(c,0)-.2,1)); k.text("comes in",655,600,38,OR,"m",ramp(t,Q(c,0)+.2),"c"); k.text("goes out",860,600,38,BL,"m",ramp(t,Q(c,0)+1.4),"c"); k.text("warms the sea",280,600,38,INK,"m",ramp(t,Q(c,0)+2.6),"c")
        a0,a1,b0=1080,1760,820; XX=lambda y:a0+y/40*(a1-a0); YY=lambda v:b0-v/.9*460; g=ramp(t,Q(c,1)-.3); axis(k,a0,a1,b0,(0,10,20,30,40),XX,g,"years"); [ (k.line([(a0,YY(v)),(a1,YY(v))],LN,1.5,g*.8),k.text(f"{v}°",a0-16,YY(v)+9,26,MUT,"m",g,"r")) for v in(.25,.5,.75)]; T=[0]; [T.append(T[-1]+(1-1.3*T[-1])/8) for _ in range(40)]; k.part([(XX(i),YY(v)) for i,v in enumerate(T)],ramp(t,Q(c,1)+.4,3),OR,6); k.text("+0.77°",a1,YY(.77)-24,64,OR,"s",ramp(t,Q(c,1)+3),"r"); k.text("after a push of 1 watt for each square metre",a0,330,32,MUT,"m",g)
    def nature(k,t,c):
        k.head("Nature alone",.3,t); frame(k,t,ramp(t,.3),ramp(t,.6,2.2)); draw(k,Tn,ramp(t,Q(c,1)-.6,3.2),BL); k.text("Sun and volcanoes",1590,Y(Tn[-1])+10,31,BL,"b",ramp(t,Q(c,1)+1.6)); k.text("measured",1590,Y(1.12)+10,34,(.78,.76,.72),"b",ramp(t,2.4)); k.rise("Far too low.",x0+40,Y(1.05),84,Q(c,1)+3.4,t,INK,"i")
    def people(k,t,c):
        k.head("Nature and people",.3,t); frame(k,t,1); draw(k,Tn,1,BL,.35); draw(k,Ta,ramp(t,Q(c,0)+.4,3.6),OR,1,7); k.text("everything",1590,Y(Ta[-1])-20,38,OR,"b",ramp(t,Q(c,0)+3)); k.text("Sun and volcanoes",1590,Y(Tn[-1])+10,31,BL,"b",.5); k.text("typical error 0.14°",x0+40,Y(1.05),64,INK,"s",ramp(t,Q(c,1)+.6))
    def test(k,t,c):
        k.head("Hide everything after 1970",.3,t); g=1; frame(k,t,1,1,1970) if 0 else None
        for v in(0,.5,1.0): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,.8); k.text(f"{v:.1f}°" if v else "0°",x0-20,Y(v)+9,26,MUT,"m",1,"r")
        axis(k,x0,x1,y0,range(1880,2021,20),X,1); hd=ramp(t,Q(c,0)+3.4,1); sh=ramp(t,Q(c,1)+2.0,1.4); [k.dot(X(a),Y(b),4.4,(.78,.76,.72),1 if a<=1970 else max(1-hd,sh)) for a,b in zip(yr,obs)]; k.rect(X(1970.5),y1,x1-X(1970.5),y0-y1,(1,1,1),.06*hd); u=ramp(t,Q(c,0)+4.6,3.4); draw(k,Tp,u,OR,1,7); x=1600
        k.text("1.12°",x,Y(1.12)-60,96,OR,"s",ramp(t,Q(c,1)+.6)); k.text("the model",x+4,Y(1.12)-20,30,MUT,"m",ramp(t,Q(c,1)+.8)); k.text("1.06°",x,Y(1.12)+100,96,INK,"s",ramp(t,Q(c,1)+2.6)); k.text("measured",x+4,Y(1.12)+140,30,MUT,"m",ramp(t,Q(c,1)+2.8)); v=ramp(t,Q(c,2)+.6); k.line([(X(1991.5),y1+20),(X(1991.5),y0)],RD,3,v,[10,10]); k.text("Pinatubo",X(1991.5)-14,y0-26,36,RD,"b",v,"r"); k.text("−0.2°, both",X(1991.5)-14,y0-80,54,INK,"s",ramp(t,Q(c,2)+4),"r")
    def finger(k,t,c):
        k.head("The fingerprint",.3,t)
        for i,(l,tt) in enumerate((("If it were the Sun",Q(c,0)+1.6),("If it is the blanket",Q(c,1)-.1))):
            x=170+i*560; u=ramp(t,tt); up=(.80,.34,.22) if i==0 else (.22,.45,.70); v=ramp(t,tt+1.2,1.2); w=ramp(t,(Q(c,0)+2.4 if i==0 else Q(c,1)+3.0),1.0); base=(.20,.21,.23); k.rect(x,300,460,190,mix(base,up,w),u*.9,10); k.rect(x,500,460,250,mix(base,(.80,.34,.22),v),u*.9,10); k.rect(x,760,460,60,(.13,.2,.16),u,6); k.text("high air",x+30,408,40,INK,"m",u); k.text("air below",x+30,640,40,INK,"m",u); k.text("warmer" if i==0 else "colder",x+430,408,56,INK,"i",w,"r"); k.text("warmer",x+430,640,56,INK,"i",v,"r"); k.text(l,x,880,46,INK,"s",u)
        x=1330; z=Q(c,2); k.text("measured since 1979",x,340,36,MUT,"m",ramp(t,z-.1)); k.text("above: colder",x,430,68,BL,"s",ramp(t,z+1.4)); k.text("below: warmer",x,620,68,RD,"s",ramp(t,z)); u=ramp(t,z+2.6); k.line([(720,280),(1200,280),(1200,842),(720,842),(720,280)],OR,5,u); k.rise("This one.",x,850,92,z+2.9,t,OR,"i")
    return [S("cold",None,"globe",(1.0,1.05,0,0),pre=1.4,post=1.4,gap=.6),S("title",T_("climate"),"globe",(1.05,1.09,0,0),(.05,.25),pre=5.2,post=0),S("suspects",suspects,"lineup",(1.0,1.03,0,0),lambda t:0.,gap=.7),S("equation",eq,gap=.7),S("nature",nature,gap=.7),S("people",people,gap=.7,post=1.2),S("test",test,gap=.8,post=1.4),S("finger",finger,gap=.7,post=1.6),S("close",closing("The trace","leads to us."),"globe",(1.12,1.0,0,0),lambda t:.2+.35*ramp(t,3,1.5),post=2.4)]
# ------------------------------------------------------------------ theories
@film("theories",["Turning of the orbits: Mercury 42.98, Venus 8.62, Earth 3.84 seconds of arc in a century, calculated and measured with modern data.","Eclipse: Dyson, Eddington and Davidson, 1920; Sobral 1.98, Principe 1.61. 3D scenes are drawings.",MU])
def _():
    M_=[("Mercury",42.98,42.98,42.98),("Venus",8.62,16.83,8.62),("Earth",3.84,10.35,3.84)]
    def vul(k,t,c): k.text("1846: Neptune, found",120,190,56,INK,"s",ramp(t,Q(c,0)+2.6),sh=True); k.text("1859: Mercury",120,270,56,INK,"s",ramp(t,Q(c,1)+1.6),sh=True); k.rise("Vulcan",120,930,170,Q(c,3)+1.6,t,OR,"i",sh=True)
    def tiny(k,t,c):
        cx,cy=560,625; a,e=275,.42; b=a*math.sqrt(1-e*e); k.head("43 seconds of arc",Q(c,0)+1.0,t); g=ramp(t,.3); k.dot(cx,cy,60,OR,g*.12); k.dot(cx,cy,30,OR,g); rot=.35*t*.35
        def P(th,r_): x,y=a*math.cos(th)-a*e,b*math.sin(th); return cx+x*math.cos(r_)-y*math.sin(r_),cy+x*math.sin(r_)+y*math.cos(r_)
        for j in range(5,-1,-1): r_=rot-.16*j; 
        for j in range(5,-1,-1): r_=rot-.16*j; k.line([P(6.2832*i/120,r_) for i in range(121)],INK if j==0 else MUT,3 if j==0 else 1.6,g*(1 if j==0 else .5*(1-j/6)))
        k.bead(*P(t*1.5,rot),13,BL,g); k.text("the turning is drawn far too large",cx,1000,26,MUT,"m",g,"c"); x=1130; k.text("in a hundred years",x,250,36,MUT,"m",ramp(t,Q(c,0)+2.4)); u=ramp(t,Q(c,1)-.1); k.dot(x+30,430,24,(.92,.74,.40),u); k.line([(x+70,430),(x+560,430)],MUT,2.5,u,[10,9]); k.text("100 m",x+315,410,34,INK,"m",u,"c"); k.text("a coin of 2 cm",x,500,32,MUT,"m",u); [k.rise(l,x,680+i*95,64,Q(c,2)+tt,t,INK if i<2 else OR,"i") for i,(l,tt) in enumerate((("A mistake in the measurement?",1.6),("A hidden planet?",3.2),("Or Newton?",4.6)))]
    def bars(k,t,j,T,col,lab,y0=330):
        X=lambda v:470+v*26; k.line([(X(0),y0-60),(X(0),y0+520)],MUT,2.5,1)
        for i,q in enumerate(M_): y=y0+i*190; u=out((t-T[i])/1.1); k.text(q[0],440,y+20,56,INK,"s",ramp(t,.4+.1*i),"r"); k.rect(X(0),y-34,q[j]*26*u,62,col,.92,8); k.line([(X(q[1]),y-58),(X(q[1]),y+52)],INK,6,ramp(t,.6+.1*i))
        k.text("measured",X(M_[0][1]),y0-76,32,INK,"b",ramp(t,.8),"c"); return X
    def hall(k,t,c):
        k.head("Another power of the distance",.3,t); T=(Q(c,1)+2.4,Q(c,2)+2.0,Q(c,2)+3.2); X=bars(k,t,2,T,BL,"Hall"); k.text("2.00000016",1800,160,72,BL,"s",ramp(t,Q(c,1)+1.2),"r"); k.text("fits",X(43)+30,350,60,GR,"i",ramp(t,Q(c,1)+3.4)); k.text("twice too much",X(17)+30,540,60,RD,"i",ramp(t,Q(c,2)+2.8)); k.text("nearly three times",X(10.4)+30,730,60,RD,"i",ramp(t,Q(c,2)+4)); k.rise("A patch.",W/2+200,980,92,c.e[3]-1.0,t,OR,"i",al="c")
    def ein(k,t,c):
        k.head("A law with nothing to adjust",.3,t); T=(Q(c,1)+1.0,Q(c,1)+2.0,Q(c,1)+2.6); X=bars(k,t,3,T,OR,"Einstein"); k.text("43",X(43)+30,375,150,OR,"s",ramp(t,Q(c,1)+1.4)); k.text("8.6",X(8.62)+40,545,72,OR,"s",ramp(t,Q(c,1)+2.6)); k.text("3.8",X(3.84)+40,735,72,OR,"s",ramp(t,Q(c,1)+3.2)); k.text("November 1915",1800,150,44,MUT,"m",ramp(t,.8),"r")
    def scale(k,t,c):
        k.head("How far does the light bend?",.3,t); X=lambda v:240+v*620; y=560; g=ramp(t,.4); axis(k,X(0),X(2.4),y,(0,.5,1,1.5,2),X,g,"seconds of arc, at the edge of the Sun"); 
        for v,l,col,tt in((.87,"Newton",BL,Q(c,0)+.8),(1.75,"Einstein",OR,Q(c,0)+4)): u=ramp(t,tt); k.line([(X(v),300),(X(v),y)],col,6,u); k.text(l,X(v),270,56,col,"s",u,"c"); k.text(str(v),X(v)+18,340,44,col,"s",u)
        for i,(l,v,s_,tt) in enumerate((("Sobral, Brazil",1.98,.18,Q(c,1)+1.4),("Principe",1.61,.45,Q(c,1)+4))): yy=720+i*110; u=ramp(t,tt); k.line([(X(v-s_),yy),(X(min(2.4,v+s_)),yy)],INK,5,u); k.dot(X(v),yy,17,INK,u); k.text(f"{v}",X(v),yy-28,52,INK,"s",u,"c"); k.text(l,X(.05),yy+12,40,INK,"m",u)
        k.rise("It could have gone the other way.",W/2,1000,68,Q(c,2)-.0,t,OR,"i",al="c")
    return [S("cold",None,"telescope",(1.0,1.06,0,0),pre=1.4,post=1.4,gap=.7),S("title",T_("theories"),"telescope",(1.06,1.10,0,0),(.05,.3),pre=5.2,post=0),S("vulcan",vul,"orrery",(1.0,1.1,0,0),gap=.7,post=1.6),S("tiny",tiny,gap=.7,post=1.2),S("hall",hall,gap=.6,post=1.4),S("einstein",ein,gap=.7,post=1.4),S("eclipse",None,"eclipse",(1.0,1.07,0,0),pre=1.2,gap=.8,post=1.6),S("scale",scale,gap=.7,post=1.6),S("close",closing("What would prove you wrong?","Ask before you look."),"orrery",(1.12,1.0,0,0),lambda t:.3+.35*ramp(t,3,1.5),post=2.4)]
NEW=("svd","monte-carlo","before-after","machine-numbers","forests","embeddings","privacy","climate","theories")
