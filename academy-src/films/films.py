"""Pictures of the nine Academy films. Every number is calculated here from the files of the site, or is a number of the lesson."""
from kit import *; import pandas as pd
R="/home/claude/stats-you-can-see/data/"; rng=np.random.default_rng
FILMS={}
def film(k,src):
    def d(f): FILMS[k]=(f,src); return f
    return d
def make(k): f,src=FILMS[k]; x=Film(k,f()); x.src=src; return x
def T_(k): return lambda K_,t,c:title(K_,t,c,F[k]["t"],F[k]["s"])
Q=lambda c,i:c.q[i]
def fig(k,x,y,s,c,a=1): k.dot(x,y-s*.62,s*.26,c,a); k.rect(x-s*.36,y-s*.28,s*.72,s*.62,c,a,s*.3)
# ------------------------------------------------------------------ 1
@film("eigenvectors",["The bikes are a made-up example. Countries: Our World in Data, 2022 (164 countries with income, energy and CO₂).","Shares of variation: principal component analysis of the logarithms, standardised. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    A=np.array([[.8,.1],[.2,.9]]); a=[np.array([90.,0])]; b=[np.array([0.,90])]
    for _ in range(31): a.append(A@a[-1]); b.append(A@b[-1])
    def bikes(k,t,c):
        k.text("Park",190,330,74,INK,"s",ramp(t,Q(c,0)+1.2),sh=True); k.text("Railway",1470,330,74,INK,"s",ramp(t,Q(c,0)+2.3),sh=True)
        k.text("90",190,470,130,OR,"s",ramp(t,Q(c,1)+.6),sh=True); k.text("0",1470,470,130,OR,"s",ramp(t,Q(c,1)+.6),sh=True)
        u=ramp(t,Q(c,2)+.8,1.1); y=300
        if u>0: k.arrow(420,y,420+980*u,y,BL,6,u,30); k.text("1 in 5, every day",910,y-28,40,BL,"b",u,"c",sh=True)
        u=ramp(t,Q(c,2)+4.0,1.1)
        if u>0: k.arrow(1400,y+90,1400-980*u,y+90,OR,6,u,30); k.text("1 in 10, every day",910,y+148,40,OR,"b",u,"c",sh=True)
        if t>Q(c,3)+1: k.rise("Where will they be in a month?",W/2,900,84,Q(c,3)+1.4,t,al="c",sh=True)
    def days(k,t,c):
        k.head("Bikes at the park",.3,t); x0,x1,y0,y1=190,1800,860,250; X=lambda d:x0+d/30*(x1-x0); Y=lambda v:y0-v/90*(y0-y1); g=ramp(t,.4)
        for v in(0,30,60,90): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8); k.text(str(v),x0-22,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,range(0,31,5),X,g,"days after Monday")
        n=1+ (0 if t<Q(c,0) else sum(t>Q(c,0)+s for s in(.9,3.2,4.4))); 
        s=ramp(t,Q(c,1),4.5)*28+min(3,sum(ramp(t,Q(c,0)+v,.6) for v in(.9,2.5,3.5))); P=[(X(d),Y(a[d][0])) for d in range(31)]
        k.part(P,(P and s/30)*1.0,OR,4,.55) if 0 else None
        for d in range(31):
            u=cl(s-d+.35 if d else 1); 
            if d and u>0: k.line([P[d-1],(P[d-1][0]+(P[d][0]-P[d-1][0])*min(1,u),P[d-1][1]+(P[d][1]-P[d-1][1])*min(1,u))],OR,4,.7)
            if u>=.9 or d==0: k.bead(*P[d],11,OR)
        for d,v,tt in((0,"90",.8),(1,"72",Q(c,0)+1.0),(2,"59",Q(c,0)+2.7),(3,"51",Q(c,0)+3.7)): k.text(v,P[d][0]+20,P[d][1]-14,46,INK,"s",ramp(t,tt)*(1-ramp(t,Q(c,1)+3)*.55))
        s2=ramp(t,Q(c,2)+.6,4.2)*30; B_=[(X(d),Y(b[d][0])) for d in range(31)]
        if s2>0:
            for d in range(31):
                u=cl(s2-d+.35 if d else 1)
                if d and u>0: k.line([B_[d-1],(B_[d-1][0]+(B_[d][0]-B_[d-1][0])*u,B_[d-1][1]+(B_[d][1]-B_[d-1][1])*u)],BL,4,.7)
                if u>=.9: k.bead(*B_[d],9,BL)
        u=ramp(t,Q(c,1)+3.4); k.text("30",x1-6,Y(30)-34,92,INK,"s",u,"r"); 
        k.text("all start at the park",X(3.2),Y(74),30,OR,"b",ramp(t,Q(c,2))); k.text("all start at the railway",X(3.2),Y(8),30,BL,"b",ramp(t,Q(c,2)+1.3))
        k.rise("The ending is in the rule.",x1,Y(66),82,Q(c,4)+2.6,t,OR,"i",al="r")
    PX=lambda v:(330+v[0]*8.6,930-v[1]*7.0)
    def plane(k,t,c):
        k.head("The rule moves the arrow",.3,t); g=ramp(t,.5); O_=PX((0,0))
        for v in range(0,91,15): k.line([PX((v,0)),PX((v,90))],LN,1.2,g*.55); k.line([PX((0,v)),PX((90,v))],LN,1.2,g*.55)
        k.line([O_,PX((94,0))],MUT,2.5,g); k.line([O_,PX((0,94))],MUT,2.5,g); k.text("bikes at the park",PX((92,0))[0]+12,PX((0,0))[1]+8,30,INK,"m",ramp(t,Q(c,0)+2.2)); k.text("bikes at the railway",O_[0]+18,PX((0,94))[1]+4,30,INK,"m",ramp(t,Q(c,0)+4.6))
        s=ramp(t,Q(c,1)+.8,1.3); 
        for q in(.1,1.0): s+=ramp(t,Q(c,2)+q,.8)
        s+=ramp(t,Q(c,3)-1.2,4.2)*14; d=int(s); v=a[d]+(a[d+1]-a[d])*(s-d)
        qv=ramp(t,Q(c,3)+.6,1); e=(94*.45,94*.9); k.line([O_,PX(e)],OR,3,qv*.8,[14,12])
        for i in range(min(d+1,8)): 
            if s>i: k.arrow(*O_,*PX(a[i]),BL,3,.34*(1-i/9),16)
        k.arrow(*O_,*PX(v),INK if qv<.5 else OR,9,ramp(t,Q(c,0)+.6),34); 
        x=1330; k.text("day",x,420,34,MUT,"m",g); k.text(str(round(s)) if s<15 else "15",x+70,420,60,INK,"s",g); k.text(f"{v[0]:.0f}",x,540,120,INK,"s",g); k.text("park",x+150,540,32,MUT,"m",g); k.text(f"{v[1]:.0f}",x,660,120,INK,"s",g); k.text("railway",x+150,660,32,MUT,"m",g)
        k.rise("It no longer turns.",x,810,76,Q(c,4)+.4,t,OR,"i")
    def formula(k,t,c):
        k.head("Eigenvector",.5,t,OR); u=ramp(t,Q(c,0)+2.6,1); k.tex("eig",620,440,190,u)
        P=((300,"the rule",INK,Q(c,1)+1.1),(455,"the arrow",OR,Q(c,1)+2.0),(815,"a number",BL,Q(c,1)+4),(965,"the same arrow",OR,Q(c,1)+4.6))
        k.text("A does to v what a plain number would do.",180,590,46,INK,"s",ramp(t,Q(c,1)+2.2)*(1-ramp(t,Q(c,3)-.4)))
        O_=(1500,700); g=ramp(t,.6); z=2.6
        for i in range(24):
            an=i*math.pi/12; v=np.array([math.cos(an),math.sin(an)]); w_=A@v; s=(math.sin(t*1.1)*.5+.5); p=v+(w_-v)*s; k.line([O_,(O_[0]+p[0]*330,O_[1]-p[1]*330)],LN,2,g)
        for d,col,tt,l in(((1,2),OR,Q(c,2),1.),((1,-1),BL,Q(c,3),.7)):
            v=np.array(d)/math.hypot(*d); f=1+(l-1)*(math.sin(t*1.1)*.5+.5); a_=ramp(t,tt); k.arrow(*O_,O_[0]+v[0]*330*f,O_[1]-v[1]*330*f,col,7,a_,28); k.arrow(*O_,O_[0]-v[0]*330*f,O_[1]+v[1]*330*f,col,7,a_*.5,28)
        k.tex("l1",300,730,84,ramp(t,Q(c,2)+1.6),"l"); k.text("no bike is lost",300,820,32,MUT,"m",ramp(t,Q(c,2)+2.4)); k.tex("l07",680,730,84,ramp(t,Q(c,3)+1.7),"l"); k.text("30% smaller every day",680,820,32,MUT,"m",ramp(t,Q(c,4)+.6))
        k.tex("decay",640,925,54,ramp(t,Q(c,4)+2)*.95)
    d=pd.read_csv(R+"episode-1/countries_2022.csv"); co=[x for x in d.columns if x in("gdp_per_person","energy_per_person_kwh","co2_per_person")] ; 
    cc=[x for x in d.columns if "gdp" in x or "income" in x][:1]+[x for x in d.columns if "energy" in x][:1]+[x for x in d.columns if "co2" in x and "person" in x][:1]; Z=d[cc].dropna(); Z=Z[(Z>0).all(axis=1)]; Z=np.log(Z); Z=((Z-Z.mean())/Z.std()).to_numpy(); ev,V=np.linalg.eigh(np.cov(Z.T)); print("countries",len(Z),"share",round(ev[-1]/ev.sum(),3)); v1=V[:,-1]*np.sign(V[:,-1].sum())
    def cloud(k,t,c):
        k.head("164 countries, three measurements",.4,t); u=ramp(t,Q(c,2)-.3,3.2); th=.25+t*.10*(1-u)+u*1.15; ph=.35*(1-u)+.0*u
        # turn towards a view across the long axis
        z=np.array([0,0,1.]); e1=v1; e2=np.cross(z,e1); e2/=np.linalg.norm(e2); e3=np.cross(e1,e2)
        r=lambda th,ph:np.array([[math.cos(th),math.sin(th),0],[-math.sin(th)*math.sin(ph),math.cos(th)*math.sin(ph),math.cos(ph)]])
        A0=r(.25+t*.10,.42); B0=np.stack([e1,e3]); M=A0*(1-u)+B0*u; M[0]/=np.linalg.norm(M[0]); M[1]-=M[0]*(M[1]@M[0]); M[1]/=np.linalg.norm(M[1]); sc=175+u*25; cx,cy=W/2,580
        g=ramp(t,Q(c,1)-.6)
        for i,n in enumerate(("income","energy","CO₂")):
            q=M[:,i]*sc*1.95; k.line([(cx,cy),(cx+q[0],cy-q[1])],MUT,2,g*(1-u*.8)); k.text(n,cx+q[0]*1.08,cy-q[1]*1.08,32,INK,"m",ramp(t,Q(c,1)+1.7+.8*i)*(1-u),"c")
        ln=ramp(t,Q(c,3)-.2,1.2); k.line([(cx-e1@M[0]*sc*4*ln,cy+e1@M[1]*sc*4*ln),(cx+e1@M[0]*sc*4*ln,cy-e1@M[1]*sc*4*ln)],OR,4,ln)
        for i,p in enumerate(Z): q=M@p*sc; k.bead(cx+q[0],cy-q[1],7.5,BL,ramp(t,Q(c,1)-.3+i*.012,.5)*.95)
        k.text("96%",1500,380,170,OR,"s",ramp(t,Q(c,3)+2.4)); k.text("of the variation lies along this line",1500,440,30,INK,"m",ramp(t,Q(c,3)+3),"l" if 0 else "c"); k.cap("Our World in Data, 2022. Logarithms, standardised.",ramp(t,2))
    return [S("cold",pl="needles",mv=(1.0,1.07,0,0),pre=1.4,post=1.4,gap=.9),S("title",T_("eigenvectors"),"bikes",(1.02,1.07,20,0),(.1,.35),pre=5.2,post=0),S("bikes",bikes,"bikes",(1.06,1.10,30,0),(.35,.62)),S("days",days,gaps={2:.7,4:.6}),S("plane",plane),S("formula",formula),S("cloud",cloud,gap=.55),S("close",closing("Look for the ones","that do not turn."),"needles",(1.09,1.02,0,0),lambda t:.15+.42*ramp(t,3.2,1.5),post=2.4)]
# ------------------------------------------------------------------ 2
@film("survival",["Trial of 6-mercaptopurine: Freireich et al., Blood, 1963; Gehan, Biometrika, 1965. 42 patients, data from the R package MASS.","Expected relapses and probability: log-rank test. The light bulbs are a made-up example. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    B_=[(2,1),(3,1),(5,1),(6,1),(8,1),(9,1),(12,0),(12,0),(12,0),(12,0)]
    def lamp(k,x,y,s,on,a=1):
        if on: 
            for r,q in((s*3.1,.05),(s*2.2,.08),(s*1.5,.15)): k.dot(x,y,r,OR,q*a)
        k.dot(x,y,s,OR if on else (.23,.22,.21),a); k.rect(x-s*.42,y+s*.75,s*.84,s*.6,MUT,a*.9,4)
    def bars(k,t,c):
        k.head("How long does a bulb last?",.3,t); x0=330; X=lambda m:x0+m*112; y=lambda i:262+i*63; g=ramp(t,.4)
        now=0.; steps=[(2,Q(c,0)+.6),(3,Q(c,0)+3.0),(5,Q(c,0)+4.0),(6,Q(c,0)+4.8),(8,Q(c,0)+5.5),(9,Q(c,0)+6.3),(12,Q(c,1)+.3)]; pm,pt=0,.6
        for m,tt in steps: now+= (m-pm)*ramp(t,min(tt-.35,tt),.6); pm=m
        lo=ramp(t,Q(c,3)-.2)*(1-ramp(t,Q(c,4)+1.2)); sel=ramp(t,Q(c,4)+1.6)
        for i,(m,d) in enumerate(B_):
            L=min(now,m); on=now<m or not d; q=1-(lo*.75 if not d else sel*.6); k.rect(X(0),y(i)-7,L*112,14,OR if not d and now>=12 else BL,g*q,7); lamp(k,x0-70,y(i)-4,17,on,g*q)
            if d and now>=m: k.bead(X(m),y(i),12,RD,q); k.text(str(m),X(m)+30,y(i)+13,40,INK,"s",q)
            if not d and now>=11.9: k.arrow(X(12),y(i),X(12)+52+14*math.sin(t*2+i),y(i),OR,5,q,20)
        axis(k,x0,X(12)+90,900,range(0,13,2),X,g,"months")
        k.line([(X(now),225),(X(now),900)],INK,2,.35*g*(1-ramp(t,Q(c,1)+2)))
        k.text("5.5 months",X(5.5)+16,222,70,INK,"s",ramp(t,Q(c,3)+3.2)); k.line([(X(5.5),235),(X(5.5),900)],INK,2.5,ramp(t,Q(c,3)+3)*.8,[10,10]); k.line([(X(5.5)+4,202),(X(5.5)+300,202)],RD,6,ramp(t,Q(c,4)+3.2))
    S_=[(0,1),(2,.9),(3,.8),(5,.7),(6,.6),(8,.5),(9,.4)]
    def stair(k,t,c):
        k.head("Who gets through this month?",Q(c,1)+3.2,t); x0,x1,y0,y1=190,1790,850,250; X=lambda m:x0+m/12*(x1-x0); Y=lambda v:y0-v*(y0-y1); g=ramp(t,Q(c,1)-.2)
        e=1-ramp(t,Q(c,1)-.2)
        if e>0:
            for m in range(12): u=ramp(t,Q(c,0)+2.0+m*.42,.4); lamp(k,370+m*108,520,26,True,e*(.25+.75*u)); k.text("JFMAMJJASOND"[m],370+m*108,625,44,INK,"s",u*e,"c")
            k.text("at least twelve months",W/2,350,84,OR,"i",ramp(t,Q(c,0)+.2)*e,"c")
        for v in(0,.25,.5,.75,1): k.line([(x0,Y(v)),(x1,Y(v))],LN if v!=.5 else MUT,1.5,g*.8); k.text(f"{v:.0%}",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,range(0,13,2),X,g,"months"); tt=[0,Q(c,2)+.8,Q(c,2)+3.4]+[Q(c,3)+.9+.75*i for i in range(4)]; P=[(X(0),Y(1))]; 
        for i in range(1,7):
            u=ramp(t,tt[i],.6)
            if u>0: P+=[(X(S_[i][0]),P[-1][1]),(X(S_[i][0]),P[-1][1]+(Y(S_[i][1])-P[-1][1])*u)]
            z=(1-ramp(t,tt[i]+2.4,.6)); n=11-i; k.text(f"{n-1} of {n}",X(S_[i][0])+18,Y(S_[i-1][1])-16,48,OR,"s",u*(z if i>2 else 1-ramp(t,Q(c,3)+.6,.6)))
        if t>tt[6]+.6: P.append((X(9)+(X(12)-X(9))*ramp(t,tt[6]+.6,1),P[-1][1]))
        elif g>0: P.append((min(X(12),P[-1][0]+70*g),P[-1][1]))
        k.line(P,OR,7,g); u=ramp(t,Q(c,4)+.8); k.dot(X(8),Y(.5),15*u,INK); k.line([(X(8),Y(.5)),(X(8),y0)],INK,2.5,u,[10,10]); k.text("month 8",X(8)+34,Y(.5)-24,76,INK,"s",u); k.line([(X(5.5),y0),(X(5.5),Y(.12))],RD,3,ramp(t,Q(c,4)+2.6),[6,9]); k.text("5.5",X(5.5)-14,Y(.12)-14,48,RD,"s",ramp(t,Q(c,4)+2.6),"r")
    def form(k,t,c):
        k.head("The Kaplan–Meier curve",.4,t,OR); k.tex("km",W/2,520,250,ramp(t,Q(c,0)+1.4,1)); k.text("d: events at this moment",W/2-60,760,42,OR,"m",ramp(t,Q(c,0)+4),"r"); k.text("n: people still being watched",W/2+60,760,42,BL,"m",ramp(t,Q(c,0)+4.8)); k.text("Whoever leaves early counts in n until then.",W/2,890,56,INK,"i",ramp(t,Q(c,1)+1),"c")
    d=pd.read_csv(R+"academy/remission.csv")
    def ward(k,t,c):
        k.text("6-mercaptopurine",110,250,86,INK,"s",ramp(t,Q(c,0)+1.4),sh=True); 
        for s,(nm,x,col) in enumerate((("placebo",250,BL),("drug",1100,OR))):
            g=d[d.treatment==("placebo" if s==0 else "6-MP")].sort_values("weeks"); u=ramp(t,Q(c,1)+2.6+s*.8); k.text(nm,x,400,54,col,"s",u,sh=True)
            for i in range(21): 
                op=s==1 and i>=9; z=ramp(t,Q(c,2)+(4 if s else 1)+i*.05,.5); xx,yy=x+20+i%7*78,480+i//7*105; fig(k,xx,yy,56,col,u*(1 if not z else (1 if op else 1-.72*z)))
                if op: k.ring(xx,yy-14,36,INK,2.5,z)
        k.text("21 of 21 returned",250,810,44,INK,"m",ramp(t,Q(c,2)+2),sh=True); k.text("12 still well when last seen",1100,810,44,OR,"b",ramp(t,Q(c,2)+5),sh=True)
    def km(g):
        s,o=1.,[(0,1.)]
        for w in sorted(set(g.weeks[g.ended==1])): s*=1-((g.weeks==w)&(g.ended==1)).sum()/(g.weeks>=w).sum(); o.append((w,s))
        return o,g.weeks.max()
    def trial(k,t,c):
        k.head("Still well",.4,t); x0,x1,y0,y1=190,1790,850,250; X=lambda m:x0+m/36*(x1-x0); Y=lambda v:y0-v*(y0-y1); g=ramp(t,.4)
        for v in(0,.25,.5,.75,1): k.line([(x0,Y(v)),(x1,Y(v))],LN if v!=.5 else MUT,1.5,g*.8); k.text(f"{v:.0%}",x0-20,Y(v)+9,26,MUT,"m",g,"r")
        axis(k,x0,x1,y0,range(0,37,6),X,g,"weeks after the illness had gone back")
        for nm,col,tt in(("placebo",BL,Q(c,0)+3.6),("6-MP",OR,Q(c,0)+4.4)):
            o,mx=km(d[d.treatment==nm]); P=[(X(0),Y(1))]
            for (w,s),(_,s0) in zip(o[1:],o): P+=[(X(w),Y(s0)),(X(w),Y(s))]
            P.append((X(mx),Y(o[-1][1]))); k.part(P,ramp(t,tt,3.4),col,7)
        k.text("with the drug",X(26),Y(.52),50,OR,"s",ramp(t,Q(c,0)+7)); k.text("placebo",X(11.5),Y(.33),50,BL,"s",ramp(t,Q(c,0)+6.5))
        for w,col,tt in((8,BL,Q(c,1)+1.4),(23,OR,Q(c,1)+3.8)): u=ramp(t,tt); k.line([(X(w),Y(.5)),(X(w),y0)],col,3,u,[9,9]); k.dot(X(w),Y(.5),12*u,INK); k.text(f"week {w}",X(w)+16,y0-24,46,INK,"s",u)
        u=ramp(t,Q(c,2)+1.2); k.rect(1180,205,640,215,(.05,.05,.05),u*.9,14); k.text("relapses with the drug",1215,250,28,MUT,"m",u); k.text("19",1215,370,120,INK,"s",u); k.text("expected",1335,370,30,MUT,"m",u); v=ramp(t,Q(c,2)+4); k.text("9",1530,370,120,OR,"s",v); k.text("seen",1600,370,30,MUT,"m",v); k.cap("Log-rank test: p = 0.00004",ramp(t,Q(c,3)+.5))
    def warn(k,t,c):
        k.head("Leaving must not be a message.",Q(c,0)+1.4,t); 
        for i in range(40):
            x,y=300+i%10*145,370+i//10*140; bad=(i*7)%40<11; a=1-ramp(t,Q(c,1)+.8+(i*7%40)*.12,.8) if bad else 1; fig(k,x,y-40*(1-a),66,RD if bad and t>Q(c,1) else BL,ramp(t,.4+i*.02)*a)
        k.text("Those who stay look healthier than those who began.",W/2,970,46,INK,"i",ramp(t,Q(c,1)+3),"c")
    return [S("cold",pl="bulbs",mv=(1.0,1.05,0,0),pre=1.3,post=1.2,gap=.6),S("title",T_("survival"),"bulbs",(1.05,1.09,0,0),(0,.3),pre=5.2,post=0),S("bulbs",bars),S("stairs",stair,gaps={1:.4}),S("formula",form,post=1.4),S("ward",ward,"ward",(1.0,1.06,0,0),(0,.5)),S("trial",trial,gap=.6),S("warning",warn),S("close",closing("What has not ended yet","also has something to say."),"bulbs4",(1.0,1.06,0,0),lambda t:.1+.3*ramp(t,5.5,1.5),post=2.4)]
# ------------------------------------------------------------------ 3
@film("causal-graphs",["The helicopter numbers are invented. Birth weight paradox: Hernández-Díaz, Schisterman and Hernán, American Journal of Epidemiology, 2006.","The cloud of babies is a simulation of two unrelated causes. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    def cold(k,t,c):
        k.text("24",100,850,230,OR,"s",ramp(t,Q(c,1)+2),sh=True); k.text("of 100 die,",108,915,34,INK,"b",ramp(t,Q(c,1)+2.4),sh=True); k.text("7",430,850,230,BL,"s",ramp(t,Q(c,1)+5.4),sh=True); k.text("of 100 die,",438,915,34,INK,"b",ramp(t,Q(c,1)+5.6),sh=True); k.text("by helicopter",108,960,34,OR,"b",ramp(t,Q(c,1)+2.4),sh=True); k.text("by road",438,960,34,BL,"b",ramp(t,Q(c,1)+5.6),sh=True)
    G=[("severe",400,120,100,40),("mild",100,2,900,27)]
    def table(k,t,c):
        z=ramp(t,Q(c,1)+1.6,1.2); f=ramp(t,Q(c,6)-.2,.8); g=ramp(t,.4)*(1-f)
        k.head("By air and by road",.3,t,end=Q(c,1)+1.2); k.head("How badly were they hurt?",Q(c,1)+1.7,t,end=Q(c,5)+1.6); k.head("It flies to the worst accidents.",Q(c,5)+2.4,t,OR,end=Q(c,6)-.3)
        # one dot = 5 people
        for s,(nm,col,x0,ncol) in enumerate((("by air, 500",OR,200,10),("by road, 1,000",BL,1010,20))):
            k.text(nm,x0,250,40,col,"b",g); n=100 if s==0 else 200; sev=80 if s==0 else 20; dy=[24,8]; 
            dead=set(range(24))|{80} if s==0 else set(range(8))|set(range(20,25))
            sp=33
            for i in range(n):
                a=(x0+12+i%ncol*sp*(1 if s else 1),300+i//ncol*sp); sv=i<sev; j=i if sv else i-sev; b=(x0+12+j%ncol*sp,(330 if sv else (640 if s==0 else 480))+j//ncol*sp); 
                x,y=a[0]+(b[0]-a[0])*z,a[1]+(b[1]-a[1])*z; u=ramp(t,.6+s*1.2+i*.004,.5)*g; k.dot(x,y,11,RD if i in dead else mix(col,(0,0,0),0 if sv or z<.01 else .35*z),u)
            k.text("severe",x0,304,28,INK,"m",z*g); k.text("mild",x0,(614 if s==0 else 454),28,INK,"m",z*g)
            tt=Q(c,2)+(1.2 if s==0 else 3.4); k.text(("30%" if s==0 else "40%"),x0+ncol*sp+34,400,86,col,"s",ramp(t,tt)*g); tt=Q(c,3)+(1.0 if s==0 else 2.6); k.text(("2%" if s==0 else "3%"),x0+ncol*sp+34,(720 if s==0 else 560),86,col,"s",ramp(t,tt)*g)
            k.text(("24%" if s==0 else "7%"),x0,(960 if s==0 else 960),76,INK,"s",ramp(t,Q(c,4)+2.4)*g); k.text("die in total",x0+150,958,30,MUT,"m",ramp(t,Q(c,4)+2.6)*g)
        if f>0:
            k.rise("If everybody had the same mixture of injuries",W/2,330,70,Q(c,6)+.3,t,al="c"); 
            for i,(v,nm,col) in enumerate(((11.3,"by air",OR),(15.3,"by road",BL))): u=out((t-Q(c,6)-1.2-i*.6)/1.1); w=v*78*u; k.rect(360,430+i*170,w,110,col,1,8); k.text(nm,335,500+i*170,38,col,"b",u,"r"); k.text(f"{v}% die",380+w,510+i*170,76,INK,"s",u)
            k.rise("4 of 100 saved",W/2,900,110,Q(c,6)+4,t,OR,"i",al="c")
    def ward(k,t,c): k.rise("Always hold it constant?",110,250,100,Q(c,0)+2.6,t,sh=True,end=Q(c,2)-.4); k.rise("Does smoking protect them?",110,250,100,Q(c,3)+5.2,t,OR,"i",sh=True)
    r=rng(3); XX=r.normal(size=520); YY=r.normal(size=520); sel=XX+YY>1.15
    def babies(k,t,c):
        k.head("Two reasons for a very light baby",.3,t); cx,cy=760,610; u=ramp(t,Q(c,2),1.2); g=ramp(t,.6)
        k.line([(cx-470,cy+330),(cx+470,cy+330)],MUT,2.5,g); k.line([(cx-470,cy+330),(cx-470,cy-330)],MUT,2.5,g); k.text("smoking",cx+470,cy+378,34,OR,"b",ramp(t,Q(c,0)+2.6),"r"); k.text("birth defect",cx-470,cy-350,34,BL,"b",ramp(t,Q(c,0)+4.4))
        sg=ramp(t,Q(c,1)-.4,1)
        for x,y,q in zip(XX,YY,sel):
            px,py=cx+x*150,cy-y*105
            if abs(x)<3 and abs(y)<3: k.dot(px,py,7,mix(MUT,RD,sg if q else 0),g*(.9 if q else .9-.68*u))
        ln=ramp(t,Q(c,2)+1.6,1.4); b=np.polyfit(XX[sel],YY[sel],1); X_=(-.6,2.6); P=[(cx+x*150,cy-(b[0]*x+b[1])*105) for x in X_]; k.part(P,ln,INK,6)
        x=1330; k.text("the very light babies",x,430,36,RD,"b",ramp(t,Q(c,1)-.2)); k.rise("If one reason is there,",x,540,62,Q(c,1)+.4,t); k.rise("the other is less likely.",x,615,62,Q(c,1)+1.6,t); k.text("In all babies: no link.",x,790,44,MUT,"i",ramp(t,Q(c,2)+3.8)); k.text("In the light ones: a false one.",x,850,44,OR,"i",ramp(t,Q(c,2)+4.8))
    def tri(k,kind,cx,cy,s,a,u=1.,z=0.,lab=("X","Z","Y")):
        P=dict(X=(cx-s,cy+s*.62),Y=(cx+s,cy+s*.62),Z=(cx,cy-s*.62)); E=dict(fork=("ZX","ZY"),pipe=("XZ","ZY"),collider=("XZ","YZ"))[kind]; rr=s*.3
        for e in E: p,q=P[e[0]],P[e[1]]; d=math.dist(p,q); ux,uy=(q[0]-p[0])/d,(q[1]-p[1])/d; st=(p[0]+ux*rr*1.15,p[1]+uy*rr*1.15); en=(q[0]-ux*rr*1.25,q[1]-uy*rr*1.25); k.arrow(*st,st[0]+(en[0]-st[0])*u,st[1]+(en[1]-st[1])*u,INK,6,a,26)
        for n,l in zip("XZY",lab): col=OR if n=="Z" else BL; x,y=P[n]; k.dot(x,y,rr,mix(BG,col,.22),a); k.ring(x,y,rr,col,4,a); k.text(l,x,y+rr*.32,rr*.95,col,"i",a,"c")
        if z>0 : k.rect(P["Z"][0]-rr*1.28,P["Z"][1]-rr*1.28,rr*2.56,rr*2.56,INK,a*z,8,4)
        return P
    def shapes(k,t,c):
        k.head("Three dots, three shapes",.3,t)
        for i,(n,h,l1,l2) in enumerate((("fork","Fork","Z causes both.","Hold it constant."),("pipe","Pipe","Z lies on the way.","Leave it alone."),("collider","Collider","Both cause Z.","Leave it alone."))):
            cx=360+i*600; tt=Q(c,i+1); a=ramp(t,.8+.3*i)*(.35+.65*ramp(t,tt-.2)); P=tri(k,n,cx,460,180,a,ramp(t,tt,1),ramp(t,tt+2.4)); k.text(h,cx,730,72,INK,"s",ramp(t,tt),"c"); k.text(l1,cx,800,36,MUT,"m",ramp(t,tt+.8),"c"); k.text(l2,cx,856,38,OR if i==0 else RD,"b",ramp(t,tt+2.4),"c")
            if i==1: k.line([(P["Z"][0]-34,P["Z"][1]-34),(P["Z"][0]+34,P["Z"][1]+34)],RD,7,ramp(t,tt+3))
            if i==2: u=ramp(t,tt+3.4,1); k.line([(P["X"][0]+62,P["X"][1]),(P["X"][0]+62+(P["Y"][0]-P["X"][0]-124)*u,P["Y"][1])],RD,6,u,[16,12])
    def same(k,t,c):
        k.head("One table",.3,t); T=[("","X","Y","Z"),("X","1","0.50","0.50"),("Y","0.50","1","0.50"),("Z","0.50","0.50","1")]; x0,y0=190,350; g=ramp(t,.5)
        for i,rw in enumerate(T):
            for j,v in enumerate(rw): k.text(v,x0+60+j*165,y0+i*110,56 if i and j else 50,INK if i and j else BL,"s" if i and j else "i",g,"c")
            if i: k.line([(x0-20,y0+i*110-72),(x0+640,y0+i*110-72)],LN,2,g)
        k.text("how strongly each pair goes together",x0-10,y0+420,30,MUT,"m",g)
        ph=(t-Q(c,0)-1.2)/2.1; 
        for i,n in enumerate(("fork","pipe","collider")): 
            a=ramp(ph,i-.1,.25)*(1-ramp(ph,i+.9,.25) if i<2 else 1); u=ramp(ph,i,.4)
            if a>0:
                P=tri(k,n,1370,520,250,a,u); rr=75; k.arrow(P["X"][0]+rr*1.2,P["X"][1],P["X"][0]+rr*1.2+(P["Y"][0]-P["X"][0]-rr*2.45)*u,P["Y"][1],INK,6,a,26); k.text(["Fork","Pipe","Collider"][i],1370,850,64,INK,"s",a,"c")
        k.rise("The numbers do not know the arrows.",190,930,60,Q(c,1)+.8,t,OR,"i")
    return [S("cold",cold,"heli",(1.0,1.055,0,0),(.0,.25),pre=1.2,post=1.2,gap=.6),S("title",T_("causal-graphs"),"heli",(1.06,1.10,0,0),(.1,.35),pre=5.2,post=0),S("table",table,gap=.55),S("ward",ward,"incubator",(1.0,1.06,0,0),(0,.35),gap=.6),S("babies",babies),S("shapes",shapes,gap=.8),S("same",same),S("close",closing("The data did not change.","Your story did.",470,1),"pen",(1.0,1.07,0,0),lambda t:.05+.6*ramp(t,3.4,1.2),post=2.6)]
# ------------------------------------------------------------------ 4
@film("sql",["The shop is a made-up example. Countries: Gapminder, 142 countries, every fifth year from 1952 to 2007.","China and Mongolia: people in 2007. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    CO=dict(Maya=OR,Omar=BL,Lin=GR)
    def card(k,x,y,n,v,a,w=330,h=96): k.rect(x,y,w,h,(.10,.10,.10),a,12); k.rect(x,y,9,h,CO[n],a,4); k.text(n,x+34,y+h*.64,46,INK,"s",a); k.text(v,x+w-24,y+h*.64,42,CO[n],"s",a,"r")
    Oy=[300,450,600]; Py=[270,385,535,665]; Pn=["Maya","Maya","Omar","Lin"]
    def join(k,t,c):
        sh=ramp(t,Q(c,3)-.4,1); xl=190; xr=1400-560*sh; g=1
        k.head("Orders and payments",.3,t,end=Q(c,5)-.2); k.head("A join does not look things up. It pairs.",Q(c,5)+.1,t,OR)
        k.text("orders",xl,240,32,MUT,"m",ramp(t,Q(c,0))); k.text("payments",xr,240-22*0,32,MUT,"m",ramp(t,Q(c,1)))
        for i,n in enumerate(CO): card(k,xl,Oy[i],n,"€100",ramp(t,Q(c,0)+1.3+.6*i))
        for i,n in enumerate(Pn): card(k,xr,Py[i],n,"€50" if i<2 else "€100",ramp(t,Q(c,1)+(1.4+.5*i if i<2 else 3.0+.3*i)),300)
        k.text("key: the name",(xl+330+xr)/2,250,32,INK,"b",ramp(t,Q(c,2)+2.2)*(1-ramp(t,Q(c,3)+1)),"c")
        rows=[(0,0),(0,1),(1,2),(2,3)]
        for i,(a,b) in enumerate(rows):
            u=ramp(t,Q(c,3)+.6+.55*i,.8); x0,x1=xl+340,xr-10; P=[(x0+(x1-x0)*v,Oy[a]+48+(Py[b]+48-Oy[a]-48)*(v*v*(3-2*v))) for v in np.linspace(0,1,30)]; k.part(P,u,CO[Pn[b]],5,.95 if u else 0)
            z=ramp(t,Q(c,3)+2.6+.55*i,.7); X0=1290; card(k,X0-60*(1-z),Py[i] if 0 else 300+i*112,Pn[b],"€100",z,440)
        k.text("the list",1290,250,32,MUT,"m",ramp(t,Q(c,3)+2.4)); v=ramp(t,Q(c,3)+7); k.line([(1290,765),(1730,765)],INK,2.5,v); k.text("€400",1706,850,92,RD,"s",v,"r"); k.text("sum",1310,845,36,MUT,"m",v)
        w=ramp(t,Q(c,3)+4.6)*(1-ramp(t,Q(c,4)+3)); k.rect(1278,290,464,226,RD,w,14,4)
    def form(k,t,c):
        k.head("How many lines?",.3,t); k.tex("rows",560,360,170,ramp(t,Q(c,0)+1)); 
        u=ramp(t,Q(c,1)-.3); n=[(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)]
        for i in range(2): k.rect(1130,270+i*170,150,70,OR,u,10); 
        for j in range(3): k.rect(1610,230+j*120,150,70,BL,u,10)
        for q,(i,j) in enumerate(n): k.part([(1290,305+i*170),(1600,265+j*120)],ramp(t,Q(c,1)+1+.3*q,.6),INK,3,.9)
        k.text("2 × 3 = 6",1445,640,84,INK,"s",ramp(t,Q(c,1)+2.6),"c")
        # vanishing and doubling
        v=ramp(t,Q(c,2)-.3); 
        for i,(nm,f) in enumerate((("Maya",2),("Omar",0),("Lin",1))):
            y=560+i*120; a=v*(1-.8*ramp(t,Q(c,2)+1.8) if f==0 else 1); k.rect(190,y,230,80,(.10,.10,.10),a,10); k.rect(190,y,9,80,CO[nm],a,4); k.text(nm,225,y+54,42,INK,"s",a); k.text(f"{f} payment{'s' if f!=1 else ''}",440,y+52,30,MUT,"m",a)
            if f==0: k.line([(180,y+40),(430,y+40)],RD,5,ramp(t,Q(c,2)+1.8))
        z=ramp(t,Q(c,3)-.2)
        for i,nm in enumerate(("Maya","Maya","Lin")): y=560+i*120; k.rect(830,y,230,80,(.10,.10,.10),z,10); k.rect(830,y,9,80,CO[nm],z,4); k.text(nm,865,y+54,42,INK,"s",z)
        k.arrow(690,720,800,720,MUT,5,z); k.rise("3 orders, 3 lines. Still wrong.",1130,790,58,Q(c,3)+2.4,t,RD,"i")
    LQ=[("SELECT","continent, AVG(life_expectancy)",3),("FROM","life",0),("WHERE","year = 2007",1),("GROUP BY","continent",2)]
    g7=pd.read_csv(R+"python/gapminder.csv"); d7=g7[g7.year==2007]; me=d7.groupby("continent").life_expectancy.mean().sort_values(ascending=False)
    def query(k,t,c):
        k.head("Describe the answer",.3,t); g=ramp(t,.6); k.rect(180,230,1010,470,(.075,.08,.09),g,18); off=[.2,2.0,4.4,6.4]
        for i,(a,b,q) in enumerate(LQ): u=ramp(t,Q(c,1)+[.0,1.3,3.7,5.4][q]); y=320+i*105; k.text(a,230,y,42,BL,"b",u); k.text(b,480,y,42,INK,"m",u)
        for i,(n,v) in enumerate(me.items()): u=out((t-Q(c,1)-6.8-.15*i)/.9); y=290+i*92; k.text(n,1240,y,38,INK,"m",u); k.rect(1430,y-30,v*3.6*u,38,OR,u,6); k.text(f"{v:.1f}",1440+v*3.6*u,y+2,40,INK,"s",u)
        k.rise("How to find it is the machine’s business.",180,850,70,Q(c,2)+.8,t,OR,"i")
    A=d7[d7.continent=="Asia"].sort_values("population",ascending=False); am=A.life_expectancy.mean(); aw=(A.life_expectancy*A.population).sum()/A.population.sum(); print("Asia",round(am,1),round(aw,1),len(A))
    def weights(k,t,c):
        k.head("What is one row?",.3,t); u=ramp(t,Q(c,2)-.1,2); x0,x1,y0=190,1790,760; X=lambda v:x0+(v-42)/(86-42)*(x1-x0); axis(k,x0,x1,y0,range(45,86,5),X,ramp(t,.6),"life expectancy in 2007, years. Each circle is a country in Asia")
        rr=rng(4).uniform(-1,1,len(A))
        for i,(_,q) in enumerate(A.iterrows()):
            r=15+(max(4,math.sqrt(q.population/1.3187e9)*120)-15)*u; y=520+rr[i]*170*(1-.45*u if q.population>2e8 else 1); y=min(y,y0-r-6) if u>.02 else y; hot=q.country in("China","Mongolia"); k.dot(X(q.life_expectancy),y,r,OR if hot else BL,ramp(t,.9+.02*i)*(.9 if hot else .42 if u>.3 else .7)); 
            if hot: k.text(q.country,X(q.life_expectancy),y-r-14 if r<100 else y+12,36,INK if r<100 else (.08,.07,.05),"b",ramp(t,Q(c,1)+.4),"c")
        for v,tt,col,l,yy in((am,Q(c,1)+5.6,INK,"mean of the countries",262),(aw,Q(c,2)+2.2,OR,"mean of the people",330)): a=ramp(t,tt); k.line([(X(v),yy+10),(X(v),y0)],col,3.5,a,[12,9]); s=-1 if col==OR else 1; k.text(f"{v:.1f}",X(v)+18*s,yy+18,70,col,"s",a,"l" if s>0 else "r"); k.text(l,X(v)+(160 if s>0 else -160),yy+14,30,col,"m",a,"l" if s>0 else "r")
    W_=g7.pivot(index="country",columns="year",values="life_expectancy"); yr=list(W_.columns); fall=int((W_[2002]<W_[1997]).sum()); up=int((W_[2007]>W_[1952]).sum()); print("fell",fall,"up",up)
    def lines(k,t,c):
        k.head("142 countries",.3,t); x0,x1,y0,y1=190,1790,870,240; X=lambda v:x0+(v-1952)/55*(x1-x0); Y=lambda v:y0-(v-23)/(84-23)*(y0-y1); g=ramp(t,.4); axis(k,x0,x1,y0,range(1952,2008,10),X,g)
        for v in(30,50,70): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.3,g*.7); k.text(str(v),x0-18,Y(v)+9,26,MUT,"m",g,"r")
        k.text("life expectancy, years",x0,y1-12,26,MUT,"m",g); u=ramp(t,.9,4.2); e=ramp(t,Q(c,0)+5)*(1-ramp(t,Q(c,1)-.3)); f=ramp(t,Q(c,1)+2.6)
        for i,(n,r_) in enumerate(W_.iterrows()):
            P=[(X(y),Y(r_[y])) for y in yr]; dn=r_[2002]<r_[1997]; bad=r_[2007]<r_[1952]; k.part(P,u,BL,2,(.42-.3*f)*(1-.72*e))
            if e>0: k.line([P[0],P[-1]],RD if bad else OR,2.4,e*(1 if bad else .55))
            if f>0 and dn: k.line(P[9-0-0:11] if 0 else [P[yr.index(1997)],P[yr.index(2002)]],RD,5,f); k.dot(*P[yr.index(2002)],6,RD,f)
        k.text(f"{up} of 142 went up",x1,980 if 0 else 200,64,OR,"i",e,"r"); k.text(f"{fall} countries fell",x1,200,76,RD,"s",ramp(t,Q(c,1)+4.4),"r")
    def shop(k,t,c): 
        k.rise("Add up. Then join.",110,250,100,Q(c,0)+2.4,t,sh=True,end=Q(c,1)-.4); closing("Before you add anything up,","ask what one row is.",470)(k,t,c)
    return [S("cold",pl="counter",mv=(1.0,1.05,0,0),pre=1.3,post=1.5,gap=.8),S("title",T_("sql"),"counter",(1.12,1.16,-120,0),(.1,.35),pre=5.2,post=0),S("join",join,gap=.65),S("formula",form),S("query",query),S("weights",weights),S("lines",lines,gap=.6),S("close",shop,"counter",(1.03,1.09,0,0),lambda t:.15+.45*ramp(t,5.6,1.5),post=2.4)]
# ------------------------------------------------------------------ 5
@film("attention",["The arrows are chosen by hand for this film. In a real model they have hundreds of numbers and are learned.","Attention: Vaswani et al., 2017. On what the shares explain: Jain and Wallace, 2019; Wiegreffe and Pinter, 2019. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    WO=[("Maya",.7,1.7),("bathed",-.9,.9),("the",-1.2,-.5),("dog",1.9,.15),("because",-1.4,.2),("it",.35,-.3),("was",-.8,-1.1),("muddy",.8,-1.5)]; q=(1.6,-.3); sc=np.array([(q[0]*a+q[1]*b)*.55 for _,a,b in WO]); p=np.exp(sc)/np.exp(sc).sum(); print("attention",dict(zip([w[0] for w in WO],p.round(3))))
    def row(k,y,z,a,t0,t,col=lambda i:INK,gap=26,f="s"):
        ws=[k.wd(w[0],z,f) for w in WO]; x=W/2-(sum(ws)+gap*7)/2; X=[]
        for i,w in enumerate(WO): k.text(w[0],x,y,z,col(i),f,a*ramp(t,t0+.24*i),sh=True); X.append(x+ws[i]/2); x+=ws[i]+gap
        return X
    def cold(k,t,c):
        h=ramp(t,Q(c,2)+2.6); row(k,270,96,1,Q(c,0)+.1,t,lambda i:OR if (i==5 and t>Q(c,1)+1.6) or (i==3 and h>.3) else INK)
    def word(k,t,c):
        a=ramp(t,Q(c,2)-.6); 
        if a<1:
            u=ramp(t,Q(c,0)+2.6,2.5); k.text("it",W/2,600,210+20*math.sin(t*.8)*0,OR,"i",ramp(t,.4)*(1-a),"c")
            for i,(w,x,y) in enumerate(WO):
                if i==5: continue
                an=(i-(i>5))*2*math.pi/7-1.4; k.text(w,W/2+math.cos(an)*620,560+math.sin(an)*320,62,INK,"s",u*(.35+.3*math.sin(t*1.3+i*1.7)**2)*(1-a),"c")
        if a>0:
            k.head("One small note",Q(c,2)+.2,t); s=cl((t-Q(c,2)-.8)/(Q(c,3)+3.5-Q(c,2)-.8)); L="Maya bathed the dog which had been running across the wet field behind the old school all afternoon because it was muddy".split(); n=int(s*len(L)); x=190; y=330
            for i,w in enumerate(L):
                ww=k.wd(w,46)+16
                if x+ww>1740: x=190; y+=70
                k.text(w,x,y,46,OR if i==n else INK,"s",a*(1 if i<=n else .25)); 
                if i==n: k.line([(x,y+14),(x+ww-16,y+14)],OR,4,a)
                x+=ww
            k.rect(640,590,640,300,(.86,.83,.74),a,8); k.rect(640,590,640,46,RD,a*.85,8)
            for j,i in enumerate(range(max(0,n-6),n+1)): age=n-i; k.text(L[min(i,len(L)-1)],690+j%3*195,710+j//3*72,44,(.10,.10,.11),"i",a*max(.08,1-age*.16))
            k.text("“Maya” is gone.",1350,770,54,RD,"i",ramp(t,Q(c,3)+1.4))
    def lib(k,t,c): k.text("query",110,240,84,OR,"i",ramp(t,Q(c,0)+2.4),sh=True); k.text("your question",110,290,30,INK,"b",ramp(t,Q(c,0)+2.7),sh=True); k.text("key",110,420,84,BL,"i",ramp(t,Q(c,1)+.6),sh=True); k.text("the label",110,470,30,INK,"b",ramp(t,Q(c,1)+.9),sh=True); k.text("value",110,600,84,INK,"i",ramp(t,Q(c,2)+.8),sh=True); k.text("what is inside",110,650,30,INK,"b",ramp(t,Q(c,2)+1.1),sh=True)
    def arrows(k,t,c):
        k.head("What does “it” ask?",.3,t); cx,cy,s=600,600,185; g=ramp(t,.4); k.line([(cx-470,cy),(cx+470,cy)],LN,2,g); k.line([(cx,cy-350),(cx,cy+350)],LN,2,g)
        sh=ramp(t,Q(c,2)-.1,1.4); 
        for i,(w,a,b) in enumerate(WO): u=ramp(t,Q(c,0)+2.4+.12*i); k.arrow(cx,cy,cx+a*s*u,cy-b*s*u,BL,3+9*p[i]*2*sh,u*(1-sh*.6*(1-p[i]/p.max())),20); k.text(w,cx+a*s*1.13,cy-b*s*1.13+(12 if b<0 else 0),38,INK,"m",u*(1-sh*.5*(1-p[i]/p.max())),"c" if abs(a)<1 else "l" if a>0 else "r")
        u=ramp(t,Q(c,0)+.8); wob=1; k.arrow(cx,cy,cx+q[0]*s*u*1.0,cy-q[1]*s*u*1.0,OR,9,u,32); k.text("the question of “it”",cx+q[0]*s*.62,cy+112,36,OR,"b",u*(1-sh*.4))
        x0,y0=1290,300; 
        for i,w in enumerate(WO):
            y=y0+i*68; v=ramp(t,Q(c,1)+.4+.1*i); mx=.42; val=(sc[i]-sc.min()+.15)/(sc.max()-sc.min()+.15)*360*v*(1-sh)+p[i]/p.max()*360*sh; k.text(w[0],x0-24,y,36,INK if i in(3,7) else MUT,"m",v,"r"); k.rect(x0,y-26,val,32,OR if i==3 else BL,v,6); k.text(f"{p[i]:.0%}",x0+val+14,y,38,INK,"s",ramp(t,Q(c,2)+(4.0 if i==3 else 5.6 if i==7 else 6.4)))
        k.text("score" if sh<.5 else "share of the attention",x0,y0-56,28,MUT,"m",ramp(t,Q(c,1)+.2)); z=ramp(t,Q(c,3)+.4,1.6); k.rise("it = 42% dog + 21% muddy + …",x0-140,900,66,Q(c,3)+1.2,t,OR,"i")
    def softm(d): s=sc*math.sqrt(d)/math.sqrt(4)*1.0; e=np.exp(s-s.max()); return e/e.sum()
    def form(k,t,c):
        k.head("The whole idea in one line",.3,t); k.tex("att",W/2,400,220,ramp(t,Q(c,0)+.9,1)); 
        for i,(tx,x,col,tt) in enumerate((("questions",690,OR,2.6),("labels",900,BL,3.6),("divide",880,INK,4.4),("mix",1330,INK,6.6))): 0
        for x,l,col,tt in((560,"compare",OR,2.4),(830,"divide",INK,4.7),(1090,"shares",BL,5.5),(1360,"mix",INK,6.6)): k.text(l,x,590,40,col,"b",ramp(t,Q(c,0)+tt),"c")
        for col,(d,l,tt) in enumerate(((4,"4 numbers",Q(c,1)+1.2),(64,"64",Q(c,1)+3),(1024,"1,024",Q(c,2)+.3))):
            u=ramp(t,tt); r=ramp(t,Q(c,2)+5.6,1.2); v=softm(d)*(1-r)+p*r; x0=300+col*500; k.text(l,x0+145,960,34,MUT,"m",u,"c")
            for i in range(8): h=v[i]*250/.99*u; k.rect(x0+i*38,900-h,30,h,OR if i==3 else BL,u,3)
            k.line([(x0-10,902),(x0+310,902)],MUT,2,u)
        k.tex("sqd",1800,840,64,ramp(t,Q(c,2)+5.4),"r")
    r=rng(8); HD=[r.dirichlet(np.ones(8)*.45,8) for _ in range(12)]
    def heads(k,t,c):
        k.head("Many heads, many layers",.3,t); f=ramp(t,Q(c,2)-.2)
        for h in range(12):
            cx,cy=330+h%4*420,330+h//4*225; u=ramp(t,.6+.16*h); X=[cx-150+i*43 for i in range(8)]
            for i in range(8):
                for j in range(8):
                    w=HD[h][i][j]
                    if w>.14: hh=abs(i-j)*20+10; P=[(X[i]+(X[j]-X[i])*v,cy+60-hh*math.sin(math.pi*v)*1.0) for v in np.linspace(0,1,14)]; k.line(P,(OR,BL,INK,GR)[h%4],1+w*7,u*(.25+.6*w)*(1-.75*f)*(.65+.35*math.sin(t*1.4+h)))
                k.dot(X[i],cy+60,5,INK,u*(1-.75*f))
        if f>0: k.rise("The shares are not a reason.",W/2,560,120,Q(c,2)+1.6,t,OR,"i",al="c"); k.rise("They show where one head looked.",W/2,670,64,Q(c,2)+3.2,t,al="c")
    return [S("cold",cold,"tub",(1.0,1.05,0,0),(.12,.3),pre=1.2,post=1.2,gap=.6),S("title",T_("attention"),"library",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("word",word,gap=.6),S("library",lib,"library",(1.05,1.12,0,0),(.1,.4)),S("arrows",arrows,gap=.6),S("formula",form),S("heads",heads,gap=.6),S("close",closing("That is all it is.","And that is a great deal."),"library",(1.12,1.0,0,0),lambda t:.15+.4*ramp(t,3.8,1.5),post=2.4)]
# ------------------------------------------------------------------ 6
@film("clustering",["The customers and the noise are simulated. Penguins: Gorman, Williams and Fraser, PLoS ONE, 2014; Horst, Hill and Gorman. 342 birds.","Silhouettes: 0.53 for two groups, 0.45 for three; noise with the same spread, 0.37 for two. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    PAL=[BL,OR,RD,GR,(.80,.76,.66)]
    def km(X,M,n):
        H_=[M.copy()]; 
        for _ in range(n): g=((X[:,None]-M[None])**2).sum(2).argmin(1); M=np.array([X[g==j].mean(0) if (g==j).any() else M[j] for j in range(len(M))]); H_.append(M.copy())
        return H_
    def flag(k,x,y,c,a=1): k.line([(x,y),(x,y-62)],INK,4,a); k.poly([(x,y-62),(x+44,y-48),(x,y-32)],c,a); k.dot(x,y,6,INK,a)
    def regions(k,M,X,Y,a,x0,x1,y0,y1,st=24):
        gx,gy=np.meshgrid(np.arange(x0,x1,st)+st/2,np.arange(y0,y1,st)+st/2); g=((gx[...,None]-np.array([X(m) for m in M]))**2+(gy[...,None]-np.array([Y(m) for m in M]))**2).argmin(-1)
        for iy in range(g.shape[0]):
            s=0
            for ix in range(1,g.shape[1]+1):
                if ix==g.shape[1] or g[iy,ix]!=g[iy,s]: k.rect(x0+s*st,y0+iy*st,(ix-s)*st+.5,st+.5,PAL[g[iy,s]],a); s=ix
    r=rng(5); XC=np.concatenate([r.normal(m,.55,(48,2)) for m in((-3.6,1.1),(-.9,-1.2),(1.1,1.2),(3.0,-1.2),(4.1,1.25))]); HC=km(XC,np.array([(-1.2,2.2),(-.4,1.6),(.6,-2.0),(1.8,.2),(4.8,-.2)]),14); rn=rng(6); XN=np.stack([rn.uniform(-5.4,5.4,420),rn.uniform(-2.45,2.45,420)],1); HN=km(XN,np.array([(-1,.2),(-.5,-.4),(.2,.5),(.6,-.1),(1.2,.3)]),24)
    SX=lambda p:W/2+p[0]*152; SY=lambda p:575-p[1]*128
    def play(HH,XX,T,first):
        def f(k,t,a=1):
            n=sum(t>=x for x in T)-1; s=0
            if n>=0: s=ez((t-T[n])/.75)
            m=max(0,min(len(HH)-1,n)); M=HH[m]+(HH[min(len(HH)-1,m+1)]-HH[m])*(s if n>=0 else 0); col=t>first; g=((XX[:,None]-M[None])**2).sum(2).argmin(1); cu=ramp(t,first,.6)
            if col: regions(k,M,SX,SY,.10*cu*a,120,1800,220,950)
            for p_,j in zip(XX,g): k.dot(SX(p_),SY(p_),9,mix(MUT,PAL[j],cu),a*ramp(t,.4+ (p_[0]+5)*.07,.5))
            return M
        return f
    def walk(k,t,c):
        T=[Q(c,1)+2.2]+[Q(c,2)-.3+i*.62 for i in range(13)]; k.head("k-means",Q(c,3)+.6,t,OR); k.head("Every dot is a customer",.3,t,end=Q(c,3)-.2); M=play(HC,XC,T,Q(c,1)+.3)(k,t)
        for j,m in enumerate(M): u=out((t-Q(c,0)-4.4-.18*j)/.6); flag(k,SX(m),SY(m)-(1-u)*260,PAL[j],u)
    def noise(k,t,c):
        T=[Q(c,1)+1.2+i*.3 for i in range(24)]; k.head("Pure noise",.3,t,end=Q(c,1)+3.0); k.head("Five neat groups. All of them invented.",Q(c,1)+3.4,t,RD); M=play(HN,XN,T,Q(c,1)+.5)(k,t)
        for j,m in enumerate(M): u=out((t-Q(c,1)+.2-.1*j)/.6); flag(k,SX(m),SY(m)-(1-u)*260,PAL[j],u)
    d=pd.read_csv(R+"r/penguins.csv").dropna(subset=["bill_length_mm","bill_depth_mm","flipper_length_mm","body_mass_g"]).reset_index(drop=True); N4=d[["bill_length_mm","bill_depth_mm","flipper_length_mm","body_mass_g"]]; Zr=N4.to_numpy(float); Zs=((N4-N4.mean())/N4.std()).to_numpy()
    def best(Z,kk): 
        b=None
        for s in range(20):
            q=rng(s); M=Z[q.choice(len(Z),kk,replace=False)]; h=km(Z,M,60)[-1]; g=((Z[:,None]-h[None])**2).sum(2).argmin(1); j=((Z-h[g])**2).sum()
            if b is None or j<b[0]: b=(j,g)
        return b[1]
    gr,gs=best(Zr,3),best(Zs,3); sp=d.species.to_numpy(); print(pd.crosstab(sp,gs).to_numpy().tolist())
    order=lambda g,key:{v:i for i,v in enumerate(pd.Series(key).groupby(g).mean().sort_values().index)}; og=order(gr,Zr[:,3]); GR_=[og[v] for v in gr]; gen=pd.Series(gs[sp=="Gentoo"]).mode()[0]; oth=[v for v in range(3) if v!=gen]; ad=pd.Series(gs[sp=="Adelie"]).mode()[0]; GS_=[2 if v==gen else 0 if v==ad else 1 for v in gs]; SPN=dict(Adelie=0,Chinstrap=1,Gentoo=2); wrong=[GS_[i]!=SPN[sp[i]] for i in range(len(sp))]; print("wrong",sum(wrong))
    PC=[BL,OR,GR]; jt=rng(2).uniform(-1,1,len(d))
    def pen(k,t,c): k.text("Adelie",150,300,64,INK,"s",ramp(t,Q(c,1)+.6),sh=True); k.text("chinstrap",150,375,64,INK,"s",ramp(t,Q(c,1)+1.0),sh=True); k.text("gentoo",150,450,64,INK,"s",ramp(t,Q(c,1)+1.4),sh=True); k.text("342 birds, 4 measurements",150,215,40,OR,"b",ramp(t,Q(c,0)+2.4),sh=True)
    def birds(k,t,c):
        x0,x1,y0,y1=230,1500,880,240; X=lambda v:x0+(v-31)/(61-31)*(x1-x0); Y=lambda v:y0-(v-2600)/(6400-2600)*(y0-y1); g=ramp(t,.4); axis(k,x0,x1,y0,range(35,61,5),X,g,"length of the bill, mm"); 
        for v in(3000,4000,5000,6000): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.3,g*.7); k.text(f"{v//1000} kg",x0-18,Y(v)+9,26,MUT,"m",g,"r")
        k.head("Weight in grams",.3,t,end=Q(c,1)-.2); k.head("All on one scale",Q(c,1)+.3,t); a=ramp(t,Q(c,0)+1); b=ramp(t,Q(c,1)+3.2,1.2)
        for i,(bl,_,_,m) in enumerate(Zr): c1=mix(MUT,PC[GR_[i]],a); c2=PC[GS_[i]]; k.dot(X(bl),Y(m+jt[i]*15),9.5,mix(c1,c2,b),ramp(t,.5+.003*i)*.92); k.ring(X(bl),Y(m+jt[i]*15),14,RD,3,ramp(t,Q(c,2)+5.2)*(1 if wrong[i] else 0))
        x=1560; k.text("groups found",x,300,28,MUT,"m",a); k.text("cut by weight",x,350,46,INK,"i",ramp(t,Q(c,0)+2)*(1-ramp(t,Q(c,1)))); 
        k.text("123",x,430,120,GR,"s",ramp(t,Q(c,2)+1.4)); k.text("of 123 gentoo",x,475,30,INK,"m",ramp(t,Q(c,2)+1.8)); k.text(str(sum(wrong)),x,640,120,RD,"s",ramp(t,Q(c,2)+5.2)); k.text("of 219 others",x,685,30,INK,"m",ramp(t,Q(c,2)+5.6)); k.text("in the wrong group",x,725,30,INK,"m",ramp(t,Q(c,2)+5.6))
    SI=[(2,.53,.37),(3,.45,.27),(4,.40,.26),(5,.38,.24),(6,.37,.25)]
    def score(k,t,c):
        a=1-ramp(t,Q(c,1)-.3)
        if a>0:
            k.head("The silhouette",.3,t,end=Q(c,1)-.45); q=rng(3); A_=q.normal((520,610),55,(13,2)); B_=q.normal((1080,560),60,(13,2)); p0=(560,560); u=ramp(t,Q(c,0)+3.2); v=ramp(t,Q(c,0)+5.6)
            for x,y in A_: k.line([p0,(x,y)],OR,2,u*a*.6); k.dot(x,y,12,OR,a*ramp(t,.5))
            for x,y in B_: k.line([p0,(x,y)],BL,2,v*a*.5); k.dot(x,y,12,BL,a*ramp(t,.7))
            k.dot(*p0,18,INK,a*ramp(t,Q(c,0)+1.6)); k.tex("sil",1500,600,170,a*ramp(t,Q(c,0)+4.4)); k.text("a",470,740,60,OR,"i",u*a); k.text("b",820,540,60,BL,"i",v*a)
        g=ramp(t,Q(c,1)-.1)
        if g>0:
            k.head("How good are the groups?",Q(c,1),t); y0=850; Y=lambda v:v*1000
            for i,(n,s1,s2) in enumerate(SI):
                x=230+i*310; u=out((t-Q(c,1)-.3-.12*i)/.9); hi=i==0; k.rect(x,y0-Y(s1)*u,105,Y(s1)*u,OR,g*(1 if hi else .55),6); k.text(f"{s1:.2f}",x+52,y0-Y(s1)*u-16,56 if hi else 42,INK,"s",u,"c"); w=out((t-Q(c,2)-1.4-.1*i)/.9); k.rect(x+115,y0-Y(s2)*w,105,Y(s2)*w,MUT,w*(1 if hi else .6),6); k.text(f"{s2:.2f}",x+167,y0-Y(s2)*w-16,56 if hi else 42,INK,"s",w,"c"); k.text(f"{n} groups",x+110,y0+56,34,MUT,"m",g,"c")
            k.line([(200,y0),(1750,y0)],MUT,2.5,g); k.text("penguins",1720,300,38,OR,"b",g,"r"); k.text("pure noise",1720,350,38,MUT,"b",ramp(t,Q(c,2)+1.2),"r")
    ii=int(d.bill_length_mm.idxmax()) if 0 else int(d.index[(d.species=="Chinstrap")&(d.bill_length_mm==58)][0])
    def stranger(k,t,c):
        ch=d[d.species=="Chinstrap"]; x0,x1,y0,y1=230,1250,870,250; X=lambda v:x0+(v-172)/(216-172)*(x1-x0); Y=lambda v:y0-(v-39)/(60-39)*(y0-y1); g=ramp(t,.4); k.head("One bird alone",.3,t); axis(k,x0,x1,y0,range(180,216,10),X,g,"flipper, mm (chinstrap penguins)")
        for v in(40,45,50,55): k.line([(x0,Y(v)),(x1,Y(v))],LN,1.3,g*.7); k.text(f"{v} mm",x0-18,Y(v)+9,26,MUT,"m",g,"r")
        k.text("bill",x0,y1-14,26,MUT,"m",g)
        for i,q in ch.iterrows(): k.bead(X(q.flipper_length_mm),Y(q.bill_length_mm),11 if i!=ii else 16,BL if i!=ii else OR,g)
        p0=(X(181),Y(58)); u=ramp(t,Q(c,0)+1.4); k.ring(*p0,34+4*math.sin(t*3),OR,4,u); k.text("58.0 mm",p0[0]+60,p0[1]+18,76,OR,"s",ramp(t,Q(c,0)+2.6)); k.rise("A typing error?",1330,470,66,Q(c,0)+4.6,t); k.rise("A remarkable animal?",1330,555,66,Q(c,0)+5.9,t); k.rise("Somebody has to look.",1330,750,60,Q(c,1)+1.4,t,OR,"i")
    return [S("cold",pl="figures",mv=(1.0,1.05,0,0),pre=1.2,post=1.2,gap=.7),S("title",T_("clustering"),"figures",(1.08,1.13,-60,0),(.1,.4),pre=5.2,post=0),S("walk",walk,gap=.7),S("noise",noise,gap=.8),S("penguins",pen,"penguins",(1.0,1.06,0,0),(0,.5)),S("birds",birds,gap=.7),S("score",score,gap=.7),S("stranger",stranger),S("close",closing("What would it have found,","if there had been nothing to find?"),"figures",(1.0,1.07,0,0),lambda t:.15+.45*ramp(t,3.6,1.5),post=2.4)]
# ------------------------------------------------------------------ 7
@film("database",["Tree: 200 entries on each page. Table: 100 rows on each page. B-tree: Bayer and McCreight, Acta Informatica, 1972.","Diamonds: 53,940 rows from ggplot2, measured in SQLite as pages of the file. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    def cold(k,t,c): k.text("1,000,000,000",110,260,130,OR,"s",ramp(t,Q(c,0)+2.2),sh=True); k.text("drawers",118,315,34,INK,"b",ramp(t,Q(c,0)+2.6),sh=True); k.text("31 years",110,480,100,INK,"s",ramp(t,Q(c,1)+2.6),sh=True)
    def tree(k,t,c):
        k.head("The index",Q(c,0)+1.8,t); LV=[(1,"1 page"),(7,"200 pages"),(21,"40,000 pages"),(61,"8 million pages")]; tt=[Q(c,0)+.4,Q(c,1)+1.2,Q(c,1)+3.2,Q(c,2)-.2]; pick=[0,4,13,38]; Pp=None; cx=1080; Wd=[90,330,760,1230]
        for l,((n,lab),wd) in enumerate(zip(LV,Wd)):
            u=out((t-tt[l])/.9); y=250+l*150; w=wd/n; q=ramp(t,Q(c,2)+.4+.45*l,.5)
            if u<=0: continue
            for i in range(n): k.rect(cx-wd/2+i*w+w*.08,y+(1-u)*20,w*.84,62,OR if i==pick[l] and q>.5 else (.36,.36,.37),u*(1 if i==pick[l] else .8),6 if n<30 else 3)
            x=cx-wd/2+(pick[l]+.5)*w
            if Pp: k.line([Pp,(x,y-2)],OR,5,q)
            Pp=(x,y+64); k.text(lab,390,y+44,38,INK if q>.5 else MUT,"m",u,"r")
        k.text("more than a billion entries",cx,840,60,OR,"i",ramp(t,Q(c,2)+2),"c")
        a=ramp(t,Q(c,3)+.8); k.text("with the index: 4 pages",190,955,42,OR,"b",a*(1-ramp(t,Q(c,4)-.2))); k.text("reading the whole list: 5,000,000 pages",1790,955,42,BL,"b",a*(1-ramp(t,Q(c,4)-.2)),"r"); b=ramp(t,Q(c,4)+.4); k.tex("log",560,950,70,b); k.text("200 times larger: one page more",1790,965,46,INK,"s",ramp(t,Q(c,4)+2.2),"r")
    def split(k,t,c):
        k.head("A full page splits",.3,t); L=list("abcdefgh"); u=ramp(t,Q(c,0)+.2,1.8); v=ramp(t,Q(c,0)+2.0,1.1); w=ramp(t,Q(c,0)+3.6,.9); y=640; cw=118; n=8
        def cell(x,y,s,c_,a): k.rect(x,y,cw-10,96,c_,a,10); k.text(s,x+(cw-10)/2,y+66,58,BG if c_==OR else INK,"i",a,"c")
        gx=130*v
        for i in range(n):
            a=ramp(u*n,i,.6) if i>4 else ramp(t,.4); x=W/2-n*cw/2+i*cw+(gx if i>=4 else -gx); cell(x,y,"bdfhjlnp"[i],(.26,.27,.29),a)
        k.rect(W/2-n*cw/2-14-gx,y-14,4*cw+8,124,MUT,ramp(t,.4),14,3); k.rect(W/2+gx+(0 if v>0 else 0)-4,y-14,4*cw+8,124,MUT,ramp(t,.4),14,3)
        yt=320; cell(W/2-cw-20,yt,"b",(.26,.27,.29),ramp(t,.6)); cell(W/2+30,yt,"j",OR,w); k.rect(W/2-cw*2-40,yt-14,cw*4+60,124,MUT,ramp(t,.6),14,3); k.arrow(W/2-cw/2-20,yt+112,W/2-2*cw-gx,y-22,INK,4,ramp(t,.8)); k.arrow(W/2+80,yt+112,W/2+2*cw+gx,y-22,OR,5,w)
        k.rise("Every entry stays equally near.",W/2,920,70,Q(c,1)+1,t,OR,"i",al="c")
    def cost(k,t,c):
        z=ramp(t,Q(c,3)-.4)
        if z<1:
            k.head("With the index, or read everything?",.3,t,end=Q(c,3)-.5); x0,x1,y0,y1=250,1760,850,260; lx=lambda s:x0+(math.log10(s)+7)/7*(x1-x0); ly=lambda p:y0-math.log10(p)/7.2*(y0-y1); n=1e9/100; g=ramp(t,.4)*(1-z)
            # table of 10 million rows, 100 on a page: 100,000 pages
            N=1e7; full=1e5; X=lambda s:x0+(math.log10(s)+7)/7*(x1-x0); axis(k,x0,x1,y0,(1e-6,1e-4,1e-2,1),X,g,"share of the rows that you want",lambda s:{1e-6:"1 in a million",1e-4:"0.01%",1e-2:"1%",1:"all"}[s])
            for p_,l in((1,"1"),(1e3,"1,000"),(1e6,"1 million")): k.line([(x0,ly(p_)),(x1,ly(p_))],LN,1.3,g*.7); k.text(l,x0-18,ly(p_)+9,26,MUT,"m",g,"r")
            k.text("pages read",x0,y1-14,26,MUT,"m",g); P=[(X(s),ly(4+max(1,s*N))) for s in np.logspace(-7,0,120)]; k.part(P,ramp(t,Q(c,1)-2.4,6.5),OR,7,g); k.line([(x0,ly(full)),(x0+(x1-x0)*ramp(t,.9,1.4),ly(full))],BL,7,g); k.text("with the index",X(1e-4),ly(14),38,OR,"b",ramp(t,Q(c,1)-1)*g); k.text("read everything: 100,000 pages",X(2e-7),ly(full)-22,38,BL,"b",g*ramp(t,1.6)); u=ramp(t,Q(c,2)+1.4)*g; k.line([(X(.01),ly(full)),(X(.01),y0)],INK,3,u,[10,10]); k.dot(X(.01),ly(full),13*max(u,0),INK); k.text("1%",X(.01)-20,ly(300),92,INK,"s",u,"r"); k.cap("Worst case: every row wanted lies on another page. 10 million rows.",g*ramp(t,2))
        if z>0:
            k.head("Every index takes space",Q(c,3),t); B_=[("the table",100,BL),("5 indexes",90,OR)]; x=250
            for i,(l,v,col) in enumerate(B_): w=v*7.2*out((t-Q(c,3)-.6-(2.2 if i else 0))/1.3); k.rect(x,440,w,190,col,z,10); k.text(l,x+24,550,50,BG,"b",z*ramp(t,Q(c,3)+1.2+(2.2 if i else 0)) if w>260 else 0); x+=w+8
            k.text("+ 90%",250+190*7.2,780,130,OR,"s",ramp(t,Q(c,3)+4.6),"r"); k.cap("53,940 diamonds, SQLite",ramp(t,Q(c,3)+1))
    PL=[("WHERE carat = 1.23","SCAN diamonds","no index",BL,0),("WHERE carat = 1.23","SEARCH diamonds USING INDEX by_carat","with an index",OR,1),("WHERE carat * 100 = 123","SCAN diamonds","column hidden in a calculation",RD,2)]
    def plan(k,t,c):
        k.head("Ask for the plan",.3,t); tt=[Q(c,0)+2.6,Q(c,0)+5.0,Q(c,1)+.6]
        for i,(q_,p_,n,col,_) in enumerate(PL): u=ramp(t,tt[i]); y=250+i*225; k.rect(180,y+(1-u)*20,1560,190,(.075,.08,.09),u,16); k.rect(180,y+(1-u)*20,10,190,col,u,5); k.text(q_,230,y+66,40,INK,"m",u); k.text(p_,230,y+138,46,col,"b",ramp(t,tt[i]+.6)); k.text(n,1700,y+66,32,MUT,"i",u,"r")
        k.text("everything",1700,250+138,40,BL,"s",ramp(t,tt[0]+1.2),"r"); k.text("the tree",1700,475+138,40,OR,"s",ramp(t,tt[1]+1.2),"r"); k.text("everything again",1700,700+138,40,RD,"s",ramp(t,tt[2]+2),"r")
    def bk(k,t,c): k.text("p … pe … penguin",110,1000,62,OR,"i",ramp(t,Q(c,1)+3.4)*(1-ramp(t,Q(c,2)-.2)),sh=True); k.rise("Order.",110,985,130,Q(c,2)+2.8,t,OR,"i",sh=True)
    return [S("cold",cold,"drawers",(1.0,1.06,0,0),(0,.45),pre=1.2,post=1.0,gap=.6),S("title",T_("database"),"drawers2",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("book",bk,"book",(1.0,1.09,-60,30),(0,.3)),S("tree",tree,gap=.65),S("split",split),S("cost",cost,gap=.6),S("plan",plan),S("close",closing("The fastest work","is the work you do not do."),"drawers2",(1.09,1.0,0,0),lambda t:.15+.58*ramp(t,1.6,1.5),post=2.4,gap=.8)]
# ------------------------------------------------------------------ 8
@film("health",["Polio vaccine trial of 1954: T. Francis Jr., 1955. 33 of 200,745 vaccinated, 115 of 201,229 with placebo, 121 of 338,778 not inoculated.","The coin stands for the coded vials that decided by chance. The screening example is invented. 3D scenes are drawings.","Not medical advice. Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    def cold(k,t,c): k.rise("Compared with whom?",W/2,520,140,Q(c,3)-.05,t,al="c",sh=True)
    def house(k,x,y,s,col,a,garden): 
        k.rect(x-s*.5,y-s*.62,s,s*.62,col,a,4); k.poly([(x-s*.62,y-s*.6),(x,y-s*1.08),(x+s*.62,y-s*.6)],mix(col,(0,0,0),.3),a); k.rect(x-s*.1,y-s*.34,s*.2,s*.34,(.08,.08,.08),a); [k.rect(x+q*s-s*.08,y-s*.46,s*.16,s*.16,(1,.86,.55),a*.9) for q in(-.29,.29)]
        if garden: k.dot(x+s*.82,y-s*.42,s*.24,GR,a); k.rect(x+s*.79,y-s*.3,s*.06,s*.3,(.35,.24,.15),a)
    def fam(k,t,c):
        k.head("Yes or no?",.3,t,end=Q(c,1)-.2); k.head("They were never alike",Q(c,1)+.2,t); r_=rng(4); g=r_.random(24)
        for i in range(24):
            rich=i%2==0; yes=g[i]<(.78 if rich else .3); col=(.78,.74,.66) if rich else (.50,.38,.31); a=ramp(t,.4+.05*i); u=ramp(t,Q(c,0)+2.2+.05*i,1.1); L=[j for j in range(24) if (g[j]<(.78 if j%2==0 else .3))==yes]; q=L.index(i); x0,y0=260+i%8*200,400+i//8*200; x1=(250 if yes else 1130)+q%5*150,420+q//5*148; rn_=ramp(t,Q(c,1)+1.2); cc=mix((.6,.58,.55),col,rn_); house(k,x0+(x1[0]-x0)*u,y0+(x1[1]-y0)*u,86,cc,a,rich and rn_>.5)
        k.text("said yes",250,300,52,OR,"s",ramp(t,Q(c,0)+3)); k.text("said no",1130,300,52,BL,"s",ramp(t,Q(c,0)+4.2)); k.line([(980,260),(980,900)],LN,3,ramp(t,Q(c,0)+2.6))
        v=ramp(t,Q(c,2)+1.8); k.text("Polio hit children from better-off homes harder.",W/2,1000,56,OR,"i",v*(1-ramp(t,Q(c,3)-.2)),"c"); k.text("An early infection, still protected by the mother, often left them immune.",W/2,1000,46,INK,"i",ramp(t,Q(c,3)+1.4),"c")
    def coin(k,t,c): k.text("vaccine",90,300,80,BL,"s",ramp(t,Q(c,0)+3.4),sh=True); k.text("or salt water",90,385,80,OR,"s",ramp(t,Q(c,0)+4.2),sh=True); k.rise("Fair, because it knows nothing.",W/2,1000,80,Q(c,2)+2.2,t,INK,"i",al="c",sh=True)
    D_=[("vaccine",33,200745,BL,0),("salt water",115,201229,OR,0),("said no",121,338778,MUT,1)]
    def bars(k,t,c):
        k.head("Polio in every 100,000 children",.3,t); y0=860; k.line([(300,y0),(1620,y0)],MUT,2.5,ramp(t,.4))
        for i,(n,a,b,col,ln) in enumerate(D_):
            tt=[Q(c,0)+.8,Q(c,0)+4.2,Q(c,1)+.3][i]; v=a/b*1e5; u=out((t-tt)/1.2); x=390+i*430; k.rect(x,y0-v*9.4*u,250,v*9.4*u,col,1,8); k.text(f"{v:.0f}",x+125,y0-v*9.4*u-22,110,INK,"s",u,"c"); k.text(n,x+125,y0+58,40,INK,"m",ramp(t,tt),"c")
        u=ramp(t,Q(c,2)+3.2); ya,yb=y0-57.1*9.4,y0-35.7*9.4; x=1560; k.line([(1080,ya),(x+20,ya)],INK,2.5,u,[9,9]); k.arrow(x-15,(ya+yb)/2-20,x-15,ya+6,INK,4,u,18); k.arrow(x-15,(ya+yb)/2+20,x-15,yb-6,INK,4,u,18); k.text("two kinds",x+12,(ya+yb)/2-4,40,OR,"i",u); k.text("of families",x+12,(ya+yb)/2+40,40,OR,"i",u); k.cap("Randomised areas, 1954. Paralytic cases.",ramp(t,1.5))
    def three(k,t,c):
        k.head("One result, three ways to say it",.3,t)
        for i,(b,l,col) in enumerate((("71%","fewer cases",OR),("41","fewer in 100,000 children",BL),("2,456","vaccinated for each case prevented",INK))): u=ramp(t,Q(c,i)+.2); k.text(b,820,400+i*210,190,col,"s",u*(1-.0),"r"); k.text(l,880,385+i*210,50,INK,"m",ramp(t,Q(c,i)+1))
        u=ramp(t,Q(c,3)+1.6); k.rect(455,235,395,190,RD,u,20,5)
    def lead(k,t,c):
        k.head("Found earlier is not cured",Q(c,3)+.8,t,OR); k.head("An illness that ends at 70",Q(c,0)+2.6,t,end=Q(c,3)+.3); X=lambda a:250+(a-55)/17*1450; g=ramp(t,Q(c,0)+1); axis(k,250,1720,820,range(55,73,5),X,g,"age")
        for i,(a,l,col,tt) in enumerate(((67,"found by symptoms",BL,Q(c,1)),(60,"found by a test",OR,Q(c,2)))):
            y=380+i*230; u=ramp(t,tt+.4); k.line([(X(55),y),(X(70),y)],LN,10,g if i==0 else ramp(t,tt)); k.line([(X(a),y),(X(a)+(X(70)-X(a))*ramp(t,tt+1,1.2),y)],col,16,u); k.bead(X(a),y,20,col,u); k.text(l,X(a),y-42,36,col,"b",u,"c" if i else "r"); k.rect(X(70)-7,y-34,14,68,RD,g if i==0 else ramp(t,tt),4); 
            v=ramp(t,tt+2.6); 
            if X(a)+5*1450/17<X(72): k.line([(X(a+5),y-52),(X(a+5),y+52)],INK,3,v,[8,8]); k.text("5 years later",X(a+5),y+88,28,INK,"m",v,"c")
            k.text(("0%" if i==0 else "100%"),X(56.0),y+92,84,col,"s",ramp(t,Q(c,3)+(1.6 if i==0 else 2.8))); k.text("alive after 5 years",X(56.0)+(110 if i==0 else 190),y+88,28,MUT,"m",ramp(t,Q(c,3)+(1.8 if i==0 else 3)))
        k.text("70",X(70),300,60,RD,"s",g,"c"); k.rise("Count the deaths among everybody.",W/2,985,58,Q(c,4)+3,t,INK,"i",al="c")
    return [S("cold",cold,"pool",(1.0,1.06,0,0),lambda t:.0+.45*ramp(t,17,2.0),pre=1.2,post=1.6,gap=.6),S("title",T_("health"),"coin",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("families",fam,gap=.6),S("coin",coin,"coin",(1.05,1.12,0,0),(.05,.3)),S("bars",bars,gap=.7),S("three",three,gap=.7),S("lead",lead,gap=.65),S("close",closing("Compared with whom?","And who tossed the coin?"),"coin",(1.12,1.0,0,0),lambda t:.15+.45*ramp(t,4.4,1.5),post=2.4)]
# ------------------------------------------------------------------ 9
@film("fool-ourselves",["The game: Wason, 1960. False alarms: 400 simulated studies of pure noise, 24 ways to analyse each.","Applications: Bertrand and Mullainathan, American Economic Review, 2004. 4,870 CVs, data from OpenIntro. 3D scenes are drawings.","Music: VSCO 2 Community Edition instruments (CC0). Voice: computer voice."])
def _():
    def tri(k,x,y,T,a,s=1.,ok=None,oa=0):
        for i,n in enumerate(T): k.rect(x+i*190*s,y,165*s,210*s,(.87,.84,.76),a,12*s); k.text(str(n),x+i*190*s+82*s,y+142*s,(104 if n<100 else 84)*s,(.09,.09,.10),"s",a,"c")
        if ok is not None: k.text(ok,x+3*190*s+30*s,y+140*s,104*s,GR if ok=="yes" else RD,"i",oa)
    def game(k,t,c):
        f=ramp(t,Q(c,3)-.2); 
        for i,T in enumerate(((8,10,12),(20,22,24),(100,102,104))): u=ramp(t,Q(c,i)-.2); e=c.e[i]; k.c.save(); tri(k,230 if 1 else 0,190+i*250,T,u*(1-.0*f),.95,"yes",ramp(t,e-.75,.3)); k.c.restore()
        x=1130; k.rise("Even numbers,",x,330,76,Q(c,3)+1.4,t,end=Q(c,4)-.05); k.rise("going up by two.",x,415,76,Q(c,3)+2.4,t,end=Q(c,4)-.05); k.text("No.",x,380,230,RD,"i",ramp(t,Q(c,4)-.05,.2)*(1-ramp(t,Q(c,5)-.2)))
        k.rise("Each number is larger",x,330,76,Q(c,5)+1.8,t,OR); k.rise("than the one before.",x,415,76,Q(c,5)+3,t,OR); k.rise("Nothing learned.",x,590,64,Q(c,6)+1.4,t,INK,"i"); u=ramp(t,Q(c,7)-.1); tri(k,x,690,(1,2,3),u,.95,"yes",ramp(t,Q(c,7)+1.9))
    def odds(k,t,c):
        k.head("How much is an answer worth?",.3,t); k.tex("odds",520,480,240,ramp(t,Q(c,0)+1.6,1)); x=1080
        for i,(T,a,b,l,tt) in enumerate((((8,10,12),1,1,"= 1. Worth nothing.",Q(c,1)-.1),((1,2,3),0,1,"One idea is finished.",Q(c,1)+3.0))):
            y=250+i*350; u=ramp(t,tt); tri(k,x,y,T,u,.6); 
            for j,(v,col,n) in enumerate(((a,OR,"if you are right"),(b,BL,"if you are wrong"))): yy=y+30+j*74; k.text(n,x+380,yy,26,MUT,"m",u); k.rect(x+380,yy+10,330,24,LN,u*.6,6); k.rect(x+380,yy+10,330*v*ramp(t,tt+.5),24,col,u,6); k.text(f"{v:.0%}",x+722,yy+34,34,col,"s",u)
            k.text(l,x,y+190,48,RD if i==0 else GR,"i",ramp(t,tt+1.2))
        k.text("chance of a “yes”",x,215,28,MUT,"m",ramp(t,Q(c,1)))
    def mz(k,t,c):
        for i,(l,tt) in enumerate((("two strange values?",Q(c,1)+2.0),("only for women?",Q(c,1)+4.4),("the other question?",Q(c,1)+6.4))): k.text(l,130,330+i*110,72,INK,"i",ramp(t,tt)*(1-ramp(t,Q(c,2)+1.4)),sh=True)
        k.rise("You remember only one path.",130,440,92,Q(c,2)+2.6,t,OR,"i",sh=True)
    r=rng(12); al1=set(r.choice(400,20,replace=False).tolist()); rest=[i for i in range(400) if i not in al1]; al2=al1|set(r.choice(rest,124,replace=False).tolist())
    def ways(k,t,c):
        k.head("400 studies of nothing",.3,t); u1=ramp(t,Q(c,1)+2.6,1.2); u2=ramp(t,Q(c,2)+1,2.2)
        for i in range(400):
            x,y=210+i%25*39,270+i//25*39; hot=(i in al1 and u1>(i%25)/30) or (i in al2 and i not in al1 and u2>(i%25)/27); k.dot(x,y,13,RD if hot else (.30,.31,.33),ramp(t,.5+i*.003))
        x=1300; k.text("5%",x,430,190,INK,"s",ramp(t,Q(c,1)+3)*(1-.6*ramp(t,Q(c,2)))); k.text("one plan, fixed in advance",x,490,34,MUT,"m",ramp(t,Q(c,1)+.6)); k.text("36%",x,740,190,RD,"s",ramp(t,Q(c,2)+2.6)); k.text("24 reasonable ways to look",x,800,34,MUT,"m",ramp(t,Q(c,2)+.8)); k.text("false alarms",x,860,34,RD,"b",ramp(t,Q(c,2)+3))
    def let(k,t,c): k.text("4,870",130,250,150,INK,"s",ramp(t,Q(c,0)+1.4),sh=True); k.text("invented applications",138,305,36,INK,"b",ramp(t,Q(c,0)+2.6),sh=True); k.text("3.2 points",130,490,130,OR,"s",ramp(t,Q(c,1)+3.4),sh=True); k.text("more calls back for names that sounded white",138,545,36,INK,"b",ramp(t,Q(c,1)+3.8),sh=True)
    TOP=[("men, 10 or more years",16.4,1.3),("men, with an e-mail",9.6,3.7),("5–6 years, with an e-mail",8.7,3.4),("10 or more, no e-mail",7.4,.4),("10 or more years",6.3,3.8)]
    def hunt(k,t,c):
        k.head("The five largest gaps",.3,t); X=lambda v:700+v*30; g=ramp(t,.6); k.line([(X(3.2),250),(X(3.2),880)],INK,2.5,g,[10,10]); k.text("everybody: 3.2",X(3.2)+10,935,30,INK,"m",g,"c")
        for i,(n,a,b) in enumerate(TOP):
            y=310+i*120; u=out((t-Q(c,0)-3.4+.0-.25*(4-i))/1.0); v=ramp(t,Q(c,2)+.8+.15*i,1.3); k.text(n,660,y+12,36,INK,"m",ramp(t,Q(c,0)+2.6+.1*(4-i)),"r"); k.line([(X(0),y),(X(a*u),y)],OR,5,u*(1-.6*v)); k.dot(X(a*u),y,20 if i==0 else 15,OR,u*(1-.45*v)); 
            if v>0: k.line([(X(a),y),(X(a+(b-a)*v),y)],BL,3,.6); k.dot(X(a+(b-a)*v),y,20 if i==0 else 15,BL,1)
            if i==0: k.text("16.4",X(a)+40,y+22,84,OR,"s",ramp(t,Q(c,1)+1.4)); k.text("1.3",X(3.2)+18,y-20,84,BL,"s",ramp(t,Q(c,2)+2.0))
        k.text("first half: searched",1760,560,36,OR,"b",ramp(t,Q(c,0)+2),"r"); k.text("second half: looked again",1760,615,36,BL,"b",ramp(t,Q(c,2)+.6),"r"); k.rise("Luck does not come along.",1760,800,72,Q(c,3)+2.8,t,OR,"i",al="r"); k.cap("Gap in calls back, percentage points",g)
    return [S("cold",pl="cards",mv=(1.0,1.06,0,0),pre=1.3,post=1.3,gap=.8),S("title",T_("fool-ourselves"),"maze",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("game",game,gap=.7),S("odds",odds,gap=.6),S("maze",mz,"maze",(1.0,1.08,0,0),(.1,.45)),S("ways",ways,gap=.7),S("letters",let,"letters",(1.0,1.06,0,0),(.05,.4)),S("hunt",hunt,gap=.8),S("close",closing("Ask how you would find out","that you are not right."),"cards",(1.14,1.02,0,0),lambda t:.15+.45*ramp(t,5,1.5),post=2.4)]
