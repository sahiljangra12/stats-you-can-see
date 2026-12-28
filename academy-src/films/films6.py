"""Pictures of the films bell, hypothesis, cleaning, ideas, once. Every number is calculated here, or is a number of the lesson."""
from films5 import *
def tab(k,x,y,W_,rows,a=1.,rh=62,z=36,head=None,col=None,ra=None):
    """a table: widths, rows of strings; col(i,j) gives (text colour, ground colour, ground alpha), ra(i) the share of a row that is there"""
    T=sum(W_)
    if head: 
        q=x; [(k.text(h,q+18+sum(W_[:j])-0*j,y-20,26,MUT,"m",a)) for j,h in enumerate(head)]
    k.line([(x,y),(x+T,y)],MUT,2,a)
    for i,r in enumerate(rows):
        b=a*(ra(i) if ra else 1); Y=y+i*rh; q=x
        for j,s in enumerate(r):
            c,g,ga=(INK,None,0) if not col else col(i,j) or (INK,None,0)
            if g: k.rect(q+4,Y+5,W_[j]-8,rh-10,g,ga*b,6)
            k.text(s,q+18,Y+rh*.5+z*.33,z,c,"s",b); q+=W_[j]
        k.line([(x,Y+rh),(x+T,Y+rh)],LN,1.3,b*.7)
# ------------------------------------------------------------------ bell
@film("bell",["The counties are invented: 3,000 places of different size, all with the same risk, counted over ten years. Program of the lesson.","Coins and waiting times are simulated.",SRC3,MU])
def _():
    ns=lesson_("s4",3); N_,RT,OD=ns["people"],ns["rate"],ns["order"]; X=lambda n:250+(math.log10(n)-2.5)*372; Y=lambda v:900-v*12.6; assert len(N_)==3000
    big_=set(np.argsort(N_)[-100:].tolist()); lo=set(OD[:100].tolist()); hi=set(OD[-100:].tolist()); pr=[(X(max(330,n)),Y(min(58,v))) for n,v in zip(N_,RT)]; ag=rng(1).random(3000)
    def ax(k,a): 
        k.line([(230,900),(1830,900)],MUT,2.5,a); [(k.line([(X(10**e),900),(X(10**e),910)],MUT,2,a),k.text(f"{10**e:,}",X(10**e),948,30,MUT,"m",a,"c")) for e in(3,4,5,6)]; k.text("people in the county",1830,1000,30,MUT,"m",a,"r"); [(k.line([(230,Y(v)),(1830,Y(v))],LN,1.3,a*.5),k.text(str(v),208,Y(v)+10,30,MUT,"m",a,"r")) for v in(0,20,40)]; k.text("cases per 100,000 and year",208,150,30,MUT,"m",a)
    def list_(k,t,c):
        ax(k,ramp(t,.2)); l=ramp(t,Q(c,1)+.4); h=ramp(t,Q(c,1)+3.2); b=ramp(t,Q(c,2)+.3)
        for i,(x,y) in enumerate(pr):
            q=ramp(t,.6+3.2*ag[i],.4); s=l if i in lo else h if i in hi else b if i in big_ else 0; co=GR if i in lo else RD if i in hi else OR; k.dot(x,y,3.6+3.4*s,mix(BL,co,s),q*(.55+.45*s)*(1-.45*max(l,b)*(s<.05)))
        k.text("the 100 lowest",X(820),Y(5.0),46,GR,"i",l,"c"); k.text("the 100 highest",X(9000),Y(48),46,RD,"i",h); k.text("the 100 largest",X(480000),Y(17),46,OR,"i",b,"c"); yy=Y(10); k.line([(230,yy),(1830,yy)],INK,2.5,ramp(t,Q(c,0)+4.0)*.8,[12,10]); k.text("the same risk everywhere",1830,330,50,INK,"i",ramp(t,Q(c,0)+3.4)*(1-ramp(t,Q(c,2),.6)),"r")
    def why(k,t,c):
        f=ramp(t,Q(c,1)-.2,.9)
        if f<1:
            for j,(s,n,x0) in enumerate((("2,000 people",2,430),("200,000 people",200,1300))):
                a=ramp(t,.3+.25*j)*(1-f); k.text(s,x0,250,54,INK,"i",a,"c"); one=ramp(t,Q(c,0)+1.4); 
                g=(7 if j==0 else 700); r=rng(3+j); R_=70 if j==0 else 300
                for i in range(g): an=i*2.39996; ra=R_*math.sqrt((i+.5)/g); k.dot(x0+ra*math.cos(an),520+ra*math.sin(an)*.72,5,(.62,.60,.56),a*.9)
                k.dot(x0+8,520,13,RD,a*one); v0=(0,9.5)[j]; v1=(5.0,9.55)[j]; v=v0+(v1-v0)*one; k.text("rate over ten years, before and after one case",x0,850,30,MUT,"m",a,"c"); [k.text(s_,x0+(-60 if q_ else 60),950,92,(RD,INK)[j],"s",a*one,"r" if q_ else "l") for q_,s_ in((1,"0" if j==0 else "10"),(0,"5" if j==0 else "10.05"))]; k.arrow(x0-36,920,x0+36,920,(RD,INK)[j],6,a*one)
        if f>0:
            ax(k,f); [k.dot(x,y,3.6,BL,f*.5) for x,y in pr]; u=ez((t-Q(c,1)-.6)/2.4); n=np.logspace(2.62,6.1,90); k.part([(X(v),Y(min(58,10+2*10/math.sqrt(v/1000)))) for v in n],u,OR,6,f); k.part([(X(v),Y(max(0,10-2*10/math.sqrt(v/1000)))) for v in n],u,OR,6,f); k.rise("a funnel",X(60000),Y(38),110,Q(c,1)+1.6,t,OR,"i")
    r0=rng(6); MN={n:r0.exponential(1,(520,n)).mean(1) if 0 else (r0.integers(1,7,(520,n))).mean(1) for n in(1,4,16,64)}
    def root(k,t,c):
        XD=lambda v:520+(v-1)*220; a=ramp(t,.2); [(k.line([(XD(v),180),(XD(v),900)],LN,1.3,a*.5),k.text(str(v),XD(v),950,40,MUT,"s",a,"c")) for v in range(1,7)]; k.text("mean of the dice",XD(6),1010,30,MUT,"m",a,"r"); r=rng(2)
        for j,n in enumerate((1,4,16,64)):
            t0=[.5,Q(c,0)+.6,Q(c,0)+4.0,Q(c,1)+.6][j]; y=265+j*175; q=ramp(t,t0); k.text(f"{n} dice" if n>1 else "one die",440,y+16,54,INK,"i",q,"r"); s=1.708/math.sqrt(n); k.line([(XD(3.5-s),y+62),(XD(3.5+s),y+62)],OR,7,ramp(t,t0+.9)); k.text(f"{s:.2f}",XD(3.5+s)+24,y+76,40,OR,"s",ramp(t,t0+1.1))
            jy=r.uniform(-38,38,520); jx=r.uniform(-14,14,520) if n==1 else np.zeros(520); [k.dot(XD(v)+jx[i],y+jy[i],4.4,BL,.8*ramp(t,t0+.0018*i,.3)) for i,v in enumerate(MN[n]) if t>t0]
        k.text("half the scatter: 4 times the data",1880,150,46,INK,"i",ramp(t,Q(c,1)+2.4),"r")
    import films2; h_=lesson("s4",1)["heads"] if 0 else None
    r=np.random.default_rng(1); ns1=lesson_("s4",1); hd=ns1["heads"]; cs=np.concatenate([[0],hd.cumsum()]); n_=np.unique(np.logspace(1,6,900).astype(int)); sh=cs[n_]/n_*100; su=cs[n_]-n_/2; assert round(su[-1])==-844
    def coin(k,t,c):
        XC=lambda n:260+(math.log10(n)-1)*312; u=cl((t-.6)/(Q(c,0)+6.2-.6)); m=max(2,int(len(n_)*u)); i=min(m,len(n_))-1; a=ramp(t,.2)
        for j,(s,V,YC,co) in enumerate((("share of heads",sh,lambda v:330-(v-50)*9,BL),("heads too many or too few",su,lambda v:660-v*.27,RD))):
            k.text(s,260,[170,560][j],40,co,"i",a); k.line([(260,YC(50 if j==0 else 0)),(1820,YC(50 if j==0 else 0))],MUT,2,a,[8,8]); k.line([(XC(n),max(150,min(960,YC(v)))) for n,v in zip(n_[:i+1],V[:i+1])],co,5,a); k.bead(XC(n_[i]),YC(V[i]),13,co,a); k.text("50%" if j==0 else "0",240,YC(50 if j==0 else 0)+12,34,MUT,"m",a,"r")
        [k.text(f"{10**e:,}",XC(10**e),1010,30,MUT,"m",a,"c") for e in range(1,7)]; k.text(f"{n_[i]:,} throws",1820,175,52,INK,"s",a,"r"); k.text("−844",1610,925,92,RD,"s",ramp(t,Q(c,0)+5.6),"r"); k.text("49.92%",1820,440,72,BL,"s",ramp(t,Q(c,1)+1.4),"r")
    E1=rng(3).exponential(1,60000); E2=np.concatenate([rng(20+i).exponential(1,(6000,100)).mean(1) for i in range(10)])
    def bell_(k,t,c):
        for j,(V,lo_,hi_,x0,s,co,t0) in enumerate(((E1,0,5,170,"a single waiting time",BL,Q(c,0)+1.6),(E2,.6,1.4,1040,"the mean of 100",OR,Q(c,0)+4.4))):
            h,e=np.histogram(V,44,(lo_,hi_)); h=h/h.max(); w=700/44; a=ramp(t,t0); k.line([(x0,850),(x0+700,850)],MUT,2.5,a); [k.rect(x0+i*w+1,850-v*560*out((t-t0-.012*i)/1.0),w-2,v*560*out((t-t0-.012*i)/1.0),co,.85*a,3) for i,v in enumerate(h)]; k.text(s,x0+350,930,56,co,"i",a,"c")
        k.part([(1040+(i/100)*700,850-560*math.exp(-((.6+i/100*.8-1)/.1)**2/2)) for i in range(101)],ez((t-Q(c,0)-6.4)/1.5),INK,5); k.head("Always the same shape",Q(c,0)+.2,t)
        q=ramp(t,Q(c,1)+.4); [k.line([(1040+(v-.6)/.8*700,850),(1040+(v-.6)/.8*700,250)],GR,4,q,[10,9]) for v in(.8,1.2)]; k.text("95 of 100",1390,230,60,GR,"i",q,"c")
    return [S("cold",None,"hamlet",(1.0,1.09,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.4),S("title",T_("bell"),"hamlet",(1.09,1.13,0,0),(.0,.25),pre=5.2,post=0),S("list",list_,gap=1.0,post=2.0),S("why",why,gap=1.2,post=2.2),S("root",root,gap=1.0,post=2.0),S("coin",coin,gap=1.0,post=1.8),S("bell",bell_,gap=1.0,post=2.0),S("close",closing("Before you look for the cause,","look at the size.",330),"hamletb",(1.0,1.08,0,0),lambda t:.0+.22*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ hypothesis
@film("hypothesis",["Tests with the horse Hans: Oskar Pfungst, Clever Hans, 1907, English 1911, as counted in his tables.","With blinders: 56 cases seen, 35 not seen; 11 undecided cases are left out.",SRC3,MU])
def _():
    def big(k,t,c):
        e=Q(c,1)-.2; k.rise("Can animals think?",W/2,440,130,Q(c,0),t,INK,al="c",end=e); [k.rise(s,W/2,600+j*76,54,Q(c,0)+2.6+.5*j,t,MUT,"i",al="c",end=e) for j,s in enumerate(("Which animals?   What is thinking?   What would show that they cannot?",))]
        k.rise("Does Hans still know the answer,",W/2,430,104,Q(c,1)+1.6,t,INK,al="c"); k.rise("when nobody around him knows it?",W/2,560,104,Q(c,1)+3.4,t,OR,"i",al="c"); q=ramp(t,Q(c,1)+5.0); k.text("If yes, he can count.",W/2-60,760,56,GR,"i",q,"r"); k.text("If no, he cannot.",W/2+60,760,56,RD,"i",ramp(t,Q(c,1)+5.5))
    def grid(k,x,y,n,g,co,t0,t,s,cols=7,a=1.):
        q=ramp(t,t0-.4)*a; k.text(s,x,y-120,46,INK,"i",q); 
        for i in range(n):
            b=ramp(t,t0+.05*i,.3)*a; X_,Y_=x+30+i%cols*82,y+i//cols*70; ok=i in g; k.ring(X_,Y_,22,(.36,.37,.38),3,q*.7); ok and k.bead(X_,Y_,23,co,b); (not ok) and k.dot(X_,Y_,6,MUT,b)
        k.text(f"{len(g)} of {n}",x+cols*82-22,y-120+0,72,co,"s",ramp(t,t0+.05*n+.2)*a,"r")
    def spread_(n,g,s): return set(rng(s).permutation(n)[:g].tolist())
    A_,B_,C_,D_=spread_(42,41,1),spread_(49,4,5),spread_(56,50,3),spread_(35,2,8)
    def table(k,t,c): k.head("Which number is on the card?",.2,t); grid(k,190,400,42,A_,BL,.9,t,"the man knows it"); t>Q(c,1)-1 and grid(k,1130,400,49,B_,RD,Q(c,1)+.2,t,"he does not know it"); k.text("98%",190+590,960,110,BL,"s",ramp(t,Q(c,0)+3.6),"r"); k.text("8%",1130+590,960+0,110,RD,"s",ramp(t,Q(c,1)+3.0),"r")
    def seen(k,t,c): k.head("With blinders",.2,t); grid(k,190,380,56,C_,BL,.5,t,"Hans sees the man",8); grid(k,1130,380,35,D_,RD,1.6,t,"Hans does not"); k.rise("He watches.",1425,900,100,Q(c,1)+1.4,t,OR,"i",al="c")
    def face(k,t,c):
        t1=Q(c,0)+1.0; bt=.56; n=(t-t1)/bt; X=lambda i:250+i*118; k.head("7 + 4 =",.2,t); a=ramp(t,.3); 
        for i in range(1,12): q=out((n-i)/.35); k.ring(X(i),850,34,(.36,.37,.38),3,a*.8); n>i and k.bead(X(i),850,34*q,BL if i<11 else OR,1); k.text(str(i),X(i),930,40,MUT if i<11 else OR,"s",a*(n>i),"c")
        def ten(x): return .08+.84*(x/11)**1.7 if x<11.12 else .08+.84*math.exp(-(x-11.12)*2.6)
        xs=[i*.05 for i in range(int(max(1,min(13.6,n)/.05)))]; k.line([(X(x),730-ten(x)*420) for x in xs],RD,7,a); k.line([(X(0),730),(X(13.6),730)],MUT,2.5,a); k.text("how tense the questioner is",X(.1),660-330,46,RD,"i",ramp(t,t1+.8))
        if n>11.4: q=ramp(t,t1+11.6*bt); k.text("a hair’s breadth",1890,290,56,INK,"i",q,"r"); k.text("Hans stops",X(11.7),862,56,OR,"i",ramp(t,t1+12.4*bt))
        k.rise("Nobody knew that they did it.",W/2+100,1030,58,c.e[0]-1.7,t,INK,"i",al="c")
    def rivals(k,t,c):
        L=[("He counts",9,9),("He reads faces",9,1),("He guesses",1,1)]; k.text("the questioner knows",1000,190,44,INK,"i",ramp(t,.4),"c"); k.text("does not know",1560,190,44,INK,"i",ramp(t,Q(c,1)+.3),"c"); w=ramp(t,Q(c,1)+.2); k.rect(1300,120,520,840,OR,.10*w,20)
        for j,(s,p,q_) in enumerate(L):
            y=330+j*190; a=ramp(t,Q(c,0)+.2+.35*j); gone=ramp(t,Q(c,1)+3.4) if j!=1 else 0; k.text(s,150,y+18,72,INK,"s",a*(1-.65*gone))
            for x0,v,b in((1000,p,a),(1560,q_,w)): [k.dot(x0+(i-4.5)*44,y,17,(BL if i<v else (.24,.245,.25)),b*(1-.6*gone)) for i in range(10)]
        a=ramp(t,Q(c,1)+2.0); k.line([(150,800),(1800,800)],MUT,2,a); k.text("Hans, 1904",150,898,72,OR,"i",a); k.text("41 of 42",1000,898,72,BL,"s",a,"c"); k.text("4 of 49",1560,898,72,RD,"s",a,"c")
    return [S("cold",None,"stable",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("hypothesis"),"stable",(1.08,1.12,0,0),(.0,.40),pre=5.2,post=0),S("big",big,gap=1.2,post=2.2),S("table",table,gap=1.4,post=2.4),S("seen",seen,gap=1.2,post=2.0),S("face",face,gap=1.0,post=2.0),S("rivals",rivals,gap=1.2,post=2.4),S("close",closing("Do not ask whether you are right.","Ask what you would see if you were wrong.",330),"stableb",(1.0,1.08,0,0),lambda t:.05+.35*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ cleaning
@film("cleaning",["Gene names: Ziemann, Eren and El-Osta, Genome Biology, 2016: 704 of 3,597 papers with gene lists. New names: HGNC, 2020.","Countries: the table countries_2022.csv of the lesson, 218 countries and areas.",SRC3,MU])
def _():
    ns=lesson_("d2",3); CT=ns["c"]; HO=ns["hole"].to_numpy(); assert HO.sum()==54 and len(CT)==218
    G=[("SEPT2","2-Sep","SEPTIN2"),("BRCA1",0,0),("MARCH1","1-Mar","MARCHF1"),("TP53",0,0),("SEPT7","7-Sep","SEPTIN7"),("DEC1","1-Dec","DELEC1"),("EGFR",0,0),("SEPT9","9-Sep","SEPTIN9")]; VL=["2.41","0.87","1.62","3.05","0.44","1.18","2.76","0.93"]
    def spread(k,t,c):
        a=ramp(t,.2)*(1-ramp(t,Q(c,1)-.2,.6)); b=ramp(t,Q(c,1)+.2)*(1-ramp(t,Q(c,2)-.3,.6)); d=ramp(t,Q(c,2)+.2)
        def sheet(al,f,co):
            x,y=560,190; k.rect(x-70,y-60,870,60+8*86,(.075,.078,.085),al,8); [k.text(s,x+w/2,y-20,30,MUT,"m",al,"c") for s,w in(("A",460),)]; k.text("B",x+630,y-20,30,MUT,"m",al,"c")
            for i in range(8): Y=y+i*86; k.line([(x-70,Y),(x+800,Y)],LN,1.5,al); k.text(str(i+1),x-35,Y+54,30,MUT,"m",al,"c"); s,o,q=f(i); q and k.rect(x+3,Y+3,454,80,co,.20*q*al,4); k.text(s,x+26,Y+60,56,mix(INK,co,q),"s",al*o); k.text(VL[i],x+774,Y+60,56,INK,"s",al,"r")
            [k.line([(X_,y-60),(X_,y+688)],LN,1.5,al) for X_ in(x,x+460)]
        if a>0:
            def f(i): 
                g=G[i]; u=(t-1.2-.28*i)/.5; 
                return (g[0],1,0) if not g[1] or u<0 else ((g[0],1-ez(u*2),0) if u<.5 else (g[1],ez(u*2-1),ez(u*2-1)))
            sheet(a,f,RD)
        if b>0:
            pm=set(rng(4).permutation(100)[:20].tolist())
            for i in range(100): x=190+i%20*78; y=250+i//20*118; q=ramp(t,Q(c,1)+3.0+.02*i,.4) if i in pm else 0; h=ramp(t,Q(c,1)+.3+.01*i); k.rect(x,y,56,78,mix((.62,.60,.56),RD,q),h*b*(.35+.6*q if i in pm else .35),4); [k.rect(x+9,y+14+j*13,38-10*(j==3),4,(.05,.05,.055),h*b*.8) for j in range(4)]
            k.rise("704 of 3,597 papers",W/2,980,80,Q(c,1)+4.6,t,RD,"i",al="c",end=Q(c,2)-.4)
        if d>0:
            L=[g for g in G if g[1]][:4]
            for i,g in enumerate(L): y=300+i*160; q=ramp(t,Q(c,2)+.4+.2*i); u=ramp(t,Q(c,2)+2.6+.3*i); k.text(g[0],800,y,100,mix(INK,MUT,u),"s",q,"r"); k.arrow(860,y-32,860+190*u,y-32,OR,6,u); k.text(g[2],1110,y,100,OR,"s",u)
    TB=[("Berlin","12.1"),("berlin","11.4"),("Berlin ","12.8"),("Berlin","−99"),("Berlin","11.9"),("Berlin","12.3")]; ok=[12.1,11.4,12.8,11.9,12.3]; m1=(sum(ok)-99)/6; m2=sum(ok)/5
    def mess(k,t,c):
        def col(i,j):
            if j==0 and i<3: q=ramp(t,Q(c,0)+.2+.7*i); return (mix(INK,(BL,GR,OR)[i],q),(BL,GR,OR)[i],.18*q)
            if j==1 and i==3: q=ramp(t,Q(c,1)); return (mix(INK,RD,q),RD,.22*q)
        tab(k,230,250,[400,260],[(a if a!="Berlin " else "Berlin",b) for a,b in TB],ramp(t,.2),104,64,["city","temperature, °C"],col); q=ramp(t,Q(c,0)+1.7); k.rect(230+18+k.wd("Berlin",64),250+2*104+26,16,56,OR,.55*q,2); k.text("a space",230+18+k.wd("Berlin",64)+30,250+2*104+66,32,OR,"i",q)
        a=ramp(t,Q(c,0)+3.4)*(1-ramp(t,Q(c,1)-.2,.5)); k.text("3",1370,560,300,INK,"s",a,"c"); k.text("different cities",1370,660,60,MUT,"i",a,"c"); b=ramp(t,Q(c,1)+3.2); k.text("mean temperature",1370,350,44,MUT,"m",b,"c"); k.text(f"{m1:.1f} °C".replace("-","−"),1370,530,190,RD,"s",b,"c"); k.text(f"without the code: {m2:.1f} °C",1370,650,54,INK,"i",ramp(t,Q(c,1)+4.4),"c"); k.rise("No error message.",1370,840,72,Q(c,2)+.1,t,OR,"i",al="c")
    PO=CT.population.to_numpy(float); rr=rng(2); jj=rr.uniform(-1,1,218); XP=lambda p:220+(math.log10(p)-2.7)*225; nm=dict(zip(CT.country,range(218))); LB=[(s,l) for s,l in ns.get("_l",[])]
    WAR=[s for s in CT.country[ns["hole"]] if s in("Somalia","South Sudan")]
    def holes(k,t,c):
        k.head("Income per person, 2022",.2,t); a=ramp(t,.3); k.line([(220,900),(1800,900)],MUT,2.5,a); [k.text(s,XP(10**e),950,32,MUT,"m",a,"c") for e,s in((4,"10,000"),(6,"1 million"),(8,"100 million"))]; k.text("people in the country",1800,1000,30,MUT,"m",a,"r"); u=ez((t-Q(c,0)-2.0)/1.8)
        for i in range(218): h=HO[i]; y=560+jj[i]*150; y=y+((350 if not h else 730)+jj[i]*95-y)*u; k.dot(XP(PO[i]),y,9,mix(BL,OR,u) if h else BL,.8*ramp(t,.4+.006*i,.4))
        k.text("known",1800,300,56,BL,"i",u,"r"); k.text("missing: 54",1800,660,56,OR,"i",u,"r"); q=ramp(t,Q(c,1)+1.4)
        for m,y0,co in((~HO,350,INK),(HO,730,INK)): x=XP(float(np.median(PO[m]))); k.line([(x,y0-115),(x,y0+115)],co,6,q); k.text(("half have more than 9 million" if 0 else ""),x+16,y0-90,34,INK,"i",q)
        q=ramp(t,Q(c,1)+3.4)
        for s in WAR[:0]+[w for w in WAR if w in("Somalia","South Sudan")]: i=nm[s]; y=730+jj[i]*95; k.ring(XP(PO[i]),y,18,RD,4,q)
        any(w in WAR for w in("Somalia","South Sudan")) and k.text("Somalia, South Sudan",XP(1.4e7),870,42,RD,"i",q,"c")
    TR,XX,HD=ns["truth"].to_numpy(),ns["x"].to_numpy(),ns["hide"]; FM=ns["fill_mean"].to_numpy(); cr=lambda y:np.corrcoef(XX,y)[0,1]; assert f"{cr(TR):.2f}"=="0.91" and f"{cr(FM):.2f}"=="0.76",(cr(TR),cr(FM))
    def fill(k,t,c):
        X=lambda v:330+(v+1.75)*285; Y=lambda v:900-(v-2.75)*265; a=ramp(t,.2); k.line([(260,900),(1330,900)],MUT,2.5,a); k.line([(260,900),(260,200)],MUT,2.5,a); k.text("carbon dioxide per person",1330,955,34,MUT,"m",a,"r"); k.text("income per person",260,170,34,MUT,"m",a); g=ramp(t,.9,.8); u=ez((t-Q(c,0)-1.0)/1.6)
        for x,y,z,h in zip(XX,TR,FM,HD): k.dot(X(x),Y(z if h else y) if not h else Y(y+(z-y)*u),8 if h else 7.5,mix(BL,OR,u) if h else BL,(.85 if not h else (1-g*.75)*(1-u)+u)*a)
        k.text("filled with the mean",1330,865,46,OR,"i",ramp(t,Q(c,0)+2.8),"r"); v=.91+(.76-.91)*ez((t-Q(c,1)-1.0)/2.2); b=ramp(t,.8); k.text("correlation",1880,400,44,MUT,"m",b,"r"); k.text(f"{v:.2f}",1880,560,200,INK if v>.9 else RD,"s",b,"r")
    def rules(k,t,c):
        for j,(s,x) in enumerate((("Never touch the original.",330),("Write down every change.",960),("Leave open what you do not know.",1590))):
            q=ramp(t,(Q(c,0)+1.6,Q(c,1)+.1,Q(c,2)+.1)[j]); k.rise(s,x,900,46,(Q(c,0)+1.8,Q(c,1)+.3,Q(c,2)+.3)[j],t,INK,"i",al="c"); k.rect(x-210,230,420,540,(.80,.77,.68),.95*q,10); I=(.10,.10,.11)
            if j==0: [k.rect(x-170,300+i*56,340-60*(i%3==2),16,I,.55*q,4) for i in range(6)]; k.rect(x-70,650,140,96,RD,q,12); k.c.new_path(); k.c.arc(x,650,44,math.pi,0); k.c.set_line_width(16); k.col(RD,q); k.c.stroke()
            if j==1: [k.text(l,x-180,310+i*92,36,I,"i",ramp(t,Q(c,1)+.9+.55*i)) for i,l in enumerate(("row 4:  −99, now empty","code for “not measured”","row 2:  berlin, now Berlin","spelling","row 9:  twice, one removed"))]
            if j==2: [k.rect(x-170,300+i*80,150,46,I,.5*q,6) for i in range(5)]; [k.rect(x+20,300+i*80,150,46,I,.5*q,6) for i in range(5) if i!=2]; k.rect(x+20,460,150,46,RD,ramp(t,Q(c,2)+.9),6,5); k.text("unknown",x+95,560-64 if 0 else 494,34,RD,"i",ramp(t,Q(c,2)+1.2),"c")
    return [S("cold",None,"lab",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.2),S("title",T_("cleaning"),"lab",(1.08,1.12,0,0),(.0,.40),pre=5.2,post=0),S("spread",spread,gap=1.2,post=2.4,pre=2.4),S("mess",mess,gap=1.2,post=2.0),S("holes",holes,gap=1.0,post=2.2),S("fill",fill,gap=1.2,pre=1.4,post=2.0),S("rules",rules,gap=1.2,post=2.2),S("close",closing("An honest hole","is better than an invented number.",330),"labb",(1.0,1.08,0,0),lambda t:.12+.50*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ ideas
@film("ideas",["Coasts: Natural Earth. The turn is fitted by the program of the lesson; Bullard and others found nearly the same in 1965.","The magnetic profile is simulated with noise. Vine and Matthews, Nature, 1963. The game with ideas uses invented numbers.",SRC3,MU])
def _():
    n1=lesson("t5",1); to3,turn,gap=n1["to3d"],n1["turn"],n1["gap"]; A0=n1["A"]; best=n1["best"]; co=json.load(open("/tmp/coasts.json")); SA,AF=to3(np.array(co["sa"],float)),to3(np.array(co["af"],float)); LO,LA=best[1],best[2]; TH=best[3]; assert (LO,LA,TH)==(-30,42,60),(LO,LA,TH)
    lon0,lat0=np.radians(-17),np.radians(7); e_=np.array([-math.sin(lon0),math.cos(lon0),0]); n_=np.array([-math.sin(lat0)*math.cos(lon0),-math.sin(lat0)*math.sin(lon0),math.cos(lat0)]); f_=np.array([math.cos(lat0)*math.cos(lon0),math.cos(lat0)*math.sin(lon0),math.sin(lat0)]); R_=440; CX,CY=690,555
    pj=lambda v:np.stack([CX+R_*(v@e_),CY-R_*(v@n_),v@f_],-1)
    def ball():
        y,x=np.mgrid[0:1000,0:1000].astype(np.float32); u=(x-500)/R_; w=(y-500)/R_; r2=u*u+w*w; z=np.sqrt(np.clip(1-r2,0,1)); l=np.clip(-.45*u-.5*w+.74*z,0,1)*.85+.15; B=np.stack([k_*l for k_ in(70,50,30)],-1); al=np.clip((1-np.sqrt(r2))*R_+.5,0,1)[...,None]; g=GROUND[CY-500:CY+500 if CY+500<=H else H,CX-500:CX+500,:3].astype(np.float32); h=g.shape[0]; return np.dstack([(B[:h]*al[:h]+g*(1-al[:h])).astype(np.uint8),np.zeros((h,1000),np.uint8)])
    BA=ball()
    def cont(k,P,c,a,al=.9): Q_=pj(P); pts=[(x,y) if z>0 else (CX+(x-CX)/max(1e-6,math.hypot(x-CX,y-CY))*R_,CY+(y-CY)/max(1e-6,math.hypot(x-CX,y-CY))*R_) for x,y,z in Q_]; k.poly(pts,c,al*a); k.line(pts+pts[:1],mix(c,(1,1,1),.45),2.5,a)
    def grat(k,a):
        for g in [np.array([(l,b) for b in range(-90,91,3)],float) for l in range(-180,180,15)]+[np.array([(l,b) for l in range(-180,181,3)],float) for b in range(-75,90,15)]:
            q=pj(to3(g)); seg=[]
            for x,y,z in q:
                if z>.02: seg.append((x,y))
                elif seg: k.line(seg,(1,1,1),1.2,a*.13); seg=[]
            k.line(seg,(1,1,1),1.2,a*.13)
    def fit(k,t,c):
        paste(k,BA,CX-500,CY-500,ramp(t,.15)); a=ramp(t,.4); grat(k,a); w=TH*ez((t-Q(c,2)-.4)/3.6); cont(k,AF,(.62,.50,.33),a); 
        if w>0: q=pj(SA); k.line([(x,y) for x,y,z in q if z>0],INK,2,.35,[6,8])
        cont(k,turn(SA,LO,LA,w),(.62,.30,.13),a); p=to3(np.array([[LO,LA]],float))[0]; q=ramp(t,Q(c,1)+2.6); x,y,_=pj(p[None])[0]; x2,y2,_=pj(p[None]*1.22)[0]; k.line([(x,y),(x2,y2)],OR,7,q); k.bead(x,y,13,OR,q); k.text("the pole of the turn",x2+16,y2+8 if y2>60 else 80,44,OR,"i",q*(1-ramp(t,Q(c,2)+3.2)))
        if q>0: 
            P=[pj(turn(A0[7][None],LO,LA,j*TH/30))[0][:2] for j in range(31)]; k.part([tuple(v) for v in P],q,OR,3,.8*q)
        g=float(gap(turn(A0,LO,LA,w)).mean()); b=ramp(t,Q(c,2)-.2); k.text("between the coasts",1840,430,44,MUT,"m",b,"r"); k.text(f"{g:,.0f} km",1840,590,160,INK if w<TH*.98 else OR,"s",b,"r"); k.text("on average",1840,650,44,MUT,"m",b,"r"); k.text("today",1840,760,56,INK,"i",b*(w<.5),"r"); k.rise("Were they once one?",1840,470,72,Q(c,0)+4.6,t,INK,"i",al="r",end=Q(c,1)-.1)
    def laugh(k,t,c):
        o=1-ramp(t,Q(c,1)-.3,.7); k.rise("1912",W/2,430,220,.4,t,INK,al="c",end=Q(c,1)-.3); k.rise("What moves a continent?",W/2,620,92,Q(c,0)+3.4,t,RD,"i",al="c",end=Q(c,1)-.3)
        for j,(h,x,L,cc,t0) in enumerate((("It explains",230,["the two coasts","the same fossils on both sides","mountains that go on beyond the sea"],BL,Q(c,1)+.2),("It demands",1240,["something that","nobody has seen"],OR,Q(c,1)+4.0))):
            q=ramp(t,t0); k.text(h,x,300,92,cc,"i",q); k.line([(x,335),(x+560,335)],cc,4,q); [k.text(l,x,450+i*100,56,INK,"s",ramp(t,t0+.6+.35*i)) for i,l in enumerate(L)]
        k.text("old",230,830,46,MUT,"i",ramp(t,Q(c,1)+2.2)); k.text("new",1240,830,46,MUT,"i",ramp(t,Q(c,1)+5.4))
    TU=[.78,.99,1.07,1.77,1.95,2.58,3.58]; fld=lambda g:sum(g>v for v in TU)%2==0
    def stripes(k,t,c):
        t0=Q(c,0)+2.2; t1=c.e[1]+.6; ag=4.1*(1-cl((t-t0)/(t1-t0))); el=4.1-ag; V=218; y0,y1=250,760; a=ramp(t,.2); k.rect(100,y0,1720,y1-y0,(.13,.15,.17),a,4); mx=el*V
        E=[ag]+[v for v in TU if ag<v<ag+el]+[ag+el]; mag=ramp(t,Q(c,1)-.6)
        for u,v in zip(E,E[1:]):
            on=fld((u+v)/2); cc=mix((.36,.33,.31),OR if on else (.20,.30,.40),mag); [k.rect(960+s*(u-ag)*V-(0 if s>0 else (v-u)*V),y0,(v-u)*V,y1-y0,cc,.92*a) for s in(1,-1) if v>u]
        el>0 and [k.line([(960+s*mx,y0),(960+s*mx,y1)],MUT,3,a) for s in(1,-1)]; [k.rect(960-w,y0,2*w,y1-y0,(1,.42,.12),q*a) for w,q in((26,.18),(12,.35),(5,.95))]; k.text("ridge",960,y0-28,46,(1,.55,.28),"i",a,"c"); q=ramp(t,Q(c,0)+3.4); [k.arrow(960+s*90,815,960+s*300,815,INK,6,q) for s in(1,-1)]; k.text("new rock",960,832,46,INK,"i",q,"c")
        b=ramp(t,Q(c,1)-.4); up=fld(ag+1e-6); lf=min([abs(ag-v) for v in TU]); an=(0 if up else math.pi); cx,cy=300,935; k.ring(cx,cy,66,MUT,4,b); nx=next((v for v in TU if v>=ag),None); s_=0
        fl=[v for v in TU if v>=ag]; since=(min(fl)-ag)/4.1*(t1-t0) if fl else 9; an+=(0 if since>.5 else math.pi*(1-ez(since/.5))); k.arrow(cx-math.sin(an)*50,cy+math.cos(an)*50,cx+math.sin(an)*52,cy-math.cos(an)*52,RD,8,b,30); k.text("the magnetism of the Earth",cx+100,cy-6,46,INK,"i",b); k.text("as today" if up else "turned round",cx+100,cy+50,46,OR if up else BL,"i",b); k.text(f"{ag:.1f} million years ago" if ag>.04 else "today",1820,cy+20,60,INK,"s",ramp(t,t0),"r")
    n2=lesson("t5",2); xm,ME=n2["x"],n2["measured"]; SP=n2["s"]; assert round(SP/10,1)==1.1
    def found(k,t,c):
        X=lambda v:960+v*21.5; Y=lambda v:520-v*95; sm=np.convolve(ME,np.ones(5)/5,"same"); a=ramp(t,.2); m=ramp(t,Q(c,0)+4.2); E=[0]+TU
        for j,(u,v) in enumerate(zip(E,E[1:]+[38/11])): 
            if u<38/11: v=min(v,38/11); [k.rect(X(s*u*11) if s>0 else X(-v*11),250,(v-u)*11*21.5,540,OR if j%2==0 else (.20,.30,.40),.42*m) for s in(1,-1)]
        k.line([(X(-38),790),(X(38),790)],MUT,2.5,a); [k.text(str(abs(v)),X(v),840,34,MUT,"m",a,"c") for v in(-30,-20,-10,0,10,20,30)]; k.text("km from the ridge",X(38),890,32,MUT,"m",a,"r"); k.text("magnetism, a simulated profile",X(-38),215,36,MUT,"m",a); k.part([(X(p),Y(q)) for p,q in zip(xm[2:-2],sm[2:-2])],ez((t-.5)/2.8),BL,5); k.line([(X(0),230),(X(0),790)],(1,.5,.2),4,a,[10,8]); k.rise("There they were.",X(38),160,72,Q(c,0)+4.8,t,OR,"i",al="r")
        k.rise("1.1 cm a year, on each side",W/2,1000,80,Q(c,1)+1.2,t,INK,"i",al="c")
    n3=lesson("t5",3); bo=n3["best_of"]; n3["r"]=rng(7); V_={(n,j):bo(n,j) for n in(1,3,10,30,100) for j in(1.5,.4)}; BP,BG=V_[30,1.5],V_[10,.4]; assert round(BG,1)==5.2; assert BG>BP,(BP,BG)
    def many(k,t,c):
        r=rng(11); w=r.lognormal(0,1,40); k.head("Have many. Judge well.",.2,t); 
        for j,(n,s,v,cc,t0) in enumerate(((30,"30 ideas, a poor judge",BP,BL,Q(c,1)+.2),(10,"10 ideas, a good judge",BG,OR,Q(c,1)+1.2))):
            y=400+j*330; a=ramp(t,.5+.3*j); k.text(s,150,y-90,62,INK,"i",a); [k.dot(170+i%15*52,y+i//15*52,8+4.2*min(4,w[i+10*j*0]),(.36,.37,.38) if i!=(17,2)[j] else mix((.36,.37,.38),cc,ramp(t,t0)),a*ramp(t,.6+.05*i,.4)) for i in range(n)]
            q=ramp(t,t0); k.rect(1050,y-40,v*115*out((t-t0)/1.1),100,cc,.9*q,12); k.text(f"{v:.1f}",1050+v*115+26,y+34,84,INK,"s",q)
        k.text("worth of the idea that was chosen; an average idea has 1.6",1050,980,30,MUT,"m",ramp(t,Q(c,1)+1.6)) if 1 else 0
    return [S("cold",None,"pieces",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("ideas"),"pieces",(1.08,1.12,0,0),(.0,.40),pre=5.2,post=0),S("fit",fit,gap=1.2,post=2.4,gaps={2:.6}),S("laugh",laugh,gap=1.2,post=2.0),S("stripes",stripes,gap=1.2,post=2.6),S("found",found,gap=1.4,pre=1.4,post=2.2),S("many",many,gap=1.2,post=2.2),S("close",closing("A good idea explains the past.","A testable one sticks its neck out.",300),"piecesb",(1.0,1.08,0,0),lambda t:.12+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ once
@film("once",["The shop, its customers and its orders are invented. Method: E. F. Codd, Communications of the ACM, 1970.",SRC3,MU])
def _():
    AR=[("Table","120"),("Lamp","35"),("Chair","60"),("Lamp","35"),("Table","120"),("Chair","60"),("Chair","60"),("Lamp","35")]; WH=["Ada","Emil","Ada","Noor","Ada","Noor","Ada","Noor"]; ST={"Ada":"Mill Street 4","Emil":"Harbour Road 9","Noor":"Station Road 1"}; N="Garden Lane 2"; WD=[130,220,420,250,170]; HD=["no.","name","street","article","price"]; X0,Y0=190,260; RH=84; ADA=[i for i,w in enumerate(WH) if w=="Ada"]; assert ADA==[0,2,4,6]
    R0=[[str(i+1),w,ST[w],*AR[i]] for i,w in enumerate(WH)]
    def list_(k,t,c):
        q=ramp(t,Q(c,1)+1.4); tab(k,X0,Y0,WD,R0,1,RH,50,HD,lambda i,j:(mix(INK,RD,q),RD,.22*q) if j==2 and i in ADA else None,lambda i:ramp(t,.3+.22*i)); k.rise("Ada moves.",1840,470,84,Q(c,1)+1.2,t,RD,"i",al="r")
    def forget(k,t,c):
        n=[Q(c,0)+2.2,Q(c,0)+3.3]; R=[r[:] for r in R0]; 
        for i,z in zip(ADA,n): 
            if t>z: R[i][2]=N[:max(1,int((t-z)/.035))]
        def col(i,j):
            if j==2 and i in ADA: g=i in ADA[:2] and t>n[ADA.index(i)]; return (OR if g else RD,OR if g else RD,.22)
        tab(k,X0,Y0,WD,R,1,RH,50,HD,col); q=pulse(t,Q(c,0)+4.4,Q(c,1)-.2,.4); y=Y0+4.5*RH; wob=6*math.sin(t*46)*q*(math.sin(t*5)>-.2); [k.ring(1560+wob,y,34+i*30+8*((t*2)%1),OR,5,q*(1-.3*i)) for i in range(3)]; k.text("the telephone",1560,y+170,50,OR,"i",q,"c")
        b=ramp(t,Q(c,1)+.3); k.text("Where does Ada live?",1840,380,56,INK,"i",b,"r"); k.text(N,1840,530,84,OR,"s",ramp(t,Q(c,1)+2.0),"r"); k.text(ST["Ada"],1840,650,84,RD,"s",ramp(t,Q(c,1)+2.5),"r")
    def delete(k,t,c):
        g=ramp(t,Q(c,0)+1.8,.9); y=lambda i:0; R=R0; tab(k,X0,Y0,WD,R,1,RH,50,HD,lambda i,j:(mix(INK,RD,ramp(t,Q(c,0)+.3)),RD,.16*ramp(t,Q(c,0)+.3)) if i==1 else (mix(INK,MUT,.45),None,0),lambda i:1-g if i==1 else 1); q=ramp(t,Q(c,0)+2.6); k.text("Harbour Road 9",1840,370,60,RD,"i",q,"r"); k.text("known no more",1840,440,44,MUT,"i",q,"r"); w=ramp(t,Q(c,1)+.1); Y=Y0+8*RH; k.rect(X0,Y+6,sum(WD),RH-12,OR,.8*w,8,3); [k.text(s,X0+18+sum(WD[:j]),Y+58,50,co,"s",w) for j,s,co in((0,"?",RD),(1,"?",RD),(2,"?",RD),(3,"Shelf",OR),(4,"80",OR))]; k.text("nobody has ordered it",1840,Y+56,48,OR,"i",ramp(t,Q(c,1)+1.6),"r")
    CU=[["1","Ada",ST["Ada"]],["2","Emil",ST["Emil"]],["3","Noor",ST["Noor"]]]; AT=[["a","Table","120"],["b","Lamp","35"],["c","Chair","60"],["d","Shelf","80"]]; ci={"Ada":0,"Emil":1,"Noor":2}; ai={"Table":0,"Lamp":1,"Chair":2}
    P1,P2,P3=(110,300),(850,300),(1400,300); W1,W2,W3=[80,150,360],[120,160,160],[80,170,120]; rh=78
    def three(k,t,c,u,mv=None,al=1.):
        for (x,y),s in((P1,"customers"),(P2,"orders"),(P3,"articles")): k.text(s,x,y-70,56,OR,"i",u*al)
        R=[r[:] for r in CU]
        if mv is not None and t>mv: R[0][2]=N[:max(1,int((t-mv)/.04))]
        hot=ramp(t,mv-.4) if mv else 0; tab(k,*P1,W1,R,u*al,rh,46,None,lambda i,j:(mix(INK,OR,hot),OR,.25*hot) if i==0 and j==2 else None); tab(k,*P2,W2,[[str(i+1),str(ci[WH[i]]+1),"abc"[ai[AR[i][0]]]] for i in range(8)],u*al,rh,46,["no.","customer","article"],lambda i,j:(BL,None,0) if j==1 else (GR,None,0) if j==2 else None); tab(k,*P3,W3,AT,u*al,rh,46)
    def cut(k,t,c):
        u=ez((t-Q(c,0)-.6)/2.2)
        if u<.999:
            for i,r in enumerate(R0):
                T_=[(P2[0]+18,P2[1]+i*rh),(P1[0]+18+80,P1[1]+ci[WH[i]]*rh),(P1[0]+18+230,P1[1]+ci[WH[i]]*rh),(P3[0]+18+80,P3[1]+ai[AR[i][0]]*rh),(P3[0]+18+250,P3[1]+ai[AR[i][0]]*rh)]
                for j,s in enumerate(r): x=X0+18+sum(WD[:j]); y=Y0+i*RH; a=1 if j==0 or WH.index(WH[i])==i and j<3 or j>2 and [z[0] for z in AR].index(AR[i][0])==i else 1-u*.9; k.text(s,x+(T_[j][0]-x)*u,y+58+(T_[j][1]-y-4)*u,50-4*u,INK,"s",a*(1 if u<.8 else 1-(u-.8)/.2))
        three(k,t,c,ramp(t,Q(c,0)+2.4,.8)); q=ramp(t,Q(c,1)+2.0); 
        for i in range(8):
            y=P2[1]+(i+.5)*rh; b=q*ramp(t,Q(c,1)+2.0+.1*i); k.line([(P2[0]-6,y),(P1[0]+sum(W1)+8,P1[1]+(ci[WH[i]]+.5)*rh)],BL,2.6,b*.7); k.line([(P2[0]+sum(W2)+6,y),(P3[0]-8,P3[1]+(ai[AR[i][0]]+.5)*rh)],GR,2.6,b*.7)
        k.rise("every fact once",P1[0],760,72,Q(c,1)+.2,t,INK,"i")
    def move(k,t,c):
        three(k,t,c,1,Q(c,0)+1.6); 
        for i in range(8):
            y=P2[1]+(i+.5)*rh; ad=WH[i]=="Ada"; g=ramp(t,Q(c,0)+3.4+.12*i) if ad else 0; k.line([(P2[0]-6,y),(P1[0]+sum(W1)+8,P1[1]+(ci[WH[i]]+.5)*rh)],mix(BL,OR,g),2.6+3*g,.35+.6*g); k.line([(P2[0]+sum(W2)+6,y),(P3[0]-8,P3[1]+(ai[AR[i][0]]+.5)*rh)],GR,2.6,.3); ad and k.rect(P2[0]+4,P2[1]+i*rh+5,sum(W2)-8,rh-10,OR,.20*g,6)
        k.rise("1 cell",P1[0],790,150,Q(c,0)+2.4,t,OR); k.rise("instead of 4",P1[0],870,64,Q(c,0)+3.2,t,MUT,"i"); k.rise("Nothing left to forget.",P3[0]+370,960,60,Q(c,1)+.6,t,INK,"i",al="r")
    return [S("cold",None,"mail",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("once"),"mail",(1.08,1.12,0,0),(.0,.72),pre=5.0,post=0),S("list",list_,gap=1.0,pre=1.6,post=2.0),S("forget",forget,gap=2.0,post=2.2),S("delete",delete,gap=1.4,post=2.2),S("cut",cut,gap=1.4,post=2.4),S("move",move,gap=1.0,post=2.2),S("close",closing("Write it down once.","Then it cannot contradict itself.",320),"mailb",(1.0,1.08,0,0),lambda t:.22+.40*ramp(t,.4,1.5),post=2.4)]
