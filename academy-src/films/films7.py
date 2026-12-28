"""Pictures of the films sample, watching, leaks, charts, optimum. Every number is calculated here, or is a number of the lesson."""
from films6 import *
TR=(1,1,1)
# ------------------------------------------------------------------ sample
@film("sample",["Counts of the poll: The Literary Digest, 31 October and 14 November 1936. Share of the votes for the two leading men.","That the cards went to a perfect picture of the country is an assumption. The later polls are simulated.",SRC3,MU])
def _():
    ns=lesson("s5",3); po,tr=ns["poll"],ns["truth"]; assert round(po*100)==43 and round(tr*100)==62 and round(ns["worth"])==6; rL=ns["landon"]/(1e7*(1-tr)); rR=ns["roosevelt"]/(1e7*tr); assert round(rL*100)==34 and round(rR*100)==16
    def poll(k,t,c):
        for j,(s,v,co,t0) in enumerate((("the poll",po,BL,Q(c,0)+1.8),("the election",tr,OR,Q(c,1)+.1))):
            y=330+j*300; a=ramp(t,t0-1.2 if j==0 else t0-.4); k.text(s,170,y-30,62,INK,"i",a); k.rect(170,y,1580,130,(.17,.18,.19),a,12); w=1580*v*out((t-t0)/1.4); k.rect(170,y,w,130,co,.92*a,12); k.text(f"{v*100:.0f}%",170+max(60,w)-24,y+94,96,(.05,.05,.06),"s",ramp(t,t0+.8),"r")
        k.line([(960,280),(960,810)],INK,3,ramp(t,.5)*.8,[10,10]); k.text("half",960,850,40,MUT,"i",ramp(t,.6),"c"); k.text("for Roosevelt",1750,240,52,MUT,"i",ramp(t,.6),"r"); k.text("2,266,566 answers",1750,300 if 0 else 505,44,BL,"i",ramp(t,Q(c,0)+2.6),"r")
    P=rng(4); side=(P.permutation(1000)<round(1000*tr)); ans=np.where(side,P.random(1000)<rR,P.random(1000)<rL); 
    sr=[i for i in range(1000) if side[i]]; sl=[i for i in range(1000) if not side[i]]; r_=rng(9); kR=set(r_.permutation(len(sr))[:round(len(sr)*rR)].tolist()); kL=set(r_.permutation(len(sl))[:round(len(sl)*rL)].tolist()); share=len(kR)/(len(kR)+len(kL)); assert abs(share-po)<.01,share
    def who(k,t,c):
        gone=ez((t-Q(c,1)-3.0)/1.4); mv=ez((t-Q(c,2)-.6)/1.8); k.head("Ten million cards",.3,t)
        for j,(L,K_,x0,n,co) in enumerate(((sl,kL,150,18,RD),(sr,kR,770,30,OR))):
            q=0
            for i in range(len(L)):
                x=x0+i%n*31.5; y=265+i//n*27; a=ramp(t,.5+.0012*i); on=i in K_
                if on:
                    X,Y=(480+j*560+(q%14)*31.5,880+(q//14)*27-0) if 0 else (x,y); k.rect(x,y,24,17,co,a,2); q+=1
                else: k.rect(x,y,24,17,mix((.60,.58,.53),(.17,.17,.18),gone),a*(1-.35*gone),2)
        k.text("wanted a change",150,225,46,RD,"i",ramp(t,1.0)); k.text("were for Roosevelt",770,225,46,OR,"i",ramp(t,1.2)); k.text("34 of 100 answer",150,905,60,RD,"s",ramp(t,Q(c,1)+2.6)); k.text("16 of 100 answer",770,905,60,OR,"s",ramp(t,Q(c,1)+5.0)); k.rise("43% of those who wrote back",770,1005,76,Q(c,2)+1.4,t,INK,"i")
    n1=lesson("s5",1); pl,mg=n1["polls"][:100],n1["margin"][:100]; ok_=np.abs(pl-.61)<=mg
    st=next(s for s in range(200) if (np.abs((q:=rng(s).binomial(1000,.61,100)/1000)-.61)>1.96*np.sqrt(q*(1-q)/1000)).sum()==5 and q.max()<.65 and q.min()>.57); pl=rng(st).binomial(1000,.61,100)/1000; mg=1.96*np.sqrt(pl*(1-pl)/1000); ok_=np.abs(pl-.61)<=mg; assert ok_.sum()==95
    def lot(k,t,c):
        Y=lambda v:590-(v-.61)*5600; X=lambda i:150+i*15.6; a=ramp(t,.3); k.line([(130,Y(.61)),(1730,Y(.61))],INK,3,a,[12,10]); k.text("the truth",1748,Y(.61)+14,44,INK,"i",a); [k.text(f"{v}%",118,Y(v/100)+10,28,MUT,"m",a,"r") for v in(56,58,60,62,64,66)]
        for i in range(100):
            t0=.8+.045*i; q=ramp(t,t0,.4); h=ramp(t,Q(c,1)+1.2) if not ok_[i] else 0; co=mix(BL,RD,h); k.line([(X(i),Y(pl[i]-mg[i]*q)),(X(i),Y(pl[i]+mg[i]*q))],co,5+4*h,q*(.8 if ok_[i] else 1)); k.dot(X(i),Y(pl[i]),5.5,co,q)
        k.head("100 polls of 1,000 people",.3,t); k.rise("95 of 100",150,1035,84,Q(c,1)+1.4,t,OR,"s"); k.text("contain the truth",150+k.wd("95 of 100",84)+26,1035,54,INK,"i",ramp(t,Q(c,1)+2.0))
    def size(k,t,c):
        k.head("The same thousand",.3,t)
        for j,(s,R_,n,x,v) in enumerate((("5,000 people",70,120,330,"1.4"),("100,000 people",165,500,850,"1.5"),("100 million people",265,1500,1490,"1.6"))):
            a=ramp(t,.6+.6*j); g=out((t-.6-.6*j)/1.2); r=rng(j); k.dot(x,500,R_*g,(.12,.125,.135),a); 
            for i in range(n): q=R_*.95*math.sqrt((i+.5)/n)*g; an=i*2.39996; k.dot(x+q*math.cos(an),500+q*math.sin(an),2.6,MUT,a*.75)
            k.dot(x,500,13,OR,ramp(t,2.6)); k.text(s,x,850,50,INK,"s",a,"c"); k.text(f"scatter {v} points",x,920,50,OR,"i",ramp(t,3.2+.4*j),"c")
    def worth(k,t,c):
        u=ez((t-Q(c,1)+.3)/1.6); n=int(2266*(1-u)); r=rng(2)
        for i in range(2266):
            if i<n or i<6: 
                if i>=6 or u<.05: x=150+(i*61.803)%1620; y=250+(i*37.713)%560; k.rect(x,y,17,12,BL,.75*ramp(t,.2+.0005*i),2)
        k.text(f"{2266566:,}",W/2,960,120,INK,"s",ramp(t,.8)*(1-u),"c")
        if u>0: [fig(k,W/2+(i-2.5)*190,620,190,OR,ramp(t,Q(c,1)+.9+.22*i)) for i in range(6)]; k.text("6",W/2,300,190,OR,"s",ramp(t,Q(c,1)+.3),"c"); k.text("drawn by lot are wrong by just as much, on average",W/2,860,56,INK,"i",ramp(t,Q(c,1)+2.0),"c")
    return [S("cold",None,"ballots",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("sample"),"ballots",(1.08,1.12,0,0),(.0,.55),pre=5.2,post=0),S("poll",poll,gap=1.6,post=2.2,pre=1.2),S("who",who,gap=1.1,post=2.4),S("lot",lot,gap=1.2,pre=1.0,post=2.0),S("size",size,gap=1.0,post=2.2),S("worth",worth,gap=1.4,post=2.6),S("close",closing("One spoon is enough for any pot.","If somebody has stirred it.",330),"soup",(1.0,1.08,0,0),lambda t:.10+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ watching
@film("watching",["Men in twenty London hospitals: R. Doll and A. B. Hill, British Medical Journal, 30 September 1950, tables IV and V.","The followed people and the trembling instrument are simulated by the programs of the lesson.",SRC3,MU])
def _():
    r=rng(3); XY=[(150+i%50*32.7,250+i//50*32) for i in range(1000)]
    def wait(k,t,c):
        k.head("1,000 healthy people, one year",.3,t); T0=Q(c,0)+3.0; u=cl((t-T0)/5.0); [k.dot(x,y,8.5,mix((.30,.34,.37),BL,.55),ramp(t,.3+.0008*i)) for i,(x,y) in enumerate(XY)]; k.rect(150,930,1635,12,(.17,.18,.19),ramp(t,.6),6); k.rect(150,930,1635*u,12,OR,ramp(t,.6),6); k.text(["January","February","March","April","May","June","July","August","September","October","November","December"][min(11,int(u*12))],150,1000,46,OR,"i",ramp(t,.8)*(1-ramp(t,Q(c,1)-.2,.5))); k.text("0 cases",1785,1000,72,RD,"s",ramp(t,T0+4.6)*(1),"r"); k.text("in 78 of 100 such studies",1785-k.wd("0 cases",72)-30,1000,46,INK,"i",ramp(t,T0+5.0),"r")
    def turn(k,t,c):
        n1=Q(c,1); y=430; a=ramp(t,.4); u=ez((t-Q(c,0)-1.6)/1.8); k.text("habit",330,y+130,56,INK,"i",a,"c"); k.text("illness",1590,y+130,56,INK,"i",a,"c"); k.bead(330,y,26,OR,a); k.bead(1590,y,26,RD,a); x0,x1=(390,1530); k.arrow(x0,y,x0+(x1-x0)*ramp(t,.6,1.2),y,MUT,7,a*(1-u),36); k.arrow(x1,y,x1-(x1-x0)*max(.02,u),y,OR,9,u,42); k.text("wait",960,y-40,60,MUT,"i",a*(1-u),"c"); k.text("ask",960,y-40,72,OR,"i",u,"c")
        for i in range(6): x=430+i*212; q=ramp(t,Q(c,1)+.1+.12*i); p=ramp(t,Q(c,1)+1.4+.16*i); fig(k,x-34,860,120,RD,q); fig(k,x+44,860,120,BL,p)
        k.text("with lung cancer",96,975,44,RD,"i",ramp(t,n1+.4)); k.text("same sex, same age, another illness",1824,975,44,BL,"i",ramp(t,n1+2.0),"r")
    def grid(k,x0,n,hot,co,t0,t,lab,big_):
        H_=set(rng(n+hot).permutation(649)[:hot].tolist()); 
        for i in range(649): q=ramp(t,t0+.0014*i,.4); h=ramp(t,t0+2.2+.05*(i%20)) if i in H_ else 0; k.dot(x0+i%30*26,300+i//30*25,8+4.5*h,mix((.31,.32,.34),co,h),q)
        k.text(lab,x0-8,240,56,INK,"i",ramp(t,t0)); k.text(big_,x0-8,975,140,co,"s",ramp(t,t0+2.6)); k.text("had never smoked",x0+k.wd(big_,140)+20,975,50,INK,"i",ramp(t,t0+3.0))
    def count(k,t,c): grid(k,120,1,2,RD,Q(c,0)-.2,t,"649 men with lung cancer","2"); t>Q(c,1)-.6 and grid(k,1030,2,27,BL,Q(c,1)-.4,t,"649 others","27")
    sick,oth=np.array([33,250,196,136,32]),np.array([55,293,190,71,13]); od=sick/oth/(sick[0]/oth[0]); assert [round(v,1) for v in od]==[1.0,1.4,1.7,3.2,4.1]
    def stairs(k,t,c):
        k.head("Odds of lung cancer",.3,t); [ (k.rect(230+i*300,900-v*150*out((t-1.6-.55*i)/.9),268,v*150*out((t-1.6-.55*i)/.9),mix(BL,RD,i/4),.92,8),k.text(f"{v:.1f}",364+i*300,900-v*150-24,72,INK,"s",ramp(t,2.0+.55*i),"c"),k.text(s,364+i*300,955,38,MUT,"m",ramp(t,.7),"c")) for i,(v,s) in enumerate(zip(od,("1 to 4","5 to 14","15 to 24","25 to 49","50 or more")))]; k.line([(200,900),(1730,900)],MUT,2.5,ramp(t,.4)); k.text("cigarettes a day",1730,1015,34,MUT,"m",ramp(t,.7),"r"); k.text("1 to 4 a day = 1",200,215,40,MUT,"i",ramp(t,.9))
    q=rng(5); n=420; sa=q.normal(9,2,n); pr=110+2*sa+q.normal(0,5,n); er=q.normal(0,1,n)*4; sl=lambda x:np.cov(x,pr)[0,1]/np.var(x,ddof=1); s0=sl(sa); s1=sl(sa+er)
    def blur(k,t,c):
        X=lambda v:960+(v-9)*62; Y=lambda v:590-(v-128)*14; u=ez((t-Q(c,0)-3.6)/3.2); x=sa+er*u; b=np.cov(x,pr)[0,1]/np.var(x,ddof=1); m=x.mean(); a=ramp(t,.3); k.line([(130,1000),(1790,1000)],MUT,2.5,a); k.line([(130,1000),(130,200)],MUT,2.5,a); k.text("salt, as measured",1790,1050,34,MUT,"m",a,"r"); k.text("blood pressure",130,170,34,MUT,"m",a)
        for i in range(n): X_,Y_=X(x[i]),Y(pr[i]); (110<X_<1850 and 190<Y_<995) and k.dot(X_,Y_,6.5,BL,.62*ramp(t,.3+.002*i))
        f=lambda b_,x0,x1,co,w,al,d=None:k.line([(X(v),Y(pr.mean()+b_*(v-9))) for v in(x0,x1)],co,w,al,d); f(s0,1.0,17,MUT,4,ramp(t,Q(c,1)-.3),[14,12]); f(b,-3+4*(1-u),21-4*(1-u),RD,8,ramp(t,1.4)); k.text("slope",1880,330,44,MUT,"m",ramp(t,1.6),"r"); k.text(f"{b:.1f}",1880,460,140,RD,"s",ramp(t,1.6),"r")
    return [S("cold",None,"asked",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("watching"),"asked",(1.08,1.12,0,0),(.0,.72),pre=5.2,post=0),S("wait",wait,gap=1.2,post=2.0),S("turn",turn,gap=1.2,post=2.2),S("count",count,gap=2.4,post=2.8),S("stairs",stairs,gap=1.2,pre=1.4,post=2.2),S("blur",blur,gap=1.2,post=2.2),S("close",closing("Not every question can be an experiment.","But every question can be asked well.",300),"askedb",(1.0,1.08,0,0),lambda t:.05+.40*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ leaks
@film("leaks",["Marks of hospitals: after DeGrave, Janizek and Lee, Nature Machine Intelligence, 2021. The numbers here come from the invented worlds of the lesson.","Bicycles, patients and measurements are simulated.",SRC3,MU])
def _():
    ns=lesson("d3",3); n2=lesson("d3",2); assert round(np.mean(n2["leak"])*100)==90 and round(np.mean(n2["monday"])*100)==50
    def bar2(k,x,y,w,v,co,s,t0,t,z=64): a=ramp(t,t0); k.rect(x,y,w,96,(.17,.18,.19),a,10); k.rect(x,y,w*v*out((t-t0)/1.2),96,co,.92*a,10); k.text(s,x,y-22,z*.75,INK,"i",a); k.text(f"{v*100:.0f}%",x+w+26,y+74,z*1.25,co,"s",ramp(t,t0+.7))
    def mark(k,t,c):
        o=1-ramp(t,Q(c,1)-.3,.7)
        for i in range(12):
            s=i<6; x=230+i%6*250; y=170+i//6*400; a=ramp(t,.3+.12*i)*o; k.rect(x,y,190,250,(.10,.12,.14),a,6); 
            for sg in(-1,1): k.c.save(); k.c.new_path(); k.c.translate(x+95+sg*40,y+140); k.c.scale(30,72); k.c.arc(0,0,1,0,7); k.c.restore(); k.col((.30,.36,.40),a); k.c.fill()
            m=ramp(t,Q(c,0)+2.6); k.rect(x+118,y+10,62,40,(RD if s else BL),a*m*.9,5); k.text("H2" if s else "H1",x+149,y+42,34,(.05,.05,.06),"b",a*(m if m>.1 else .0),"c"); k.text("sick" if s else "healthy",x+95,y+300,40,RD if s else BL,"i",a,"c")
        if t>Q(c,1)-.4: bar2(k,300,360,1200,.95,BL,"in the hospitals it knows",Q(c,1)+.2,t); bar2(k,300,680,1200,.50,RD,"in a new hospital",Q(c,1)+4.6,t); k.line([(900,300),(900,800)],INK,3,ramp(t,Q(c,1)+5.4),[10,10]); k.text("a coin",900,850,46,INK,"i",ramp(t,Q(c,1)+5.6),"c")
    q=rng(12); V=q.normal(0,1,5000); top=np.argsort(-np.abs(V))[:10]; TP=set(top.tolist()); jy=q.uniform(-1,1,5000)
    def noise(k,t,c):
        X=lambda v:960+v*225; k.head("5,000 columns of noise",.3,t); h=ramp(t,Q(c,1)+.4); f=1-.55*h
        for i in range(5000): 
            if i not in TP: k.dot(X(V[i]),430+jy[i]*170,2.6,BL,.5*f*ramp(t,.4+.0006*i,.3))
        [k.bead(X(V[i]),430+jy[i]*170,6+7*h,mix(BL,OR,h),ramp(t,1)) for i in top]; k.text("the ten that fit best",1840,215,48,OR,"i",h,"r"); bar2(k,300,740,1180,.90,OR,"in the test",Q(c,1)+2.6,t,60); bar2(k,300,930,1180,.50,RD,"on Monday, with new patients",Q(c,2)+.8,t,60)
    def door(k,x,y,w,h,u,co,a):
        k.rect(x-14,y-14,w+28,h+14,(.24,.22,.20),a,6); k.rect(x,y,w,h,(.05,.05,.055),a); k.poly([(x,y+h),(x+w,y+h),(x+w+150*u,y+h+130*u),(x-60*u,y+h+130*u)],co,.22*a*u); k.rect(x,y,w,h,co,.80*a*u); s=w*(1-.78*u); k.poly([(x,y),(x+s,y+34*u),(x+s,y+h+44*u),(x,y+h)],(.30,.19,.11),a); k.dot(x+s-22*(1-.6*u),y+h*.54+20*u,7,(.80,.62,.30),a)
    def doors(k,t,c):
        for j,(s,s2,co,dt) in enumerate((("the future","reminders sent",OR,2.0),("the test","chosen with all rows",BL,3.3),("twins","the same patient twice",GR,4.5))): x=250+j*560; a=ramp(t,.3+.2*j); t0=Q(c,0)+dt; door(k,x,190,280,520,ez((t-t0)/1.1),co,a); k.text(s,x+140,900,72,co,"i",ramp(t,t0),"c"); k.text(s2,x+140,960,38,MUT,"m",ramp(t,t0+.6),"c")
    def clock(k,t,c):
        u=ez((t-Q(c,1)-3.2)/2.6); a=ramp(t,.4); cx,cy,R_=960,560,330
        P=[]
        for h in range(24):
            lx,ly=200+h*66,560; an=2*math.pi*h/24-math.pi/2; X_=lx+(cx+R_*math.cos(an)-lx)*u; Y_=ly+(cy+R_*math.sin(an)-ly)*u; P.append((X_,Y_))
        k.line(P,MUT,3,a*.6); u>.98 and k.line([P[23],P[0]],MUT,3,.6)
        for h,(x,y) in enumerate(P): hot=h in(0,23); k.bead(x,y,24 if hot else 13,OR if hot else BL,a*ramp(t,.4+.04*h)); hot and k.text(str(h),x+(0 if u<.5 else (46 if h==0 else -46)*0),y-44-14*u,64,INK,"s",a,"c")
        g=ramp(t,Q(c,1)+.6)*(1-ramp(u,.02,.2)); k.line([(200,680),(200+23*66,680)],RD,5,g); k.text("23 apart",960,760,64,RD,"i",g,"c"); k.text("neighbours",960,580,72,GR,"i",ramp(t,Q(c,1)+5.6),"c")
    n1=lesson("d3",1); bk,tt=n1["bikes"],n1["t"]; tr=n1["train"]; hr,wk=n1["hour"],n1["work"]; tn=n1["turns"]
    def pred(C_): X=np.column_stack([np.ones(tt.size),*C_]); w=np.linalg.lstsq(X[tr],bk[tr],rcond=None)[0]; p=X@w; e=bk-p; return p,1-(e[~tr]**2).mean()/bk[~tr].var()
    M_=[("the bare hour",*pred([hr])),("a clock",*pred(tn)),("clock and weekends",*pred([*tn,wk,*[f_*wk for f_ in tn]]))]; assert [round(m[2]*100) for m in M_]==[4,64,91]; WS=np.flatnonzero(~tr)[0]; WS=WS+(-WS%168)
    def bikes_(k,t,c):
        X=lambda i:150+i*9.6; Y=lambda v:900-v*1.75; a=ramp(t,.2); y=bk[WS:WS+168]; k.poly([(X(0),900)]+[(X(i),Y(v)) for i,v in enumerate(y)]+[(X(167),900)],(.20,.24,.27),a); k.line([(150,900),(1770,900)],MUT,2.5,a); [k.text(s,X(d*24+12),950,34,MUT,"m",a,"c") for d,s in enumerate(("Mon","Tue","Wed","Thu","Fri","Sat","Sun"))]
        T=[Q(c,0)+3.4,Q(c,0)+7.0,Q(c,0)+8.8]
        for j,(s,p,v) in enumerate(M_): q=ramp(t,T[j]-.4)*(1-(ramp(t,T[j+1]-.4) if j<2 else 0)); k.line([(X(i),max(180,Y(z))) for i,z in enumerate(p[WS:WS+168])],[RD,OR,GR][j],6,q); k.text(f"{v*100:.0f}%",1800,240,150,[RD,OR,GR][j],"s",q,"r"); k.text(s,1800-k.wd("91%",150)-40,240,60,INK,"i",q,"r")
    return [S("cold",None,"xray",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("leaks"),"xray",(1.08,1.12,0,0),(.0,.62),pre=5.2,post=0),S("mark",mark,gap=1.2,post=2.2),S("noise",noise,gap=1.1,post=2.4),S("doors",doors,gap=1.0,post=2.0),S("clock",clock,gap=1.0,post=3.0),S("bikes",bikes_,gap=1.0,post=2.4),S("close",closing("Ask of every number:","would I have known it in time?",760),"xrayb",(1.0,1.08,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ charts
@film("charts",["Order of the eye: Cleveland and McGill, Journal of the American Statistical Association, 1984. Four groups: invented, after Weissgerber and others, 2015.","Africa and Europe: Gapminder, 142 countries, 1952 to 2007, the country in the middle.",SRC3,MU])
def _():
    def bars_(k,s,x0,y0,h,a,w=230,gap=330,lab=1):
        top=55 if s<40 else 54.6; sc=h/(top-s); [ (k.rect(x0+i*gap,y0-(v-s)*sc,w,(v-s)*sc,co,.92*a,10),lab and k.text(str(v),x0+i*gap+w/2,y0-(v-s)*sc-22,84,INK,"s",a,"c")) for i,(v,co) in enumerate(((50,BL),(54,RD)))]; return sc
    def cut(k,t,c):
        T=Q(c,1)+1.4; s=20*ez((t-T)/.9)+20*ez((t-T-1.4)/.9)+8*ez((t-T-2.8)/.9); a=ramp(t,.4); g=out((t-.4)/1.2); sc=bars_(k,s,520,880,640*g if g>.05 else 32,a); step=10 if s<30 else 5 if s<44 else 2
        for v in range(int(math.ceil(s/step)*step),56,step): y=880-(v-s)*sc; y>230 and (k.line([(420,y),(1240,y)],LN,1.4,a*.55),k.text(str(v),395,y+11,34,MUT,"m",a,"r"))
        k.line([(420,880),(1240,880)],MUT,3,a); k.text("last year",635,940,40,MUT,"m",a,"c"); k.text("this year",965,940,40,MUT,"m",a,"c"); r=(54-s)/(50-s); k.text("in the data",1840,330,44,MUT,"m",ramp(t,Q(c,0)+3.4),"r"); k.text("+8%",1840,450,120,INK,"s",ramp(t,Q(c,0)+3.4),"r"); k.text("in the picture",1840,610,44,MUT,"m",ramp(t,T-.4),"r"); k.text(f"+{(r-1)*100:.0f}%",1840,760,160,RD if r>1.12 else INK,"s",ramp(t,T-.4),"r"); k.text(f"axis from {s:.0f}",395,1010,46,OR,"i",ramp(t,T-.2),"l")
    def factor(k,t,c):
        a=ramp(t,Q(c,0)+1.4); k.text("change in the picture",820,410,84,RD,"i",a,"c"); k.line([(470,455),(1170,455)],INK,4,ramp(t,Q(c,0)+2.6)); k.text("change in the data",820,555,84,BL,"i",ramp(t,Q(c,0)+3.0),"c"); k.text("=  lie factor",1230,478,84,INK,"s",ramp(t,Q(c,0)+3.8)); b=ramp(t,Q(c,0)+5.0); k.text("honest",430,790,48,MUT,"i",b,"c"); k.text("1",430,940,150,GR,"s",b,"c"); d=ramp(t,c.e[0]-2.0); k.text("200% : 8%",1230,790,48,MUT,"i",d,"c"); k.text("25",1230,940,150,RD,"s",d,"c")
    def area(k,t,c):
        o=1-ramp(t,Q(c,1)-.3,.7)
        for j,(s,co,t0) in enumerate((("positions: very good",GR,.8),("lengths: fair",OR,1.8),("areas: poor",RD,2.8))):
            x=330+j*630; a=ramp(t,t0-.4)*o; k.text(s,x,860,54,co,"i",a,"c")
            if j==0: k.line([(x-170,700),(x+170,700)],MUT,3,a); k.line([(x-170,700),(x-170,330)],MUT,3,a); k.bead(x-60,560,20,co,a); k.bead(x+90,420,20,co,a)
            if j==1: k.rect(x-150,430,210,60,co,a,8); k.rect(x-60,560,280-0,60,co,a,8)
            if j==2: k.dot(x-90,520,78,co,a*.9); k.dot(x+100,520,104,co,a*.9)
        u=ramp(t,Q(c,1)); g=out((t-Q(c,1)-2.6)/1.4); k.dot(560,520,130,BL,u); k.text("1",560,860,80,BL,"s",u,"c"); g>0 and k.dot(1240,520,130+130*g,RD,.92); k.text("2",1240,860,80,RD,"s",ramp(t,Q(c,1)+3.0),"c"); v=ramp(t,Q(c,1)+4.4); [k.ring(1240+dx*130,520+dy*130,128,INK,2.5,v*.75) for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1))]; k.rise("4 times the ink",900,985,84,Q(c,1)+4.6,t,INK,"i",al="c")
    G=lesson("c7",2)["groups"]
    def hide(k,t,c):
        u=ramp(t,Q(c,1)-.2,1.0)
        for j,(nm,v) in enumerate(G.items()):
            x=330+j*420; Y=lambda z:890-z*12.6; g=out((t-.5-.15*j)/1.0); a=ramp(t,.4+.15*j); k.rect(x-95,Y(30*g),190,890-Y(30*g),BL,.92*a*(1-.82*u),8); se=8/10**.5; k.line([(x,Y(30-se)),(x,Y(30+se))],INK,5,ramp(t,1.6)*(1-.7*u)); [k.line([(x-26,Y(30+s*se)),(x+26,Y(30+s*se))],INK,5,ramp(t,1.6)*(1-.7*u)) for s in(-1,1)]
            for i,z in enumerate(v): dx=(i-4.5)*15 if j==3 else [0,34,-34,17,-17,48,-48,8,-26,26][i]; k.bead(x+dx,Y(z),13,OR,ramp(t,Q(c,1)+.3+.05*i+.15*j))
            k.text(["no pattern","two camps","one outlier","a steady climb"][j],x,965,48,OR,"i",ramp(t,Q(c,1)+[1.2,2.0,2.9,3.8][j]),"c")
        k.line([(170,890),(1750,890)],MUT,3,ramp(t,.3)); k.text("mean 30",1840,890-30*12.6+12,40,MUT,"i",ramp(t,1.2),"r")
    n3=lesson_("c7",3); md=n3["middle"]; YR_=list(range(1952,2008,5)); LA,LE=[md("Africa",y,"life_expectancy") for y in YR_],[md("Europe",y,"life_expectancy") for y in YR_]; GA,GE=[md("Africa",y,"gdp_per_person") for y in YR_],[md("Europe",y,"gdp_per_person") for y in YR_]; assert round(LE[0]-LA[0])==27 and round(LE[-1]-LA[-1])==26 and round(GE[0]/GA[0])==5 and round(GE[-1]/GA[-1])==19
    def gap(k,t,c):
        for j,(A,E,mx,ti,t0,f1,f2,x0) in enumerate(((LA,LE,90,"years of life",.3,"27 years","26 years",170),(GA,GE,30000,"production per person, dollars",Q(c,1)-.4,"5 times","19 times",1080))):
            X=lambda i:x0+i*58; Y=lambda v:880-v/mx*600; a=ramp(t,t0); k.text(ti,x0,205,50,INK,"i",a); k.line([(x0,880),(X(11),880)],MUT,2.5,a); [k.text(str(y),X((y-1952)/5),930,32,MUT,"m",a,"c") for y in(1952,1977,2007)]; u=ez((t-t0-.4)/2.4); k.part([(X(i),Y(v)) for i,v in enumerate(E)],u,BL,8,a); k.part([(X(i),Y(v)) for i,v in enumerate(A)],u,OR,8,a); 
            for i,s,d in((0,f1,.6),(11,f2,2.8)): q=ramp(t,t0+d+.4); k.line([(X(i),Y(E[i])+14),(X(i),Y(A[i])-14)],RD,5,q,[10,8]); k.text(s,X(i)+(18 if i==0 else -18),(Y(E[i])+Y(A[i]))/2+(14 if not(j==1 and i==0) else -150),56,RD,"s",q,"l" if i==0 else "r")
            q=ramp(t,t0+3.0); k.text("Europe",X(11),Y(E[-1])-30,44,BL,"i",q,"r"); k.text("Africa",X(11)-(0 if j==0 else 26),Y(A[-1])+(56 if j==0 else -24),44,OR,"i",q,"r")
    return [S("cold",None,"pillars",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.6,gap=1.4),S("title",T_("charts"),"pillars",(1.08,1.12,0,0),(.0,.45),pre=5.2,post=0),S("cut",cut,gap=1.4,post=2.2),S("factor",factor,gap=1.0,post=2.0),S("area",area,gap=1.6,post=2.4),S("hide",hide,gap=1.2,pre=1.4,post=2.2),S("gap",gap,gap=1.2,post=2.2),S("close",closing("The numbers can all be right.","Look at where the water stands.",300),"pillarsb",(1.0,1.07,0,0),lambda t:.0+.34*ramp(t,.4,1.5),post=2.8)]
# ------------------------------------------------------------------ optimum
@film("optimum",["Prices and results: G. J. Stigler, Journal of Farm Economics, 1945; G. B. Dantzig, Interfaces, 1990. In prices of 1939.","Bread, beans and their three needs are invented. The proof is calculated by the program of the lesson.",SRC3,MU])
def _():
    X=lambda v:300+v*76; Y=lambda v:930-v*66; N_=[((3,2),18,OR,"energy"),((1,3),12,GR,"protein"),((1,1),7,BL,"iron")]
    n1=lesson("m11",1); n3=lesson("m11",3); assert abs(min(n1["found"])[0]-16.5)<1e-9 and abs(n3["top"][0]-16.5)<1e-9 and np.allclose(n3["top"][1:],[0,.5,1.5])
    def guess(k,t,c):
        r=rng(5); m=(t-.8)/.10; Z=[]
        for i in range(60): Z.append(39.93+34*math.exp(-i/16)*r.random()+ (0 if i<59 else 0))
        Z[34]=39.93; k.head("77 foods, by trial",.3,t); a=ramp(t,.3); k.line([(200,900),(1760,900)],MUT,2.5,a); n=int(cl(m,0,60)); y=lambda v:900-(v-36)*17.5
        for i in range(n): k.dot(215+i*25.8,y(Z[i]),9,OR if i==34 and t>Q(c,0)+3.4 else BL,.85)
        b=[min(Z[:i+1]) for i in range(n)]; n>1 and k.line([(215+i*25.8,y(v)) for i,v in enumerate(b)],MUT,3,.8); k.text("plans tried",1760,950,34,MUT,"m",a,"r"); k.text("$ 39.93",1840,330,150,OR,"s",ramp(t,Q(c,0)+4.0),"r"); k.text("for one year",1840,395,50,INK,"i",ramp(t,Q(c,0)+5.4),"r"); k.line([(200,y(39.93)),(1760,y(39.93))],OR,3,ramp(t,Q(c,0)+4.2),[12,10]); k.rise("Is there anything below?",980,985,64,Q(c,1)+.1,t,RD,"i",al="c")
    def region(k,t,T,a=1.):
        """T: when each need cuts"""
        k.line([(X(0),Y(0)),(X(13.4),Y(0))],MUT,3,a); k.line([(X(0),Y(0)),(X(0),Y(11.6))],MUT,3,a); k.text("bread",X(13.4),Y(0)+50,42,MUT,"i",a,"r"); k.text("beans",X(0)-20,Y(11.2),42,MUT,"i",a,"r"); xs=[i*.1 for i in range(131)]; lv=[]
        for x in xs: lv.append(max([0]+[ez((t-t0)/.9)*0+((b-p[0]*x)/p[1]) for (p,b,co,s),t0 in zip(N_,T) if t>t0+.45]))
        k.poly([(X(x),Y(min(11.4,v))) for x,v in zip(xs,lv)]+[(X(13),Y(11.4)),(X(0),Y(11.4))],BL,.16*a)
        for ((p,b,co,s),t0) in zip(N_,T): q=ez((t-t0)/.9); k.part([(X(0),Y(b/p[1])),(X(min(13,b/p[0])),Y(max(0,(b-p[0]*min(13,b/p[0]))/p[1])))],q,co,5,a); 
    LB=((1.0,9.2,OR,"energy"),(9.6,1.6,GR,"protein"),(.35,5.2,BL,"iron"))
    def corner(k,t,c):
        T=[Q(c,0)+3.2,Q(c,0)+4.4,Q(c,0)+5.6]; region(k,t,T,ramp(t,.3)); [k.text(s,X(x),Y(y),46,co,"i",ramp(t,T[j]+.4)) for j,(x,y,co,s) in enumerate(((1.3,8.1,OR,"energy"),(9.0,1.75,GR,"protein"),(-1.05,6.8,BL,"iron")))]
        [k.bead(X(x),Y(y),13,INK,ramp(t,T[2]+1.0+.15*i)) for i,(x,y) in enumerate(((0,9),(4,3),(4.5,2.5),(12,0)))]; u=ez((t-Q(c,1)-.4)/3.4); C_=38+(16.5-38)*u; a=ramp(t,Q(c,1)); P=[(x,(C_-2*x)/3) for x in(max(0,(C_-3*11.4)/2),min(13,C_/2))]; k.line([(X(x),Y(y)) for x,y in P],RD,7,a); k.text("everywhere on the line",1850,490,40,MUT,"i",a,"r"); k.text("cost",1850,300,46,MUT,"m",a,"r"); k.text(f"{C_:.1f}",1850,430,140,RD,"s",a,"r"); q=ramp(t,Q(c,1)+3.8); k.ring(X(4.5),Y(2.5),30,OR,6,q)
    def clerks(k,t,c):
        o=1-ramp(t,Q(c,1)-.2,.7); n=int(cl((t-Q(c,0)-3.4)/4.2)*120)
        for i in range(9): x=300+i*165; a=ramp(t,.4+.10*i)*o; fig(k,x,470,130,INK,a*.9); k.rect(x-52,500,104,70,(.20,.21,.22),a,8); [k.dot(x-34+q*17,520+w_*17,5,OR if (int(t*7)+i*3+q+w_*2)%7==0 else MUT,a) for q in range(5) for w_ in range(3)]
        for i in range(120): x=190+i%40*39; y=690+i//40*62; k.rect(x,y,30,46,OR if i<n else (.17,.18,.19),ramp(t,1.2)*o*.95,4)
        k.text(f"{n} working days",190,950,72,OR,"i",ramp(t,Q(c,0)+3.4)*o)
        a=ramp(t,Q(c,1)+.1); k.text("by trial",520,350,54,MUT,"i",a,"c"); k.text("$ 39.93",520,500,150,INK,"s",a,"c"); k.text("corner by corner",1400,350,54,MUT,"i",a,"c"); k.text("$ 39.69",1400,500,150,OR,"s",ramp(t,Q(c,1)+.4),"c"); k.rise("24 cents",W/2,780,130,Q(c,1)+3.6,t,RD,"i",al="c")
    def proof(k,t,c):
        yv=lambda v:940-(v-0)*0; Yc=lambda v:900-(v-8)*42; a=ramp(t,.3); x0,x1=560,1360; k.text("cost",x0-40,190,42,MUT,"m",a,"r"); [(k.line([(x0,Yc(v)),(x1,Yc(v))],LN,1.4,a*.6),k.text(str(v),x0-40,Yc(v)+12,36,MUT,"m",a,"r")) for v in(8,12,16,20,24)]
        dn=ez((t-.8)/3.0); u=24+(16.5-24)*dn; up=ez((t-Q(c,1)-1.8)/(c.e[1]+.6-Q(c,1)-1.8)); lo=8+(16.5-8)*up; k.rect(x0,Yc(25.4),x1-x0,max(0,Yc(u)-Yc(25.4)),BL,.24*a); k.line([(x0,Yc(u)),(x1,Yc(u))],BL,8,a); k.text("the plans",x1+40,Yc(u)-10,60,BL,"i",a); b=ramp(t,Q(c,1)+.2); k.rect(x0,Yc(lo),x1-x0,900-Yc(lo)+40,OR,.20*b); k.line([(x0,Yc(lo)),(x1,Yc(lo))],OR,8,b); k.text("the floor",x1+40,Yc(lo)+54,60,OR,"i",b)
        for i,(s,v,co) in enumerate((("energy","0",OR),("protein","0.50",GR),("iron","1.50",BL))): q=ramp(t,Q(c,1)+2.4+.4*i); k.text(s,96,560+i*86,48,co,"i",q); k.text(v,390,560+i*86,56,INK,"s",q,"r")
        k.text("price of a need",96,480,34,MUT,"m",ramp(t,Q(c,1)+2.2)); q=ramp(t,Q(c,2)+.2); k.rise("16.5 = 16.5",(x0+x1)/2,Yc(16.5)-50,100,Q(c,2)+.4,t,INK,"s",al="c")
    n2=lesson("m11",2); R0=rng(3); st=np.sort(R0.uniform(-8,8,60)); WV=lambda x:x*x+6*(1-np.cos(2*x)); BW=lambda x:x*x
    path={}
    for nm,g_ in(("b",lambda x:2*x),("w",lambda x:2*x+12*np.sin(2*x))):
        x=st.copy(); Z=[x.copy()]
        for _ in range(400): x=x-.008*g_(x); Z.append(x.copy())
        path[nm]=np.array(Z)
    fw=(np.abs(path["w"][-1])<.1).mean()
    def valley(k,t,c):
        for j,(nm,f,x0,s,co) in enumerate((("b",BW,500,"one valley",GR),("w",WV,1420,"ripples",RD))):
            t0=Q(c,0)+[2.0,5.0][j]-.6; a=ramp(t,.3+.3*j); X_=lambda v:x0+v*50; Y_=lambda v:860-v*7.6; pt=[(X_(v/20),Y_(f(v/20))) for v in range(-165,166)]; k.line(pt,MUT,6,a); i=int(cl((t-t0)/3.2)**1.6*400); P=path[nm][i]; cnt={}
            for q,v in enumerate(P): e=round(float(v)*(4 if i<395 else 2)); h=cnt.get(e,0); cnt[e]=h+1; k.bead(X_(v),Y_(f(v))-14-(h*7 if i>120 else 0),10,co if i<395 or abs(v)<.1 or nm=="b" else (.45,.46,.48),a)
            k.text(s,x0,985,62,co,"i",a,"c"); q=ramp(t,t0+3.4); k.text("all arrive" if j==0 else "1 in 5 arrives",x0,215,72,INK,"i",q,"c")
    return [S("cold",None,"larder",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("optimum"),"larder",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("guess",guess,gap=1.2,post=2.0),S("corner",corner,gap=1.4,post=2.4),S("clerks",clerks,gap=1.4,post=2.4),S("proof",proof,gap=1.2,post=2.6),S("valley",valley,gap=1.0,post=2.4),S("close",closing("Finding something good is work.","Proving that it is the best is mathematics.",300),"larderb",(1.0,1.08,0,0),lambda t:.12+.46*ramp(t,.4,1.5),post=2.6)]
