"""Pictures of the films sharks, nile, pipes, street, shadows. Every number is calculated here, or is a number of the lesson."""
from films10 import *
def sharkp(k,x,y,s,c,a=1.):
    """a shark that swims to the left, about 3.2 s long"""
    P=[(-1.5,.02),(-1.1,-.20),(-.5,-.33),(-.12,-.36),(.10,-.78),(.22,-.72),(.30,-.30),(.9,-.13),(1.22,-.06),(1.66,-.60),(1.56,-.02),(1.72,.34),(1.24,.06),(.8,.13),(.62,.30),(.56,.18),(.0,.27),(-.05,.62),(-.32,.30),(-.9,.22),(-1.3,.12)]
    k.poly([(x+p*s,y+q*s) for p,q in P],c,a); k.dot(x-1.06*s,y-.06*s,.045*s,(.05,.05,.06),a)
def rk(f,v,h): a=f(v); b=f([p+h/2*q for p,q in zip(v,a)]); c=f([p+h/2*q for p,q in zip(v,b)]); d=f([p+h*q for p,q in zip(v,c)]); return [p+h/6*(q+2*r+2*s+u) for p,q,r,s,u in zip(v,a,b,c,d)]
# ------------------------------------------------------------------ sharks
@film("sharks",["The numbers of fish and sharks come from the model of the lesson. They are no counts from the Adriatic. The two worlds: Lorenz 1963.",SRC3,MU])
def _():
    sea=lambda f:(lambda v:[v[0]*(1-f)-.1*v[0]*v[1],.02*v[0]*v[1]-v[1]*(.6+f)])
    def path(f,n,h=.02,v=(50.,15.)): P=[list(v)]; [P.append(rk(sea(f),P[-1],h)) for _ in range(n)]; return P
    W0=path(0,1600); n2=lesson("m10",2); SH=[]; FI=[]
    for f in(0.,.1,.2,.3): X,Y=n2["run"](n2["better"],f); a,b=sum(X)/len(X),sum(Y)/len(Y); SH.append(b/(a+b)); FI.append(a)
    assert [round(v*1000) for v in SH]==[252,206,168,134] and [round(v) for v in FI]==[30,35,40,45]
    eu=[[50.,15.]]
    for _ in range(620): p=sea(0)(eu[-1]); eu.append([eu[-1][0]+.05*p[0],eu[-1][1]+.05*p[1]])
    lo=lambda v:[10*(v[1]-v[0]),v[0]*(28-v[2])-v[1],v[0]*v[1]-8/3*v[2]]
    def lor(e): v=[1.+e,1.,20.]; O=[v]; [O.append(rk(lo,O[-1],.005)) for _ in range(12000)]; return np.array(O)
    A_,B_=keep("lorenz11",lambda:(lor(0),lor(1e-6))); bad=int(np.argmax(abs(A_[:,0]-B_[:,0])>5))*.005; assert round(bad,1)==15.0
    def boatp(k,x,y,s,c,a): k.poly([(x-s,y),(x+s,y),(x+s*.72,y+s*.42),(x-s*.66,y+s*.42)],c,a); k.line([(x,y),(x,y-s*1.1)],c,s*.08,a); k.poly([(x+s*.08,y-s*1.05),(x+s*.72,y-s*.12),(x+s*.08,y-s*.12)],c,a*.75)
    def market(k,t,c):
        g=ramp(t,Q(c,0)+1.6,1.6); w=ramp(t,Q(c,1)+.6,1.6)
        for i in range(9): boatp(k,260+i*175,270,56,BL,ramp(t,.3+.08*i)*(1 if i<2 else 1-.88*g))
        k.text("boats",150,420,64,INK,"i",ramp(t,.5)); k.line([(150,470),(1770,470)],MUT,2,ramp(t,.5)*.5)
        for i in range(9): 
            on=i<2 or i>=6; a=ramp(t,.9+.08*i) if i<4 else 0
            if i<4: sharkp(k,330+i*410,690,86,mix(GF,RD,w if i>=1 else 0) if i<4 else RD,a*(1 if i<1 else .18+.82*w))
        k.text("sharks among the catch",150,900,64,INK,"i",ramp(t,1.0)); q=ramp(t,Q(c,1)+1.2); k.text("more",1770,910,150,RD,"i",q,"r")
    def rule(k,t,c):
        T=[Q(c,1)-.1,Q(c,1)+1.5,Q(c,1)+3.3]; z=1-ramp(t,Q(c,1)-.5,.6); k.text("how many?",700,560,130,MUT,"i",ramp(t,.4)*(1-.6*ramp(t,Q(c,0)+3.4))*z,"c"); q=ramp(t,Q(c,0)+3.2)*z; k.text("how do they change?",960,780,150,OR,"i",q,"c")
        a=ramp(t,T[0]); fish(k,300,250,62,BL,a); k.arrow(440,250,590,250,GR,7,a,30); [fish(k,700+i*175,250+(i%2)*26-13,62,BL,ramp(t,T[0]+.3+.2*i)) for i in range(3)]; k.text("multiply",1770,275,84,GR,"i",a,"r")
        a=ramp(t,T[1]); sharkp(k,470,540,105,RD,a); fish(k,215,545,46,BL,a*(1-ramp(t,T[1]+.9))); k.arrow(690,540,840,540,GR,7,a,30); [sharkp(k,1010+i*270,540,72,RD,ramp(t,T[1]+.5+.25*i)) for i in range(2)]; k.text("eat, and grow",1810,565,72,RD,"i",a,"r")
        a=ramp(t,T[2]); sharkp(k,470,830,105,RD,a); k.arrow(690,830,840,830,RD,7,a,30); sharkp(k,1080,830,72,GF,a*.45); k.text("starve",1770,855,84,MUT,"i",a,"r")
    def wave(k,t,c):
        u=cl((t-Q(c,0)-1.2)/(c.d-Q(c,0)-3.2)); n=int(u*1500)+1; X=lambda i:170+i/1500*1000; a=ramp(t,.3); k.line([(170,880),(1180,880)],MUT,3,a); Y=lambda v,m:880-v/m*640
        k.line([(X(i),Y(W0[i][0],95)) for i in range(0,n,4)],BL,7); k.line([(X(i),Y(W0[i][1],30)) for i in range(0,n,4)],RD,7); n>4 and (k.dot(X(n),Y(W0[n][0],95),12,BL),k.dot(X(n),Y(W0[n][1],30),12,RD)); k.text("fish",170,170,72,BL,"i",a); k.text("sharks",330,170,72,RD,"i",a); k.text("time",1180,945,46,MUT,"i",a,"r")
        GX=lambda v:1290+v/80*540; GY=lambda v:800-v/22*560; k.line([(GX(p),GY(q)) for p,q in W0[:n:4]],GR,6); k.bead(GX(W0[n][0]),GY(W0[n][1]),18,OR,a); k.text("fish",1830,870,46,MUT,"i",a,"r"); k.text("sharks",1290,200,46,MUT,"i",a); k.line([(1290,800),(1830,800)],MUT,2,a*.6); k.line([(1290,800),(1290,230)],MUT,2,a*.6)
    def boats_(k,t,c):
        a=ramp(t,.3)
        for i,(f,s,fi) in enumerate(zip((0,10,20,30),SH,FI)):
            x=230+i*400; t0=.7+.5*i if i==0 else Q(c,1)+.2+.7*(i-1); h=s*1950*out((t-t0)/.9); q=ramp(t,t0); k.rect(x,800-h,240,h,RD,.92*q,10); k.text(f"{s*100:.0f}%",x+120,775-h,84,RD,"s",q,"c"); k.text("no boats" if f==0 else f"{f}% caught",x+120,870,56,INK,"i",q,"c"); [fish(k,x+22+j%5*46,922+j//5*30,13,BL,ramp(t,t0+.5+.03*j)) for j in range(round(fi/3))]
        k.line([(180,800),(1740,800)],MUT,3,a); k.text("share of the sharks",180,130,64,RD,"i",a); k.text("fish",180,1030,48,BL,"i",ramp(t,Q(c,1)+.4)) if 0 else None
    def step(k,t,c):
        GX=lambda v:260+v/112*1000; GY=lambda v:900-v/30*740; a=ramp(t,.3); k.line([(260,900),(1300,900)],MUT,3,a); k.line([(260,900),(260,140)],MUT,3,a); k.text("fish",1300,970,50,MUT,"i",a,"r"); k.text("sharks",280,160,50,MUT,"i",a); o=1-.6*ramp(t,Q(c,1)-.2)
        n=int(cl((t-Q(c,0)-.8)/(c.e[0]-Q(c,0)-.6))*620)+1; k.line([(GX(p),GY(q)) for p,q in eu[:n]],RD,4,o); k.dot(GX(eu[n-1][0]),GY(eu[n-1][1]),12,RD,o); k.text("simple steps",1770,330,84,RD,"i",ramp(t,Q(c,0)+.8)*o,"r"); m=int(cl((t-Q(c,1)-.6)/2.6)*480)+1; q=ramp(t,Q(c,1)+.4); k.line([(GX(p),GY(s)) for p,s in W0[:m]],GR,9,q); k.text("looking ahead",1770,470,84,GR,"i",q,"r")
    def twins_(k,t,c):
        X=lambda s:160+s/30*1600; Y=lambda v:520-v*13.4; T0=Q(c,0)+3.0; u=cl((t-T0)/(c.e[1]-T0-.2)); n=int(u*6000)+1; a=ramp(t,.3); k.line([(160,790),(1760,790)],MUT,3,a); k.text("time",1760,850,46,MUT,"i",a,"r")
        k.line([(X(i*.005),Y(A_[i,0])) for i in range(0,n,8)],BL,7); k.line([(X(i*.005),Y(B_[i,0])) for i in range(0,n,8)],OR,4); k.text("start: 1.000000",160,110,60,BL,"i",ramp(t,Q(c,0)+4.2)); k.text("start: 1.000001",160,182,60,OR,"i",ramp(t,Q(c,0)+4.6)); q=ramp(t,T0+(c.e[1]-T0)*.52+.3); k.line([(X(15),110),(X(15),790)],RD,4,q,[14,12]); k.text("here they part",X(15)+24,140,56,RD,"i",q)
        for i,(e,s) in enumerate((("1/1,000",8.6),("1/1,000,000",15.0),("1/1,000,000,000",20.3))): t0=Q(c,2)+.2+.7*i; q=ramp(t,t0); y=885+i*56; k.rect(560,y-30,s*48*out((t-t0)/.8),34,GR,.9*q,6); k.text("error "+e,535,y,42,INK,"i",q,"r"); k.text(f"good until {s:.1f}".replace(".0",""),580+s*48,y,42,GR,"i",ramp(t,t0+.6))
    def climate(k,t,c):
        for P,co,cx in((A_,BL,510),(B_,OR,1410)):
            n=int(cl((t-.3)/(c.d-1.8))*11990)+10; Z=P[1000:1000+n] if 0 else P[:n]; L=[(cx+x*17,960-z*17.5) for x,y,z in Z[::4]]; 
            for s in range(0,len(L)-1,300): k.line(L[s:s+301],co,2.2,.75)
            k.bead(*L[-1],13,INK)
        k.text("two different paths, one shape",960,110,72,INK,"i",ramp(t,Q(c,0)),"c")
    return [S("cold",None,"deep",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.8),S("title",T_("sharks"),"deep",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("market",market,gap=1.0,pre=1.2,post=2.6),S("rule",rule,gap=1.2,pre=1.2,post=2.8),S("wave",wave,pre=1.4,post=3.0),S("boats",boats_,gap=1.4,pre=1.0,post=3.4),S("step",step,gap=1.4,pre=1.0,post=3.0),S("twins",twins_,gap=1.2,pre=1.2,post=3.0),S("climate",climate,pre=1.6,post=4.2),S("close",closing("The single day cannot be known.","The climate can.",250),"boats",(1.0,1.07,0,0),lambda t:.16+.44*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ nile
@film("nile",["The Nile at Aswan: Cobb 1978, data set of statsmodels, public domain. Lines and fields are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n1=lesson("s12",1); v,yr=np.asarray(n1["v"]),n1["d"].year.to_numpy(); assert round(n1["worth"])==33 and round(n1["a"].mean())==1098 and round(n1["b"].mean())==850; m=v.mean()
    X=lambda i:165+i*16; Y=lambda q:900-(q-300)/1100*700
    def bars(k,a,f,col): [k.rect(X(i),Y(v[i]) if 1 else 0,11.5,900-Y(v[i]),col(i),a*f(i),3) for i in range(100) if a*f(i)>.01]
    def axis_(k,a): k.line([(155,900),(1770,900)],MUT,3,a); [k.text(str(y),X(y-1871)+6,960,44,MUT,"m",a,"c") for y in(1871,1900,1935,1970)]
    def years(k,t,c):
        g=ramp(t,Q(c,1)+.8); bars(k,1,lambda i:ramp(t,.4+.022*i),lambda i:mix(BL,OR if v[i]<m else BL,g)); axis_(k,ramp(t,.3)); k.text("water in the Nile",160,150,64,INK,"i",ramp(t,.5)); q=ramp(t,Q(c,1)+1.4); k.line([(155,Y(m)),(1770,Y(m))],INK,3,q,[14,12]); k.text("dry years",1770,250,84,OR,"i",q,"r")
    order=rng(3).permutation(100)[:33].tolist()
    def worth(k,t,c):
        g=ramp(t,Q(c,1)+.6,1.2)
        for i in range(100): x,y=260+i%20*74,270+i//20*104; on=i in order; k.bead(x,y,28,mix(BL,GR if on else (.20,.22,.24),g),ramp(t,.4+.02*i))
        k.text("100 years",160,140,64,INK,"i",ramp(t,.5)); k.text("33",1500,980,210,GR,"s",ramp(t,Q(c,1)+1.6),"r"); k.text("that count",1780,980,64,INK,"i",ramp(t,Q(c,1)+2.0),"r")
    def once(k,t,c):
        g=ramp(t,Q(c,0)+3.0); w=yr<=1898; bars(k,1,lambda i:1,lambda i:mix(BL,GR if w[i] else BL,g)); axis_(k,1); 
        for s,u,co in((w,0,GR),(~w,1,BL)): q=ramp(t,Q(c,0)+3.2+.5*u); I=np.flatnonzero(s); y=Y(v[s].mean()); k.line([(X(I[0]),y),(X(I[-1])+12,y)],INK,7,q); k.text(f"{v[s].mean():,.0f}",(X(I[0]) if u==0 else 1770),(150 if u==0 else 300),110,co,"s",q,"l" if u==0 else "r")
        q=ramp(t,Q(c,0)+4.4); x=X(28)-2; k.line([(x,190),(x,900)],RD,5,q,[14,12]); k.text("1898",x+22,230,84,RD,"i",q)
        q=ramp(t,Q(c,1)+.3); k.text("memory, or one step?",1770,140,72,OR,"i",q,"r")
    n2=lesson("s12",2); WK=n2["pair"](1,100,400); CC=n2["corr"](WK); j=int(np.argsort(-CC)[12]); wa,wb=WK[j]; assert CC[j]>.75
    def walks(k,t,c):
        g=ez((t-Q(c,2)-.3)/1.2); u=cl((t-Q(c,0)-.6)/(c.e[0]-Q(c,0)-.4)); n=int(u*99)+1; XX=lambda i:170+i*12.6; z=lambda w:(w-w.mean())/w.std()
        for w,co,dy in((wa,BL,-60),(wb,OR,60)):
            P=z(w); D=np.diff(w,prepend=w[0]); D=D/D.std(); L=[(XX(i),(500+dy*(1-g)*.6+(-150 if co is BL else 190)*g)-(P[i]*125*(1-g)+D[i]*62*g)) for i in range(n)]; k.line(L,co,6)
        q=ramp(t,Q(c,1)+.2)*(1-ramp(t,Q(c,2)-.1)); k.text("related!",1810,250,110,RD,"i",q,"r"); q=ramp(t,Q(c,1)+2.4)*(1-ramp(t,Q(c,2)-.1)); k.text("78",1700,560,260,RD,"s",q,"r"); k.text("of 100 times",1810,650,60,INK,"i",q,"r"); q=ramp(t,Q(c,2)+1.2); k.text("4",1700,560,260,GR,"s",q,"r"); k.text("of 100 times",1810,650,60,INK,"i",q,"r"); k.text("the changes",170,160,72,GR,"i",ramp(t,Q(c,2)+.4))
    n3=lesson("s12",3); fz=n3["field"](3) if 0 else n3["z"]
    def field(k,t,c):
        s=41; x0,y0=170,130; g=ramp(t,Q(c,1)-.1,.8); a=ramp(t,.3); lo,hi=fz.min(),fz.max()
        for i in range(20):
            for j_ in range(20): q=(fz[i,j_]-lo)/(hi-lo); k.rect(x0+j_*s,y0+i*s,s-2,s-2,mix((.13,.09,.05),(.36,.56,.24),q),ramp(t,.3+.01*(i+j_)),4)
        f=ramp(t,Q(c,0)+3.6)
        for i in range(20):
            for j_ in range(20):
                w=(1-g)*(j_<10)+g*((i+j_)%2==0); w*f>.02 and k.dot(x0+j_*s+s/2-1,y0+i*s+s/2-1,8,OR,w*f)
        k.text("fertiliser",1050,220,64,OR,"i",f); q=ramp(t,Q(c,0)+7.4)*(1-g); k.text("54%",1800,600,250,RD,"s",q,"r"); q=ramp(t,Q(c,1)+1.6); k.text("8%",1800,600,250,GR,"s",q,"r"); k.text("false alarms",1800,690,72,INK,"i",ramp(t,Q(c,0)+7.6),"r")
    return [S("cold",None,"river",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.8),S("title",T_("nile"),"river",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("years",years,gap=1.4,pre=1.6,post=2.8),S("worth",worth,gap=1.2,pre=1.4,post=2.8),S("once",once,gap=1.4,pre=1.0,post=2.8),S("walks",walks,gap=1.4,pre=1.0,post=3.0),S("field",field,gap=1.6,pre=1.2,post=3.0),S("close",closing("More numbers are not always more knowledge.","Ask whether they tell you something new.",230),"riverb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ pipes
@film("pipes",["Deaths in seven weeks: John Snow, On the Mode of Communication of Cholera, 1855. For each 10,000 houses. Scholarship and letters are simulated.",SRC3,MU])
def _():
    n1=lesson("r9",1); assert [round(n1["d1"]/n1["h1"]*1e4),round(n1["d2"]/n1["h2"]*1e4)]==[315,38]; WH=rng(12).permutation([0]*7+[1]*6).tolist()
    def house(k,x,y,w,h,co,a): k.rect(x,y,w,h,(.20,.215,.23),a,6); k.poly([(x-8,y+4),(x+w+8,y+4),(x+w/2,y-w*.42)],(.15,.16,.175),a); [k.rect(x+w*q,y+h*z,w*.22,h*.20,co,a,3) for q in(.18,.60) for z in(.16,.52)]
    def houses(k,t,c):
        a=ramp(t,.3); u=out((t-.4)/1.6); v2=out((t-Q(c,0)-4.6)/1.6)
        for y,co,z in((790,RD,u),(890,BL,v2)): k.line([(150,y),(150+1620*z,y)],co,20,1 if z>0 else 0)
        for i in range(13):
            x=165+i*124; w=WH[i]; g=ramp(t,Q(c,1)+.1+.16*i); co=mix((.30,.32,.34),BL if w else RD,g); house(k,x,430,98,210,co,ramp(t,.3+.05*i)); g>0 and k.line([(x+49,640),(x+49,640+((890 if w else 790)-640)*g)],BL if w else RD,9,g)
        k.line([(130,660),(1790,660)],(.30,.31,.33),8,a); k.text("from the middle of the city",150,1000,56,RD,"i",ramp(t,Q(c,0)+1.4)); k.text("from up the river",1770,1000,56,BL,"i",ramp(t,Q(c,0)+5.4),"r"); q=ramp(t,Q(c,1)+3.2); k.text("the same air, the same street",960,200,90,OR,"i",q,"c")
    def count(k,t,c):
        g1=cl((t-Q(c,1)-1.6)/1.0); g2=cl((t-Q(c,1)-4.2)/2.6); a=ramp(t,.3)
        for n,x0,co,g,s,t0 in((38,190,BL,g1,"clean water",Q(c,1)+1.4),(315,880,RD,g2,"dirty water",Q(c,1)+3.8)):
            for i in range(int(n*g)): k.dot(x0+i%(12 if n<99 else 26)*34,330+i//(12 if n<99 else 26)*35,11.5,co)
            k.text(s,x0-10,250,72,co,"i",ramp(t,.5)); k.text(str(n),x0-10 if n<99 else 1770,960,230,co,"s",ramp(t,t0+(.6 if n<99 else 2.2)),"l" if n<99 else "r")
        k.text("deaths for each 10,000 houses",190,140,56,MUT,"i",ramp(t,Q(c,1)))
    n3=lesson("r9",3); pt,la,got=n3["points"],n3["later"],n3["got"]; I=rng(4).permutation(4000)[:900]; X=lambda p:180+p*13.6; Y=lambda q:930-(q-25)*12.2
    def line(k,t,c):
        g=ramp(t,Q(c,1)+2.6); a=ramp(t,.4); [k.dot(X(pt[i]),Y(la[i]),5.5,OR if got[i] else BL,.75*ramp(t,.4+.0016*q)*(1-g*.78*(abs(pt[i]-60)>10))) for q,i in enumerate(I) if 25<la[i]<92]
        k.line([(180,930),(1540,930)],MUT,3,a); [k.text(str(p),X(p),990,46,MUT,"m",a,"c") for p in(0,20,40,60,80,100)]; q=ramp(t,Q(c,0)+4.6); k.line([(X(60),110),(X(60),930)],INK,3,q,[14,12]); k.text("scholarship",X(60)+24,150,64,OR,"i",q)
        w=n3["w"] if 0 else 10; q=ramp(t,Q(c,1)+3.6); ps=abs(pt-60)<w; 
        for s,co in((ps&(pt<60),(50,60)),(ps&(pt>=60),(60,70))): f=np.polyfit(pt[s],la[s],1); k.line([(X(p),Y(np.polyval(f,p))) for p in co],INK,10,q)
        lo_,hi_=[np.polyval(np.polyfit(pt[s],la[s],1),60) for s in(ps&(pt<60),ps&(pt>=60))]; q=ramp(t,Q(c,1)+5.0); k.line([(X(60),Y(lo_)),(X(60),Y(hi_))],RD,12,q); k.text("the effect",1800,640,96,RD,"i",q,"r"); k.arrow(1490,612,X(60)+26,Y((lo_+hi_)/2),RD,6,q,26)
    p2=n3["p2"]; hh=[np.histogram(p,np.arange(30,91,3))[0] for p in(pt,p2)]; assert hh[1][9]==96 and hh[1][10]==382
    def cheat(k,t,c):
        g=ez((t-Q(c,0)-.6)/1.6); XX=lambda i:200+i*77; a=ramp(t,.3)
        for i in range(20): h=(hh[0][i]*(1-g)+hh[1][i]*g)*1.62; co=OR if i>=10 else BL; k.rect(XX(i),880-h*out((t-.3-.02*i)/.8),69,h*out((t-.3-.02*i)/.8),mix(co,RD,g if i in(9,10) else 0),.92,6)
        k.line([(190,880),(1750,880)],MUT,3,a); k.line([(XX(10)-4,150),(XX(10)-4,900)],INK,3,a,[14,12]); k.text("60 points",XX(10)-4,950,50,INK,"i",a,"c"); k.text("too few",XX(9)-40,300,84,RD,"i",ramp(t,Q(c,0)+3.0),"r"); k.text("too many",XX(11)+30,250,84,RD,"i",ramp(t,Q(c,0)+4.4))
    def push(k,t,c):
        a=ramp(t,.4); r=rng(8); mv=set(r.permutation(40)[:12].tolist())
        for j,(x0,s) in enumerate(((180,"with a letter"),(1040,"without"))):
            k.text(s,x0,200,72,INK if j else OR,"i",ramp(t,.5+.4*j))
            for i in range(40):
                x,y=x0+26+i%10*68,280+i//10*78; z=(i in mv)*ramp(t,Q(c,0)+5.6) if j==0 else 0; kn=(i*7%40)<11 and i not in mv; k.bead(x,y,24,mix(mix(BL,(.30,.34,.38),0 if kn else .75),GR,z),a)
                if j==0: k.rect(x-13,y-34,26,17,(.85,.80,.68),ramp(t,Q(c,0)+.8+.02*i),2)
        k.text("30% moved",180,690,110,GR,"i",ramp(t,Q(c,0)+6.0)); q=ramp(t,Q(c,1)+.4); k.text("+1.5",180,920,170,OR,"s",q); k.text("result",180+k.wd("+1.5",170)+24,920,56,MUT,"i",q); q=ramp(t,Q(c,1)+2.6); k.text("1.5 / 0.3  =",1330,920,110,INK,"s",q,"r"); k.text("5",1520,930,260,GR,"s",ramp(t,Q(c,1)+3.6),"r")
    return [S("cold",None,"trench",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("pipes"),"trench",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("houses",houses,gap=1.4,pre=1.0,post=2.8),S("count",count,gap=1.2,pre=1.0,post=3.2),S("line",line,gap=1.4,pre=1.0,post=3.2),S("cheat",cheat,pre=1.6,post=2.8),S("push",push,gap=1.4,pre=1.0,post=3.0),S("close",closing("Sometimes, the world has already done the experiment.","One only has to notice it.",230),"pump",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ street
@film("street",["Points, streets and borders are calculated by the programs of the lesson.",SRC3,MU])
def _():
    n1=lesson("d6",1); P,y=n1["X"],n1["y"]; w,b=n1["w"],float(n1["b"]); on=np.flatnonzero(n1["on"]); assert len(on)==3; best=math.atan2(w[1],w[0]); XX=lambda p:960+p*205; YY=lambda q:540-q*205
    def gap(q): u=np.array([math.cos(q),math.sin(q)]); p=P@u; return u,p[y<0].max(),p[y>0].min()
    def strip(k,u,lo,hi,a,co=OR):
        n=np.array([-u[1],u[0]])*8; A=[lo*u+n,lo*u-n,hi*u-n,hi*u+n]; k.poly([(XX(p),YY(q)) for p,q in A],co,.26*a); 
        for s,wd,ds in((lo,3,None),(hi,3,None),((lo+hi)/2,4,[22,18])): k.line([(XX((s*u+n)[0]),YY((s*u+n)[1])),(XX((s*u-n)[0]),YY((s*u-n)[1]))],co if ds is None else INK,wd,a,ds)
    def pts(k,a,f=lambda i:1,r_=17): [k.bead(XX(P[i,0]),YY(P[i,1]),r_,BL if y[i]<0 else OR,a*f(i)) for i in range(60) if a*f(i)>.01]
    LN=[]; r=rng(5)
    while len(LN)<9:
        q=best+r.uniform(-.55,.55); u,lo,hi=gap(q)
        if hi-lo>.12: LN.append((u,r.uniform(lo+.05,hi-.05)))
    def lines(k,t,c):
        for i,(u,s) in enumerate(LN): n=np.array([-u[1],u[0]])*8; k.line([(XX((s*u+n)[0]),YY((s*u+n)[1])),(XX((s*u-n)[0]),YY((s*u-n)[1]))],INK,3.5,.8*ramp(t,Q(c,0)+.3+.28*i))
        pts(k,1,lambda i:ramp(t,.3+.012*i)); q=ramp(t,Q(c,0)+3.6); k.text("which one?",90,170,96,GR,"i",q)
    def widen(k,t,c):
        T1=Q(c,0)+2.4; u1=ez((t-T1)/2.6); q0=best-.46; q=q0+(best-q0)*ez((t-T1-3.0)/3.2); u,lo,hi=gap(q); m=(lo+hi)/2; hw=(hi-lo)/2*(u1 if t<T1+3.0 else 1); strip(k,u,m-hw,m+hw,ramp(t,Q(c,0)+.6)); pts(k,1); z=ramp(t,T1); k.text(f"{2*hw:.2f}",1790,960,170,GR,"s",z,"r"); k.text("wide",1790,1030,56,INK,"i",z,"r")
    U,LO,HI=gap(best)
    def kerb(k,t,c):
        g=ramp(t,Q(c,0)+2.8,1.6); strip(k,U,LO,HI,1); pts(k,1,lambda i:1 if i in on else 1-g); [k.ring(XX(P[i,0]),YY(P[i,1]),34,INK,6,ramp(t,Q(c,0)+.8)) for i in on]; k.text(f"{HI-LO:.2f}",1790,960,170,GR,"s",1,"r"); k.text("wide",1790,1030,56,INK,"i",1,"r"); k.text("the same street",130,990,84,GR,"i",ramp(t,Q(c,0)+5.4))
    n2=lesson("d6",2); Z,tt=n2["Z"],n2["t"]
    def ringf(k,t,c):
        g=ez((t-Q(c,1)-.4)/2.8); th=.35+.25*g+.05*math.sin(t*.35); ph=1.571*(1-g)+.36*g; H=(Z**2).sum(1); s=170-20*g; cx,cy=960,540+190*g; ct,st=math.cos(th*g),math.sin(th*g); Pj=[]
        for i in range(120): x0=Z[i,0]*ct-Z[i,1]*st; y0=Z[i,0]*st+Z[i,1]*ct; Pj.append((cx+x0*s*1.35,cy-y0*s*1.0*math.sin(ph)-g*H[i]*s*.42,y0,i))
        z=ramp(t,Q(c,1)+4.4); lv=1.7; e=2.5; cor=[(-e,-e),(e,-e),(e,e),(-e,e)]; Gp=[]
        for a_,b_ in cor: x0=a_*ct-b_*st; y0=a_*st+b_*ct; Gp.append((cx+x0*s*1.35*.92,cy-y0*s*math.sin(ph)*.92-g*lv*s*.42))
        for x_,y_,d_,i in sorted(Pj,key=lambda v:-v[2]):
            if tt[i]>0: k.bead(x_,y_,15,OR,ramp(t,.3+.006*i))
        z>0 and (k.poly(Gp,(.70,.88,.92),.20*z),k.line(Gp+[Gp[0]],(.80,.93,.96),4,z))
        for x_,y_,d_,i in sorted(Pj,key=lambda v:-v[2]):
            if tt[i]<0: k.bead(x_,y_,15,BL,ramp(t,.3+.006*i))
        q=ramp(t,Q(c,0)+3.6)*(1-ramp(t,Q(c,1)-.2)); [k.line([(960-900*math.cos(a_),540-900*math.sin(a_)),(960+900*math.cos(a_),540+900*math.sin(a_))],RD,4,.75*ramp(t,Q(c,0)+3.4+.4*j)*(1-ramp(t,Q(c,1)-.2)),[20,16]) for j,a_ in enumerate((.3,1.5,2.4))]; k.text("no straight street",1790,990,84,RD,"i",q,"r"); k.text("lifted",130,990,84,GR,"i",ramp(t,Q(c,1)+1.6))
    n3=lesson("d6",3); MA,mu,MB,mv=n3["A"],n3["u"],n3["B"],n3["v"]
    def grids():
        O={}; gx=np.linspace(-2.1,3.1,193); gy=np.linspace(-1.35,1.85,109); G=np.array([(p,q) for q in gy[::-1] for p in gx])
        for wd in(.03,.5): a,b_=n1["svm"](n2["alike"](MA,MA,wd),mu,1,200) if wd<.1 else n1["svm"](n2["alike"](MA,MA,wd),mu,1,200); f=n2["alike"](G,MA,wd)@(a*mu)+b_; O[wd]=(f.reshape(109,193),((n2["alike"](MB,MA,wd)@(a*mu)+b_)*mv>0).mean())
        return O
    FG=keep("street11",grids); assert round(FG[.03][1]*100)==67 and round(FG[.5][1]*100)==96
    def ground(F,wd):
        im=np.zeros((109,193,4),np.uint8); s=np.tanh(F*3)*np.clip(abs(F)*(1.6 if wd<.1 else 1.2),0,1); B=np.array([c_*255 for c_ in BL[::-1]]); O=np.array([c_*255 for c_ in OR[::-1]]); bg=np.array([15,14,13.]); z=abs(s)[...,None]*.42; im[...,:3]=np.where((s>0)[...,None],B,O)*z+bg*(1-z); im[...,3]=255; return cv2.resize(im,(1240,700),interpolation=cv2.INTER_CUBIC)
    GI={wd:ground(FG[wd][0],wd) for wd in FG}; mx=lambda p:110+(p+2.1)/5.2*1240; my=lambda q:180+(1.85-q)/3.2*700; NB=[i for i in range(260) if -2.05<MB[i,0]<3.05 and -1.3<MB[i,1]<1.8]
    bad_=(n2["alike"](MB[:260],MA,.03)@(n1["svm"](n2["alike"](MA,MA,.03),mu,1,200)[0]*mu)+n1["svm"](n2["alike"](MA,MA,.03),mu,1,200)[1])*mv[:260]<0
    def knobs(k,t,c):
        g=ramp(t,Q(c,2)-.2,1.0); a=ramp(t,Q(c,0)+2.4); a>.01 and paste(k,GI[.03],110,180,a); g>.01 and paste(k,GI[.5],110,180,g); k.rect(110,180,1240,700,MUT,.5*ramp(t,.3),4,st=2)
        q=a*(1-g); q>.01 and [k.dot(mx(MA[i,0]),my(MA[i,1]),21,BL if mu[i]>0 else OR,.30*q) for i in range(150)]   # three times the reach of a point
        [k.bead(mx(MA[i,0]),my(MA[i,1]),12,BL if mu[i]>0 else OR,ramp(t,.3+.006*i)*(1-.35*ramp(t,Q(c,1)+2.0)*(1-g))) for i in range(150)]
        q=ramp(t,Q(c,1)+2.0)*(1-g); q>.01 and [k.ring(mx(MB[i,0]),my(MB[i,1]),11,RD if bad_[i] else INK,3.5,q*(1 if bad_[i] else .35)) for i in NB]
        q=ramp(t,Q(c,1)+.2)*(1-g); k.text("99%",1800,330,150,INK,"s",q,"r"); k.text("learned",1800,395,56,MUT,"i",q,"r"); q=ramp(t,Q(c,1)+2.4)*(1-g); k.text("67%",1800,650,190,RD,"s",q,"r"); k.text("new points",1800,720,56,MUT,"i",q,"r"); k.text("96%",1800,650,190,GR,"s",ramp(t,Q(c,2)+1.4),"r"); k.text("new points",1800,720,56,MUT,"i",ramp(t,Q(c,2)+1.4),"r")
    return [S("cold",None,"twovill",(1.0,1.07,0,0),(.0,.0),pre=1.8,post=1.8),S("title",T_("street"),"twovill",(1.07,1.11,0,0),(.0,.60),pre=5.2,post=0),S("lines",lines,pre=1.6,post=2.4),S("widen",widen,gap=1.8,pre=1.0,post=3.0),S("kerb",kerb,pre=1.2,post=2.8),S("ring",ringf,gap=1.6,pre=1.2,post=3.2),S("knobs",knobs,gap=1.4,pre=1.2,post=3.2),S("close",closing("It does not listen to everybody.","It listens to those who stand closest.",230),"bowl",(1.0,1.07,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ shadows
@film("shadows",["Wines: Aeberhard and Forina, UCI Machine Learning Repository, CC BY 4.0. The rolled sheet is simulated by the program of the lesson.",SRC3,MU])
def _():
    n1=lesson("d8",1); PW=np.asarray(n1["P"])[:,:2]; g=n1["g"]; sh=n1["share"]; assert [round(sh[0]*1000),round(sh[1]*1000)]==[362,192]; K3={1:BL,2:GR,3:OR}
    r=rng(3); base=np.vstack([r.normal(m,(.42,.30,.12),(60,3)) for m in((-1.6,-.5,.25),(1.5,-.45,-.2),(0,1.15,-.1))]); base-=base.mean(0); kk=np.repeat([1,2,3],60); tot=(base**2).sum()
    def turn(k,t,c):
        T0=Q(c,0)+4.4; seq=[(T0,(.35,.25)),(Q(c,1)-.4,(1.571,0.0)),(Q(c,1)+3.0,(0.,1.571))]; a,b=(.35+.16*(t),.25)
        if t>T0: u=ez((t-T0)/(Q(c,1)-.4-T0+1.0)); a0=.35+.16*T0; a,b=a0+(1.571-a0)*u,.25*(1-u)
        if t>Q(c,1)+2.0: u=ez((t-Q(c,1)-2.0)/2.2); a,b=1.571*(1-u),1.571*u
        ca,sa,cb,sb=math.cos(a),math.sin(a),math.cos(b),math.sin(b); x=base[:,0]*ca+base[:,1]*sa; d=-base[:,0]*sa+base[:,1]*ca; yv=d*sb+base[:,2]*cb; dp=d*cb-base[:,2]*sb; kp=((x**2+yv**2).sum())/tot; s=235
        [k.bead(960+x[i]*s,470-yv[i]*s,13+2*dp[i],INK if 1 else 0,ramp(t,.3+.006*i)*(.55+.45*cl(.5-dp[i]*.2))) for i in np.argsort(dp)[::-1]]
        q=ramp(t,T0-.6); k.rect(330,930,1260,30,(.17,.18,.19),q,15); k.rect(330,930,1260*kp,30,mix(RD,GR,cl((kp-.2)/.7)),q,15); k.text(f"{kp*100:.0f}% of the spread is left",960,890,56,INK,"i",q,"c")
    def wines(k,t,c):
        X=lambda v:900+v*150; Y=lambda v:530-v*105; z=ramp(t,Q(c,1)+.2,1.0); T=Q(c,0)+1.4; gg=ez((t-Q(c,0)-5.0)/2.0)
        for i in range(178):
            sx,sy=200+i%20*81,200+i//20*76; k.bead(sx+(X(PW[i,0])-sx)*gg,sy+(Y(PW[i,1])-sy)*gg,15,mix((.62,.64,.66),K3[g[i]],z),ramp(t,.3+.006*i))
        q=ramp(t,T+2.0)*(1-ramp(t,Q(c,0)+5.0)); k.text("178 wines, 13 measurements",1770,1000,84,INK,"i",q,"r"); q=ramp(t,Q(c,0)+7.0); k.text("the widest shadow",150,140,72,INK,"i",q); q=ramp(t,Q(c,1)+2.0); [k.text(s,x_,y_,56,K3[j],"i",q,"c") for j,s,x_,y_ in((1,"first grape",1560,190),(2,"second",880,1010),(3,"third",330,250))]
    X0=np.asarray(n1["X"]); nm=n1["names"]; V=X0.var(0); V=V/V.sum(); assert nm[int(V.argmax())]=="proline"; od=list(range(13))
    def unit(k,t,c):
        a=ramp(t,.3); q=ramp(t,Q(c,0)+3.8); k.text("99.8%",150,330,280,GR if t<Q(c,1)+.4 else RD,"s",q); k.text("in the first shadow",160,420,64,INK,"i",q); g_=ramp(t,Q(c,1)+.8)
        for i in range(13): x=170+i*124; h=max(3,V[i]*430)*out((t-Q(c,1)-.6-.05*i)/1.0); hot=nm[i]=="proline"; k.rect(x,940-h,84,h,RD if hot else BL,g_,6); k.text(dict(malic_acid="malic",alkalinity="alkali",magnesium="magnes.",flavanoids="flavan.",other_phenols="other",proanthocyanins="proanth.").get(nm[i],nm[i]),x+42,985,28,INK if hot else MUT,"m",g_,"c")
        k.text("spread of each column, in its own unit",1770,430,50,MUT,"i",g_,"r"); g_>0 and k.line([(150,940),(1770,940)],MUT,3,g_)
    n3=lesson("d8",3); R3,ln,hg=n3["R"],n3["length"],n3["high"]; cn=(ln-ln.min())/(ln.max()-ln.min()); col=[mix(mix(BL,GR,cl(q*2)),OR,cl(q*2-1)) if q>.5 else mix(BL,GR,q*2) for q in cn]; near=n3["near"] if 0 else None
    A8=np.sqrt(((R3[:,None]-R3[None])**2).sum(2)); N6=[(i,int(j)) for i in range(400) for j in np.argsort(A8[i])[1:7] if i<j or i not in np.argsort(A8[j])[1:7]]
    def iso(n): return n3["unroll"](n)
    U12=keep("iso11",lambda:iso(12)); 
    def roll3(i,rot): x,yy,z=R3[i,0],R3[i,1]-10,R3[i,2]; a=.30+rot; d=yy*math.cos(a); return 960+x*26*1.0+yy*math.sin(a)*30,500-z*24+yy*8
    PR=[roll3(i,.45) for i in range(400)]; F_=[(200+cn[i]*1520,300+hg[i]/20*480) for i in range(400)]
    def roll(k,t,c):
        g_=ez((t-Q(c,1)-4.4)/3.0); e=ramp(t,Q(c,1)+1.2); fl=ez((t-Q(c,0)-4.6)/1.6)*(1-ez((t-Q(c,1)+.6)/1.0)); L=[]
        for i in range(400): x,y=PR[i]; y2=960 if fl else y; x1,y1=x,y+(930-y)*fl*.0; X_=x+(F_[i][0]-x)*g_; Y_=y+(F_[i][1]-y)*g_; L.append((X_,Y_))
        if e>.01: [k.line([L[i],L[j]],INK,2,.42*e*cl((t-Q(c,1)-1.0-1.6*cn[i])*2)) for i,j in N6]
        [k.bead(*L[i],11,col[i],ramp(t,.3+.002*i)) for i in np.argsort(-R3[:,1])]
        if fl>.01: k.line([(250,1000),(1500,1000)],MUT,3,fl); [k.dot(PR[i][0],1000-14,7,col[i],.85*fl) for i in range(400)]; k.text("its shadow",1770,1000,60,INK,"i",fl,"r")
        q=ramp(t,Q(c,1)+6.6); k.text("unrolled",960,930,110,GR,"i",q,"c")
    u12=(U12-U12.min())/(U12.max()-U12.min()); 
    jm=max(((i,int(j)) for i in range(400) for j in np.argsort(A8[i])[1:13]),key=lambda p:abs(ln[p[0]]-ln[p[1]]))
    def short(k,t,c):
        g_=ez((t-Q(c,0)-4.2)/2.2); L=[(PR[i][0]+((260+u12[i]*1400)-PR[i][0])*g_,PR[i][1]+((300+hg[i]/20*480)-PR[i][1])*g_) for i in range(400)]; e=1-g_; [k.line([L[i],L[j]],INK,2,.25*e) for i,j in N6]; [k.bead(*L[i],11,col[i]) for i in np.argsort(-R3[:,1])]; q=ramp(t,Q(c,0)+1.0); i,j=jm; k.line([L[i],L[j]],RD,11,q*(1-g_)); k.ring((L[i][0]+L[j][0])/2,(L[i][1]+L[j][1])/2,70,RD,6,q*(1-g_)); k.text("short cut",1770,200,96,RD,"i",q,"r"); k.text("collapsed",960,930,110,RD,"i",ramp(t,Q(c,0)+5.6),"c")
    return [S("cold",None,"shade",(1.0,1.07,0,0),(.0,.0),pre=2.0,post=2.0),S("title",T_("shadows"),"shade",(1.07,1.11,0,0),(.0,.50),pre=5.2,post=0),S("turn",turn,gap=1.4,pre=1.0,post=3.4),S("wines",wines,gap=1.2,pre=1.2,post=3.2),S("unit",unit,gap=1.2,pre=1.0,post=3.0),S("roll",roll,gap=1.6,pre=1.2,post=3.2),S("short",short,pre=1.2,post=2.8),S("close",closing("A shadow does not lie.","But ask from which side it was taken.",230),"shadeb",(1.0,1.07,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
