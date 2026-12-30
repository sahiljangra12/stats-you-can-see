"""Pictures of the films writing, objects, pipelines, failure, genes. Every number is calculated here, or is a number of the lesson."""
from films15 import *
# ------------------------------------------------------------------ writing
@film("writing",["Conference: Cortes and Lawrence 2021. Australia: Herbert and others 2013. The nurses are invented.",SRC3,MU])
def _():
    n=lesson("r12",1); bef=lambda s:len(n["words"](s.split("*")[0])); SA=n["A"].split("\n")[2]; SB=n["B"].split("\n")[2]; NA,NB=bef(SA),bef(SB); assert (NA,NB)==(19,3) and round(sum(bef(s) for s in n["A"].split("\n"))/3)==19 and round(sum(bef(s) for s in n["B"].split("\n"))/4)==3
    def lay(k,s,z,w,x,y,lh):
        o=[]; X=x
        for q in s.replace("*","§").split(" "):
            v=q.startswith("§"); q=q.strip("§"); l=k.wd(q+" ",z,"s")
            if X+l>x+w: X=x; y+=lh
            o.append((q,X,y,v)); X+=l
        return o
    def verb(k,t,c):
        T0,T1=Q(c,0),Q(c,1); s0=T0+2.0; s1=c.e[0]-2.2; g=ramp(t,T1-.3); seen=0; cnt=0; hit=0
        for q,x,y,v in lay(k,SA,72,1240,150,210,100):
            u=s0+(s1-s0)*seen/(NA+1); a=.22+.78*ramp(t,u,.25); hit=hit or v; k.text(q,x,y,72,OR if v else INK,"s",a*(1-.65*g)*ramp(t,.4)); 
            if not hit: seen+=len(n["words"](q)); cnt+=len(n["words"](q))*(t>u)
            elif v: seen+=1
        k.text(str(min(19,cnt)),1790,360,240,RD,"s",ramp(t,s0),"r"); k.text("words until the verb",1790,440,56,MUT,"i",ramp(t,s0),"r")
        for i,(q,x,y,v) in enumerate(lay(k,SB,84,1240,150,800,110)): k.text(q,x,y,84,OR if v else INK,"s",ramp(t,T1+.1+.10*i))
        k.text("3",1790,860,240,GR,"s",ramp(t,T1+1.0),"r"); k.text("words",1790,940,56,MUT,"i",ramp(t,T1+1.4),"r")
    ROW=(("Nurses with changing shifts","sleep badly."),("They sleep badly because of","a restless plan."),("So this plan was announced","four weeks before."),("And with four weeks’ notice","they slept 40 minutes longer."))
    def chain(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; k.text("known",150,120,64,BL,"i",ramp(t,T0+.2)); k.text("new",150+k.wd("known   ",64,"i"),120,64,OR,"i",ramp(t,T0+L*.26)); P=[]
        for i,(a_,b_) in enumerate(ROW):
            t0=.4 if i==0 else T0+L*(.42+.13*i); y=290+i*215; a=ramp(t,t0); b=ramp(t,T0+L*.26 if i==0 else t0+.5); w=k.text(a_,150,y,80,BL if i else mix(INK,BL,ramp(t,T0+.2)),"s",a) or k.wd(a_,80,"s"); x=150+w+34; k.text(b_,x,y,80,OR,"s",b); w2=k.wd(b_,80,"s"); 
            if i: xp,yp,wp=P[-1]; k.arrow(xp+wp*.35,yp+28,470,y-86,MUT,5,ramp(t,t0-.5),24)
            P.append((x,y,w2))
    r=rng(9); PM=r.permutation(166).tolist(); A1=set(PM[:43]); BO=set(PM[:22]); 
    def twice(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; q1=T0+L*.48
        for i in range(166):
            x,y=190+i%22*52,230+i//22*82; ac=i in A1; g=ramp(t,q1+.02*(PM.index(i)))*ac; h=ramp(t,T1+.03*(PM.index(i)%22))*ac; co=mix(mix((.30,.34,.40),OR,g),BL if i in BO else RD,h); a=ramp(t,.3+.004*i); k.rect(x,y,38,56,co,a,4); [k.line([(x+8,y+13+j*11),(x+30-(j==3)*9,y+13+j*11)],BG,2.6,.55*a) for j in range(4)]
        k.text("166 papers",190,150,68,MUT,"i",ramp(t,.6)); k.text("first committee: 43",190,985,84,OR,"i",ramp(t,q1+.6)); k.text("22",1780,560,300,BL,"s",ramp(t,T1+.3),"r"); k.text("the second one, too",1780,650,60,BL,"i",ramp(t,T1+.7),"r"); k.text("21 not",1780,985,110,RD,"s",ramp(t,T1+1.4),"r")
    assert round(3727*34/731)==173 and round(3727/731,1)==5.1
    def days(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ez((t-T1-1.0)/1.8); z=8.9; W34=34*z
        for i in range(6):
            sh=.1 if i==5 else 1; a=ramp(t,T0+L*.52+.18*i); x0,y0=170,300+i*105; x1,y1=170+i*(W34+6),560; x=x0+(x1-x0)*g; y=y0+(y1-y0)*g; co=mix(BL,GR,ramp(t,T0+L*.84)*(i==0)); k.rect(x,y,W34*sh,82,co,a*(1 if i==0 else 1-.35*ramp(t,T0+L*.84)*(1-g)),8)
        k.text("34 days for each proposal",170,250,72,INK,"i",ramp(t,T0+L*.54)*(1-g)); k.text("funded",170+W34+40,365,72,GR,"i",ramp(t,T0+L*.86)*(1-g)); k.text("3,727 proposals, 731 funded",170,150,64,MUT,"i",ramp(t,T0+1.4))
        k.text("173 days",170,900,230,OR,"s",ramp(t,T1+2.2)); k.text("written for one success",170,1000,76,INK,"i",ramp(t,T1+2.8))
    return [S("cold",None,"oak",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("writing"),"oak",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("verb",verb,gap=1.0,pre=1.0,post=2.8),S("chain",chain,pre=1.0,post=3.0),S("twice",twice,gap=1.6,pre=1.0,post=2.8),S("days",days,gap=1.0,pre=1.0,post=3.0),S("close",closing("Your wood is not too dark for him.","Mark the way.",850),"script",(1.0,1.07,0,0),lambda t:.18+.46*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ objects
@film("objects",["The museum, the reports and the sixty parts are invented. Everything is counted by the programs of the lesson.",SRC3,MU])
def _():
    TK,KD=("price","doors","label"),("adult","child")
    def wishes(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ramp(t,T1-.2); t1,t2=T0+L*.62,T0+L*.87; w1,w2=T1+.9,T1+1.5; k.text("a ticket for a class",960,120,84,OR,"i",ramp(t,T0+L*.30)*(1-g),"c"); k.text("a new task: guides",960,120,84,OR,"i",g*ramp(t,T1+.2),"c")
        def box_(x,y,nm,cells,op,new,a,w=400):
            h=190; e=w-48; k.rect(x,y,w,h,mix((.10,.115,.135),GR,.30*new),a,16); k.rect(x,y,w,h,mix(mix((.30,.34,.40),RD,op),GR,new),a,16,4+3*op); k.text(nm,x+24,y+66,64,INK,"i",a); n_=len(cells); [k.rect(x+24+j*(e/n_),y+96,e/n_-10,66,co,a*q,8) for j,(co,q) in enumerate(cells)]; [k.text(tx,x+24+j*(e/n_)+(e/n_-10)/2,y+142,34,BG,"b",a*q,"c") for j,(tx,q) in enumerate(zip((KD+("class",) if nm in TK+("guides",) else TK+("guides",)),[q for _,q in cells]))]
        k.text("by tasks",150,230,72,BL,"i",ramp(t,T0+L*.52)); k.text("by things",1000,230,72,BL,"i",ramp(t,T0+L*.80)); o=1-g
        for i,nm in enumerate(TK): p=ramp(t,t1+.35*i)*o; box_(150,280+i*215,nm,[(BL,1),(BL,1)]+([(OR,p)] if p>.004 or 1 else []),p,0,ramp(t,.4+.12*i))
        for i,nm in enumerate(KD): p=ramp(t,w2+1.0+.35*i)*g; box_(1000,280+i*215,nm,[(GR,1)]*3+[(OR,p)],p,0,ramp(t,.7+.12*i),700)
        q=ramp(t,t2)*o; q>.004 and box_(1000,280+2*215,"class",[(OR,1)]*3+[(OR,0)],0,1,q,700); q=ramp(t,w1)*g; q>.004 and box_(575,280,"guides",[(OR,1)]*2+[(OR,0)],0,1,q)
        k.text("3 opened",150,1010,96,RD,"s",ramp(t,t1+1.0)*o); k.text("0 opened",1000,1010,96,GR,"s",ramp(t,t2+.5)*o); k.text("0 opened",150,1010,96,GR,"s",ramp(t,w1+.6)*g); k.text("2 opened",1000,1010,96,RD,"s",ramp(t,w2+1.8)*g)
    n=lesson("c5",2); PR=n["P"]; assert n["out"] and len(n["out"])==1
    def list_(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; e1,e2=T0+L*.62,T0+L*.86; u=ramp(t,e1,.6); v=ez((t-e2)/1.0); g=ramp(t,T1-.2); od=sorted(range(5),key=lambda i:PR[i])
        for i,p in enumerate(PR):
            x0=190+i*310; x1=190+od.index(i)*310; x=x0+(x1-x0)*v; gone=od.index(i) in(0,4); d=ramp(t,e2+1.0)*gone; a=ramp(t,.4+.1*i)*(1-d)*(1-.0*g); y=240+180*ramp(t,e2+1.0)*gone; k.rect(x,y,280,190,mix((.12,.135,.155),RD,.45*u*(1-v*0)),a*(1-g),16); f=abs(2*u-1); s=f"{p:.0f}" if u<.5 else f"{p*1.2:.1f}"; k.text(s,x+140,y+130,120,INK,"s",a*f*(1-g),"c")
        k.text("one list, four reports",190,180,68,MUT,"i",ramp(t,.6)); k.text("first report: into euros",190,600,80,RD,"i",ramp(t,e1-.2)*(1-g)); k.text("second report: throws two away",190,710,80,RD,"i",ramp(t,e2-.2)*(1-g))
        E_=c.e[1]-T1
        for i,(a_,b_,co,f) in enumerate((("24","orders",INK,.02),("12","different results",RD,.17),("0","times all four right",RD,.36),("1","result, if each one has a copy",GR,.80))): q=ramp(t,T1+E_*f); y=(510,665,820,1000)[i]; k.text(a_,470,y,170 if i<3 else 190,co,"s",q,"r"); k.text(b_,520,y-8,80,INK if i<3 else GR,"i",q)
    n3=lesson("c5",3); U1,U2=n3["build"]("everybody uses everybody"),n3["build"]("six rooms, each with a counter"); R1,R2=n3["reach"](U1),n3["reach"](U2); w1,w2=R1.sum(0),R2.sum(0); assert round(w1.mean(),1)==44.4 and round(w2.mean(),1)==4.5
    def dist(U,s):
        D={s:0}; q=[s]
        for v in q:
            for i in np.flatnonzero(U[:,v]):
                if i not in D: D[i]=D[v]+1; q.append(i)
        return D
    s1=int(np.argmin(abs(w1-52)+100*(w1<40))); s2=next(i for i in range(60) if w2[i]==5 and i%10 not in(0,)); D1,D2=dist(U1,s1),dist(U2,s2); assert len(D1)==w1[s1] and len(D2)==5
    PO=[]
    for i in range(60): g_=i//10; a=-pi/2+g_*pi/3+pi/6; j=i%10; cx,cy=760+520*math.cos(a),560+330*math.sin(a); PO.append((cx-58*math.cos(a),cy-48*math.sin(a)) if j==0 else (cx+92*math.cos(j*2*pi/9+a),cy+86*math.sin(j*2*pi/9+a)))
    def ripple(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; tb=T1+(c.e[1]-T1)*.34; g=ramp(t,tb)
        for U,D,s,al,t0 in((U1,D1,s1,1-g,T0+L*.66),(U2,D2,s2,g,T1+(c.e[1]-T1)*.86)):
            if al<.004: continue
            f=lambda i:ramp(t,t0+.6*D[i],.4) if i in D else 0
            for i in range(60):
                for j in np.flatnonzero(U[i]): h=min(f(i),f(j)); k.line([PO[i],PO[j]],mix((.30,.34,.40),RD,h),2+2.5*h,al*ramp(t,.5+.02*i)*(.75+.25*h))
            for i in range(60): q=f(i); k.bead(*PO[i],15 if i%10 or al==1-g else 20,mix((.55,.60,.66),OR if i==s else RD,q),al*ramp(t,.3+.012*i))
        k.text("44",1810,420,250,RD,"s",ramp(t,T1+1.4)*(1-g),"r"); k.text("of 60",1810,510,76,INK,"i",ramp(t,T1+1.7)*(1-g),"r"); k.text("4 or 5",1810,420,190,GR,"s",ramp(t,c.e[1]-1.0),"r"); k.text("of 60",1810,510,76,INK,"i",ramp(t,c.e[1]-.8),"r"); k.text("on average",1810,1000,60,MUT,"i",ramp(t,T1+1.7),"r")
    return [S("cold",None,"workshop",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("objects"),"workshop",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("wishes",wishes,gap=1.2,pre=1.0,post=3.2),S("list",list_,gap=1.0,pre=1.0,post=2.8),S("ripple",ripple,gap=1.2,pre=1.0,post=3.2),S("close",closing("Next year, somebody will want to change your program.","Perhaps it is you.",220),"toolbox",(1.0,1.07,0,0),lambda t:.20+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ pipelines
@film("pipelines",["The nine steps, the rows and the two hundred nights are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n=lesson("e4",1); NT=n["night"]; TT=n["T"]; ST={1:"sales",2:"weather",3:"stock",4:"clean",5:"clean",6:"join",7:"totals",8:"forecast",9:"report"}; PX={1:(220,280),2:(220,560),3:(220,840),4:(560,280),5:(560,840),6:(900,560),7:(1230,330),8:(1230,780),9:(1580,560)}; CH=[1,4,6,8,9]; CP=NT(70)
    def plan(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; g=ramp(t,T0+L*.62)
        for b,(_,m,need) in TT.items():
            for a in need:
                hot=a in CH and b in CH; xa,ya=PX[a]; xb,yb=PX[b]; d=math.hypot(xb-xa,yb-ya); u=ramp(t,.8+.12*b); ux,uy=(xb-xa)/d,(yb-ya)/d; ra=92 if abs(uy)>.5 else 118; k.arrow(xa+ux*ra,ya+uy*ra,xb-ux*ra,yb-uy*ra,mix((.42,.47,.54),OR,g*hot),6+4*g*hot,u*(1 if hot else 1-.5*g),26)
        for b,(_,m,need) in TT.items(): x,y=PX[b]; hot=b in CH; a=ramp(t,.4+.1*b); k.rect(x-105,y-62,210,124,mix((.12,.135,.155),OR,.75*g*hot),a*(1 if hot else 1-.35*g),18); k.text(ST[b],x,y-2,52,INK,"i",a,"c"); k.text(f"{m} min",x,y+44,38,INK,"m",a*.85,"c")
        k.text("the longest chain",150,130,76,OR,"i",g); k.text("2 h 35",1790,1010,170,OR,"s",ramp(t,c.e[0]-1.0),"r")
    ANH=NT(180); MIS=NT(180,(1,2,3)); assert ANH[9][1]==415 and MIS[9][1]==335
    def broken(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[1]-T1; X=lambda m:230+(m-60)*3.95; a=ramp(t,.3); [k.line([(X(h*60),180),(X(h*60),945)],LN,2,a) for h in range(1,8)]; [k.text(f"{h}:00",X(h*60),1005,46,MUT,"m",a,"c") for h in range(1,8)]
        for b,(s,e) in CP.items():
            if s<180: u=cl((t-.5-(s-70)/110*(T0+1.0-.5))/((min(e,180)-s)/110*(T0+.5))); k.rect(X(s)+2,250,max(0,(X(min(e,180))-X(s)-4)*u),120,mix(BL,RD,ramp(t,T0+1.0)*(b==4)),1,8); u>.6 and k.text(str(b),(X(s)+X(min(e,180)))/2,332,62,BG,"b",ramp(u,.6,.3),"c")
        k.text("breaks",X(180)+16,328,72,RD,"i",ramp(t,T0+1.4)*(1-ramp(t,T1))); 
        [ (k.rect(X(180+30+i*46),265,150,90,(.12,.135,.155),ramp(t,T0+2.6+.2*i)*(1-ramp(t,T1)),10)) for i in(2,3,4,5)][:0]
        for y,P,t0,t9 in((480,ANH,T1+.5,T1+L*.42),(690,MIS,T1+L*.62,T1+L*.94)):
            sp=max(e for _,e in P.values())-180
            for b,(s,e) in P.items(): u=cl((t-t0-(s-180)/sp*(t9-t0))/((e-s)/sp*(t9-t0))); k.rect(X(s)+2,y,max(0,(X(e)-X(s)-4)*u),120,OR if b<4 else (RD if e>360 else GR),1,8); e-s>9 and u>.6 and k.text(str(b),(X(s)+X(e))/2,y+82,62,BG,"b",ramp(u,.6,.3),"c")
        k.line([(X(360),150),(X(360),945)],INK,5,a,[18,14]); k.text("breakfast",X(360),130,60,INK,"i",a,"c"); k.text("6:55",X(420)+8,580,110,RD,"s",ramp(t,T1+L*.42),"l"); k.text("5:35",X(335)-0,912,110,GR,"s",ramp(t,T1+L*.94),"r"); k.text("all again",X(180)-24,560,64,INK,"i",ramp(t,T1+.3),"r"); k.text("only the rest",X(180)-24,770,64,INK,"i",ramp(t,T1+L*.60),"r")
    def again(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; a1=int(600*cl((t-T0-L*.22)/(L*.26))); a2=int(1000*cl((t-T0-L*.70)/(L*.24))); g=ramp(t,T1+.9,.6); a3=int(1000*cl((t-T1-1.7)/1.6)); N0=a1+a2
        for i in range(1600):
            x,y=150+i%80*20.4,230+i//80*33
            if i<N0 and g<.996: k.rect(x,y,16,26,BL if i<600 else OR,1-g,3)
            if i<a3: k.rect(x,y,16,26,GR,1,3)
            elif i<1000 and (t<T0+L*.2 or g>.5): k.rect(x,y,16,26,(.12,.135,.155),ramp(t,.3)*(1 if t<T0+L*.2 else (g-.5)*2),3)
        nn=a3 if a3>0 else N0; k.text(f"{nn:,}",1790,1040,180,(GR if a3 else RD if N0>1000 else INK) if nn else MUT,"s",ramp(t,T0+L*.2)*(1 if a3 or g<.3 else 0),"r"); k.text("1,000 rows",150,150,72,INK,"i",ramp(t,.5)); k.text("the line goes dead",150,1020,80,RD,"i",ramp(t,T0+L*.47)*(1-ramp(t,T0+L*.68))); k.text("once more",150,1020,80,OR,"i",ramp(t,T0+L*.69)*(1-ramp(t,T1))); k.text("first clear the day",150,1020,80,GR,"i",ramp(t,T1+.4))
    n3=lesson("e4",3); tr,no=n3["truth"]/1e6,n3["now"]/1e6; assert f"{tr:.2f} {no:.2f}"=="8.50 12.29"
    def lamp(k,t,c):
        T0,T1=Q(c,0),Q(c,1); g=ramp(t,T1-.2); bad=ramp(t,c.e[0]-1.4)
        for i in range(200):
            x,y=190+i%25*64.2,210+i//25*66; q=ramp(t,.4+.012*i); y_=y; r_=19; co=mix(GR,RD,bad*(i==120)); a=q*(1-.0*g); k.dot(x,y_,r_*1.9,co,.10*a); k.bead(x,y_,r_+4*bad*(i==120),co,a)
        x,y=190+120%25*64.2,210+120//25*66; k.ring(x,y,44,RD,5,bad)
        for i,(v,nm,co,t0) in enumerate(((tr,"true",GR,T1+.2),(no,"calculated",RD,T1+1.0))): yy=780+i*135; q=ramp(t,t0); k.text(nm,430,yy+74,68,INK,"i",q,"r"); k.rect(460,yy,v*72*out((t-t0)/1.1),100,co,q,8); k.text(f"{v:.2f} million",480+v*72,yy+74,64,co,"m",ramp(t,t0+.8)); 
    return [S("cold",None,"bedside",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("pipelines"),"bedside",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("plan",plan,pre=1.0,post=2.8),S("broken",broken,gap=1.0,pre=1.4,post=3.0),S("again",again,gap=1.0,pre=1.0,post=2.8),S("lamp",lamp,gap=1.2,pre=1.0,post=3.0),S("close",closing("A green lamp only says that nobody has complained.","Ask the numbers.",850),"lamps",(1.0,1.07,0,0),lambda t:.22+.44*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ failure
@film("failure",["The parts, the requests and the slow server are simulated by the programs of the lesson.",SRC3,MU])
def _():
    A6=1-.999**6; assert round(A6*8760)==52
    def chain(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; M=c.e[1]-T1; tw=ramp(t,T1+.3); ed=ramp(t,T1+M*.55); br=ramp(t,T0+L*.62)
        for i in range(6):
            x=290+i*268
            for j in range(2):
                a=ramp(t,T0+.6+.2*i) if j==0 else tw*ramp(t,T1+.3+.1*i); y=(430 if j==0 else 430)+(-105 if j==0 else 105)*tw; k.rect(x-95,y-80,190,160,(.12,.135,.155),a,24); k.rect(x-95,y-80,190,160,mix(BL,RD,ed),a,24,6); k.text("99.9",x,y+24,76,INK,"s",a,"c")
            if i<5: b=ramp(t,T0+.8+.2*i); k.line([(x+95,430),(x+173,430)],MUT,8,b)
        ed>0 and k.line([(150,430),(1770,430)],RD,8,ed,[26,16]); k.text("one common reason",1770,700,64,RD,"i",ed,"r")
        g=1-ramp(t,T1); k.text("52 hours a year",150,960,190,RD,"s",ramp(t,c.e[0]-1.4)*g); k.text("3 minutes",150,960,190,GR,"s",ramp(t,T1+1.6)*(1-ed)); k.text("2.7 hours",150,960,190,RD,"s",ramp(t,c.e[1]-1.0)); k.text("out of order",1770,960,76,MUT,"i",ramp(t,c.e[0]-1.0),"r")
    n=lesson("e9",2); C1,G1,_=n["storm"](5,n["at_once"]); C2,G2,_=n["storm"](5,n["at_once"],limit=200); assert C1.max()==540 and C2.max()==630
    def storm_(CA,GO,t0,t1,k,t,ym,hold):
        X=lambda s:190+(s-20)*20.5; Y=lambda v:890-v/ym*700; a=ramp(t,.3); u=20+cl((t-t0)/(t1-t0))*76; m=int(u); k.rect(X(30),190,X(40)-X(30),700,OR,.12*a); k.text("standstill",X(35),170,56,OR,"i",a,"c")
        for s in range(20,min(96,m+1)): q=1 if s<m else u-m; b=90; k.rect(X(s),Y(CA[s]*q),18.5,890-Y(CA[s]*q),RD,.85); k.rect(X(s),Y(min(b,CA[s]*q)),18.5,890-Y(min(b,CA[s]*q)),(.36,.42,.50),1)
        k.line([(X(20),890),(X(96),890)],MUT,3,a); k.line([(X(20),Y(120)),(X(96),Y(120))],INK,4,a,[16,12]); k.text("can do 120",X(96)+0,Y(120)-22,56,INK,"i",a,"r"); P=[(X(s)+9,Y(GO[s])) for s in range(20,min(96,m+1))]; len(P)>1 and k.line(P,GR,9)
        k.text("green: answered in time",190,990,64,GR,"i",ramp(t,.8))
    def storm(k,t,c):
        T0,T1=Q(c,0),Q(c,1); storm_(C1,G1,T0-.4,c.e[0]+1.0,k,t,700,0); k.text("540",1750,300,190,RD,"s",ramp(t,c.e[0]-1.4),"r"); k.text("they have all given up",1750,990,80,RD,"i",ramp(t,T1+2.4),"r")
    def no(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; storm_(C2,G2,T0+L*.12,c.e[0]-.4,k,t,700,0); k.text("“Not now.”",1750,360,170,INK,"i",ramp(t,T0+L*.22),"r"); k.text("and the queue melts",1750,990,80,GR,"i",ramp(t,c.e[0]-.9),"r")
    n3=lesson("e9",3); d=n3["d"]; SV=[f"s{i}" for i in range(1,9)]; MT=d.groupby(["version","server"]).slow.mean(); BV=d.groupby("version").slow.mean(); BS=d.groupby("server").slow.mean(); assert round(BV["v9"]*100)==12 and round(BS["s6"]*100)==24 and MT["v9","s6"]==1
    def find(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ramp(t,T1+.1); X=lambda j:420+j*165; k.text("which server?",420,180,72,INK,"i",ramp(t,T0+L*.72)); k.text("which version?",380,1000,72,INK,"i",ramp(t,T0+L*.55),"r") if 0 else None
        for j,s in enumerate(SV): a=ramp(t,T0+L*.70+.06*j); v=BS[s]; k.rect(X(j),220,148,130,mix((.12,.135,.155),RD,min(1,v*1.6)),a,12); k.text(s,X(j)+74,300,58,INK,"m",a,"c"); v>.01 and k.text("24%",X(j)+74,410,62,RD,"b",ramp(t,T0+L*.86),"c")
        for i,vv in enumerate(("v8","v9")):
            a=ramp(t,T0+L*.52+.1*i); v=BV[vv]; y=480+i*200; k.rect(170,y,190,170,mix((.12,.135,.155),RD,min(1,v*1.6)),a,12); k.text(vv,265,y+102,72,INK,"m",a,"c"); v>.01 and k.text("12%",150,y+102,62,RD,"b",ramp(t,T0+L*.66),"r")
            for j,s in enumerate(SV): hot=MT[vv,s]>.5; b=ramp(t,T1+.1+.04*j+.05*i); k.rect(X(j),y,148,170,mix((.12,.135,.155),RD if hot else GR,1 if hot else .22),b,12); hot and k.text("100%",X(j)+74,y+100,56,INK,"b",ramp(t,T1+1.0),"c")
        k.text("3 of 100 are slow",420,1010,90,RD,"i",ramp(t,T0+L*.36)*(1-g)); k.text("one version, on one server",420,1010,90,INK,"i",ramp(t,T1+.8))
    return [S("cold",None,"ropes",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("failure"),"ropes",(1.08,1.12,0,0),(.05,.60),pre=5.2,post=0),S("chain",chain,gap=1.2,pre=1.0,post=3.0),S("storm",storm,gap=1.4,pre=1.0,post=2.8),S("no",no,pre=1.0,post=2.8),S("find",find,gap=1.0,pre=1.0,post=3.0),S("close",closing("Do not ask whether it will break.","Ask what happens then.",840),"ropesb",(1.0,1.07,0,0),lambda t:.28+.38*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ genes
@film("genes",["Tumour samples: Khan and others 2001, from the collection ISLR. Many are cells grown in the laboratory.",SRC3,MU])
def _():
    r=rng(12); LT="ACGT"; BK=[int(v) for v in r.integers(0,4,26)]; MD=13; AL=(BK[MD]+2)%4; ROWS=[]
    for i in range(10): s=int(r.integers(1,7)) if i else 5; w=int(r.integers(13,18)); s=max(0,min(26-w,s if s+w>MD+1 else MD-w+4)); ROWS.append((s,w,i%2==0,(s+3) if i==3 else None))
    def scraps(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; z=62; X=lambda j:154+j*z; tl=lambda ch,x,y,co,a,ic=INK:(k.rect(x,y,56,64,co,a,7),k.text(ch,x+28,y+48,48,ic,"m",a,"c"))
        [tl(LT[b],X(j),130,(.86,.83,.74),ramp(t,.3+.02*j),(.10,.09,.08)) for j,b in enumerate(BK)]; k.text("the book",150,100,58,MUT,"i",ramp(t,.5)); g=ramp(t,T0+L*.50); hh=ramp(t,T1+.6)
        for i,(s,w,alt,mis) in enumerate(ROWS):
            t0=T0+.4+.26*i if i<1 else T0+.7+.22*i; u=ez((t-t0)/1.2); a=ramp(t,t0,.3)*(1 if i==0 or t>T1-.2 else 1-.72*g); dx=(1-u)*(420 if i%2 else -380); dy=(1-u)*300; y=236+i*72+dy
            for j in range(s,s+w):
                ch=AL if (alt and j==MD) else (BK[j]+1)%4 if j==mis else BK[j]; df=ch!=BK[j]; q=(g if (i==0 and j==MD) else hh) if df else 0; tl(LT[ch],X(j)+dx,y,mix((.15,.18,.22),(OR if j==MD else (.5,.5,.55)),q),a)
        k.rect(X(MD)-7,118,70,88,OR,ramp(t,T0+L*.52),10,5); k.text("a misprint?",1790,1040,90,OR,"i",ramp(t,T0+L*.60)*(1-ramp(t,T1)),"r"); k.text("half of them say the same",1790,1040,90,OR,"i",ramp(t,T1+1.0),"r")
    n=lesson("p3",3); XX,y,le,te,G=n["X"],n["y"],n["learn"],n["test"],n["G"]; Z=XX[:,G[:20]]; m_=Z[le].mean(0); s_=Z[le].std(0); Z=(Z-m_)/s_; V_=np.linalg.svd(Z[le],full_matrices=False)[2][:2]; P2=Z@V_.T; lo,hi=P2.min(0),P2.max(0); P2=(P2-lo)/(hi-lo); KC=dict(BL=BL,EWS=OR,NB=GR,RMS=RD); TI=np.flatnonzero(te); LI=np.flatnonzero(le); RK={int(K_):sum(n["nearest"](XX[le],y[le],XX[te],G[:K_])==y[te]) for K_ in(1,2,5,10,100,2308)}; assert [int(v) for v in RK.values()]==[8,13,16,19,20,15]
    XY=lambda i:(230+P2[i,0]*1330,930-P2[i,1]*740)
    def types(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; g=ramp(t,T0+L*.36,1.0); tn=T0+L*.80; r_=rng(3)
        for q,i in enumerate(LI): a=ramp(t,.3+.012*q); jx,jy=r_.normal(0,1,2); x,yy=XY(i); x0,y0=900+230*jx,560+150*jy; u=ez((t-T0-L*.30-.008*q)/1.6); k.bead(x0+(x-x0)*u,y0+(yy-y0)*u,24,mix((.38,.45,.85),KC[y[i]],g),a)
        for q,i in enumerate(TI): b=ramp(t,tn+.10*q,.4); x,yy=XY(i); b>0 and (k.dot(x,yy,21,BG,b),k.ring(x,yy,21,KC[y[i]],7,b),k.dot(x,yy,6,INK,b))
        for nm in KC: I=[i for i in range(83) if y[i]==nm]; x=float(np.mean([XY(i)[0] for i in I])); yy=float(np.min([XY(i)[1] for i in I])); k.text(nm,*((x,max(110,yy-44)) if nm!="RMS" else (max(XY(i)[0] for i in I)+110,float(np.mean([XY(i)[1] for i in I])))),84,KC[nm],"i",ramp(t,T0+L*.58),"c")
        k.text("20 new samples",1790,1030,80,INK,"i",ramp(t,tn+.6),"r"); k.text("63 samples, 20 genes",150,1030,64,MUT,"i",ramp(t,T0+L*.62))
    def many(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; KS=list(RK); TT_=dict(zip(KS,(.5,.7,.9,T0+1.2,T0+L*.42,T0+L*.62))); X=lambda i:210+i*270; a=ramp(t,.3); k.line([(150,880),(1790,880)],MUT,3,a); k.line([(150,880-20*34),(1790,880-20*34)],LN,3,a,[14,12]); k.text("20 of 20",150,180,54,MUT,"i",a)
        for i,K_ in enumerate(KS): v=int(RK[K_]); q=out((t-TT_[K_])/.9); co=RD if K_==2308 else GR if K_ in(10,100) else BL; k.rect(X(i),880-v*34*q,190,v*34*q,co,1,10); k.text(str(v),X(i)+95,880-v*34+110,110,BG,"s",ramp(t,TT_[K_]+.5),"c"); k.text(f"{K_:,}",X(i)+95,950,64,INK,"m",a,"c")
        k.text("genes",1790,1030,64,MUT,"i",a,"r")
    AP,AN=np.mean([n["folds"](s,True) for s in n["lots"]]),np.mean([n["folds"](s,False) for s in n["lots"]]); assert round(AP*100)==56 and round(AN*100)==29
    def lots(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; M=c.e[1]-T1; g=ramp(t,T1-.15,.5); o=1-ramp(t,T1-.7,.5)
        if o>.004:
            for i in range(20): x,yy=300+i%10*146,400+i//10*180; q=ramp(t,T0+L*.62+.07*i); hit=i<12; k.bead(x,yy,54,mix((.20,.23,.27),GR if hit else RD,q),o*ramp(t,.3+.03*i))
            k.text("twenty genes, drawn by lot",230,250,84,INK,"i",ramp(t,T0+L*.36)*o); k.text("11.7 of 20",1700,860,190,GR,"s",ramp(t,c.e[0]-1.0)*o,"r")
        if g>.004:
            nm=("BL","EWS","NB","RMS"); s=n["lots"][0]
            for i in range(63): x,yy=150+i%21*78,210+i//21*112; u=ez((t-T1-.3-.02*i)/.8); w=abs(2*u-1); lb=y[le][i] if u<.5 else s[i]; k.rect(x+32*(1-w),yy,64*w,92,KC[lb],g,8); w>.5 and k.text(lb,x+32,yy+58,28,BG,"b",g*(w-.5)*2,"c")
            k.text("the names are dealt out",150,160,72,INK,"i",ramp(t,T1+.6))
            for i,(v,nm_,co,t0) in enumerate(((AP,"careless",RD,T1+M*.70),(AN,"careful",GR,T1+M*.70+1.6))): yy=640+i*160; q=ramp(t,t0); k.text(nm_,430,yy+82,72,INK,"i",q,"r"); k.rect(460,yy,v*1300*out((t-t0)/1.0),116,co,q,10); k.text(f"{v:.0%} right",490+v*1300,yy+84,84,co,"s",ramp(t,t0+.7))
            k.text("and there is nothing to find",150,1020,72,MUT,"i",ramp(t,T1+M*.35))
    return [S("cold",None,"helix",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("genes"),"helix",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("scraps",scraps,gap=1.0,pre=1.0,post=2.8),S("types",types,pre=1.0,post=3.2),S("many",many,pre=1.0,post=2.8),S("lots",lots,gap=1.2,pre=1.0,post=3.4),S("close",closing("Genes can say a lot about a tumour.","And much less about tomorrow.",850),"cells",(1.0,1.07,0,0),lambda t:.28+.40*ramp(t,.4,1.5),post=2.4)]
