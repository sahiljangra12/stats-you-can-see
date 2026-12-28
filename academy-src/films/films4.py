"""Pictures of the films of five first lessons. Every number is calculated here, or is a number of the lesson."""
from films3 import *; import csv
S5="/home/claude/stats-you-can-see/"
def plot(k,X,Y,xs,ys,a=1.,xl=None,yl=None,fx=str,fy=str,z=26):
    """axes: xs, ys are the ticks"""
    x0,x1,y0,y1=X(xs[0]),X(xs[-1]),Y(ys[0]),Y(ys[-1]); k.line([(x0,y0),(x1,y0)],MUT,2.5,a*.8)
    for v in xs: k.line([(X(v),y0),(X(v),y0+9)],MUT,2,a*.8); k.text(fx(v),X(v),y0+44,z,MUT,"m",a,"c")
    for v in ys: k.line([(x0,Y(v)),(x1,Y(v))],LN,1.4,a*.55); k.text(fy(v),x0-20,Y(v)+9,z,MUT,"m",a,"r")
    if xl: k.text(xl,x1,y0+88,z,MUT,"m",a,"r")
    if yl: k.text(yl,x0-20,y1-34,z,MUT,"m",a,"l")
# ------------------------------------------------------------------ calculus
@film("calculus",["Times at every ten metres: IAAF, World Championships in Berlin, 2009, as published. Method: difference quotient and integral.",SRC3,MU])
def _():
    f=lambda t:4.9*t*t; X=lambda t:260+t*400; Y=lambda m:880-m*13.2
    tm=[0,1.89,2.88,3.78,4.64,5.47,6.29,7.10,7.92,8.75,9.58]; dt=[b-a for a,b in zip(tm,tm[1:])]; v=[10/d for d in dt]; assert round(20/(6.29-4.64),1)==12.1 and round(max(v),2)==12.35 and abs(sum(a*b for a,b in zip(v,dt))-100)<1e-9
    def frame_(k,x,y,w,h,a,p,lab):
        """a photo with a runner that is only a bright mark on a lane"""
        k.rect(x-14+6,y-14+8,w+28,h+64,(0,0,0),.4*a,6); k.rect(x-14,y-14,w+28,h+64,(.90,.875,.80),a,6); k.rect(x,y,w,h,(.30,.075,.045),a); [k.line([(x,y+h*q),(x+w,y+h*q)],(.85,.83,.78),4,a*.8) for q in(.25,.75)]; k.bead(x+w*p,y+h*.5,26,OR,a); [k.line([(x+w*p-40-i*22,y+h*.5+d),(x+w*p-70-i*22,y+h*.5+d)],OR,4,a*0) for i,d in enumerate((-12,0,12))]; k.text(lab,x+w/2,y+h+38,32,(.12,.10,.09),"m",a,"c")
    def photo(k,t,c):
        a=ramp(t,.4); b=ramp(t,Q(c,1)+.8); frame_(k,160,260,700,360,a,.36,"4.64 s"); frame_(k,1060,260,700,360,b,.74,"6.29 s"); k.rise("Where? Here.",510,790,60,1.2,t,INK,"i",al="c",end=Q(c,1)-.1); k.rise("How fast?",510,790,72,Q(c,0)+2.2,t,RD,"i",al="c",end=Q(c,1)-.1) if 0 else None
        k.rise("From 40 to 60 metres: 20 metres in 1.65 seconds",W/2,800,64,Q(c,1)+2.4,t,INK,"s",al="c"); k.rise("12.1 metres per second, on average",W/2,900,72,Q(c,2)+.6,t,OR,"i",al="c"); k.text("A falling stone: 19.6 metres after 2 seconds",96,1030,1,MUT,"m",0)
    def closer(k,t,c):
        T1,T2,T3=Q(c,0),Q(c,1),Q(c,2); H=[1,.5,.2,.05,.01]; k.head("A stone falls",.3,t); plot(k,X,Y,[0,1,2,3],[0,10,20,30,40],ramp(t,.4),"seconds","metres"); k.part([(X(i/40),Y(f(i/40))) for i in range(121)],ramp(t,.5,1.4),BL,6)
        u=cl((t-T1-1.0)/(T2+3.2-T1-1.0))*4; i=min(3,int(u)); q=ez((u-i-.45)/.5) if u<4 else 1; h=H[i]*(H[i+1]/H[i])**q; s=(f(2+h)-f(2))/h; a=ramp(t,.9)
        k.line([(X(x),Y(f(2)+s*(x-2))) for x in(1.02,3.0)],RD,5,a); k.dot(X(2+h),Y(f(2+h)),13,OR,a); k.dot(X(2),Y(f(2)),13,RD,a)
        if h>.13: k.line([(X(2),Y(f(2))),(X(2+h),Y(f(2))),(X(2+h),Y(f(2+h)))],MUT,2.5,a,[8,8])
        n=f"{h:.2f}"; k.text("time between",1890,330,34,MUT,"m",a,"r"); k.text(n+" s",1890,412,84,OR,"s",a,"r"); k.text("quotient",1890,520,34,MUT,"m",a,"r"); k.text(f"{s:.2f}",1890,625,120,RD,"s",a,"r"); k.text("metres per second",1890,670,32,MUT,"m",a,"r")
        k.rise("It comes to rest at 19.6",1890,800,48,T2+3.4,t,INK,"i",al="r",end=T3-.2); k.tex("deriv",1695,830,72,ramp(t,T3+.2,1.0))
    def zoom(k,t,c):
        k.head("Closer",.3,t); u=ez((t-1.6)/(Q(c,1)+1.2-1.6)); z=300**u; cx,cy,R_=W/2,600,400; k.dot(cx,cy,R_,(.075,.078,.085),ramp(t,.3)); g=lambda x:Y0+math.sin(2.1*x)*.62+.35*x*x*.5; Y0=0; x0=.75; y0=g(x0); s=300*z; k.c.save(); k.c.new_path(); k.c.arc(cx,cy,R_-3,0,7); k.c.clip(); st=10**math.floor(math.log10(300/s)); a=ramp(t,.4)
        for q in range(-12,13):
            for f_ in(0,1): vx=(round(x0/st)+q)*st; vy=(round(y0/st)+q)*st; k.line([(cx+(vx-x0)*s,cy-R_),(cx+(vx-x0)*s,cy+R_)],LN,1.3,a*.45); k.line([(cx-R_,cy-(vy-y0)*s),(cx+R_,cy-(vy-y0)*s)],LN,1.3,a*.45)
        P=[]
        for i in range(161): x=x0+(i/80-1)*R_*1.05/s; P.append((cx+(x-x0)*s,cy-(g(x)-y0)*s))
        k.line(P,BL,7,a); k.dot(cx,cy,12,RD,a); k.c.restore(); k.ring(cx,cy,R_,OR,9,a); k.line([(cx+R_*.72,cy+R_*.72),(cx+R_*1.08,cy+R_*1.08)],OR,26,a); k.text(f"{z:.0f} ×",1500,420,120,INK,"s",a); k.rise("a straight line",180,630,60,Q(c,1)+.9,t,OR,"i")
    XB=lambda m:250+m*13.2; YB=lambda s:850-s*44
    def bolt(k,t,c):
        k.head("The fastest ten metres",Q(c,1)-.2,t); plot(k,XB,YB,list(range(0,101,10)),[0,4,8,12],ramp(t,.3),"metres","metres per second")
        for i,s in enumerate(v):
            a=ramp(t,.7+.28*i); hot=i==6; q=ramp(t,Q(c,1)) if hot else 0; H_=(850-YB(s))*out((t-.7-.28*i)/.8); k.rect(XB(i*10)+7,850-H_,118,H_,mix(BL,RD,q),.85*a*(1 if hot else 1-.45*ramp(t,Q(c,1))),6); k.text(f"{s:.2f}",XB(i*10+5),YB(s)+46,34,(.04,.04,.05),"b",a*ramp(t,1.2+.28*i),"c")
        sh=ramp(t,Q(c,2)+1.2); x=XB(65); lo,hi=10/(dt[6]+.01),10/(dt[6]-.01); mid=12.35+(.11*math.sin(t*5.1)+.03*math.sin(t*11))*sh; k.line([(XB(60)+3,YB(mid)),(XB(70)-3,YB(mid))],INK,6,sh)
        k.text("44.4 km/h",1610,360,74,RD,"s",ramp(t,Q(c,1)+3.4)); k.text("12.23 to 12.47",1610,600,56,INK,"s",ramp(t,Q(c,2)+3.2)); k.text("all possible",1612,655,34,MUT,"m",ramp(t,Q(c,2)+3.5))
    XT=lambda s:250+s*140
    def back(k,t,c):
        k.head("And back again",.3,t); plot(k,XT,YB,list(range(0,10)),[0,4,8,12],ramp(t,.3),"seconds","metres per second"); q=cl((t-Q(c,0)-2.6)/(Q(c,1)+1.4-Q(c,0)-2.6))*10; s=0; w=0
        for i in range(10): u=cl(q-i); x0,x1=XT(tm[i]),XT(tm[i+1]); k.rect(x0,YB(v[i]),x1-x0,850-YB(v[i]),BL,.16*ramp(t,.6+.1*i)); k.rect(x0+1.5,YB(v[i]),(x1-x0-3)*u,850-YB(v[i]),OR,.8,2); w+=u*10
        k.text(f"{w:.0f}",1650,520,150,OR,"s",ramp(t,Q(c,0)+2.4),"l"); k.text("metres",1654,580,40,MUT,"m",ramp(t,Q(c,0)+2.4)); k.text("speed × time = area",1000,420,1,INK,"i",0)
    return [S("cold",None,"track",(1.0,1.09,0,-10),(.05,.05),pre=1.4,post=1.3,gap=.9),S("title",T_("calculus"),"track",(1.09,1.13,0,0),(.05,.35),pre=5.0,post=0),S("photo",photo,gap=.9,post=1.6),S("closer",closer,gap=1.0,post=2.0),S("zoom",zoom,gap=1.0,post=1.8),S("bolt",bolt,gap=.9,post=1.8),S("back",back,gap=1.0,post=1.8),S("close",closing("Nobody can photograph a speed.","But we know where it is going.",400),"trackb",(1.0,1.08,0,0),lambda t:.10+.38*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ looking
@film("looking",["Four data sets: F. J. Anscombe, The American Statistician, 1973. Life expectancy: Gapminder, 142 countries, 1952 to 2007.",SRC3,MU])
def _():
    from three4_data import AN
    st=lambda x,y:(np.mean(y),np.std(y,ddof=1),np.corrcoef(x,y)[0,1],*np.polyfit(x,y,1)); assert all(round(st(*q)[2],2)==.82 and round(st(*q)[1],2)==2.03 for q in AN); CO=(BL,OR,RD,INK)
    def cold(k,t,c):
        L=["mean 7.50","spread 2.03","correlation 0.82","line 3.0 + 0.5 x"]; B_=[Q(c,0)+1.4,Q(c,0)+2.7,Q(c,0)+4.0,Q(c,0)+5.5]
        for i in range(4):
            x=130+i*430; a=ramp(t,.4+.2*i); k.rect(x+7,250+9,370,560,(0,0,0),.4*a,10); k.rect(x,250,370,560,(.88,.855,.78),a,10); k.text(f"Report {'one two three four'.split()[i]}",x+34,330,48,(.08,.07,.07),"s",a); k.line([(x+34,356),(x+336,356)],(.35,.32,.28),2,a)
            for j,l in enumerate(L): k.text(l,x+34,450+j*88,37,(.12,.10,.10),"m",a*ramp(t,B_[j]+.12*i))
        k.rise("The same?",W/2,960,96,Q(c,1)+.2,t,OR,"i",al="c")
    def panel(k,i,x,y,w,h,a,pt=1.,ln=1.,D_=None,rr=11):
        X=lambda v:x+(v-3)/17*w; Y=lambda v:y+h-(v-2)/12*h; k.rect(x-20,y-20,w+40,h+40,(.085,.088,.095),a,14); D=D_ or AN[i]; m,s,r,b,q=st(*D); k.c.save(); k.c.rectangle(x-20,y-20,w+40,h+40); k.c.clip(); k.line([(X(3.3),Y(q+b*3.3)),(X(19.7),Y(q+b*19.7))],MUT,4,a*ln)
        for j,(u,v) in enumerate(sorted(zip(*D))): k.bead(X(u),Y(v),rr,CO[i],a*cl(pt*11-j))
        k.c.restore(); return r
    def draw(k,t,c):
        P=[(170,150),(1010,150),(170,600),(1010,600)]; now=sum(t>=Q(c,j) for j in range(5))-1
        for i in range(4): f_=1 if now-1==i or now<1 or t>c.e[4]+.2 else .45; panel(k,i,*P[i],740,350,ramp(t,.3)*(f_ if now>0 else 1),cl((t-Q(c,i+1)+.2)/1.3),ramp(t,.8))
        S_=["a cloud","a curve","one stray point","one point decides"]; [k.text(s,P[i][0]+10,P[i][1]+42,46,CO[i],"i",ramp(t,Q(c,i+1)+[.3,.3,1.8,1.5][i])) for i,s in enumerate(S_)]
    def point(k,t,c):
        k.head("One point",.3,t); q=t-Q(c,0)-.6; dy=-5.6*ez(q/2.4)+3.0*ez((q-3.0)/1.8) if q>0 else 0; x,y=AN[3]; y=list(y); y[7]+=dy; r=panel(k,3,220,220,1080,700,ramp(t,.3),1,1,(x,y),18); X=lambda v:220+(v-3)/17*1080; Y=lambda v:920-(v-2)/12*700; k.bead(X(19),Y(y[7]),24,RD,ramp(t,.5)); k.text("correlation",1420,430,36,MUT,"m",ramp(t,.6)); k.text(f"{r:.2f}".replace("-","−"),1420,560,150,RD,"s",ramp(t,.6)); k.rise("0.82, four times",1420,760,54,Q(c,1)+1.2,t,INK,"i")
    G=list(csv.DictReader(open(S5+"data/python/gapminder.csv"))); YR=sorted({int(r["year"]) for r in G}); LE={}; [LE.setdefault(r["country"],{}).__setitem__(int(r["year"]),float(r["life_expectancy"])) for r in G]; ME=[np.mean([LE[c][y] for c in LE]) for y in YR]; assert len(LE)==142 and all(b>a for a,b in zip(ME,ME[1:])); dn=sum(LE[c][b]<LE[c][a] for c in LE for a,b in zip(YR,YR[1:])); assert dn==102
    X=lambda y:230+(y-1952)*24.5; Y=lambda v:900-(v-20)*11.2; ser=lambda s:[(X(y),Y(LE[s][y])) for y in YR]; MP=[(X(y),Y(m)) for y,m in zip(YR,ME)]
    def ax(k,a): plot(k,X,Y,[1952,1962,1972,1982,1992,2002,2007],[20,40,60,80],a,None,"years of life")
    def mean(k,t,c): k.head("142 countries",.3,t); ax(k,ramp(t,.3)); e=k.part(MP,ez((t-1.2)/5.2),INK,8); k.dot(*e,13,OR,ramp(t,1.2)); k.text("49",X(1952)+6,Y(ME[0])-34,54,INK,"s",ramp(t,1.6)); k.text("67",X(2007)+34,Y(ME[-1])+16,84,INK,"s",ramp(t,6.4)); k.rise("“The world is living longer.”",1540,850,1,1e9,t); k.rise("End of the report?",X(1980),820,64,Q(c,1)+.3,t,OR,"i")
    def under(k,t,c):
        k.head("One by one",.3,t); ax(k,1); [k.part(ser(s),ez((t-.5)/2.0),BL,1.6,.20*(1-.35*ramp(t,Q(c,1)))) for s in LE]; k.line(MP,INK,6,1-.6*ramp(t,Q(c,1)))
        for s,t0,co,dx,dy,al in(("Cambodia",Q(c,1),OR,0,52,"c"),("Rwanda",Q(c,1)+1.1,RD,48,4,"l")): k.part(ser(s),ez((t-t0)/1.0),co,7); y=min(LE[s],key=LE[s].get); k.text(s,X(y)+dx,Y(LE[s][y])+dy,46,co,"s",ramp(t,t0+.6),al)
        for i,s in enumerate(("Zimbabwe","Lesotho","Swaziland","Botswana")): k.part(ser(s),ez((t-Q(c,1)-2.3-.15*i)/1.0),GR,5)
        k.text("southern Africa",X(2007)+26,Y(43),42,GR,"s",ramp(t,Q(c,1)+3.0)); k.text("102",1690,330,150,INK,"s",ramp(t,Q(c,2)+.2)); k.text("steps down",1694,385,36,MUT,"m",ramp(t,Q(c,2)+.4))
    def strange(k,t,c):
        N=["46.2","44.0","23.6","36.1","43.4"]; Z=[1982,1987,1992,1997,2002]; k.head("Rwanda",.3,t)
        for i,(y,n) in enumerate(zip(Z,N)):
            assert f"{LE['Rwanda'][y]:.1f}"==n; x=260+i*350; h=i==2; a=ramp(t,.4+.15*i); k.text(str(y),x,380,40,MUT,"m",a,"c"); k.text(n,x,530,120 if not h else 150,RD if h else INK,"s",a*(1 if h else .6),"c")
        x=960; u=ramp(t,Q(c,0)+5.0,.8); u2=1-ramp(t,Q(c,1)+.1,.6); k.line([(x-150,490),(x-150+300*u,490)],INK,9,u*u2); k.rise("Delete?",x,700,72,Q(c,0)+5.0,t,MUT,"i",al="c",end=Q(c,1)); k.rise("Where does it come from?",x,760,96,Q(c,1)+2.0,t,OR,"i",al="c")
    return [S("cold",cold,None,pre=1.2,post=1.4,gap=.9),S("title",T_("looking"),"gallery",(1.0,1.07,0,0),(.0,.3),pre=5.4,post=0),S("draw",draw,gap=1.0,post=2.2),S("point",point,gap=1.6,post=1.8,min=9.5),S("mean",mean,gap=1.0,post=1.8),S("under",under,gap=1.0,post=2.0),S("strange",strange,gap=1.0,post=1.8),S("close",closing("Look first.","Then calculate.",820),"galleryb",(1.0,1.08,0,0),lambda t:.05+.25*ramp(t,.6,1.5),pre=1.8,post=2.4)]
# ------------------------------------------------------------------ bayes
@film("bayes",["The search is simulated: 100 squares, 3,000 wrecks, a dive in the right square finds 7 of 10. Numbers from the program of the lesson.","The question with the test: Casscells and others, New England Journal of Medicine, 1978.",SRC3,MU])
def _():
    ns=lesson("s2",2); y,x=np.mgrid[0:10,0:10]; P0=np.exp(-((x-6)**2+(y-3)**2)/8); P0/=P0.sum(); see=.7; H=[P0]; K_=[]
    for i in range(30): p=H[-1].copy(); j=np.unravel_index(p.argmax(),p.shape); K_.append(j); p[j]*=1-see; H.append(p/p.sum())
    X0,Y0,U=480,120,84
    def sea(k,p,a,num=1.,rows=1.,n=0,hi=None,x0=X0,sc=1.):
        mx=P0.max()
        for i in range(10):
            for j in range(10):
                q=p[i,j]/mx; g=cl(rows*14-(i+j)*.6); k.rect(x0+j*U+3,Y0+i*U+3,U-6,U-6,mix((.07,.10,.13),(.30,.62,.80),cl(q)**.75),a*g,9)
                if num: k.text(f"{p[i,j]*100:.1f}",x0+j*U+U/2,Y0+i*U+U/2+(9 if (i,j) not in K_[:n] else 1),25,(.03,.05,.07) if q>.5 else (.72,.76,.78),"m",a*g*num,"c")
        for q in range(n): i,j=K_[q]; m=K_[:q].count((i,j)); k.dot(x0+j*U+U/2-8+m*16 if K_[:n].count((i,j))>1 else x0+j*U+U/2,Y0+i*U+U-18,5.5,OR,a)
        if hi: i,j=hi; k.rect(x0+j*U+2,Y0+i*U+2,U-4,U-4,OR,a,10,5)
    def map_(k,t,c): a=ramp(t,.3); u=ez((t-Q(c,1)-.2)/2.4); sea(k,P0*0,a*1,0,ramp(t,Q(c,1)-.2,1.6)); sea(k,P0,u,ramp(t,Q(c,1)+2.2)); 
    def map2(k,t,c):
        # first the traces, then the squares
        a=1-ramp(t,Q(c,1)-.1,.8); g=ramp(t,.4); k.c.save(); [k.line([(200+i*90+60*math.sin(t*.35+i),240+j*120),(255+i*90+60*math.sin(t*.35+i),240+j*120-14)],BL,3,.30*g*a) for i in range(17) for j in range(6)]; k.c.restore(); px,py=760,560; r=(t*.5)%1; k.dot(px,py,13,OR,ramp(t,Q(c,0)+.8)*a); k.ring(px,py,20+130*r,OR,4,(1-r)*ramp(t,Q(c,0)+.8)*a); k.text("last message",px,py+70,44,OR,"i",ramp(t,Q(c,0)+1.0)*a,"c"); q=ramp(t,Q(c,0)+2.4,.9); k.arrow(px+60,py-20,px+60+430*q,py-20-90*q,INK,8,a*(q>0.02),34); k.text("wind and current",px+300,py-170,44,INK,"i",ramp(t,Q(c,0)+3.0)*a); map_(k,t,c)
    def dive(k,t,c):
        t0=Q(c,0)+2.6; u=ramp(t,Q(c,1)+2.0,1.6); v=ramp(t,Q(c,2),1.8); p=P0.copy(); b=K_[0]; p[b]=P0[b]+(H[1][b]-P0[b])*u; 
        if v: q=H[1].copy(); p=p*(1-v)+q*v
        d=ez((t-Q(c,0)-.8)/1.6); sea(k,p,1,1,1,1 if t>t0 else 0,b if t<Q(c,2) else None); cx,cy=X0+b[1]*U+U/2,Y0+b[0]*U+U/2; k.line([(cx,60),(cx,60+(cy-60)*d)],OR,4,(d>0)*(1-ramp(t,t0+.6,.8))); k.dot(cx,60+(cy-60)*d,11,OR,(d>0)*(1-ramp(t,t0+.6,.8)))
        k.text(f"{p[b]*100:.1f}%",1420,Y0+b[0]*U+58,110,OR,"s",ramp(t,.6)); k.rise("nothing",1420,Y0+b[0]*U+150,60,t0,t,RD,"i",end=Q(c,1)+1.6); k.rise("not zero",1420,Y0+b[0]*U+150,60,Q(c,1)+4.0,t,INK,"i",end=Q(c,2)); k.rise("The others rise.",1420,Y0+b[0]*U+150,60,Q(c,2)+.2,t,BL,"i"); k.text("the best",100,300,1,INK) if 0 else None
    def again(k,t,c):
        q=cl((t-.4)/(Q(c,1)-.2)); n=int(1+29*q); sea(k,H[n],1,0 if 0 else 1,1,n,K_[n] if n<30 else None,90); k.text(f"dive {n}",1010,205,64,MUT,"s",1); L=[("learning",.51,OR,Q(c,1)+.3),("row by row",.27,BL,Q(c,1)+3.0),("never learning",.04,RD,Q(c,2)+1.2)]
        for i,(s,v,co,t0) in enumerate(L): a=ramp(t,t0); y=380+i*200; k.text(s,1010,y,46,INK,"s",a); k.rect(1010,y+24,760,54,LN,.45*a,8); k.rect(1010,y+24,760*v*out((t-t0)/1.2),54,co,a,8); k.text(f"{v*100:.0f}%",1790,y+72,70,co,"s",a,"l") if 0 else k.text(f"{v*100:.0f}%",1770,y,70,co,"s",a,"r")
        k.text("found within 30 dives",1010,960,34,MUT,"m",ramp(t,Q(c,1)+.8))
    def rule(k,t,c):
        k.head("Bayes’ theorem",.3,t); T=[Q(c,0)+2.0,Q(c,0)+4.0,Q(c,0)+6.8]
        for s,x,co,t0 in(("before",400,BL,T[0]),("fit",960,OR,T[1]),("after",1520,INK,T[2])): a=ramp(t,t0-.3); k.rect(x-220,400,440,240,co,.13*a,22); k.text(s,x,555,110,co,"s",a,"c")
        k.text("×",680,550,110,MUT,"s",ramp(t,T[1]-.3),"c"); k.text("→",1240,545,90,MUT,"m",ramp(t,T[2]-.3),"c"); k.rise("Then make the sum one again.",W/2,850,72,T[2]+1.6,t,MUT,"i",al="c")
    rg=rng(6); order=rg.permutation(1000); sick=order[0]; fals=set(order[1:51].tolist()); assert 1000*.001==1 and round(999*.05)==50
    def test(k,t,c):
        k.head("Your test is positive",Q(c,0)+7.6,t,end=Q(c,1)-.2); k.head("One thousand people",Q(c,1)-.1,t); g=ramp(t,Q(c,1)-.3,1.5); m=ramp(t,Q(c,2)-.2,1.6); [k.rise(s,W/2,430+i*130,84,Q(c,0)+a_,t,co,"s",al="c",end=Q(c,1)-.5) for i,(s,a_,co) in enumerate((("1 in 1,000 is ill.",1.6,INK),("Wrong for 5% of the healthy.",4.2,INK)))]
        pos=[sick]+sorted(fals); at={p:i for i,p in enumerate(pos)}
        for i in range(1000):
            x=150+i%50*33; y=230+i//50*36; s=i==sick; f_=i in fals; co=RD if s else OR if f_ else (.45,.46,.47); hot=ramp(t,Q(c,1)+1.8) if s else ramp(t,Q(c,1)+3.6+.02*(i%50)) if f_ else 0; r_=6+5*hot; col=mix((.45,.46,.47),co,hot); a=cl(g*2-i/1000)
            if s or f_: j=at[i]; x=x+(330+j%13*70-x)*m; y=y+(330+j//13*110-y)*m; r_=r_+11*m
            else: a*=1-m
            k.bead(x,y,r_,col,a)
        k.text("1 of 51",1360,520,150,INK,"s",ramp(t,Q(c,2)+.3)); k.text("2%",1360,720,190,RD,"s",ramp(t,Q(c,2)+2.3)); 
    return [S("cold",None,"sea",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.3,gap=.9),S("title",T_("bayes"),"sea",(1.08,1.12,0,0),(.0,.62),pre=5.0,post=0),S("map",map2,gap=1.0,post=2.4),S("dive",dive,gap=1.0,post=1.8),S("again",again,gap=1.0,post=1.8,min=0,pre=3.0),S("rule",rule,gap=.9,post=2.6),S("test",test,gap=1.0,post=2.0),S("close",closing("A fact tells you","how far to move.",820),"wreck",(1.0,1.09,0,0),lambda t:.0+.25*ramp(t,3,1.5),pre=1.8,post=2.4)]
# ------------------------------------------------------------------ steps
@film("steps",["Mazes: drawn at random by the program of the lesson. Three building blocks are enough: Böhm and Jacopini, 1966.",SRC3,MU])
def _():
    import random; ns=lesson("c1",3); D4=[(0,1),(1,0),(0,-1),(-1,0)]
    def bot(k,x,y,d,s=1.,a=1.,dead=0.):
        """the robot from above; d: angle, 0 looks up"""
        k.c.save(); k.c.translate(x,y); k.c.rotate(d); k.c.scale(s,s); k.rect(-44+5,-40+8,88,84,(0,0,0),.35*a,22); [k.rect(q,-24,12,48,(.12,.12,.13),a,5) for q in(-52,40)]; k.rect(-42,-40,84,80,(.90,.875,.81),a,22); k.rect(-31,-41,62,24,(.06,.06,.07),a,9); [k.dot(q,-29,6.5,mix((.45,.85,1),RD,dead),a) for q in(-14,14)]; k.dot(0,12,8,OR,a); k.c.restore()
    def grid(k,x0,y0,u,n,m,a): [k.line([(x0+i*u,y0),(x0+i*u,y0+m*u)],LN,2,.7*a) for i in range(n+1)]; [k.line([(x0,y0+j*u),(x0+n*u,y0+j*u)],LN,2,.7*a) for j in range(m+1)]
    def go(prog,T,t,x=0,y=0,d=0,dur=.55):
        """state at the time t; the i-th word begins at T[i]"""
        P=[(x,y)]
        for w,t0 in zip(prog,T):
            if t<t0: break
            u=ez((t-t0)/dur)
            if w=="F": dx,dy=D4[round(d)%4]; x+=dx*u; y+=dy*u; P.append((x,y)) if u<1 else None; x,y=(x,y) if u<1 else (round(x),round(y)); P.append((x,y))
            elif w=="R": d+=u
            elif w=="L": d-=u
        return x,y,d,P
    def tile(k,s,x,y,on,a,co=OR): k.rect(x,y,110,110,co if on else (.17,.17,.18),a,18); k.text(s,x+55,y+80,72,(.05,.05,.05) if on else INK,"s",a,"c")
    def words(k,t,c):
        t0=Q(c,0); b=Q(c,1); one=t<b-.1; pr="FFRF" if one else "FFRf"; T=[t0+.2,t0+1.3,t0+2.4,t0+3.2] if one else [b+.2,b+.9,b+1.6,1e9]; x,y,d,P=go(pr,T,t); X=lambda v:330+v*180+90; Y=lambda v:1000-90-v*180; a=ramp(t,.3); grid(k,330,280,180,4,4,a); k.line([(X(p),Y(q)) for p,q in P],BL,8,.8*a)
        if one: k.rect(X(1)-70,Y(2)-70,140,140,GR,.25*a,16)
        dead=0 if one else ramp(t,b+3.4,.3); bot(k,X(x),Y(y),d*math.pi/2,1.15,a,dead); k.head("Three words",.3,t)
        for i,s in enumerate(pr): z=T[i] if T[i]<1e8 else b+3.2; tile(k,s,1230+i*135,420,t>=z,a,RD if s=="f" else OR)
        k.rise("As I wanted.",1230,680,72,t0+4.0,t,GR,"i",end=b-.4); k.rise("“f”? I do not know this word.",1230,680,58,b+4.6,t,RD,"i")
    def again(k,t,c):
        q=Q(c,0); T=[q+.3+.62*i for i in range(8)]; x,y,d,P=go("FR"*4,T,t,dur=.5); X=lambda v:420+v*330; Y=lambda v:830-v*330; a=ramp(t,.3)*(1-ramp(t,Q(c,1)-.3,.5)); k.line([(X(p),Y(z)) for p,z in P],BL,10,a); [k.dot(X(i),Y(j),10,MUT,a) for i in(0,1) for j in(0,1)]; bot(k,X(x),Y(y),d*math.pi/2,1.4,a); k.head("Again",.3,t); n=min(4,1+sum(t>=v for v in T[2::2])); tile(k,"F",1100,360,1,a*ramp(t,.4)); tile(k,"R",1235,360,1,a*ramp(t,.4)); k.text(f"× {n}",1400,440,110,OR,"s",a*ramp(t,.6))
        for i,(s,z,co) in enumerate((("then",0.0,BL),("if",1.5,OR),("again",2.7,GR))): k.text(s,1100+i*0,430+i*160,150,co,"s",ramp(t,Q(c,1)+z)) if 0 else (k.rect(150+i*560,600,500,230,co,.14*ramp(t,Q(c,1)+z),24),k.text(s,400+i*560,755,130,co,"s",ramp(t,Q(c,1)+z),"c"))
    N=[3,9,4,12,7,5,12,2]; N=[3,9,4,12,7,15,6]
    def biggest(k,t,c):
        k.head("The biggest number",.3,t); T0=Q(c,0)+1.5; T=[T0+1.5*i for i in range(7)]; T=[Q(c,0)+1.4]+[Q(c,0)+3.6+1.25*i for i in range(6)]; n=sum(t>=v for v in T); b=max(N[:n]) if n else None
        for i,v in enumerate(N): a=ramp(t,.3+.12*i); x=170+i*232; on=i==n-1; k.rect(x,330,190,220,OR if on else BL if i<n else (.17,.17,.18),(1 if on else .28 if i<n else 1)*a,20); k.text(str(v),x+95,480,120,(.05,.05,.05) if on else INK,"s",a,"c")
        k.text("biggest so far",170,740,54,MUT,"i",ramp(t,T[0]))
        if b: w=[v for v in T[:n] if True][-1]; new=N[n-1]==b; k.text(str(b),760,775,170,OR if new and t-w<.7 else INK,"s",1)
        k.rise("True after every step.",1060,760,72,Q(c,1)+.4,t,GR,"i")
    def solve(op,goal=(5,5),mx=400):
        h,d,W_,been=(0,0),0,[((0,0),0)],set()
        while h!=goal:
            if (h,d) in been: return W_,False
            been.add((h,d))
            for tr in(1,0,3,2):
                e=(d+tr)%4; th=(h[0]+D4[e][0],h[1]+D4[e][1])
                if (h,th) in op: h,d=th,e; break
            W_.append((h,d))
        return W_,True
    g1=g2=None
    for s in range(900):
        m=ns["maze"](11,0,random.Random(s)); w=solve(m)
        if g1 is None and 44<len(w[0])<60: g1=(m,w)
        m=ns["maze"](11,34,random.Random(s)); w=solve(m)
        if not w[1] and len(w[0])>16 and len(w[0])-w[0].index(w[0][-1])>9 and (g2 is None or len(w[0])<len(g2[1][0])): g2=(m,w)
    print("steps",len(g1[1][0]),len(g2[1][0]))
    def maze_(k,m,a,x0=500,y0=120,u=82,gone=None,q=1.):
        n=11; Y=lambda j:y0+(n-1-j)*u
        for i in range(n):
            for j in range(n):
                x,y=x0+i*u,Y(j)
                for (dx,dy),L in zip(D4,(((x,y),(x+u,y)),((x+u,y),(x+u,y+u)),((x,y+u),(x+u,y+u)),((x,y),(x,y+u)))):
                    if ((i,j),(i+dx,j+dy)) not in m: k.line(L,(.86,.83,.76),7,a)
                    elif gone is not None and ((i,j),(i+dx,j+dy)) not in gone: k.line(L,(.86,.83,.76),7,a*(1-q)); k.line(L,RD,7,a*q*(1-q)*3)
        k.rect(x0+5*u+14,Y(5)+14,u-28,u-28,OR,a,10); return lambda i:x0+(i+.5)*u,lambda j:Y(j)+u/2
    def step(W_,q):
        i=min(len(W_)-1,int(q)); f=ez((q-i)/.8) if i<len(W_)-1 else 0; (a,d)=W_[i]; (b,e)=W_[min(len(W_)-1,i+1)]; dd=(e-d+1)%4-1; return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,d+dd*min(1,f*2),[p for p,_ in W_[:i+1]]
    def wall(k,t,c):
        m,(w,ok)=g1; assert ok; a=ramp(t,.3); X,Y=maze_(k,m,a); q=cl((t-Q(c,0)-2.2)/(Q(c,1)+2.4-Q(c,0)-2.2))*(len(w)-1); x,y,d,P=step(w,q); k.line([(X(p),Y(r)) for p,r in P]+[(X(x),Y(y))],BL,9,.75*a); bot(k,X(x),Y(y),d*math.pi/2,.52,a); k.rise("Right hand",90,480,64,.8,t); k.rise("on the wall.",90,550,64,1.2,t); k.rise("It arrives.",1480,560,84,Q(c,1)+2.4,t,GR,"i")
    def ring_(k,t,c):
        m,(w,ok)=g2; assert not ok; last=w[-1]; i0=w.index(last); cyc=w[i0:-1]; a=1; base=ns["maze"](11,0,random.Random(0)); q=ramp(t,Q(c,0)+.2,1.8); wl=set(m); r=random.Random(3); opened=[e for e in sorted(m) if e[0]<e[1]]; tree=set()
        seen={(0,0)}; st=[(0,0)]
        while st:
            h=st.pop(0)
            for dx,dy in D4:
                b=(h[0]+dx,h[1]+dy)
                if (h,b) in m and b not in seen: seen.add(b); st.append(b); tree|={(h,b),(b,h)}
        X,Y=maze_(k,m,1,gone=tree,q=q); s=(t-Q(c,0)-2.4)*(i0+2.6*len(cyc))/(c.d-Q(c,0)-3.0); s=max(0,s); 
        if s<i0: x,y,d,P=step(w,s); L=[p for p in P]+[(x,y)]
        else: z=(s-i0)%len(cyc); x,y,d,P=step(cyc+[cyc[0]],z); L=[p for p,_ in w[:i0+min(len(cyc),int(s-i0))+1]]
        k.line([(X(p),Y(r)) for p,r in L],RD if s>=i0+len(cyc) else BL,9,.75); bot(k,X(x),Y(y),d*math.pi/2,.52,1,ramp(s,i0+len(cyc),3)); n=int(max(0,s-i0)//len(cyc)); k.text("round",1480,420,40,MUT,"m",ramp(t,Q(c,0)+5)); k.text(str(n),1480,560,150,RD,"s",ramp(t,Q(c,0)+5)); k.rise("Only if the walls",70,480,54,Q(c,1)+2.2,t,OR,"i"); k.rise("hang together.",70,545,54,Q(c,1)+2.7,t,OR,"i")
    return [S("cold",None,"bot",(1.0,1.08,0,0),(.0,.0),pre=1.4,post=1.2,gap=.9),S("title",T_("steps"),"bot",(1.08,1.12,0,0),(.0,.42),pre=5.2,post=0),S("words",words,gap=1.2,post=1.6),S("again",again,gap=1.6,post=2.0),S("biggest",biggest,gap=2.2,post=1.6),S("wall",wall,gap=1.6,post=2.6),S("ring",ring_,gap=1.8,post=2.2),S("close",closing("The robot did what I said.","Now I know what I said.",820),"botb",(1.0,1.08,0,0),lambda t:.15+.35*ramp(t,.6,1.5),post=2.4)]
# ------------------------------------------------------------------ ground
@film("ground",["Scaling: Galileo, Two New Sciences, 1638. Clock made of light: after Einstein, Annalen der Physik, 1905.","Muons: Frisch and Smith, American Journal of Physics, 1963; counts as reported in summaries.",SRC3,MU])
def _():
    ns=lesson("t1",3); assert round(563*math.exp(-ns["time"]/2.197))==30
    def man(k,x,y,h,c=INK,a=1.):
        """a figure of the height h that stands on y"""
        u=h/100; k.dot(x,y-91*u,8.5*u,c,a); k.rect(x-12*u,y-80*u,24*u,38*u,c,a,9*u); [k.rect(x+s*17.5*u-3.6*u,y-79*u,7.2*u,36*u,c,a,3.6*u) for s in(-1,1)]; [k.rect(x+s*6.2*u-5*u,y-46*u,10*u,46*u,c,a,4*u) for s in(-1,1)]
    def cold(k,t,c):
        g=ramp(t,.4); q=ez((t-1.8)/3.0); h=90*(1+q*9); k.c.save(); k.line([(60,960),(1860,960)],LN,3,g); man(k,1240,960,h,(.30,.33,.38),ramp(t,1.6)); man(k,560,960,90,OR,g); k.c.restore(); k.rise("Possible?",330,560,110,Q(c,1)+.6,t,OR,"i")
    def giant(k,t,c):
        k.head("Ten times as tall",.3,t); b,d=Q(c,1),Q(c,2); a=ramp(t,.4); man(k,190,900,70,OR,a); man(k,430,900,700*.93,(.36,.40,.46),a); k.line([(100,900),(720,900)],LN,3,a)
        for y,s,v,co,t0 in((350,"weight","× 1,000",RD,Q(c,0)+4.4),(560,"bone area","× 100",BL,b+3.4),(810,"load on every piece","× 10",OR,d+1.4)): u=ramp(t,t0); k.text(s,860,y,50,MUT,"i",u); k.text(v,1780,y+12,150 if co!=OR else 200,co,"s",u,"r")
        k.line([(860,640),(1780,640)],LN,3,ramp(t,d+.4))
    def habit(k,t,c):
        L=[("Size does not matter.",Q(c,0)-.1,Q(c,0)+6.2),("Time is the same for all.",Q(c,1)+2.6,None)]
        for i,(s,t0,t1) in enumerate(L):
            y=440+i*260; w=k.wd(s,120,"s"); k.rise(s,W/2,y,120,t0,t,INK if i else INK,"s",al="c")
            if t1: k.part([(W/2-w/2-20,y-34),(W/2+w/2+20,y-34)],ramp(t,t1,.7),RD,8)
        k.rise("Nobody had chosen it.",W/2,560,54,Q(c,0)+3.4,t,MUT,"i",al="c",end=Q(c,1)+2.2)
    def clock(k,t,c):
        top,bot_=300,820; H=bot_-top; b=Q(c,1); g=ramp(t,.4); v=.72*ez((t-b-.2)/1.6); gm=1/math.sqrt(1-v*v); per=3.0; ph=(t%per)/per; tri=lambda p:1-abs(1-2*p); bar=lambda x,y,co,a=1:(k.rect(x-70,y-7,140,14,co,a,7))
        x=330; bar(x,top,MUT,g); bar(x,bot_,MUT,g); k.line([(x,bot_-10),(x,top+10)],OR,3,.35*g); k.bead(x,bot_-12-(H-24)*tri(ph),15,OR,g); k.text("at rest",x,bot_+80,44,MUT,"i",g,"c"); k.text("1.00",x+90,(top+bot_)/2,1,INK)
        m=ramp(t,b-.2); x0=760; half=v*gm*H*.80; 
        if m>0:
            f=.80; tp=bot_-H*f; bars=[(x0,bot_),(x0+half,tp),(x0+2*half,bot_)]; bar(x0,tp,BL,.35*m); bar(x0+2*half,tp,BL,.35*m); bar(x0+half,bot_,BL,.35*m); [bar(*p,BL,m) for p in bars]; pg=((t-b)%(per*gm))/(per*gm); k.line([(x0,bot_-10),(x0+half,tp+10),(x0+2*half,bot_-10)],OR,4,.55*m); s=tri(pg); X=x0+2*half*pg; k.bead(X,bot_-12-(H*f-24)*s,15,OR,m); k.text("flying past",x0+half,bot_+80,44,BL,"i",m,"c")
            if t>Q(c,2)-.2: k.text(f"a tick lasts {gm:.2f} times as long",x0+half,170,64,INK,"s",ramp(t,Q(c,2)+2.6),"c")
        k.head("A clock made of light",.3,t,end=Q(c,2)+1.8)
    def muon(k,t,c):
        k.head("Mount Washington",Q(c,0)+4.0,t); g=ramp(t,.3); M=[(60,930),(300,820),(520,700),(700,520),(860,400),(960,330),(1060,390),(1200,560),(1400,700),(1620,860),(1860,930)]; k.poly(M,(.13,.15,.18),g); k.poly([(700,520),(860,400),(960,330),(1060,390),(1140,488),(1050,455),(985,500),(900,452),(820,520),(760,485)],(.80,.82,.84),g*.85); k.rect(0,930,W,12,(.16,.30,.40),g); r=rng(5); q=r.random((90,3)); 
        for i,(x,y,s) in enumerate(q):
            z=((t*.55*(.8+.4*s)+y)%1); X=80+x*1780; Y_=60+z*860; die=.30+.62*((i*37)%90)/90; slow=t>Q(c,2)-.2; keep=(i%4!=3) if slow else (i%19==0); a=1 if z<die or keep else 0; k.line([(X,Y_),(X+3,Y_-46)],OR,3,.75*a*g*ramp(t,.8))
        k.text("563",1130,330,130,INK,"s",ramp(t,Q(c,0)+7.4)); k.text("in an hour",1135,378,34,MUT,"m",ramp(t,Q(c,0)+7.6)); k.text("30",1420,880,150,RD,"s",ramp(t,Q(c,1)+2.0)*(1-ramp(t,Q(c,2)-.1,.5)),sh=True); k.text("412",1420,880,190,OR,"s",ramp(t,Q(c,2)+.3),sh=True)
    return [S("cold",cold,None,pre=1.4,post=1.4,gap=1.2),S("title",T_("ground"),"lightclock",(1.0,1.06,0,0),(.05,.2),pre=5.4,post=0),S("giant",giant,gap=1.0,post=1.6),S("habit",habit,gap=1.4,post=1.8),S("clock",clock,gap=1.2,post=2.0),S("muon",muon,gap=1.2,post=2.0),S("close",closing("What is so obvious to you","that you have never said it?",850),"lightclockb",(1.0,1.08,0,0),lambda t:.1+.42*ramp(t,.5,1.5),post=2.6)]
