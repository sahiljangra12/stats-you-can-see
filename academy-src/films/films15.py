"""Pictures of the films software, storage, containers, policy, answering. Every number is calculated here, or is a number of the lesson."""
from films14 import *
import films2,tempfile
def lesson(i,n):
    """as in films2, but in a folder that also has the data of the older lessons"""
    a=films2.A_; w=tempfile.mkdtemp(); [os.symlink(p,w+"/"+p.name) for p in [*pathlib.Path(a).iterdir(),*[pathlib.Path(R)/q for q in("r/penguins.csv","episode-1/diamonds.csv","python/gapminder.csv")]]]; films2.A_=w+"/"
    try: return films2.lesson(i,n)
    finally: films2.A_=a
# ------------------------------------------------------------------ software
@film("software",["Penguins: Palmer Station, Gorman and others 2014, CC0. The rules were rebuilt from the manuals.",SRC3,MU])
def _():
    n=lesson("c2",3); X_=np.array([2,3,5,5,8,9,13,21,34,55.]); QV=[("R, Excel",float(np.quantile(X_,.75)),BL),("Stata",float(np.quantile(X_,.75,method="averaged_inverted_cdf")),OR),("SPSS",float(np.quantile(X_,.75,method="weibull")),RD)]; assert [q[1] for q in QV]==[19,21,24.25]
    def quarter(k,t,c):
        X=lambda v:200+v/57*1500; a=ramp(t,.3); k.line([(180,330),(1740,330)],MUT,4,a); T0=Q(c,0)+3.4
        for i,v in enumerate(X_): d=(sum(X_[:i]==v))*34; k.bead(X(v),330-d,19,INK,ramp(t,.4+.10*i)); (v in(2,8,13,21,34,55)) and k.text(f"{v:.0f}",X(v),255,46,MUT,"m",ramp(t,.6+.10*i),"c")
        g=ramp(t,Q(c,1)); k.rect(X(19),285,X(24.25)-X(19),470,OR,.13*g)
        for i,(nm,v,co) in enumerate(QV): q=ramp(t,T0+1.45*i); y=470+i*135; k.line([(X(v),350),(X(v),y)],co,5,.55*q); k.text(f"{v:.0f}",X(v)-26,y+4,120,co,"s",q,"r"); k.text(nm,X(v)-170,y,64,INK,"i",q,"r")
        k.text("between two numbers",960,970,84,OR,"i",ramp(t,Q(c,1)+2.0),"c")
    P=[("15",0),("72",1),("",2),("40",0),("81",1)]
    def gap(k,t,c):
        T0=Q(c,0); T1=T0+(c.e[0]-T0)*.42; T2=T0+(c.e[0]-T0)*.62; L=T0+(c.e[0]-T0)*.93
        for i,(s,o) in enumerate(P):
            x=250+i*290; a=ramp(t,.3+.12*i); hot=o==1; q=ramp(t,T0+1.4)*hot; q2=ramp(t,L-.3)*(o==2); k.rect(x,170,230,250,mix(DK,GR,.8*q) if o!=2 else mix(DK,RD,.85*q2),a,18); k.text(s if s else "?",x+115,345,140,INK if o!=2 or q2<.5 else INK,"s",a*(1 if s else .55),"c")
        k.text("older than 65",250,125,60,MUT,"i",ramp(t,T0+.4)); k.text("gap left out",250,620,72,INK,"i",ramp(t,T1)); k.text("2",250+640,650,170,GR,"s",ramp(t,T1+.5)); k.text("gap = larger than any number",250,850,72,INK,"i",ramp(t,T2)); k.text("3",250+870,880,170,RD,"s",ramp(t,L-.1))
    F1,F2=n["one"],n["two"]; assert round(F1["island"])==415 and F2["island"]<.05
    def order(k,t,c):
        T0=Q(c,0); T1=T0+(c.e[0]-T0)*.42; T2=T0+(c.e[0]-T0)*.72; sc=1100/760; a=ramp(t,.3)
        for j,(F,ord_,t0) in enumerate(((F1,("island","species"),T1),(F2,("species","island"),T2))):
            y=180+j*410; k.text(f"{ord_[0]} first",150,y,72,INK,"i",ramp(t,t0-.4))
            for i,nm in enumerate(ord_):
                v=F[nm]; co=OR if nm=="island" else BL; q=ramp(t,t0+.5*i,.3); w=v*sc*out((t-t0-.5*i)/1.0); yy=y+40+i*120; k.text(nm,430,yy+72,62,co,"i",q,"r"); k.rect(470,yy,max(4,w),96,co,q,8); k.text(f"{v:.0f}",490+max(4,w),yy+76,92,co,"s",ramp(t,t0+.7+.5*i))
        k.text("the same data, the same model",1790,1020,64,MUT,"i",ramp(t,Q(c,1)+.4),"r")
    rw,ou=n["rows"],n["out"]; assert n["bad"]==11
    def cells(k,t,c):
        T1=Q(c,1)+1.4; W3=(330,470,760); X3=(150,500,990); o=0
        for j,h in enumerate(rw[0]): k.text(h,X3[j]+20,150,54,MUT,"i",ramp(t,.3))
        for i in range(5):
            for j in range(3):
                y=190+i*140; a=ramp(t,.4+.06*(i*3+j)); ch=rw[i+1][j]!=ou[i+1][j]; g=ramp(t,T1+.16*o) if ch else 0; o+=ch; k.rect(X3[j],y,W3[j],116,mix((.12,.135,.155),RD,.55*g),a,12); f=abs(2*g-1) if ch else 1; k.text(ou[i+1][j] if g>.5 else rw[i+1][j],X3[j]+24,y+78,62,INK,"m",a*f)
        k.text("11 of 15",1800,1010,130,RD,"s",ramp(t,c.e[1]-1.6),"r"); k.text("no message",150,1000,80,MUT,"i",ramp(t,c.e[1]-.6))
    return [S("cold",None,"calendar",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("software"),"calendar",(1.07,1.11,0,0),(.0,.60),pre=5.2,post=0),S("quarter",quarter,gap=1.0,pre=1.0,post=2.8),S("gap",gap,pre=1.0,post=2.8),S("order",order,gap=1.0,pre=1.0,post=2.8),S("cells",cells,gap=1.0,pre=1.0,post=3.0),S("close",closing("The program knows what you have typed.","Only you know what you meant.",500),"clocks",(1.0,1.07,0,0),lambda t:.28+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ storage
@film("storage",["Diamonds: from the R package ggplot2. The shop is simulated. Bytes are counted by the programs of the lesson.",SRC3,MU])
def _():
    n2=lesson("e3",2); size,small=n2["size"],n2["small"]; full=sum(size.values()); two=size["cut"]+size["price"]; pk=small["cut"][0]+small["price"][0]; assert (full,two,pk)==(955263,245651,51144); cut=n2["text"](n2["t"],"cut")
    r=rng(3); CN=("product","shop","day","pieces"); 
    def star(k,t,c):
        T1=Q(c,1); a=ramp(t,.3); k.rect(660,250,600,560,(.10,.115,.135),a,16)
        for i in range(9):
            for j in range(4): k.rect(684+j*140,282+i*58,124,42,mix((.24,.28,.33),(OR,BL,GR,INK)[j],.45 if j<3 else .22),ramp(t,.5+.05*i+.03*j),6)
        k.text("events",960,220,70,INK,"i",ramp(t,Q(c,0)+.4),"c")
        for j,(nm,x,y,co,W_) in enumerate((("what",150,190,OR,("bread","lamp","book")),("where",150,640,BL,("Lyon","Graz","Porto")),("when",1440,410,GR,("Monday","Saturday","May")))):
            t0=Q(c,0)+4.4+.7*j; b=ramp(t,t0); cx=660 if x<900 else 1260; k.line([(x+(340 if x<900 else 0),y+140),(cx,530+(j-1)*60)],co,6,b); k.rect(x,y,340,270,(.10,.115,.135),b,16); k.rect(x,y,340,270,co,.8*b,16,4); k.text(nm,x+170,y-24,64,co,"i",b,"c"); [k.text(w,x+36,y+82+i*76,54,INK,"m",ramp(t,t0+.25+.12*i)) for i,w in enumerate(W_)]
        q=ramp(t,T1+1.2); k.text("“Is Saturday stronger?”",960,950,96,INK,"i",q,"c"); k.ring(1440+170,410+158,0+1,GR,1,0); k.rect(1456,410+102,308,74,GR,.0+.9*q,12,5)
    def read(k,t,c):
        T1=Q(c,1); a=ramp(t,.3)
        for s,(x0,nm) in enumerate(((150,"in rows"),(1010,"in columns"))):
            k.text(nm,x0,150,76,INK,"i",ramp(t,Q(c,0)+(1.8 if s==0 else 3.0)))
            for i in range(14):
                for j in range(10):
                    need=j in(1,6); g=ramp(t,Q(c,0)+5.6+.02*i)*need; u=cl((t-T1-.2-.10*i)/.4) if s==0 else (cl((t-T1-2.4-.10*i)/.4) if need else 0); co=mix((.17,.19,.22),BL if need else RD,max(g,u*(1 if need else .62))); gapx=0 if s==0 else 10; gapy=8 if s==0 else 0; k.rect(x0+j*(62+gapx)*(.98 if s else 1.08),190+i*(27+gapy)+(0 if s==0 else 0),60 if s else 64,25 if s==0 else 26,co,a,4)
        for i,(v,nm,co,t0) in enumerate(((full,"rows",RD,T1+.4),(two,"columns",BL,T1+2.6),(pk,"packed",GR,T1+4.6))): y=745+i*94; w=v/full*980*out((t-t0)/1.0); q=ramp(t,t0,.3); k.text(nm,420,y+58,62,INK,"i",q,"r"); k.rect(450,y,w,72,co,q,8); k.text(f"{v/1000:,.0f} thousand",450+w+24,y+56,56,co,"m",ramp(t,t0+.5))
    CO=dict(zip(("Fair","Good","Very Good","Premium","Ideal"),(RD,OR,(.62,.50,.86),BL,GR))); SH=cut[:1200]; OS=sorted(range(1200),key=lambda i:("Fair","Good","Ideal","Premium","Very Good").index(SH[i])); PS={i:p for p,i in enumerate(OS)}; IT=rng(7).random(1200)
    def sort(k,t,c):
        T0=Q(c,0)+(c.e[0]-Q(c,0))*.63; XY=lambda p:(150+p%60*27,190+p//60*33)
        for i in range(1200): u=ez((t-T0-.8*IT[i])/1.6); x0,y0=XY(i); x1,y1=XY(PS[i]); k.rect(x0+(x1-x0)*u,y0+(y1-y0)*u,24,29,CO[SH[i]],ramp(t,.3+.0006*i),3)
        g=ramp(t,T0-.2); k.text("the column “cut”",150,140,64,INK,"i",ramp(t,.4)); k.text("13,095 changes",1780,1000,120,RD,"s",ramp(t,Q(c,0)+4.4)*(1-g),"r"); k.text("5 entries",1780,1000,120,GR,"s",ramp(t,c.e[0]-.8),"r")
    def book(k,t,c):
        T0=Q(c,0); T1=Q(c,1); g=ramp(t,T1-.2); fl=lambda x,y,nm,v,co,a,st=0:(k.rect(x,y,250,150,(.12,.135,.155),a,14),k.rect(x,y,250,150,co,a,14,5),k.text(nm,x+28,y+94,84,co,"s",a),k.text(str(v),x+222,y+94,60,INK,"m",a,"r"))
        for j,(nm,co) in enumerate((("a",OR),("b",MUT),("c",MUT))): fl(200+j*310,170,nm,100,co,ramp(t,.4+.15*j)*(1 if nm!="a" else 1-.75*ramp(t,T0+3.0)))
        a=ramp(t,T0+1.6); k.text("Ada",200,480,76,BL,"i",a); k.text("Ben",770,480,76,GR,"i",ramp(t,T0+2.0)); k.arrow(325,340,325,520,BL,7,ramp(t,T0+2.6),28); k.arrow(400,340,700,520,GR,7,ramp(t,T0+2.9)*(1-ramp(t,T1+3.6)),28); fl(200,550,"a2",90,BL,ramp(t,T0+3.0)); 
        no=ramp(t,T1+3.2)-ramp(t,T1+5.0); y2=ramp(t,T1+5.0); fl(620,550,"a3",105 if t<T1+5.0 else 95,GR if no<.5 else RD,ramp(t,T0+3.4)); y2 and k.arrow(455,625,612,625,GR,7,y2,28); k.text("look again",620,770,64,RD,"i",no)
        k.rect(1160,150,620,640,(.86,.82,.72),g,10); inkc=(.10,.09,.08); k.text("what counts",1200,235,64,inkc,"i",g); [k.text(s,1210,330+i*82,58,inkc,"m",ramp(t,t0)*g) for i,(s,t0) in enumerate((("0   a, b, c",T1+.6),("1   − a, + a2",T1+1.6),("2   − a2, + a3",T1+5.4)))]
        k.text("395 rows",1780,560,170,RD,"s",ramp(t,c.e[0]-1.2)*(1-g),"r"); k.text("right would be 295",1780,650,64,INK,"i",ramp(t,c.e[0]-.6)*(1-g),"r"); k.text("295",1780,1000,190,GR,"s",ramp(t,c.e[1]-.7),"r")
    return [S("cold",None,"depot",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("storage"),"depot",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("star",star,gap=1.2,pre=1.0,post=3.0),S("read",read,gap=1.0,pre=1.0,post=2.8),S("sort",sort,pre=1.0,post=2.6),S("book",book,gap=1.2,pre=1.0,post=3.0),S("close",closing("A cellar full of boxes is not knowledge.","Knowledge is a book that says where.",850),"ledger",(1.0,1.07,0,0),lambda t:.12+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ containers
@film("containers",["The versions, times and requests are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n1=lesson("e8",1); RV=[n1["run"](n1["install"](m)) for m in(1,6,9,11)]; assert RV==["stops with an error","stops with an error","6.00","4.50"]; MO=[("January",1,"1.0"),("September",9,"2.0"),("November",11,"2.1")]; RS=[RV[0],RV[2],RV[3]]
    def works(k,t,c):
        L=c.e[0]-Q(c,0); TT=[Q(c,0)+L*.36,Q(c,0)+L*.56,Q(c,0)+L*.80]; k.text("4     8     nothing     6",960,150,84,INK,"i",ramp(t,Q(c,0)+1.0),"c"); g=ramp(t,Q(c,1)+1.8)
        for i,(m,_,v) in enumerate(MO):
            x=150+i*570; a=ramp(t,TT[i]-.6); ok_=i==1; co=(RD,GR,OR)[i]; k.rect(x,240,480,560,(.10,.115,.135),a,20); k.text(m,x+240,330,72,MUT,"i",a,"c"); k.rect(x+60,390,360,90,BL,a*.85,10); k.text("program",x+240,452,54,BG,"i",a,"c"); k.rect(x+60,492,360,90,mix(DK,co,.85*g),a,10); k.text(f"numbers {v}",x+240,554,50,INK,"m",a,"c"); b=ramp(t,TT[i]); k.text("stops" if i==0 else ("6" if i==1 else "4.5"),x+240,745,130 if i else 110,co,"s" if i else "i",b,"c")
        k.text("the program is the same",960,900,72,BL,"i",ramp(t,Q(c,1)+.3),"c"); k.text("what lies underneath is not",960,1000,84,OR,"i",ramp(t,Q(c,1)+2.0),"c")
    LG=[("system",BL,40),("packages",(.62,.50,.86),180),("data",(.62,.66,.72),60),("program",OR,3)]; LB=[LG[0],LG[3],LG[1],LG[2]]
    def layers(k,t,c):
        T0,T1=Q(c,0),Q(c,1); g=ramp(t,T1-.1); L=c.e[1]-T1
        for s,(O_,x,t0) in enumerate(((LG,270,T0+1.8),(LB,1090,T1+L*.55))):
            for i,(nm,co,sec) in enumerate(O_):
                a=ramp(t,t0+.45*i if s==0 else t0-.3+.10*i); y=640-i*130; pi_=[q[0] for q in O_].index("program"); re_=i>=pi_; u=(t-(T1+1.0 if s==0 else t0+1.0)); f=(.5+.5*math.sin(u*7))*.5 if re_ and 0<u<2.4 else 0; k.rect(x,y,560,112,mix(co,(1,1,1),f),a*(1 if re_ or u<0 else 1-.55*ramp(t,T1+1.0 if s==0 else t0+1.0)),12); k.text(nm,x+36,y+76,64,BG,"i",a); re_ and k.text("again",x+524,y+76,52,BG,"i",ramp(u,0),"r")
            k.text("3 seconds" if s==0 else "4 minutes",x+280,890,130,GR if s==0 else RD,"s",ramp(t,T1+1.8 if s==0 else c.e[1]-.8),"c")
        k.text("a small change in the program",960,1000,64,MUT,"i",g,"c")
    def wait(k,t,c):
        X=lambda r:260+r*1400; Y=lambda w:900-w/20*760; a=ramp(t,.3); L=c.e[0]-Q(c,0); k.line([(260,900),(1700,900)],MUT,3,a); [k.text(s,X(r),965,48,MUT,"m",a,"c") for r,s in((0,"0%"),(.5,"50%"),(.9,"90%"))]; k.text("busy",1700,1035,54,MUT,"i",a,"r"); k.text("waiting, compared with the work",260,130,58,MUT,"i",a); u=cl((t-Q(c,0)-1.6)/(L*.93-1.6)); R_=np.linspace(0,.952,300); mx=[0,.5,.9,.952]; tt=[0,.36,.78,1]; r1=float(np.interp(u,tt,mx)); P=[(X(r),Y(r/(1-r))) for r in R_ if r<=r1]; len(P)>1 and k.line(P,BL if r1<.7 else mix(BL,RD,cl((r1-.7)/.2)),11); P and k.bead(*P[-1],20,INK,1)
        for r,s,t0 in((.5,"once",.36),(.9,"9 times",.78)): q=ramp(t,Q(c,0)+1.6+t0*(L*.93-1.6)); k.ring(X(r),Y(r/(1-r)),30,OR,5,q); k.text(s,X(r)-50,Y(r/(1-r))-30,100,OR,"s",q,"r")
    n3=lesson("e8",3); LD=n3["load"]; HV=[]; h=4
    for m,v in enumerate(LD): h-=n3["broken"].get(m,0); HV.append(h); h=max(2,int(np.ceil(v*.1/.6-1e-9)))
    assert HV==[4,4,4,5,10,14,20,20,10,5],HV
    def thermo(k,t,c):
        T0,T1=Q(c,0),Q(c,1); s0=T0+2.8; u=(t-s0)/((T1+1.2-s0)/5) if t<T1+1.2 else 5+(t-T1-1.2)/((c.e[1]-.3-T1-1.2)/1.0); u=max(0,min(9.0,u if u<6 else 6+(u-6)*1.0)); m=int(u); X=lambda i:200+i*160; a=ramp(t,.3); k.line([(160,430),(1780,430)],MUT,2,a); k.text("requests",160,120,58,BL,"i",a); k.text("servers",160,520,58,INK,"i",a)
        for i in range(m+1): q=ramp(u,i-.0,.4) if i else 1; hh=LD[i]/120*270; k.rect(X(i),430-hh*q,110,hh*q,BL,.9*a,6)
        for i in range(m+1):
            n_=HV[i]; q=ramp(u,i,.4) if i else 1; dead=6 if i==5 else 0; bs=min(1,LD[i]*.1/n_)
            for j in range(n_+dead): x,y=X(i)+j%4*28,930-j//4*46; d=j>=n_; k.rect(x,y,24,38,RD if d else mix(GR,OR,cl((bs-.65)/.3)),q*(.55 if d else 1),4)
        k.text("goal: 60% busy",1780,120,72,OR,"i",ramp(t,T0+2.4),"r"); k.text("six fail",X(5)-10,1040,64,RD,"i",ramp(u,5.1,.3)); k.text("back",X(6)+10,1040,64,GR,"i",ramp(u,6.15,.3))
    return [S("cold",None,"port",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("containers"),"port",(1.07,1.11,0,0),(.05,.62),pre=5.2,post=0),S("works",works,gap=1.0,pre=1.0,post=2.8),S("layers",layers,gap=1.2,pre=1.0,post=2.8),S("wait",wait,pre=1.0,post=2.6),S("thermo",thermo,gap=1.2,pre=1.0,post=3.4),S("close",closing("Do not say: it works on my machine.","Send the machine.",230),"portb",(1.0,1.07,0,0),lambda t:.30+.38*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ policy
@film("policy",["Organ donors: Kessler and Roth 2014, from the collection causaldata. Markets and rules are simulated.",SRC3,MU])
def _():
    n=lesson("p4",3); T_c=n["T"]; ca,m=n["ca"].to_numpy(),n["m"].to_numpy(); E=n["E"]; assert round(E["California"],2)==-2.25 and list(E.index).index("California")==2
    def law(k,t,c):
        T0,T1=Q(c,0),Q(c,1); g=ramp(t,T1-.4); o=1-g
        if o>.004:
            k.text("Do you want to be an organ donor?",960,300,104,INK,"i",ramp(t,T0+1.2)*o,"c"); b=ramp(t,T0+(c.e[0]-T0)*.70)
            for j,(s,x) in enumerate((("yes",560),("no",960),("nothing",1360))): f=1 if j<2 else 1-.85*b; k.rect(x-150,480,300,170,(.12,.135,.155),ramp(t,T0+2.6+.3*j)*o*f,18); k.rect(x-150,480,300,170,(GR,RD,MUT)[j],ramp(t,T0+2.6+.3*j)*o*f,18,5); k.text(s,x,595,92,INK,"i",ramp(t,T0+2.6+.3*j)*o*f,"c")
            k.line([(1220,665),(1500,465)],RD,12,b*o)
        if g>0:
            X=lambda i:300+i*230; Y=lambda v:560-v*130; d1,d2=ca-ca[:3].mean(),m-m[:3].mean(); k.line([(260,Y(0)),(1520,Y(0))],MUT,2,g,[12,12]); k.rect(X(2.5),120,X(5.25)-X(2.5),760,OR,.10*g); k.text("the new question",X(2.62),180,58,OR,"i",ramp(t,T1+.3)); u=cl((t-T1-.6)/3.4); v=cl((t-T1-4.0)/3.4)
            k.part([(X(i),Y(d1[i])) for i in range(6)],u,RD,10,1); k.part([(X(i),Y(d2[i])) for i in range(6)],v,BL,10,1); [k.bead(X(i),Y(d1[i]),15,RD,ramp(u*5,i-.05,.1)) for i in range(6)]; [k.bead(X(i),Y(d2[i]),15,BL,ramp(v*5,i-.05,.1)) for i in range(6)]
            k.text("California",1490,Y(d1[-1])+24,72,RD,"i",ramp(t,T1+3.8)); k.text("26 others",1490,Y(d2[-1])+24,72,BL,"i",ramp(t,T1+7.0)); [k.text(s,X(i),950,44,MUT,"m",g,"c") for i,s in enumerate(("2010","2011","","","","2012")) if s]; k.text("−2.25 points",290,1050,110,OR,"s",ramp(t,c.e[1]-1.2))
    def placebo(k,t,c):
        T0,T1=Q(c,0),Q(c,1); X=lambda i:170+i*59; Y=lambda v:640-v*38; a=ramp(t,.3); k.line([(140,Y(0)),(1780,Y(0))],INK,3,a); oo=rng(4).permutation(27).tolist(); f=ramp(t,T1+2.4)
        for i,(s,v) in enumerate(E.items()):
            is_=s=="California"; q=ramp(t,.6 if is_ else T0+2.2+.11*oo[i]); h=v*38*q; far=abs(v)>=abs(E["California"])-1e-9; co=RD if is_ else mix(BL,OR,f*far); k.rect(X(i),Y(0)-max(0,h),44,abs(h),co,a*(q>0),4)
        k.text("California",X(2)-10,Y(E["California"])+76,68,RD,"i",a); k.text("no law here",1100,260,84,BL,"i",ramp(t,T0+4.0),"c"); k.text("5 of 27 are at least as far from zero",140,980,76,OR,"i",ramp(t,T1+2.8)); k.text("points",140,150,54,MUT,"i",a)
    def letters(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; N0=1024; stg=[T0+.4]+[T0+L*.52+i*((c.e[1]-.9-T0-L*.52)/9) for i in range(9)]; st=max(0,sum(t>=s for s in stg)-1) if t>=stg[0] else 0; nn=N0>>st
        half=t<stg[1]
        for i in range(1024):
            x,y=150+i%43*37.5,180+i//43*33; al=i<nn; co=(BL if i%2==0 else OR) if half else GR; k.rect(x,y,31,23,co if al else (.12,.13,.145),ramp(t,.3+.0005*i),3)
            if al and nn>8: k.line([(x+2,y+3),(x+15,y+12),(x+29,y+3)],BG,1.6,.55*ramp(t,.6))
        k.text("blue: “it will rise”",150,130,60,BL,"i",ramp(t,T0+1.6)*(1-ramp(t,stg[1]-.2))); k.text("yellow: “it will fall”",760,130,60,OR,"i",ramp(t,T0+3.8)*(1-ramp(t,stg[1]-.2))); k.text(f"right {st} time{'s' if st>1 else ''} in a row",150,130,76,GR,"i",ramp(t,stg[1])); k.text(f"{nn:,}",1790,1040,130,GR if not half else INK,"s",ramp(t,.6),"r"); k.text("“a genius!”",150,1035,90,INK,"i",ramp(t,c.e[1]-1.2))
    G_=n["gain"]; b=n["b"]; cu=np.cumprod(1+G_,1); cu=np.concatenate([np.ones((1000,1)),cu],1); sh=[i for i in range(130) if i!=b][:120]; assert round((cu[b,250]-1)*100)==63 and round((cu[b,-1]/cu[b,250]-1)*100)==11; LC=np.log(cu)
    def best(k,t,c):
        T0,T1=Q(c,0),Q(c,1); X=lambda i:170+i*2.75; Y=lambda v:600-v*640; u=int(250*cl((t-T0-1.0)/(c.e[0]-T0-2.6))); w=int(250*cl((t-T1-.6)/2.6)); a=ramp(t,.3); k.line([(150,Y(0)),(1700,Y(0))],MUT,3,a,[14,12]); k.rect(X(250),110,X(500)-X(250),830,INK,.05*ramp(t,T1))
        for i in sh: k.line([(X(j),Y(LC[i,j])) for j in range(0,u+1,5)],(.36,.42,.50),1.6,.55)
        k.line([(X(j),Y(LC[b,j])) for j in range(0,u+1)],GR,8,ramp(t,c.e[0]-3.0) if u>=0 else 0); w>1 and k.line([(X(250+j),Y(LC[b,250+j])) for j in range(0,w+1)],RD,8)
        k.text("this year",170,150,64,MUT,"i",a); k.text("next year",X(258),150,64,MUT,"i",ramp(t,T1)); k.text("+63%",X(250)-30,Y(LC[b,250])-50,130,GR,"s",ramp(t,c.e[0]-1.6),"r"); k.text("+11%, luck again",1800,1010,96,RD,"s",ramp(t,T1+3.0),"r"); k.text("all of them throw coins",170,1010,64,INK,"i",ramp(t,T0+2.4))
    return [S("cold",None,"vane",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("policy"),"vane",(1.07,1.11,0,0),(.05,.62),pre=5.2,post=0),S("law",law,gap=1.2,pre=1.0,post=3.0),S("placebo",placebo,gap=1.0,pre=1.0,post=2.8),S("letters",letters,gap=1.0,pre=1.0,post=2.8),S("best",best,gap=1.0,pre=1.0,post=3.2),S("close",closing("Do not only ask how good the best one is.","Ask: the best of how many?",230),"coinsb",(1.0,1.07,0,0),lambda t:.16+.44*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ answering
@film("answering",["The pill warning of 1995: Gigerenzer and others 2007. Meetings and river: simulated.",SRC3,MU])
def _():
    A7=np.zeros((840,1500,3)); r=rng(2); 
    def dots7(two):
        I=np.zeros((840,1500,3)); I[:]=np.array([.043,.045,.05]); yy,xx=np.mgrid[0:12,0:12]; m=((xx-5.5)**2+(yy-5.5)**2<16)[...,None]
        for i in range(7000): x,y=i%125*12,i//125*14+20; hot=i==3187 or (two and i==4461); I[y:y+12,x:x+12]=np.where(m,np.array(RD if hot else (.30,.36,.44)),I[y:y+12,x:x+12])
        return I
    D1,D2=dots7(0),dots7(1); P7=[(150+i%125*12+6,110+i//125*14+26) for i in(3187,4461)]
    def risk(k,t,c):
        T0,T1=Q(c,0),Q(c,1); g=ramp(t,T1-.3); o=1-g
        if o>.004: k.text("“doubles the risk”",960,480,190,RD,"i",ramp(t,T0+(c.e[0]-T0)*.36)*o,"c"); k.text("true",960,640,110,INK,"i",ramp(t,T0+(c.e[0]-T0)*.55)*o,"c"); k.text("October 1995",960,240,64,MUT,"i",ramp(t,T0+.6)*o,"c")
        if g>.004:
            f=ramp(t,T1+3.0); blit(k,D1*(1-f)+D2*f,150,110,g); [k.ring(x,y,34+6*math.sin(t*3),OR,5,q) for (x,y),q in zip(P7,(ramp(t,T1+1.8),ramp(t,T1+3.0)))]; k.text("from 1",150,1040,96,INK,"s",ramp(t,T1+1.8)); k.text("to 2",460,1040,96,RD,"s",ramp(t,T1+3.0)); k.text("of 7,000",1650,1040,96,INK,"s",ramp(t,T1+3.6),"r")
    PO=[(960+520*math.sin(i*2*pi/9),500-300*math.cos(i*2*pi/9)) for i in range(9)]; OW=[0,1,1,0,1,1,0,1,1]
    def meeting(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; b=t>=T1-.1; k.c.save(); k.c.translate(960,500); k.c.scale(1,.58); k.dot(0,0,400,(.15,.12,.10),ramp(t,.3)); k.c.restore(); t2=T0+L*.40
        for i,(x,y) in enumerate(PO):
            a=ramp(t,.4+.08*i); own=GR if OW[i] else RD
            if not b: bos=i==0; q=ramp(t,t2 if bos else t2+1.0+.22*i); fol=i in(1,2,3,5,6,8); co=mix((.36,.40,.46),RD if bos or fol else own,q)
            else: q=ramp(t,T1+1.6+.05*i); co=mix((.36,.40,.46),own,q)
            fig(k,x,y,120 if i==0 else 96,co,a)
            if b: p=ramp(t,T1+.5+.06*i); xx,yy=960+(x-960)*.60,500+(y-500)*.52; k.rect(xx-24,yy-30,48,60,(.88,.85,.76),p,4); [k.line([(xx-14,yy-14+j*13),(xx+14-(j==2)*10,yy-14+j*13)],(.4,.38,.34),3,p) for j in range(3)]
        k.text("the boss first",130,150,76,OR,"i",ramp(t,t2-.3)*(not b)); k.text("all write first",130,150,76,GR,"i",ramp(t,T1+.4)*b); k.text("65" if not b else "83",1800,960,260,RD if not b else GR,"s",ramp(t,T0+L*.76) if not b else ramp(t,c.e[1]-.7),"r"); k.text("of 100 are right",1800,1040,58,INK,"i",ramp(t,T0+L*.80) if not b else 1,"r"); k.text("one alone: 65",130,1030,66,MUT,"i",ramp(t,c.e[0]-1.2) if not b else 1)
    def river(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ramp(t,T1+(c.e[1]-T1)*.55); Y=lambda v:420-v*.32; a=ramp(t,.3); k.line([(150,420),(1790,420)],MUT,3,a); q1=ez((t-T0-L*.22)/1.2); q2=ez((t-T0-L*.52)/1.2)
        for i in range(100):
            x=150+i*16.4; lose=i>=90; v0=300*q1 if not lose else -1500*q2; v1=125 if not lose else 25; v=v0*(1-g)+v1*g; y0,y1=sorted((Y(0),Y(v))); k.rect(x,y0,13.5,max(2,y1-y0),RD if v<0 else GR,a,3)
        z=ramp(t,T0+L*.80); mean=120*(1-g)+115*g; k.line([(150,Y(mean)),(1790,Y(mean))],OR,6,z,[18,14]); k.text("900 people",150,260,72,GR,"i",ramp(t,T0+L*.25)); k.text("100 people",1570,1010,72,RD if g<.5 else GR,"i",ramp(t,T0+L*.55),"r"); k.text("on average: a gain",150,560,84,OR,"i",z*(1-ramp(t,T1+.2))); k.text("nobody lives here",150,560,84,OR,"i",ramp(t,T1+.6)*(1-g)); k.text("nobody loses",150,560,110,GR,"i",ramp(t,c.e[1]-.8))
    def four(k,t,c):
        L=c.e[0]-Q(c,0)
        for i,(s,f,co) in enumerate((("Look ahead.",.0,BL),("Look at yourself.",.20,OR),("Ask the others.",.42,GR),("Be ready to change it.",.76,RD))): q=ramp(t,Q(c,0)+L*f); y=250+i*200; k.text(str(i+1),330,y+30,190,co,"s",q,"r"); k.rise(s,420,y+10,124,Q(c,0)+L*f+.1,t,INK,"i")
    return [S("cold",None,"ninechairs",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("answering"),"ninechairs",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("risk",risk,gap=1.2,pre=1.0,post=2.8),S("meeting",meeting,gap=1.4,pre=1.0,post=2.8),S("river",river,gap=1.2,pre=1.0,post=2.8),S("four",four,pre=1.0,post=2.6),S("close",closing("Who has to live with your result?","And has anybody asked them?",820),"ninechairsb",(1.0,1.07,0,0),lambda t:.16+.42*ramp(t,.4,1.5),post=2.4)]
