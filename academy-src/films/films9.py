"""Pictures of the films likelihood, counterfactual, testing, winner, backprop. Every number is calculated here, or is a number of the lesson."""
from films8 import *
def fish(k,x,y,s,c,a=1.):
    k.c.save(); k.c.translate(x,y); k.c.scale(s,s*.46); k.c.new_path(); k.c.arc(0,0,1,0,7); k.c.restore(); k.col(c,a); k.c.fill(); k.poly([(x+s*.72,y),(x+s*1.5,y-s*.44),(x+s*1.34,y),(x+s*1.5,y+s*.44)],c,a); k.dot(x-s*.58,y-s*.10,s*.09,(.05,.05,.06),a)
GF=(.40,.44,.46)
# ------------------------------------------------------------------ likelihood
@film("likelihood",["The lake is an example. The flashes are simulated. Patients: Freireich and others 1963, and Gehan 1965. A lesson about a method, not advice about a treatment.",SRC3,MU])
def _():
    n1=lesson("s6",1); n3=lesson("s6",3); lak,Lk=n1["lakes"],n1["L"]; assert n1["best"]==1000 and n1["near"][0]==579 and n1["near"][-1]==2081; r=rng(5); mk=set(r.permutation(80)[:8].tolist())
    def mark(k,t,c):
        T1=Q(c,1); o=1-ramp(t,T1-.6,.8); go=ez((t-Q(c,0)-5.0)/2.0)
        for i in range(100): x=190+i%20*82+go*(120+i*7%90); y=300+i//20*110+go*30*math.sin(i*1.7); h=ramp(t,Q(c,0)+2.4+.016*i,.3); fish(k,x,y,25,mix(GF,OR,h),ramp(t,.4+.012*i)*o*(1-.75*go))
        k.text("100 with a mark",150,960,84,OR,"i",ramp(t,Q(c,0)+3.6)*o)
        for i in range(80): a=ramp(t,T1+.2+.014*i); h=ramp(t,T1+3.0+.02*i,.3) if i in mk else 0; fish(k,190+i%16*102,300+i//16*118,32,mix(GF,OR,h),a)
        k.text("8 of 80",1770,975,150,OR,"s",ramp(t,T1+3.6),"r")
    def worlds(k,t,c):
        for j,(N,t0,co) in enumerate(((300,Q(c,1)-.2,RD),(1000,c.e[1]-.2,OR),(4000,Q(c,1)+4.4,RD))):
            e=80*100/N; n=round(e); x0=150+j*590; a=ramp(t,t0); s=set(rng(j+2).permutation(80)[:n].tolist()); k.text(f"{N:,} fish",x0,285,72,INK,"i",a)
            for i in range(80): fish(k,x0+16+i%10*49,350+i//10*52,15,mix(GF,OR,ramp(t,t0+.7+.012*i,.3)) if i in s else GF,a*(1 if i in s else .8))
            k.text(f"{n}",x0,880,130,co,"s",ramp(t,t0+1.6)); k.text("marks to expect",x0+k.wd(str(n),130)+18,880,44,MUT,"i",ramp(t,t0+1.8))
        k.text("8 were in the net",1770,170,64,OR,"i",ramp(t,.4),"r")
    def hill(k,t,c):
        X=lambda v:200+v/4000*1520; Y=lambda v:850-v*600; P=[(X(n),Y(math.exp(l-Lk.max()))) for n,l in zip(lak[::12],Lk[::12]) if n<=4000]; a=ramp(t,.3); w=ramp(t,Q(c,1)+1.4)
        if w>0: q=[p for p,n in zip(P,lak[::12]) if 579<=n<=2081]; k.poly([(q[0][0],Y(0))]+q+[(q[-1][0],Y(0))],BL,.32*w); k.text("580",X(579),930+50,60,BL,"s",w,"c"); k.text("2,080",X(2081),930+50,60,BL,"s",w,"c")
        axis(k,200,1720,850,(0,1000,2000,3000,4000),X,a,None,lambda v:f"{v:,}",30); u=out((t-.6)/3.0); e=k.part(P,u,BL,8); u<1 and k.dot(*e,11,INK); q=ramp(t,Q(c,0)+3.4); k.line([(X(1000),Y(0)),(X(1000),Y(1))],OR,5,q); k.dot(X(1000),Y(1),14,OR,q); k.text("1,000",X(1000)+34,Y(1)+26,120,OR,"s",q); k.text("fish in the lake",1720,990,44,MUT,"i",a*(1-w),"r"); k.text("how well it explains the catch",1720,190,48,MUT,"i",a,"r")
    n2=lesson("s6",2); H=n2["hits"]; cm=np.cumsum(H)/np.arange(1,5001); ml=[n2["most_likely"](H[:n]) for n in range(1,201)]
    def light(k,t,c):
        X=lambda v:960+(v-3)*62; ys,yl=860,330; a=ramp(t,.4); k.rect(0,ys,W,H_-ys if 0 else 220,(.13,.12,.10),a); k.line([(0,ys),(W,ys)],(.55,.50,.40),4,a); T=Q(c,0)+2.4; n=int(cl((t-T)/7.5)**1.5*200); 
        for i in range(max(0,n-3),n): k.line([(X(3),yl),(X(3)+(H[i]-3)*62,ys)],OR,5,.25+.25*(i-n+3))
        for i in range(n): -200<X(H[i])<2100 and k.dot(X(H[i]),ys+22+(i*37%60),7,OR,.8)
        k.rect(X(3)-20,yl-70,40,70,(.80,.78,.72),a,4); k.dot(X(3),yl-84,20,OR,a*(.7+.3*math.sin(t*7))); k.rect(X(3)-150,yl,300,26,(.24,.22,.19),a,13)
        if n>2: s=ramp(t,Q(c,1)-.4); xm=max(70,min(1850,X(cm[n-1]))); k.arrow(xm,ys-190,xm,ys-14,RD,8,max(s,.0),34); k.text("mean",xm+(24 if xm>X(3) else -24),ys-150,64,RD,"i",s,"l" if xm>X(3) else "r"); z=ramp(t,Q(c,1)+3.6); xl=X(ml[n-1]); k.arrow(xl,ys-330,xl,ys-14,GR,8,z,34); k.text("most likely",xl-26,ys-270,64,GR,"i",z,"r")
        k.text(f"{n} flashes",1770,200,60,INK,"i",ramp(t,T),"r")
    d=n3["d"]; g=d[d.treatment=="6-MP"].sort_values(["weeks","ended"],ascending=[True,False]); wk,en=g.weeks.to_numpy(),g.ended.to_numpy(); assert len(wk)==21 and (en==0).sum()==12; ra=9/359; rb=9/wk[en==1].sum(); assert round(rb,3)==.083
    def weeks(k,t,c):
        z=ramp(t,Q(c,1)+.1,1.0); k.text("weeks without relapse, with the drug",150,175,60,INK,"i",ramp(t,.4))
        for i in range(21):
            y=232+i*35; w=wk[i]*34*out((t-.5-.05*i)/.9); co=BL if en[i] else GR; a=ramp(t,.4+.05*i)*(1-.86*z*(1-en[i])); k.rect(150,y,w,22,co,.9*a,5); en[i] and k.dot(150+w,y+11,12,RD,a*ramp(t,1.6+.05*i)); en[i] or k.arrow(150+w+2,y+11,150+w+58,y+11,GR,6,a*ramp(t,Q(c,0)+3.4+.05*i),22)
        o=1-ramp(t,Q(c,1)-.2,.5); k.text("still well",1770,330,72,GR,"i",ramp(t,Q(c,0)+3.6)*o,"r"); k.text(f"{ra:.3f}",1770,560,130,INK,"s",ramp(t,Q(c,0)+1.0)*o,"r"); k.text("relapses a week",1770,625,44,MUT,"i",ramp(t,Q(c,0)+1.0),"r"); k.text(f"{rb:.3f}",1770,560,150,RD,"s",ramp(t,Q(c,1)+1.2),"r")
    return [S("cold",None,"lake",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.4,gap=1.2),S("title",T_("likelihood"),"lake",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("mark",mark,gap=2.2,pre=1.0,post=2.6),S("worlds",worlds,gap=1.0,pre=1.0,post=2.8),S("hill",hill,gap=1.6,pre=1.2,post=2.4),S("light",light,gap=1.0,pre=1.0,post=2.4),S("weeks",weeks,gap=1.4,pre=1.0,post=2.4),S("close",closing("You will never see all the fish.","Ask which lake would not surprise you.",300),"shoal",(1.0,1.07,0,0),lambda t:.10+.42*ramp(t,.4,1.5),post=2.4)]
H_=1080
# ------------------------------------------------------------------ counterfactual
@film("counterfactual",["The eight people are an example. Programme: National Supported Work, after LaLonde 1986, and Dehejia and Wahba 1999. Earnings in the year 1978.",SRC3,MU])
def _():
    n1=lesson("r6",1); y0,y1=n1["y0"],n1["y1"]; cmp_=n1["compare"]; st_=y0>=23; assert np.allclose(cmp_(st_),(12,.5,11.5)) and np.allclose(cmp_(~st_),(-8,3.5,-11.5)); D70=np.array([v[0] for v in n1["every"]]); assert len(D70)==70 and abs(D70.mean()-2)<1e-9
    def two(k,t,c):
        a=ramp(t,.4); P=lambda s:[(560+u*760,540+s*230*ez(u)) for u in[i/40 for i in range(41)]]; k.line([(230,540),(560,540)],INK,8,a); T0,T1=Q(c,0)+1.8,Q(c,0)+3.6; gone=ramp(t,Q(c,1)+1.4,1.2)
        k.part(P(-1),out((t-T0)/1.2),OR,8); [k.line(P(1)[i:i+2],mix(BL,(.25,.27,.28),gone),8,ramp(t,T1+i*.03)) for i in range(0,40,2 if gone>.5 else 1)]
        fig(k,230,540,170,INK,a); u=ramp(t,T0+1.0); k.dot(1400,310,86,OR,u); k.text("with",1520,330,84,OR,"i",u); u=ramp(t,T1+1.0); k.dot(1400,770,86,mix(BL,(.12,.13,.14),gone),u); k.ring(1400,770,86,mix(BL,MUT,gone),4,u); k.text("without",1520,790,84,mix(BL,MUT,gone),"i",u); k.text("?",1400,808,120,INK,"s",gone,"c"); k.text("happens",1520,400,48,MUT,"i",ramp(t,Q(c,1)+.2)); k.text("nobody ever sees it",1520,860,48,MUT,"i",gone)
    def people(k,t,c,tk,ti,co,see,eff,b):
        Y=lambda v:880-v*17.5; T=ramp; m1=y1[tk].mean(); m0=y0[~tk].mean(); hid=T(t,Q(c,1)+(1.6 if b else 1.6)); k.text(ti,150,170,72,INK,"i",T(t,.4)); k.line([(150,880),(1340,880)],MUT,2.5,T(t,.3))
        for i in range(8):
            x=170+i*146; on=tk[i]; v=y1[i] if on else y0[i]; u=y0[i] if on else y1[i]; a=T(t,.5+.1*i); col=OR if on else BL; h=out((t-.6-.1*i)/.9); k.rect(x,Y(v*h),104,880-Y(v*h),mix(GF,col,T(t,Q(c,0)+2.8)),.92*a,8); fig(k,x+52,975,62,mix(MUT,col,T(t,Q(c,0)+2.8)),a); hid>0 and k.line([(x-6,Y(u)),(x+110,Y(u))],INK,5,hid,[12,8])
        q=T(t,Q(c,1)-.6); L=[(x_,x_) for x_ in()]; k.line([(150,Y(m1)),(1400,Y(m1))],OR,4,q,[4,10]); k.line([(150,Y(m0)),(1400,Y(m0))],BL,4,q,[4,10]); k.arrow(1410,Y(m0),1410,Y(m1),co,8,T(t,Q(c,1)+.2),30); k.text(("+" if see>0 else "−")+str(abs(see)),1840,470,190,co,"s",T(t,Q(c,1)+.3),"r"); k.text("is what one sees",1840,540,48,INK,"i",T(t,Q(c,1)+.5),"r"); k.text(eff,1840,760,120,GR,"s",T(t,Q(c,1)+2.4),"r"); k.text("is the effect on them",1840,825,48,INK,"i",T(t,Q(c,1)+2.6),"r")
    def compare(k,t,c): people(k,t,c,st_,"The keen come",RD,12,"+0.5",0)
    def weak(k,t,c): people(k,t,c,~st_,"The office sends",RD,-8,"+3.5",1)
    order=rng(3).permutation(70); hts={}; pos={}
    for i in order: v=round(D70[i]/1)*1; pos[i]=(v,hts.get(v,0)); hts[v]=hts.get(v,0)+1
    def lot(k,t,c):
        X=lambda v:960+(v-2)*76; a=ramp(t,.3); k.line([(X(-9),850),(X(13),850)],MUT,3,a); [k.text(f"{v:+d}".replace("-","−") if v else "0",X(v),915,42,MUT,"m",a,"c") for v in(-8,-4,0,4,8,12)]; k.head("Four of eight, drawn by lot",.4,t)
        for q,i in enumerate(order): v,h=pos[i]; t0=Q(c,0)+1.6+.085*q; u=ez((t-t0)/.5); k.bead(X(v),190+(820-h*52-190)*u,24,BL,ramp(t,t0,.2))
        z=ramp(t,Q(c,1)+.5); k.line([(X(2),240),(X(2),850)],OR,6,z); k.text("+2",X(2)+30,340,140,OR,"s",ramp(t,Q(c,1)+2.0)); k.text("the truth",X(2)+34,400,52,INK,"i",ramp(t,Q(c,1)+2.0))
    E=lesson("r6",3)["E"].earned_1978; e1,e0,es=E["course"],E["lot"],E["survey"]; assert round(e1-e0)==1794 and round(e1-es)==-635
    def jobs(k,t,c):
        z=ramp(t,Q(c,1)+.2,1.0); hh=lambda v:v*.088
        for j,(v,s,co,t0,x) in enumerate(((e1,"in the programme",OR,1.0,190),(e0,"not drawn",BL,Q(c,0)+4.2,600),(es,"from a survey",MUT,Q(c,1)+.4,1010))): a=ramp(t,t0); h=hh(v)*out((t-t0)/1.1); fade=1-.75*z*(j==1); k.rect(x,880-h,310,h,co,.92*a*fade,10); k.text(f"{v:,.0f}",x+155,880-h-26,72,INK,"s",ramp(t,t0+.6)*fade,"c"); k.text(s,x+155,945,46,MUT,"i",a*fade,"c")
        k.line([(150,880),(1360,880)],MUT,2.5,ramp(t,.4)); k.text("earned in 1978, in dollars",150,170,60,INK,"i",ramp(t,.6)); k.text("+1,794",1840,520,170,GR,"s",ramp(t,Q(c,0)+7.6)*(1-z),"r"); k.text("−635",1840,520,190,RD,"s",ramp(t,Q(c,1)+3.6),"r"); k.text("against the lot",1840,590,52,INK,"i",ramp(t,Q(c,0)+7.6)*(1-z),"r"); k.text("against the survey",1840,590,52,INK,"i",ramp(t,Q(c,1)+3.6),"r")
    return [S("cold",None,"points",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.4,gap=1.2),S("title",T_("counterfactual"),"points",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("two",two,gap=1.4,pre=1.2,post=2.2),S("compare",compare,gap=1.4,pre=1.4,post=3.2),S("weak",weak,gap=1.4,pre=1.2,post=2.8),S("lot",lot,gap=1.4,pre=1.0,post=3.0),S("jobs",jobs,gap=1.8,pre=1.4,post=2.4),S("close",closing("There is only one train.","So choose with care who stands in for the other.",300),"pointsb",(1.0,1.07,0,0),lambda t:.12+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ testing
@film("testing",["Mars Climate Orbiter: Mishap Investigation Board, Phase I Report, NASA, November 1999. The pictures of the craft and of Mars are free drawings.","The heights are drawn to scale, the bend of the planet is not.",SRC3,MU])
def _():
    n1=lesson("c9",1); n3=lesson("c9",3)
    def units(k,t,c):
        a=ramp(t,.4); T=Q(c,0)
        for j,(s,u,co,t0) in enumerate((("the first program","pounds of force",OR,T+.8),("the next program","newtons",BL,T+3.4))): x=170+j*1010; q=ramp(t,t0-.8); k.rect(x,250,570,250,(.13,.14,.155),q,20); k.rect(x,250,570,250,co,q,20,st=4); k.text(s,x+285,335,50,MUT,"i",q,"c"); k.text(u,x+285,430,74,co,"i",ramp(t,t0),"c")
        u=ez((t-T-4.4)/1.6); q=ramp(t,T+3.6); k.arrow(760,375,1160,375,MUT,5,ramp(t,T+3.0),26); x=690+u*560; k.rect(x-55,330 if 0 else 545,150,96,(.92,.89,.82),q,10); k.text("1.0",x+20,617,76,(.08,.08,.09),"s",q,"c"); k.text("without a unit",x+20,690,42,MUT,"i",ramp(t,Q(c,1)),"c")
        z=ramp(t,Q(c,1)+2.6); s=300; k.text("read as",330,824,48,INK,"i",z,"r"); k.rect(360,780,s*out((t-Q(c,1)-2.6)/.8),62,BL,z,8); w=ramp(t,Q(c,1)+3.6); k.text("really",330,934,48,INK,"i",w,"r"); k.rect(360,890,s*4.45*out((t-Q(c,1)-3.6)/1.2),62,OR,w,8); k.text("4.45 times as much",360+s*4.45-24,1030,60,OR,"i",ramp(t,Q(c,1)+4.6),"r")
    def path(k,t,c):
        G=lambda x:930+((x-960)/960)**2*120; S_=2.75; a=ramp(t,.3); k.poly([(0,1080)]+[(x,G(x)) for x in range(0,1921,20)]+[(1920,1080)],(.52,.25,.13),a)
        for h,co,s,t0 in((226,GR,"226 km, the plan",Q(c,0)+1.6),(80,INK,"80 km, the limit",Q(c,0)+4.4)): q=ramp(t,t0); k.line([(x,G(x)-h*S_) for x in range(0,1921,20)],co,4,q*.9,[18,14]); k.text(s,1840,G(1470)-h*S_-20,54,co,"i",q,"r")
        [k.line([(x,G(x)-j*9) for x in range(0,1921,40)],(.75,.38,.20),9,a*.16*(1-j/22)) for j in range(22)]
        def P(h): return [(x,G(x)-(h+(abs(x-900)/900)**2*150)*S_) for x in range(-20,901,10)]
        k.part(P(226),out((t-Q(c,0)-1.0)/3.2)*.999,GR,3,.35); u=cl((t-Q(c,1)+1.6)/2.6); e=k.part(P(57),u,OR,7,ramp(t,Q(c,1)-1.6)); 0<u and k.dot(*e,13,(1,.93,.75),1); u>=1 and [k.dot(e[0],e[1],13+26*j*pulse(t,Q(c,1)+1.0,Q(c,1)+2.4),OR,.18) for j in range(1,4)]
        q=ramp(t,Q(c,1)+.6); k.text("57",1000,G(960)-57*S_-190,190,RD,"s",q,"c"); k.text("km",1100,G(960)-57*S_-190,70,RD,"i",q)
    pr,mid=n1["promise"],n1["middle"]; x_=[69,53]; SQ=[x_]; sm=True
    while sm:
        sm=False; x=SQ[-1]
        for y in [x[:i]+x[i+1:] for i in range(len(x)) if len(x)>1]+[x[:i]+[int(x[i]/2)]+x[i+1:] for i in range(len(x)) if x[i]]:
            if not pr(mid,y): SQ.append(y); sm=True; break
    assert SQ[-1]==[0,1] and n1["bad"]==[69,53]
    def search(k,t,c):
        T=Q(c,1)+1.8; j=int(cl((t-T-.6)/(.5*len(SQ)),0,.999)*len(SQ)) if t>T+.6 else 0; v=SQ[min(j,len(SQ)-1)]; r=rng(3); o=ramp(t,Q(c,1)-.3); k.text("the middle value of",150,200,72,INK,"i",ramp(t,.4)); k.text("3, 1, 2",150+k.wd("the middle value of ",72,"i"),200,72,OR,"s",ramp(t,1.4)); k.text("is 2. Good.",150+k.wd("the middle value of ",72,"i")+k.wd("3, 1, 2",72)+30,200,72,GR,"i",ramp(t,2.4))
        for i in range(30):
            t0=Q(c,0)+5.6+.13*i; q=ramp(t,t0,.25)*(1-ramp(t,Q(c,1)-.5,.4)); n=1+2*int(r.random()*3); s=", ".join(str(int(round(r.random()*200-100))) for _ in range(n)).replace("-","−"); k.text(s,170+i%4*420,330+i//4*82,38,MUT,"m",q)
        if o>0:
            s=f"{v[0]}, {v[1]}"; k.text(s,960,520,220,INK,"s",o,"c"); lo,hi=min(v),max(v); k.text("the program says",620,720,52,MUT,"i",o,"c"); k.text(str(hi),620,850,140,RD,"s",o,"c"); k.text("in the middle lies",1300,720,52,MUT,"i",o,"c"); k.text(f"{(lo+hi)/2:g}",1300,850,140,GR,"s",o,"c")
    CH=n3["CHANGES"]; R3=[[f(*q)!=n3["right"](*q) for q in L] for f in n3["mutants"] for L in[n3["sets"]["every line runs once"]]]; R7=[[f(*q)!=n3["right"](*q) for q in n3["sets"]["and exactly on the borders"]] for f in n3["mutants"]]; assert sum(map(any,R3))==7 and all(map(any,R7))
    nice=lambda s:s.replace("<=","≤").replace(">=","≥").replace("'","").replace("return","give")
    def plant(k,t,c):
        k.text("twelve mistakes, put in on purpose",150,160,64,INK,"i",ramp(t,.4)); T=Q(c,1)
        for i,(p,q_) in enumerate(CH):
            y=232+i*64; a=ramp(t,Q(c,0)+2.6+.12*i); dead=any(R3[i]); t1=T+3.2+.06*i; h=ramp(t,t1); k.text(nice(p),560,y+32,38,MUT,"m",a,"r"); k.arrow(580,y+20,640,y+20,MUT,3.5,a,16); k.text(nice(q_),660,y+32,38,INK if dead else mix(INK,RD,h),"m",a)
            for j in range(3): b=ramp(t,T+.4+.8*j+.05*i); k.rect(1060+j*120,y-4,104,48,GR if R3[i][j] else (.22,.23,.245),b*(.95 if R3[i][j] else .8),7)
        k.text("7 of 12",1820,560,130,GR,"s",ramp(t,T+3.6),"r"); k.text("are noticed",1820,625,52,INK,"i",ramp(t,T+3.8),"r")
    def edge(k,t,c):
        X=lambda v:170+v*19.5; B_=((0,6,GF,"free"),(6,18,BL,"8"),(18,65,OR,"12"),(65,80,GR,"9")); k.text("the price of a ticket, by age",150,190,64,INK,"i",ramp(t,.4))
        for i,(p,q_,co,s) in enumerate(B_): a=ramp(t,.6+.2*i); k.rect(X(p)+2,430,X(q_)-X(p)-4,190,co,.85*a,8); k.text(s,(X(p)+X(q_))/2,550,80 if len(s)<3 else 42,(.05,.05,.06),"s",a,"c")
        for v,t0 in((18,Q(c,0)+3.0),(65,Q(c,0)+5.0)): q=ramp(t,t0); k.line([(X(v),380),(X(v),670)],RD,7,q); k.text(str(v),X(v),345,110,RD,"s",q,"c")
        k.text("6",X(6),345,64,MUT,"s",ramp(t,1.6)*(1-0),"c")
        for i,v in enumerate((5,6,17,18,64,65)): u=ramp(t,Q(c,1)+.3+.2*i); fig(k,X(v)+(-15 if i%2==0 else 15),800,84,INK,u); k.text(str(v),X(v)+(-26 if i%2==0 else 26),900,40,MUT,"m",u,"c")
        k.text("12 of 12",1840,850,120,GR,"s",ramp(t,c.e[1]-1.0),"r")
    return [S("cold",None,"orbiter",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.6,gap=1.6),S("title",T_("testing"),"orbiter",(1.07,1.11,0,0),(.0,.50),pre=5.2,post=0),S("units",units,gap=1.6,pre=1.2,post=2.6),S("path",path,gap=2.4,pre=1.0,post=2.8),S("search",search,gap=2.4,pre=1.0,post=3.2),S("plant",plant,gap=1.6,pre=1.0,post=2.6),S("edge",edge,gap=1.4,pre=1.2,post=2.4),S("close",closing("A wrong program does not look wrong.","Ask it something you already know.",300),"orbiterb",(1.0,1.07,0,0),lambda t:.05+.35*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ winner
@film("winner",["The competition is simulated by the program of the lesson: 4,000 answers, 1,000 attempts, nothing but chance.",SRC3,MU])
def _():
    def sim():
        
        ns=lesson("d9",3); tr=ns["truth"]
        for sd in range(200):
            V=np.zeros(4000); O=[]; r=np.random.default_rng(sd); sc=[]
            for a in range(1,1001):
                g=r.random(4000)<.5; s=(g==tr)[:2000].mean(); sc.append(s)
                if s>.5: V+=np.where(g,1,-1)
                if a%5==0 or a<10: m=V>0; O.append((a,(m==tr)[:2000].mean(),(m==tr)[2000:].mean()))
            D_={o[0]:o for o in O}
            if round(D_[100][1]*100)==56 and round(D_[1000][1]*100)==66 and round(D_[1000][2]*100)==51: return O,sc,tr[:4000],None
    O,sc,tr,_x=keep("winner9",sim); at=lambda a:next(o for o in O if o[0]==a); assert abs(at(100)[1]-.56)<.012 and abs(at(1000)[1]-.66)<.012 and abs(at(1000)[2]-.51)<.014,(at(100),at(1000))
    g1=rng(4).random(4000)<.5; ok1=g1==tr; r=rng(9)
    def game(k,t,c):
        for j,(s,co,t0) in enumerate((("public list",OR,Q(c,0)+4.0),("hidden until the end",BL,Q(c,0)+7.0))):
            x0=150+j*830; q=ramp(t,t0); k.text(s,x0,250,64,co,"i",q); h=ramp(t,Q(c,1)+1.8,1.2) if j==0 else 0
            for i in range(2000):
                a=ramp(t,.4+.0006*i,.3); b=ok1[i]; ch=ramp(t,Q(c,1)+.0004*i,.3); base=mix((.27,.28,.29),INK if g1[i+2000*j] else (.45,.46,.47),ch); k.rect(x0+i%50*15.8,310+i//50*13.6,11.6,9.6,mix(base,GR if b else (.42,.17,.13),h) if j==0 else base,a*(1 if q>0 or t<Q(c,0)+4 else 1),2)
        k.text("4,000 questions",150,160,56,MUT,"i",ramp(t,Q(c,0)+1.2)); k.text(f"{ok1[:2000].mean()*100:.0f}% right",150,970,96,GR,"s",ramp(t,Q(c,1)+2.8))
    def keep_(k,t,c):
        k.line([(960,260),(960,900)],MUT,2,ramp(t,.4)*.5); k.text("kept",250,200,76,GR,"i",ramp(t,.6)); k.text("thrown away",1670,200,76,RD,"i",ramp(t,.8),"r"); n=[0,0]; T=.8
        for i in range(56):
            good=sc[i]>.5; j=0 if good else 1; q=n[j]; n[j]+=1; t0=T+.13*i; u=ez((t-t0)/.55); x1=(210+q%5*138 if j==0 else 1040+q%5*138); y1=280+q//5*96; x=900+(x1-900)*u; y=60+(y1-60)*u; a=ramp(t,t0,.15)*(1 if good else 1-.65*ramp(t,t0+.7)); k.rect(x,y,122,82,mix((.90,.87,.80),(.30,.31,.32),(0 if good else ramp(t,t0+.7))),a,8); k.text(f"{sc[i]*100:.1f}",x+61,y+56,44,mix((.05,.35,.12),(.75,.30,.22),float(not good)),"s",a,"c")
        z=ramp(t,c.e[0]-2.0); k.rise("the kept ones vote",960,1010,80,c.e[0]-2.0,t,OR,"i",al="c")
    def climb(k,t,c):
        X=lambda v:240+v/1000*1300; Y=lambda v:830-(v-.48)*3000; a=ramp(t,.3); u=cl((t-Q(c,0)-.4)/(c.e[0]-Q(c,0)-1.2)); m=100*min(1,u/.42) if u<.42 else 100+900*((u-.42)/.58)**1.3
        for v in(.5,.55,.6,.65): k.line([(240,Y(v)),(1540,Y(v))],MUT,1.5,a*(.7 if v==.5 else .22)); k.text(f"{v*100:.0f}%",215,Y(v)+12,38,MUT,"m",a,"r")
        [k.text(f"{v:,}",X(v),905,34,MUT,"m",a,"c") for v in(0,250,500,750,1000)]; k.text("attempts",1540,965,44,MUT,"i",a,"r"); P=[(X(o[0]),Y(o[1])) for o in O if o[0]<=m]; P and (k.line(P,OR,7,1),k.dot(*P[-1],13,OR)); v=ramp(t,Q(c,1)-.2); B=[(X(o[0]),Y(o[2])) for o in O]; e=k.part(B,out((t-Q(c,1)+.2)/2.2),BL,7) if v>0 else None; q=[o for o in O if o[0]<=m]; q and k.text(f"{q[-1][1]*100:.0f}%",1820,360,170,OR,"s",ramp(t,Q(c,0)+.6),"r"); k.text("on the list",1820,425,50,INK,"i",ramp(t,Q(c,0)+.6),"r"); k.text(f"{at(1000)[2]*100:.0f}%",1820,760,170,BL,"s",ramp(t,Q(c,1)+1.8),"r"); k.text("in the end",1820,825,50,INK,"i",ramp(t,Q(c,1)+1.8),"r")
    def forty():
        ns=lesson("d9",2); 
        for s in range(3000):
            q=np.random.default_rng(s); X=q.normal(size=(80,200)); y=np.argsort(q.random(80))%2; ns["r"]=q; v=ns["cross"](X,y,np.arange(80))
            if .565<=v.max()<=.5751 and (v>v.max()-.006).sum()==1 and .47<v.mean()<.52: return v
    V4=keep("forty9",forty); w=int(V4.argmax())
    def many(k,t,c):
        Y=lambda v:900-(v-.38)*3000; a=ramp(t,.4); k.line([(150,Y(.5)),(1400,Y(.5))],MUT,3,a,[14,10]); k.text("a coin",1420,Y(.5)+14,46,MUT,"i",a); o=np.argsort(rng(2).random(40)); k.text("forty settings, pure noise",150,190,64,INK,"i",ramp(t,.6))
        for q,i in enumerate(o): x=160+q*30.6; h=ramp(t,c.e[0]-2.0) if i==w else 0; z=out((t-.7-.05*q)/.6); y=Y(.5+(V4[i]-.5)*z); y0=Y(.5); k.rect(x,min(y,y0),26,max(4,abs(y-y0)),mix(BL,OR,h),(.9 if i==w else .9-.45*ramp(t,c.e[0]-2.0))*a,5)
        k.text("57%",1820,420,190,OR,"s",ramp(t,Q(c,1)+1.0),"r"); k.text("the winner, on average",1820,488,50,INK,"i",ramp(t,Q(c,1)+1.2),"r")
    n1=lesson("d9",1); cv=n1["mean"]; se=n1["se"]; nw=[n1["error"](n1["fit"](n1["x"],n1["y"],q),n1["X_new"],n1["Y_new"]) for q in range(1,11)]; assert cv.argmin()==4 and round(nw[2],3)==.174 and round(nw[4],3)==.213
    def folds(k,t,c):
        o=1-ramp(t,Q(c,1)-.4,.6); s=int(max(0,(t-Q(c,0)-1.6)/.34)); 
        for r_ in range(10):
            for i in range(10): a=ramp(t,.4+.03*i+.06*r_)*o*(1 if r_<=s or r_==0 else .30); ex=i==r_ and s>=r_ and t>Q(c,0)+1.4; k.rect(240+i*130,215+r_*72,120,58,OR if ex else BL,a*(.95 if ex else .55),8)
        k.text("the exam",1810,330,72,OR,"i",ramp(t,Q(c,0)+2.4)*o,"r"); k.text("practice",1810,430,72,BL,"i",ramp(t,Q(c,0)+2.8)*o,"r")
        z=ramp(t,Q(c,1)-.1)
        if z>0:
            X=lambda v:230+(v-1)*135; Y=lambda v:860-(v-.12)*3300; k.line([(180,860),(1500,860)],MUT,2.5,z); [k.text(str(v),X(v),915,40,MUT,"m",z,"c") for v in range(1,11)]; k.text("degree of the curve",1500,975,44,MUT,"i",z,"r"); k.text("error in the cross-validation",180,190,56,INK,"i",z); k.part([(X(i+1),Y(cv[i])) for i in range(10)],out((t-Q(c,1))/1.6),BL,6); [k.dot(X(i+1),Y(cv[i]),11,BL,ramp(t,Q(c,1)+.12*i)) for i in range(10)]
            q=ramp(t,c.e[1]-3.4); k.ring(X(5),Y(cv[4]),30,RD,6,q); k.text("5 wins",X(5)+30,Y(cv[4])-150 if 0 else Y(cv[4])+70,60,RD,"i",q); q=ramp(t,c.e[1]-1.4); k.ring(X(3),Y(cv[2]),30,GR,6,q); k.text("3 is better",X(3)-10,Y(cv[2])-60,60,GR,"i",q); k.text("on new points",1820,470,48,MUT,"i",q,"r"); k.text(f"{nw[2]:.3f}",1820,580,100,GR,"s",q,"r"); k.text(f"{nw[4]:.3f}",1820,700,100,RD,"s",q,"r")
    return [S("cold",None,"prize",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.6,gap=1.6),S("title",T_("winner"),"prize",(1.07,1.11,0,0),(.0,.50),pre=5.2,post=0),S("game",game,gap=1.6,pre=1.2,post=2.6),S("keep",keep_,pre=1.0,post=2.4),S("climb",climb,gap=1.4,pre=1.2,post=2.6),S("many",many,gap=1.4,pre=1.0,post=2.2),S("folds",folds,gap=1.2,pre=1.2,post=2.8),S("close",closing("The exam is not for practice.","Look at it once.",300),"prizeb",(1.0,1.07,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ backprop
def cog(k,x,y,z,m,ph,co,a=1.,hub=(.05,.055,.06)):
    R_=z*m/2; w=2*math.pi/z; P=[]
    for i in range(z):
        for d,q in((-.30,-1.1),(-.17,.55),(-.09,.92),(.09,.92),(.17,.55),(.30,-1.1)): P.append((x+(R_+q*m)*math.cos(ph+i*w+d*w),y+(R_+q*m)*math.sin(ph+i*w+d*w)))
    k.poly(P,co,a); R_>90 and [k.dot(x+R_*.52*math.cos(ph+j*2*math.pi/5+.3),y+R_*.52*math.sin(ph+j*2*math.pi/5+.3),R_*.20,(.05,.055,.06),a) for j in range(5)]; k.dot(x,y,R_*.16,hub,a)
@film("backprop",["The networks are calculated by the programs of the lesson. The clock is an example.",SRC3,MU])
def _():
    M=18.; Z=(36,12,6); 
    def ratio(k,t,c):
        x1,y1=640,560; R1,R2,R3=[z*M/2 for z in Z]; x2=x1+R1+R2; x3=x2+R2+R3; a=ramp(t,.3); th=.0; 
        th=.42*ez((t-Q(c,0)-1.2)/2.4)+.42*ez((t-Q(c,1)-.2)/2.2); cog(k,x1,y1,36,M,th,BL,a); cog(k,x2,y1,12,M,math.pi+math.pi/12-3*th,OR,a); cog(k,x3,y1,6,M,math.pi-math.pi/12*0+6*th,GR,a); ang=-math.pi/2+6*th; k.line([(x3,y1),(x3+230*math.cos(ang),y1+230*math.sin(ang))],INK,9,a); k.dot(x3,y1,15,INK,a)
        for s,x,co,t0 in(("× 3",x2-R2*.2-40,OR,Q(c,0)+3.4),("× 2",x3+20,GR,c.e[0]-1.4)): k.text(s,x,980 if 0 else 960,120,co,"s",ramp(t,t0),"c")
        k.text("= 6",1640,640,240,INK,"s",ramp(t,Q(c,1)+1.4),"c"); k.text("the first wheel",x1,960,52,MUT,"i",a,"c") if 0 else None; k.text("first wheel",x1,185,56,BL,"i",ramp(t,.8),"c"); k.text("hand",x3+70,430,56,INK,"i",ramp(t,1.0),"l")
    L_=(4,7,7,7,1); rr=rng(3); WT=[rr.normal(size=(L_[i],L_[i+1])) for i in range(4)]
    def net(k,t,c):
        X=lambda i:260+i*350; Y=lambda i,j:540+(j-(L_[i]-1)/2)*112; f=(t-Q(c,0)-3.0)/2.6*4; b=(t-Q(c,1)-1.0)/3.4*4; a=ramp(t,.3); back=t>Q(c,1)+.8
        for i in range(4):
            for p in range(L_[i]):
                for q in range(L_[i+1]):
                    h=math.exp(-((f-i-.5)*1.7)**2) if not back else math.exp(-((b-(3-i)-.5)*1.7)**2); co=mix((.27,.28,.30),BL if not back else RD,h); done=back and b>4-i; k.line([(X(i),Y(i,p)),(X(i+1),Y(i+1,q))],mix(co,RD,.45) if done and h<.3 else co,1.4+abs(WT[i][p,q])*(1.6+2.6*h),a*(.55+.45*h))
        for i in range(5):
            for p in range(L_[i]): h=math.exp(-((f-i)*1.7)**2) if not back else math.exp(-((b-(4-i))*1.7)**2); lit=(f>i and not back) or (back and b>4-i); k.bead(X(i),Y(i,p),30+7*h,mix((.38,.39,.41),RD if back else BL,max(h,.6*lit)),ramp(t,.4+.15*i))
        z=ramp(t,Q(c,0)+5.8); k.text("wrong",X(4)+60,556,72,RD,"i",z) if not back else k.text("wrong",X(4)+60,556,72,RD,"i",1); k.arrow(260,1010,1660,1010,BL,6,ramp(t,Q(c,0)+2.8)*(1-ramp(t,Q(c,1)-.2)),30); k.arrow(1660,1010,260,1010,RD,6,ramp(t,Q(c,1)+.4),30); k.text("the blame",960,985,60,RD,"i",ramp(t,Q(c,1)+.6),"c")
    def train():
        ns=lesson("a2",2); P,tt,Q_,s=ns["P"],ns["t"],ns["Q"],ns["s"]; g=np.linspace(-1,1,140); GX_,GY_=np.meshgrid(g,g); GP=np.column_stack([GX_.ravel(),GY_.ravel()]); 
        for sd in range(60):
            r=np.random.default_rng(sd); W=r.normal(0,1,(2,4)); b=r.normal(0,1,4); v=r.normal(0,1,4)/2; c0=0.; fr=[]
            for n in range(6001):
                if n in STEPS: H=np.tanh(GP@W+b); A=((np.tanh(Q_@W+b)@v+c0>0)==s).mean(); fr.append((n,(1/(1+np.exp(-(H@v+c0)))).reshape(140,140).astype(np.float32),A))
                H=np.tanh(P@W+b); o=1/(1+np.exp(-(H@v+c0))); e=(o-tt)/400; bk=np.outer(e,v)*(1-H**2); v=v-.5*H.T@e; c0-=.5*e.sum(); W=W-.5*P.T@bk; b=b-.5*bk.sum(0)
            if fr[-1][2]>=.955: return fr,P,tt
    STEPS=sorted({int(6000*(i/60)**2.2) for i in range(61)}); FR,PP,TT=keep("ring9",train)
    def ring_(k,t,c):
        T=Q(c,0)+.6; u=cl((t-T)/8.0)*(len(FR)-1); i=int(u); f=u-i; m=FR[i][1]*(1-f)+FR[min(i+1,len(FR)-1)][1]*f; A=np.zeros((140,140,4),np.uint8); a0,a1=np.array((.09,.17,.24)),np.array((.42,.17,.12)); q=m[...,None]; sh=1/(1+np.exp(-(q-.5)*9)); col=a0*(1-sh)+a1*sh; A[...,:3]=(col[...,::-1]*255).astype(np.uint8); A[...,3]=255; paste(k,cv2.resize(A[::-1],(840,840),interpolation=cv2.INTER_CUBIC),150,120,ramp(t,.4,.8))
        for p,y in zip(PP,TT): k.bead(150+(p[0]+1)*420,960-(p[1]+1)*420,8.5,RD if y else BL,ramp(t,.6))
        k.text(f"{FR[i][0]:,} steps",1090,300,64,MUT,"i",ramp(t,T)); k.text(f"{FR[i][2]*100:.0f}%",1090,520,210,GR,"s",ramp(t,T)); k.text("right, with four cells",1090,590,54,INK,"i",ramp(t,T)); z=ramp(t,Q(c,1)+1.6); k.text("62%",1090,840,130,RD,"s",z); k.text("a straight line",1090,905,54,INK,"i",z)
    n3=lesson("a2",3); 
    def shares(bend,sc_):
        f,df=n3["bends"][bend]; r=np.random.default_rng(8); o=np.zeros(20)
        for _ in range(20):
            W=[r.normal(0,sc_/10,(100,100)) for _ in range(20)]; h=r.normal(size=(50,100)); Zz=[]
            for w in W: z=h@w; Zz.append(z); h=f(z)
            g=r.normal(size=(50,100)); l=(g**2).mean()**.5
            for i in range(19,-1,-1): g=(g*df(Zz[i]))@W[i].T; o[i]+=math.log10((g**2).mean()**.5/l)/20
        return o
    SG,R1_,R2_,R4=keep("shares9",lambda:(shares("sigmoid",1),shares("relu",1),shares("relu",2**.5),shares("relu",2))); assert SG[0]<-12 and abs(R1_[0]+3)<.3 and abs(R2_[0])<.25 and abs(R4[0]-3)<.3,(SG[0],R1_[0],R2_[0],R4[0])
    def fade(k,t,c):
        T=Q(c,0)+3.0; a=ramp(t,.3); k.text("20 layers, the old bend",150,180,64,INK,"i",ramp(t,.5)); k.line([(150,260),(1560,260)],MUT,2.5,a); 
        for i in range(19,-1,-1): t0=T+(19-i)*.22; h=(SG[i]+13.4)/13.4*600*ramp(t,t0,.4); x=160+i*70; k.rect(x,880-h,54,h,mix(RD,OR,i/19),.94,7); k.text(str(i+1),x+27,925,32,MUT,"m",a,"c")
        k.text("first",187,985,46,INK,"i",a,"c"); k.text("last",1517,985,46,INK,"i",a,"c"); k.arrow(1500,235,220,235,RD,6,ramp(t,T-.4),28); z=ramp(t,c.e[0]-2.2); k.text("a trillionth",230,690,84,RD,"i",z) if 0 else k.text("hardly a trillionth",190,560,96,RD,"i",z); k.text("arrives at the first layer",194,628,50,INK,"i",z); k.text("each step on the scale is a power of ten",1560,1045,34,MUT,"i",a,"r")
    def root(k,t,c):
        X=lambda i:1340-(19-i)*57; Y=lambda v:560-v*105; a=ramp(t,.3); k.line([(230,560),(1370,560)],MUT,2.5,a*.8,[14,10]); [k.text(s,205,Y(v)+12,40,MUT,"i",a,"r") for s,v in(("1,000",3),("1",0),("1/1,000",-3))]; k.text("last layer",1370,960,46,MUT,"i",a,"r"); k.text("first layer",250,960,46,MUT,"i",a)
        for S__,co,s,t0 in((R1_,BL,"size 1",Q(c,0)+1.4),(R4,RD,"size 2",c.e[0]-2.6),(R2_,GR,"√2",Q(c,1)+1.0)): P=[(X(i),Y(S__[i])) for i in range(19,-1,-1)]; u=out((t-t0)/1.8); e=k.part(P,u,co,8); u>0 and k.dot(*e,13,co)
        for s,v,co,t0 in(("size 1",-3,BL,Q(c,0)+3.0),("size 2",3,RD,c.e[0]-1.2)): k.text(s,1830,Y(v)+16,84,co,"i",ramp(t,t0),"r")
        z=ramp(t,Q(c,1)+1.8); k.text("the root of 2",1830,Y(0)+22,96,GR,"i",z,"r")
    return [S("cold",None,"gears",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.4,gap=1.2),S("title",T_("backprop"),"gears",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("ratio",ratio,gap=1.4,pre=1.2,post=2.8),S("net",net,gap=1.6,pre=1.0,post=2.0),S("ring",ring_,gap=2.2,pre=1.0,post=2.8),S("fade",fade,gap=1.4,pre=1.0,post=2.2),S("root",root,gap=1.4,pre=1.0,post=2.8),S("close",closing("Something is wrong at the end.","Learning means finding out who can change it.",300),"gearsb",(1.0,1.07,0,0),lambda t:.14+.45*ramp(t,.4,1.5),post=2.4)]
