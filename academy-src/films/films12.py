"""Pictures of the films studies, window, forecasts, world, next-word. Every number is calculated here, or is a number of the lesson."""
from films11 import *
DK=(.17,.185,.205)
# ------------------------------------------------------------------ studies
@film("studies",["Thirteen trials of the BCG vaccine: Colditz and others 1994, from the collection metadat. The remedy that does nothing is simulated.",SRC3,MU])
def _():
    n1=lesson("r3",3); d,y,v,k_=n1["d"],n1["y"],n1["v"],13; O_=np.argsort(d.year.to_numpy()); lat=d.latitude.to_numpy(float); fg=int(np.argmin(abs(np.exp(y)-.20))) ; fg=[i for i in range(13) if d.trial[i].startswith("Ferguson")][0]; md=[i for i in range(13) if "Madras" in d.trial[i]][0]
    X=lambda r:620+(math.log(r)-math.log(.07))/(math.log(7)-math.log(.07))*1130; Yr=lambda j:190+j*58; assert round(math.exp(n1["M"]),2)==.49
    def axis(k,a): k.line([(X(1),130),(X(1),930)],INK,3,a,[14,12]); k.line([(X(.07),930),(X(7),930)],MUT,3,a); [k.text(s,X(r),985,44,MUT,"m",a,"c") for r,s in((.1,"0.1"),(.2,"0.2"),(.5,"0.5"),(1,"1"),(2,"2"),(5,"5"))]
    def trials(k,t,c):
        axis(k,ramp(t,.3)); k.text("fewer cases",X(1)-30,110,52,GR,"i",ramp(t,.5),"r"); k.text("more cases",X(1)+30,110,52,RD,"i",ramp(t,.5))
        for j,i in enumerate(O_):
            a=ramp(t,.8+.22*j); s=v[i]**.5; g=ramp(t,Q(c,1)+.3); on=1 if i==fg else 0; m2=ramp(t,Q(c,1)+3.0); co=mix(BL,GR,g) if i==fg else mix(BL,OR,m2) if i==md else BL; q=a*(1-(.68*g if i not in(fg,md) else .68*g*(1-m2) if i==md else 0)); yy=Yr(j)
            k.text(f"{d.year[i]}",100,yy+15,44,INK,"m",q); k.line([(X(max(.07,math.exp(y[i]-1.96*s))),yy),(X(min(7,math.exp(y[i]+1.96*s))),yy)],co,5,q); k.rect(X(math.exp(y[i]))-12,yy-12,24,24,co,q,4)
        k.text("one of five is left",590,Yr(list(O_).index(fg))+20,64,GR,"i",ramp(t,Q(c,1)+.8),"r"); k.text("nothing",590,Yr(list(O_).index(md))+20,64,OR,"i",ramp(t,Q(c,1)+3.4),"r")
    ww=1/(v+n1["tau2"]); 
    def weigh(k,t,c):
        g=ez((t-Q(c,0)-2.0)/1.6); u=ez((t-Q(c,1)-.2)/1.8); axis(k,1)
        for j,i in enumerate(O_): r_=12*(1-g)+g*(7+.95*(1/v[i])**.40*2.1); k.dot(X(math.exp(y[i])),Yr(j)+(560-Yr(j))*u*.55,r_,BL,.9-.45*u)
        q=ramp(t,Q(c,1)+1.4); lo,hi=X(.34),X(.70); mm=X(.49); k.poly([(lo,560),(mm,505),(hi,560),(mm,615)],RD,q); k.text("0.49",470,590,210,RD,"s",q,"r"); k.text("half of the cases",470,690,62,INK,"i",ramp(t,Q(c,1)+2.4),"r"); k.text("exact studies weigh more",100,110,56,BL,"i",ramp(t,Q(c,0)+2.6)*(1-u))
    def why(k,t,c):
        XX=lambda l:260+(l-8)/50*1450; YY=lambda r:880-(math.log(r)-math.log(.16))/(math.log(1.9)-math.log(.16))*720; g=ez((t-Q(c,1)+.6)/1.8); a=ramp(t,.4); k.line([(230,880),(1760,880)],MUT,3,a); k.line([(230,YY(1)),(1760,YY(1))],INK,3,a,[14,12]); k.text("no effect",1760,YY(1)-22,50,MUT,"i",a,"r")
        for i in range(13): x0=960+(XX(lat[i])-960)*g; k.dot(x0,YY(math.exp(y[i])),8+.95*(1/v[i])**.40*2.1,BL,.62*a)
        b=n1["b"]; q=cl((t-Q(c,1)-1.6)/1.6); q>0 and k.line([(XX(l),YY(math.exp(b[0]+b[1]*l))) for l in(12,12+44*q)],RD,9); k.text("equator",240,960,56,MUT,"i",ramp(t,Q(c,1)+.4)); k.text("far away",1750,960,56,MUT,"i",ramp(t,Q(c,1)+.8),"r"); [k.text(f"{l}°",XX(l),955,46,MUT,"m",ramp(t,Q(c,1)+.6),"c") for l in(20,30,40,50)]; k.text("better protected",1760,YY(.62),70,GR,"i",ramp(t,Q(c,1)+2.8),"r")
    r=rng(17); N=420; se=2/np.sqrt(20+480*r.random(N)**2.2); e=se*r.normal(size=N); ok=(e/se>1.64)|(r.random(N)>.9); w=1/se**2; m1=(w*e)[ok].sum()/w[ok].sum(); assert m1>.05; OD=r.random(N); 
    def drawer(k,t,c):
        XX=lambda q:960+q*640; YY=lambda s:150+(s-.085)/.36*700; a=ramp(t,.3); k.line([(XX(0),120),(XX(0),880)],GR,4,a,[14,12]); k.text("the truth: nothing",XX(0),1000,60,GR,"i",ramp(t,.8),"c"); g=lambda i:ramp(t,Q(c,1)+.6+3.2*OD[i],.5)
        for i in range(N):
            if abs(e[i])>1.45: continue
            q=ramp(t,Q(c,0)+1.6+3.4*OD[i],.4); 
            if ok[i]: k.dot(XX(e[i]),YY(se[i]),8.5,mix(BL,OR,ramp(t,Q(c,2)-.2)),.92*q)
            else: k.dot(XX(e[i]),YY(se[i]),8.5,BL,.92*q*(1-g(i))); k.ring(XX(e[i]),YY(se[i]),7.5,MUT,1.6,.38*q*g(i))
        u=ez((t-Q(c,2)-.5)/1.5); q=ramp(t,Q(c,0)+5); x=XX(m1*u); k.poly([(x-30,905),(x,878),(x+30,905),(x,932)],RD,ramp(t,Q(c,2)-.2)); k.text("it works!",1800,480,130,OR,"i",ramp(t,Q(c,2)+1.2),"r"); k.text("large",110,190,54,MUT,"i",ramp(t,Q(c,0)+5.0)); k.text("small",110,850,54,MUT,"i",ramp(t,Q(c,0)+5.4))
    def fooled(k,t,c):
        g=rng(4).permutation(100); T0=Q(c,0)+2.4
        for i in range(100): x,yy=190+i%10*82,150+i//10*82; f=g[i]<86; q=ramp(t,T0+.025*g[i])*f; k.rect(x,yy,68,68,mix(DK,RD,q),ramp(t,.3+.008*i),8); f and k.line([(x+17,yy+36),(x+30,yy+49),(x+52,yy+22)],INK,6,q)
        k.text("86",1790,560,360,RD,"s",ramp(t,T0+1.4),"r"); k.text("of 100 see an effect",1790,670,66,INK,"i",ramp(t,T0+1.8),"r"); k.text("there is none",1790,770,84,GR,"i",ramp(t,c.e[0]-1.4),"r")
    return [S("cold",None,"drawer",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("studies"),"drawer",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("trials",trials,gap=1.4,pre=1.2,post=2.8),S("weigh",weigh,gap=1.2,pre=1.0,post=3.0),S("why",why,gap=1.0,pre=1.0,post=3.2),S("drawer",drawer,gap=1.3,pre=1.2,post=2.8),S("fooled",fooled,pre=1.2,post=3.2),S("close",closing("Do not only ask what the studies say.","Ask which ones are missing.",230),"drawerb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ window
@film("window",["Handwritten digits: Alpaydin and Kaynak, UCI Repository, CC BY 4.0. The network is the one of the lesson. The crackle of the cell is drawn.",SRC3,MU])
def _():
    n3=lesson("a3",3); I=n3["I"]; one=I[10]; H=n3["slide"](one,n3["down"]); HM=abs(H).max()
    def cells(k,A,x,y,s,a=1.,f=None,col=None):
        for i in range(A.shape[0]):
            for j in range(A.shape[1]): v_=A[i,j]; k.rect(x+j*s,y+i*s,s-3,s-3,col(v_) if col else mix((.13,.14,.155),(.96,.94,.88),v_),a*(f(i,j) if f else 1),5)
    sg=lambda v_:mix((.13,.14,.155),OR if v_>0 else BL,min(1,abs(v_)))
    def cell(k,t,c):
        x0,y0,w,h=560,110,800,500; a=ramp(t,.3); k.rect(x0,y0,w,h,(.10,.11,.125),a,10); r=rng(5); T1=Q(c,1)+.1
        for i in range(26):
            s=.9+i*(Q(c,1)-1.6)/26; q=pulse(t,s,s+.34,.12); k.dot(x0+80+r.random()*640,y0+70+r.random()*360,34,(.94,.93,.88) if i%2 else (.01,.01,.01),q)
        u=(t-T1)/4.6; u2=cl(u); 
        if 0<u<1.02: k.c.save(); k.c.rectangle(x0,y0,w,h); k.c.clip(); px=x0-140+u2*(w+280); k.line([(px-150,y0+h+30),(px+150,y0-30)],(.98,.96,.90),9); k.line([(px-162,y0+h+30),(px+138,y0-30)],(.01,.01,.01),6); k.c.restore()
        yy=860; k.line([(180,yy),(1740,yy)],MUT,3,a); k.text("the cell",180,770,60,INK,"i",a); tt=cl(t/(c.d-.6)); X=lambda s:180+1560*s/(c.d-.6); SP=[1.7,4.1,6.0]+[T1+1.0+.052*j+.02*r.random() for j in range(52)]
        [k.line([(X(s),yy),(X(s),yy-105)],OR if s>T1 else MUT,4) for s in SP if s<t]; k.dot(X(min(t,c.d-.6)),yy,8,INK)
    WT=[-1,0,1]
    def slide(k,t,c):
        s=92; x0,y0=130,150; a=ramp(t,.3); X2,s2=1130,104; y2=y0+56; T0=Q(c,0)+5.2; T2=c.d-1.6; u=cl((t-T0)/(T2-T0)); n=int(u*36); n=min(35,n); i,j=divmod(n,6); cells(k,one,x0,y0,s,1,lambda i_,j_:ramp(t,.3+.02*(i_+j_)))
        wa=ramp(t,Q(c,0)+3.0); wx,wy=x0+j*s,y0+i*s
        for p in range(3):
            for q in range(3): k.rect(wx+q*s,wy+p*s,s-3,s-3,(BL,(.4,.4,.4),OR)[q],.38*wa,4); k.text(("−","0","+")[q],wx+q*s+s/2-2,wy+p*s+s/2+22,66,INK,"m",wa,"c",sh=True)
        k.rect(wx-3,wy-3,3*s+3,3*s+3,INK,wa,8,6); k.text("a table of numbers",x0,110,56,INK,"i",ramp(t,Q(c,0)+1.6)); k.text("the answers",X2,y2-40,56,OR,"i",ramp(t,T0-.3))
        for p in range(6):
            for q in range(6): k.rect(X2+q*s2,y2+p*s2,s2-4,s2-4,(.13,.14,.155),ramp(t,T0-.4),6); p*6+q<=n and t>T0 and k.rect(X2+q*s2,y2+p*s2,s2-4,s2-4,sg(H[p,q]/HM*1.1),1,6)
        t>T0 and k.rect(X2+j*s2-3,y2+i*s2-3,s2+2,s2+2,INK,1,8,5)
    W0=n3["W"][0].T.reshape(12,3,3); 
    def same(k,t,c):
        a=ramp(t,.3); 
        for q in range(12):
            s=62; x,y=690+q%4*280 if 0 else 560+q%4*320,150+q//4*285; M=W0[q]/abs(W0[q]).max(); z=ramp(t,Q(c,0)+5.0+.12*q); L=rng(q).uniform(-1,1,(3,3)); u=ez((t-Q(c,0)-5.6-.1*q)/2.4); cells(k,L*(1-u)*.5+M*u,x,y,s,z,None,sg)
        k.text("80",960,500,300,GR,"s",ramp(t,Q(c,0)+2.6)*(1-ramp(t,Q(c,0)+4.8)),"c"); k.text("numbers instead of 18,720",960,640,96,INK,"i",ramp(t,Q(c,0)+3.0)*(1-ramp(t,Q(c,0)+4.8)),"c"); q=ramp(t,Q(c,0)+5.4); k.text("12 windows",110,470,76,INK,"i",q); k.text("it has learned",110,560,60,OR,"i",ramp(t,Q(c,0)+6.4))
    nn=n3["n"]; nine=I[nn]; MM=n3["M"]; assert MM[1,1]<.05 and MM[1,2]<.05 and MM[0].min()>.9
    def look(k,t,c):
        s=100; x0,y0=200,130; T0=Q(c,0)+3.4; T1=Q(c,1)+.2; u=(t-T0)/((T1-T0)/16); g=ramp(t,T1); n=int(cl(u,0,15.99)); hold=[5,6]; cells(k,nine,x0,y0,s,1,lambda i,j:ramp(t,.3+.02*(i+j)))
        if t>=T1: n=hold[int((t-T1)/1.3)%2]
        i,j=divmod(n,4); on=ramp(t,T0,.2); v_=MM[i,j] if on>.5 else MM[0,0]; k.rect(x0+j*200-2,y0+i*200-2,198,198,(.13,.14,.155),on,6); k.rect(x0+j*200-2,y0+i*200-2,198,198,RD if v_<.5 else OR,on,8,6)
        k.text("9?",1700,330,210,INK,"s",ramp(t,Q(c,0)+.6),"r"); k.text("how sure",1140,480,60,MUT,"i",ramp(t,Q(c,0)+1.0)); k.rect(1140,520,560,60,DK,ramp(t,Q(c,0)+1.0),10); k.rect(1140,520,560*max(.012,v_),60,GR if v_>.5 else RD,ramp(t,Q(c,0)+1.2),10); k.text(f"{v_:.0%}",1140,720,150,GR if v_>.5 else RD,"s",ramp(t,Q(c,0)+1.2))
        for p in range(4):
            for q in range(4): k.rect(1140+q*56,790+p*56,50,50,RD if MM[p,q]<.5 else DK,g if MM[p,q]<.5 else g*.9,6)
        k.text("only these two",1390,920,64,RD,"i",ramp(t,T1+.8))
    te,tt=n3["te"],n3["t"]; e=3/16; PN=np.clip(I[te]+e*n3["N"],0,1); PS=np.clip(I[te]+e*n3["S"],0,1); f=lambda P:n3["run"](P,n3["W"])[3].argmax(1); a0,a1,a2=f(I[te]),f(PN),f(PS); acc=[round(100*(z==tt[te]).mean()) for z in(a1,a2)]; assert acc==[88,11],acc
    pk=[]; 
    for dg in(0,3,4,6,8): pk.append(next(i for i in range(len(te)) if tt[te][i]==dg and a0[i]==dg and a1[i]==dg and a2[i]!=dg))
    def aim(k,t,c):
        for row,(P,an,t0,nm,co) in enumerate(((PN,a1,Q(c,0)+.6,"by chance",GR),(PS,a2,Q(c,1)+.6,"aimed",RD))):
            y=120+row*470
            for q,i in enumerate(pk): x=120+q*222; u=ramp(t,t0+.18*q); base=I[te][i]; z=ramp(t,.3+.1*q); cells(k,base*(1-u)+P[i]*u,x,y,25,z*(1 if row==0 else ramp(t,Q(c,1)-.4))); k.text(str(an[i] if u>.5 else a0[i]),x+100,y+308,110,(co if row==0 else RD) if u>.5 else INK,"s",z*(1 if row==0 else ramp(t,Q(c,1)-.4)),"c")
            k.text(nm,1800,y+70,72,co,"i",ramp(t,t0),"r"); k.text(str(acc[row]),1800,y+290,240,co,"s",ramp(t,(c.e[0]-1.6) if row==0 else c.e[1]-.7),"r")
    return [S("cold",None,"slide",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("window"),"slide",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("cell",cell,gap=1.2,pre=1.0,post=2.6),S("slide",slide,gap=1.0,pre=1.0,post=3.6),S("same",same,pre=1.0,post=3.0),S("look",look,gap=2.6,pre=1.0,post=3.2),S("aim",aim,gap=1.6,pre=1.2,post=3.0),S("close",closing("It gives the right name.","That does not mean that it sees what you see.",230),"pixels",(1.0,1.07,0,0),lambda t:.16+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ forecasts
@film("forecasts",["Carbon dioxide on Mauna Loa: C. D. Keeling and T. P. Whorf, monthly means, 1965 to 2001. People, films and songs are simulated.",SRC3,MU])
def _():
    n1=lesson("d11",1); y,n=n1["y"],n1["n"]; w1,w2,w3=n1["last_year"],n1["with_growth"],n1["curve"]; s0=n-61
    def err(): return [[float(np.mean([abs(f(s,h)-y[s+h-1]) for s in range(240,n-60)])) for h in range(1,61)] for f in(w2,w3)]
    E2,E3=keep("co2err12",err); assert round(E2[0],2)==.39 and round(E3[-1],2)==1.22
    def simple(k,t,c):
        a0=s0-130; X=lambda i:140+(i-a0)/(n-a0)*1640; Y=lambda v_:900-(v_-342)/32*760; a=ramp(t,.3); k.line([(140,900),(1780,900)],MUT,3,a); u=cl((t-.6)/3.4); m=a0+max(2,int(130*u)); k.line([(X(i),Y(y[i])) for i in range(a0,min(m,s0))],INK,6)
        for yr in(1987,1991,1995,1999): k.text(str(yr),X((yr-1965)*12),965,44,MUT,"m",a,"c")
        k.text("carbon dioxide",150,170,72,INK,"i",ramp(t,Q(c,0)+1.8)); q=ramp(t,Q(c,1)-.3); k.line([(X(s0),130),(X(s0),900)],OR,3,q,[14,12]); k.text("today",X(s0)-18,860,50,OR,"i",q,"r")
        for f,co,t0,nm,yy in((w1,BL,Q(c,1)+1.2,"as last year",620),(w2,GR,Q(c,1)+3.6,"plus the growth",200)): u=cl((t-t0)/1.6); u>0 and k.line([(X(s0+h-1),Y(f(s0,h))) for h in range(1,2+int(58*u))],co,6); k.text(nm,1790 if co is BL else X(s0)-30,yy if co is GR else Y(w1(s0,56))+190,68,co,"i",ramp(t,t0+.4),"r")
        q=ramp(t,c.e[1]+.5); q>0 and k.line([(X(i),Y(y[i])) for i in range(s0-1,s0+int(60*cl((t-c.e[1]-.5)/1.4)))],INK,3,.9)
    def far(k,t,c):
        X=lambda h:200+h*25.5; Y=lambda v_:880-v_/2.7*700; a=ramp(t,.3); k.line([(200,880),(1740,880)],MUT,3,a); [k.text(s,X(h),950,48,MUT,"i",a,"c") for h,s in((1,"1 month"),(12,"1 year"),(36,"3 years"),(60,"5 years"))]; k.text("how far it misses",200,130,64,INK,"i",a)
        u=cl((t-Q(c,0)-.6)/(c.e[0]-Q(c,0)-.4)); m=max(2,int(60*u)); k.line([(X(h+1),Y(E2[h])) for h in range(m)],GR,8); k.line([(X(h+1),Y(E3[h])) for h in range(m)],OR,8); k.text("last year, plus growth",X(50),Y(E2[49])-34,64,GR,"i",ramp(t,Q(c,0)+2.0),"r"); k.text("a line with a wave",1740,Y(.45),64,OR,"i",ramp(t,Q(c,0)+2.6),"r"); x=int(np.argmax(np.array(E2)>np.array(E3))); q=ramp(t,Q(c,1)+.2); k.line([(X(x+1),Y(0)),(X(x+1),Y(2.1))],INK,3,q,[14,12]); k.text("nearer",X(x+1)-24,Y(2.0),62,GR,"i",q,"r"); k.text("further",X(x+1)+24,Y(2.0),62,OR,"i",q)
    n2=lesson("d11",2); R_,tr,fc=n2["R"],n2["train"],n2["factors"](2); PI,FI=range(14),range(18); lk=lambda v_:mix(BL,OR,cl((v_-1.8)/2.8))
    def taste(k,t,c):
        s=64; x0,y0=220,120; T1=Q(c,1)+.4; a=ramp(t,.4)
        for i in PI:
            for j in FI:
                x,yy=x0+j*s,y0+i*s; kn=tr[i,j]; k.rect(x,yy,s-5,s-5,DK,a*.8,8); z=ramp(t,.6+.02*(i+j)) if kn else ramp(t,T1+1.4+.05*(i+j)); v_=R_[i,j] if kn else fc[i,j]; k.rect(x,yy,s-5,s-5,lk(v_),z*(1 if kn else .72),8)
        k.text("films",x0,95,56,INK,"i",a); k.c.save(); k.c.translate(180,y0+260); k.c.rotate(-math.pi/2); k.text("people",0,0,56,INK,"i",a,"r"); k.c.restore(); q=ramp(t,T1); k.text("good",1800,330,64,OR,"i",ramp(t,1.2),"r"); k.text("bad",1800,410,64,BL,"i",ramp(t,1.4),"r"); k.text("2 + 2",1800,700,170,GR,"s",ramp(t,Q(c,1)+3.4),"r"); k.text("hidden numbers",1800,790,60,INK,"i",ramp(t,Q(c,1)+3.7),"r")
    n3=lesson("d11",3); MK=[n3["market"](1.3) for _ in range(8)]; wn=[int(m.argmax()) for m in MK]; assert len(set(wn))==6
    def worlds(k,t,c):
        T1=Q(c,1)+.2; PO=np.random.default_rng(9).permutation(48)
        for q in range(8):
            x0,y0=130+q%4*430,470+q//4*450; a=ramp(t,.4+.12*q); k.text(f"world {q+1}",x0,y0-300,46,MUT,"i",a); k.line([(x0,y0),(x0+390,y0)],MUT,2,a); m=MK[q]; u=ez((t-T1-.2)/5.2); mx=m.max()
            for z in range(48): h=max(2,(m[PO[z]]/mx)**.8*255*u+3); k.rect(x0+z*8.1,y0-h,6.6,h,mix(BL,RD,ramp(t,c.e[1]-2.0)) if PO[z]==wn[q] else BL,a,1)
        k.text("48 songs, all at zero",960,80,64,INK,"i",ramp(t,Q(c,0)+1.4)*(1-ramp(t,T1+1)),"c"); k.text("6 different winners",960,80,72,RD,"i",ramp(t,c.e[1]-1.6),"c")
    n3b=lesson("d11",3); G0,G1,G2=[np.mean([n3b["market"](f) for _ in range(20)],0) if 0 else n3b["market"](f) for f in(0,.8,1.3)]; un=n3b["unequal"]
    def grow(k,t,c):
        X=lambda i:170+i*33; a=ramp(t,.3); L=[g/g.sum() for g in(G0,G1,G2)]; T1=Q(c,0)+3.0; u=ez((t-T1)/2.4); v2=ez((t-Q(c,1)+.6)/2.2); p=(L[0]*(1-u)+L[1]*u)*(1-v2)+L[2]*v2; mx=max(.05,p.max()); b=int(p.argmax())
        for i in range(48): h=p[i]/mx*600; k.rect(X(i),860-h*out((t-.3-.01*i)/.8),27,h*out((t-.3-.01*i)/.8),mix(BL,RD,ramp(t,Q(c,1))) if p[i]>.12 else BL,1,4)
        k.line([(160,860),(1760,860)],MUT,3,a); k.text("the worst song",170,935,52,MUT,"i",a); k.text("the best song",1750,935,52,GR,"i",a,"r"); lv=1.3*v2+.8*u*(1-v2); k.text("follow the others",170,140,58,INK,"i",a); k.rect(620,112,520,16,DK,a,8); k.dot(620+520*lv/1.3,120,20,OR,a); k.text("not at all",620,190,44,MUT,"i",a); k.text("a lot",1140,190,44,MUT,"i",a,"r")
    return [S("cold",None,"players",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("forecasts"),"players",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("simple",simple,gap=1.0,pre=1.0,post=3.4),S("far",far,gap=1.0,pre=1.0,post=2.8),S("taste",taste,gap=1.2,pre=1.0,post=3.0),S("worlds",worlds,gap=1.0,pre=1.0,post=3.2),S("grow",grow,gap=1.2,pre=1.0,post=3.0),S("close",closing("What is shown gets chosen.","And what is chosen gets shown.",230),"stacks",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ world
@film("world",["Patients, hospitals and towns are simulated by the programs of the lesson. They describe no real place.",SRC3,MU])
def _():
    n1=lesson("d12",1); (pA,bA),(pB,bB),cut=n1["A"],n1["B"],n1["cut"]; assert round(cut,2)==.64
    def lung(k,x,y,s,a,sick,mark,seed=0):
        k.rect(x,y,s,s,(.075,.085,.10),a,8); 
        for q in(-1,1):
            cx=x+s/2+q*s*.19; k.c.save(); k.c.translate(cx,y+s*.52); k.c.rotate(q*.12); k.c.scale(1,2.05); k.dot(0,0,s*.145,(.33,.39,.45),a); k.c.restore(); [k.line([(cx-s*.15,y+s*(.30+.12*j)),(cx+s*.15,y+s*(.30+.12*j)+q*s*.03)],(.52,.58,.63),s*.014,a*.55) for j in range(5)]
        k.rect(x+s*.485,y+s*.12,s*.03,s*.76,(.55,.60,.64),a*.7,3)
        if sick: r=rng(seed); [k.dot(x+s*(.31+.05*r.random()),y+s*(.52+.18*r.random()),s*(.05+.03*r.random()),(.86,.87,.84),a*.7) for _ in range(3)]
        if mark: k.rect(x+s*.80,y+s*.07,s*.12,s*.12,OR,a*mark,3)
    r=rng(3); SK=[i in(1,4,6,9,11,12) for i in range(15)]; MKK=[(i in(1,4,6,9,11,3)) for i in range(15)]
    def hospital(k,t,c):
        T1=Q(c,1)
        for i in range(15): x,y=120+i%5*212,120+i//5*290; m=ramp(t,T1+3.4+.1*i) if MKK[i] else 0; lung(k,x,y,196,ramp(t,.3+.06*i),SK[i],m,i); q=ramp(t,Q(c,0)+1.0+.12*i); k.text("sick" if SK[i] else "well",x+98,y+246,52,RD if SK[i] else MUT,"i",q,"c")
        k.text("92%",1800,330,230,GR,"s",ramp(t,Q(c,0)+2.8),"r"); k.text("right",1800,420,72,INK,"i",ramp(t,Q(c,0)+3.2),"r"); q=ramp(t,T1+3.8); k.rect(1480,620,64,64,OR,q,8); k.text("a mark",1800,672,72,OR,"i",q,"r"); k.text("it has learned this",1800,800,72,RD,"i",ramp(t,c.e[1]-1.4),"r")
    def move(k,t,c):
        a=ramp(t,.3); L=[(92,"at home",GR,.5),(64,"a new town",OR,Q(c,0)+1.2),(36,"machines exchanged",RD,Q(c,0)+3.8)]; g=1-.75*ramp(t,Q(c,1)-.2)
        for j,(v_,nm,co,t0) in enumerate(L): x=190+j*400; h=v_*6.6*out((t-t0)/.9); k.rect(x,860-h,250,h,co,.92*g,10); k.text(f"{v_}%",x+125,960-h,96,(.05,.055,.06),"s",ramp(t,t0+.2)*g,"c"); k.text(nm,x+125,925,52,INK,"i",ramp(t,t0)*g,"c")
        k.line([(150,860),(1300,860)],MUT,3,a); k.line([(150,530),(1300,530)],INK,3,a*g,[14,12]); k.text("a coin",1300,512,50,INK,"i",a*g,"r"); q=ramp(t,Q(c,1)+2.6); u=int(22*cl((t-Q(c,1)-3.4)/1.2)); g2=rng(2).permutation(50)[:11].tolist()
        for i in range(50): on=i in g2; k.dot(1400+i%5*84,150+i//5*50,17,mix(BL,GR,ramp(t,Q(c,1)+3.6+.02*i)) if on else mix(BL,DK,ramp(t,Q(c,1)+3.6+.02*i)),q)
        k.text("22%",1800,810,200,RD,"s",ramp(t,Q(c,1)+4.2),"r"); k.text("of the sick are found",1800,890,54,INK,"i",ramp(t,Q(c,1)+4.6),"r")
    BN=40; hs=[(np.histogram(p[~b],BN,(0,1))[0]/len(p),np.histogram(p[b],BN,(0,1))[0]/len(p)) for p,b in((pA,bA),(pB,bB))]; fp=lambda p,b,z:((p>z)&~b).sum()/(~b).sum(); pv=lambda p,b,z:b[p>z].mean(); X=lambda u:140+u*1200
    def dist(k,t,cA,cB,a=1.,t0=0):
        for j,((g,b),z,nm) in enumerate(zip(hs,(cA,cB),("town A","town B"))):
            y0=480+j*430
            for i in range(BN):
                x=X(i/BN); no=(i+.5)/BN>z; u=out((t-t0-.012*i)/.8); hg,hb=g[i]*3300*u,b[i]*3300*u; k.rect(x,y0-hg,27,hg,RD if no else BL,a,2); k.rect(x,y0-hg-hb,27,hb,RD if no else BL,a*.28,2)
            k.line([(140,y0),(1340,y0)],MUT,3,a); k.line([(X(z),y0-330),(X(z),y0+16)],INK,5,a); k.text(nm,1340,y0-250,68,INK,"i",a,"r")
    def towns(k,t,c):
        dist(k,t,.4,.4,1,.3); k.text("the limit",X(.4)+18,140,52,INK,"i",ramp(t,1.2)); T1=Q(c,0)+5.6; 
        for j,(p,b) in enumerate(((pA,bA),(pB,bB))): k.text(f"{fp(p,b,.4):.0%}",1800,430+j*430,210,GR if j==0 else RD,"s",ramp(t,T1+.7*j),"r")
        k.text("honest, and refused",1800,220,50,INK,"i",ramp(t,T1-.2),"r"); k.text("bright: would have paid",140,1000,46,MUT,"i",ramp(t,2.0))
    def shift(k,t,c):
        u=ez((t-Q(c,0)-.4)/2.4); z=.4+(cut-.4)*u; dist(k,t,.4,z,1,-3); g=1-ramp(t,Q(c,0)+5.0); q2=ramp(t,Q(c,0)+5.3)
        for j,(p,b,z_) in enumerate(((pA,bA,.4),(pB,bB,z))): k.text(f"{fp(p,b,z_):.0%}",1800,430+j*430,210,GR if j==0 or u>.97 else RD,"s",g,"r"); k.text(f"{pv(p,b,.4 if j==0 else cut):.0%}",1800,430+j*430,210,OR,"s",q2,"r")
        k.text("honest, and refused",1800,220,50,INK,"i",g,"r"); k.text("refused, and rightly",1800,220,50,OR,"i",q2,"r")
    def prove(k,t,c):
        P=[(960,250),(470,760),(1450,760)]; N_=["the same limit","the same risk","the same meaning"]; TT=[Q(c,0)+.0,Q(c,0)+1.4,Q(c,0)+2.8]; T1=Q(c,0)+4.4; ph=(t-T1)/1.5; [k.line([P[i],P[(i+1)%3]],MUT,4,.6*ramp(t,.4)) for i in range(3)]
        for i in range(3):
            off=0
            if ph>0: j=int(ph)%3; off=(1 if j==i else 0)
            z=ramp(t,TT[i]); co=RD if off else GR; k.dot(*P[i],112,(.05,.055,.065),1); k.dot(*P[i],104,co,z*(.22 if off else .92)); k.ring(*P[i],108,co,6,z); 
            if off: k.line([(P[i][0]-46,P[i][1]-46),(P[i][0]+46,P[i][1]+46)],RD,12); k.line([(P[i][0]-46,P[i][1]+46),(P[i][0]+46,P[i][1]-46)],RD,12)
            elif z>.5: k.line([(P[i][0]-44,P[i][1]+4),(P[i][0]-12,P[i][1]+38),(P[i][0]+48,P[i][1]-38)],(.05,.055,.065),13,z)
            k.text(N_[i],P[i][0]+(160 if i==0 else 0),P[i][1]+(24 if i==0 else 190),80,INK,"i",z,"l" if i==0 else "c")
    return [S("cold",None,"light",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=2.0),S("title",T_("world"),"light",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("hospital",hospital,gap=1.2,pre=1.0,post=2.8),S("move",move,gap=1.2,pre=1.0,post=3.0),S("towns",towns,pre=1.2,post=3.2),S("shift",shift,pre=1.0,post=3.4),S("prove",prove,pre=1.0,post=3.6),S("close",closing("Numbers can show what a choice costs.","Somebody still has to choose.",230),"lightb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ next-word
@film("next-word",["Alice’s Adventures in Wonderland, Lewis Carroll 1865, public domain. All sentences of the machine come from the programs of the lesson.",SRC3,MU])
def _():
    a_=lesson("a6",1); T,book,cut_=a_["big"],a_["book"],a_["cut"]; bitsN=[4.27,3.35,2.59,2.14,2.09,2.31]; bitsB=[4.21,3.35,2.54,1.90,1.15,.65]; KS=[0,1,2,3,5,7]
    def cand(s): q=T[min(7,len(s))][s[-7:]]; n=sum(q.values()); return [(w,v_/n) for w,v_ in q.most_common(5)]
    G=[("the ca",cand("the ca")),("q",cand("q")),("the ",cand("the "))]; assert G[0][1][0][0]=="t"
    def bars(k,L,x,y,a,t,t0,w=540,s=118):
        for i,(ch,v_) in enumerate(L): u=out((t-t0-.1*i)/.7); k.text("space" if ch==" " else ch,x-30,y+i*s+36,96 if ch!=" " else 56,INK,"s",a*u,"r"); k.rect(x,y+i*s-26,max(6,w*v_*u),66,OR if i==0 else BL,a*u,8); k.text(f"{v_:.0%}",x+max(6,w*v_*u)+22,y+i*s+26,54,MUT,"m",a*u)
    def game(k,t,c):
        TT=[Q(c,0)+2.0,Q(c,0)+4.4,Q(c,1)+.4,1e9]; TT=[1.0,Q(c,0)+3.4,Q(c,0)+5.8,1e9] 
        for i,(s,L) in enumerate(G):
            a=ramp(t,TT[i],.4)*(1-ramp(t,TT[i+1]-.4,.4)) if TT[i+1]<1e8 else ramp(t,TT[i],.4)
            if a<=.004: continue
            w=k.wd(s.replace(" ","\u00a0"),230); k.text(s.replace(" ","\u00a0"),130,560,230,INK,"s",a); k.rect(130+w+14,390,150,210,BL,a*.9,10); k.text("?",130+w+89,560,170,INK,"s",a,"c"); bars(k,L,1150,220,a,t,TT[i]+.3)
    TXT=("the cat only grinned when it saw alice. it looked good-natured, she thought. the caterpillar and alice looked at each other for some time in silence. at last the caterpillar took the hookah out of its mouth. the cook took the cauldron of soup off the fire.").lower(); assert all(p in "".join(book) for p in("the cat only grinned when it saw alice","the caterpillar and alice looked at each other","at last the caterpillar took the hookah out of its mouth","the cook took the cauldron of soup off the fire"))
    L=[];l=""
    for q in TXT.replace("the ca","the~ca").split(): 
        q=q.replace("~"," ")
        if len(l)+len(q)>41: L.append(l); l=""
        l+=q+" "
    L.append(l); ocs=[(i,j) for i,s in enumerate(L) for j in range(len(s)) if s[j:j+6]=="the ca"]
    def count(k,t,c):
        a=ramp(t,.4); z=58; T0=Q(c,0)+2.2; done={}
        for i,s in enumerate(L):
            y=250+i*100
            for (p,j) in ocs:
                if p==i and j+6<len(s): x=110+k.wd(s[:j].replace(" ","\u00a0"),z); n_=ocs.index((p,j)); q=ramp(t,T0+.9*n_,.3); w=k.wd(s[j:j+6].replace(" ","\u00a0"),z); w2=k.wd(s[j+6],z); k.rect(x-4,y-50,w+4,70,BL,.55*q,6); k.rect(x+w,y-50,w2+4,70,OR,.75*q,6); done[s[j+6]]=done.get(s[j+6],0)+(t>T0+.9*n_+.2)
            k.text(s.replace(" ","\u00a0"),110,y,z,INK,"s",ramp(t,.3+.1*i))
        k.text("the ca",1170,170,96,INK,"s",ramp(t,T0-.4)); k.text("in the whole book",1170,250,50,MUT,"i",ramp(t,c.e[0]-.6)); bars(k,G[0][1][:4],1270,380,1,t,c.e[0]-.3,430)
    WR=[a_["write"](T,q,44) for q in(0,1,2,3,5)]; 
    def write(k,t,c):
        p=c.e[0]-Q(c,0); f=[.36,.56,.69,.80,.90]
        for i,(q,s) in enumerate(zip((0,1,2,3,5),WR)): t0=Q(c,0)+p*f[i]; y=210+i*165; g=ramp(t,t0-.2); k.text(str(q),190,y+10,120,OR,"s",g,"c"); n=int(cl((t-t0)/1.5)*len(s)); k.text(s[:n].replace(" ","\u00a0"),310,y,min(82,82*1500/k.wd(s,82)),mix(MUT,INK,i/4),"s",1); k.line([(310,y+36),(1810,y+36)],MUT,1.5,.3*g)
        k.text("looks back",96,95,46,MUT,"i",ramp(t,Q(c,0)+1.4))
    def trap(k,t,c):
        X=lambda q:210+q*125; Y=lambda b:880-b/4.6*700; a=ramp(t,.3)*(1-.0); T1=Q(c,1); g=1-.0; k.line([(210,880),(1160,880)],MUT,3,a); [k.text(str(q),X(q),945,46,MUT,"m",a,"c") for q in KS]; k.text("letters it looks back",685,1010,48,MUT,"i",a,"c"); k.text("surprise",210,120,60,INK,"i",a)
        def cur(L_,u): 
            m=u*5; i=min(4,int(m)); P=[(X(KS[j]),Y(L_[j])) for j in range(i+1)]; f=m-i; P.append((X(KS[i]+(KS[i+1]-KS[i])*f),Y(L_[i]+(L_[i+1]-L_[i])*f))); return P
        u=cl((t-Q(c,0)-.4)/2.6); u>0 and k.line(cur(bitsB,u),BL,9); u=cl((t-Q(c,0)-2.8)/2.4); u>0 and k.line(cur(bitsN,u),RD,9); k.text("the book",X(7)-10,Y(.30),60,BL,"i",ramp(t,Q(c,0)+2.6),"r"); k.text("new pages",X(7)+10,Y(2.62),60,RD,"i",ramp(t,Q(c,0)+4.8),"r")
        r_=rng(6).permutation(100)
        for i in range(100): x,y=1290+i%10*50,170+i//10*42; q=ramp(t,T1+2.8+.02*r_[i]); k.rect(x,y,42,30,mix(DK,OR,q*(r_[i]<86)),ramp(t,T1+.2),4)
        k.text("86%",1790,800,210,OR,"s",ramp(t,T1+4.0),"r"); k.text("copied",1790,890,70,INK,"i",ramp(t,T1+4.3),"r")
    SZ=[(1000,3.98),(4000,3.55),(16000,3.05),(64000,2.46)]
    def more(k,t,c):
        a=ramp(t,.3); Y=lambda b:860-(b-2.0)/2.2*680; X=lambda i:330+i*400; k.line([(180,860),(1740,860)],MUT,3,a); k.text("surprise",180,95,60,INK,"i",a); T0=Q(c,0)+.8; k.text("characters read",1740,1010,52,MUT,"i",a,"r")
        for i,(n_,b) in enumerate(SZ): t0=T0+(0,1.6,4.2,5.0)[i]; q=ramp(t,t0); i and k.part([(X(i-1),Y(SZ[i-1][1])),(X(i),Y(b))],cl((t-t0+.3)/.8),GR,9); k.bead(X(i),Y(b),24,GR,q); k.text(f"{b:.2f}",X(i)+34,Y(b)-34,84,INK,"s",q); k.text(f"{n_:,}",X(i),930,56,OR,"m",q,"c"); i and k.text("× 4",X(i)-200,930,56,MUT,"m",q,"c")
    return [S("cold",None,"covered",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=2.0),S("title",T_("next-word"),"covered",(1.07,1.11,0,0),(.0,.6),pre=5.2,post=0),S("game",game,gap=1.0,pre=1.0,post=2.8),S("count",count,pre=1.0,post=3.6),S("write",write,gap=1.4,pre=1.0,post=2.8),S("trap",trap,gap=1.2,pre=1.0,post=3.2),S("more",more,pre=1.0,post=3.2),S("close",closing("It says what usually comes next.","Whether it is true, you have to check.",860),"coveredb",(1.0,1.07,0,0),lambda t:.25+.42*ramp(t,.4,1.5),post=2.4)]
