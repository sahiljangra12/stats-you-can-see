"""Pictures of the films of the foundation lessons. Every number is calculated here, or is a number of the lesson."""
from films2 import *; from itertools import product,combinations; from fractions import Fraction
SRC3="The 3D scenes are drawings."
def card(k,x,y,t,s=1.,a=1.,back=None,flip=0.,c=None,hid=False):
    """a card; flip 0 shows the front, 1 the back"""
    w,h=190*s,270*s; u=abs(math.cos(math.pi*cl(flip))); w2=max(3,w*u); f=(.88,.85,.77); face=t if flip<.5 else back; k.rect(x-w2/2+6,y-h/2+9,w2,h,(0,0,0),.35*a,14*s); k.rect(x-w2/2,y-h/2,w2,h,c or f,a,14*s)
    if u>.35 and face: k.c.save(); k.c.translate(x,y); k.c.scale(u,1); k.text(face,0,46*s,150*s,(.05,.05,.07),"s",a,"c"); k.c.restore()
# ------------------------------------------------------------------ logic
@film("logic",["The task with four cards: Wason, Quarterly Journal of Experimental Psychology, 1968. All sixteen worlds are listed by the program of the lesson.",SRC3,MU])
def _():
    X=lambda i:480+i*320; N="AK47"; Wd=list(product("47","47","AK","AK")); br=lambda w:(w[0]=="7",False,False,w[3]=="A"); bad=[any(br(w)) for w in Wd]; assert sum(bad)==12
    def task(k,t,c):
        k.head("Which cards must be turned?",Q(c,1)-.2,t); [card(k,X(i),500,q,1.25,ramp(t,.3+.25*i)) for i,q in enumerate(N)]; k.rise("If a vowel, then an even number.",W/2,820,72,Q(c,1)+1.4,t,OR,"i",al="c")
        u=cl((t-Q(c,2))/(c.d-Q(c,2)-.3)); k.rect(W/2-300,900,600,6,LN,ramp(t,Q(c,2)),3); k.rect(W/2-300,900,600*(1-u),6,OR,ramp(t,Q(c,2)),3)
    def trap(k,t,c):
        g=ramp(t,.2); on=[Q(c,0),None,Q(c,1),Q(c,2)]; fl=[ramp(t,Q(c,0)+3.6,.9),0,ramp(t,Q(c,1)+2.0,.9),ramp(t,Q(c,2)+2.6,.9)]; bk="7 AA"; k.rise("If a vowel, then an even number.",W/2,150,64,.3,t,OR,"i",al="c")
        for i,q in enumerate(N):
            s=on[i]; y=490-26*(ramp(t,s) if s else 0); card(k,X(i),y,q,1.25,g*(1-.6*ramp(t,Q(c,2),.8) if i in(1,2) else 1),bk[i],fl[i])
            if s and i!=2: k.rect(X(i)-119,y-169,238,338,RD if fl[i]>.6 else OR,ramp(t,s+.3),18,5)
        k.text("broken",X(0),730,46,RD,"s",ramp(t,Q(c,0)+4.6),"c"); k.text("still kept",X(2),730,46,GR,"s",ramp(t,Q(c,1)+3.4)*(1-.5*ramp(t,Q(c,2))),"c"); k.text("broken",X(3),730,46,RD,"s",ramp(t,Q(c,2)+4),"c"); k.rise("Only one card can be left out by feeling. Not this one.",W/2,900,1,1e9,t) if 0 else None
    def worlds(k,t,c):
        k.head("All worlds",.3,t); T1,T2,T3,T4=[Q(c,i) for i in range(4)]; ch=set() if t<T3 else {0} if t<T3+2.6 else {0,2} if t<T4 else {0,3}; n=int(16*ramp(t,T2,2.6)); see=0
        for i,w in enumerate(Wd):
            if i>=n: break
            x=130+i%8*212; y=250+i//8*290; b=br(w); found=any(b[j] for j in ch); u=ramp(t,T2+3.4+.06*i); see+=found; col=RD if bad[i] else GR; k.rect(x,y,190,240,col,.10*u+.03,14); k.rect(x,y,190,240,col if bad[i] else LN,.9*u,14,2.5)
            for j in range(4):
                cx=x+38+j*38; k.rect(cx-16,y+26,32,44,(.86,.83,.75),.9,4); k.text(N[j],cx,y+59,31,(.05,.05,.07),"s",1,"c"); h=j in ch; k.rect(cx-16,y+88,32,44,(OR if b[j] else (.86,.83,.75)) if h else (.24,.24,.26),.95,4); k.text(w[j],cx,y+121,31,(.05,.05,.07) if h else (.62,.60,.56),"s",1,"c")
            if bad[i]: k.text("noticed" if found else "false",x+95,y+192,34,OR if found else RD,"s",u,"c")
            else: k.text("true",x+95,y+192,34,GR,"s",u,"c")
        if ch: k.text("turn "+" and ".join(N[j] for j in sorted(ch)),130,930,64,INK,"s",ramp(t,T3)); k.text(f"{see} of 12 noticed",1790,930,64,OR if see==12 else RD,"s",ramp(t,T3),"r")
        else: k.text("12 of 16: false",1790,930,64,RD,"s",ramp(t,T2+5.4),"r")
    def rain(k,t,c):
        k.head("If it rains, the street is wet.",.3,t); a,b=Q(c,1),Q(c,2); r=rng(4); on=1-ramp(t,b-.4,.8); q=r.random((150,3))
        for x,y,v in q: yy=(y+t*(.8+.5*v))%1; k.line([(140+x*1640,230+yy*440),(140+x*1640-6,230+yy*440+26)],BL,2.4,.65*on*ramp(t,.6)*(1-ramp(t,a+2.2,.8)))
        wet=mix((.20,.20,.21),(.16,.27,.36),on*ramp(t,1)); k.poly([(140,700),(1780,700),(1890,880),(30,880)],wet); [k.poly([(480+i*330,780),(610+i*330,780),(616+i*330,796),(476+i*330,796)],(.75,.73,.68),.5) for i in range(4)]
        for i in range(9): k.c.save(); k.c.translate(250+i*185,725+(i*53)%120); k.c.scale(1,.24); k.dot(0,0,46+i%3*14,(.40,.62,.76),.42*on*ramp(t,1.5)); k.c.restore()
        u=ramp(t,a+3.6)*on; k.rect(860,560,330,100,(.72,.24,.17),u,26); k.rect(925,498,200,80,(.72,.24,.17),u,30); [k.dot(930+190*j,664,34,(.06,.06,.07),u) for j in(0,1)]; [k.dot(1290+22*math.sin(j*2.1),520+j*24,9,BL,u) for j in range(6)]
        k.text("wet, so rain?",W/2,975,72,RD,"i",ramp(t,a+1.4)*(1-ramp(t,b-.3)),"c"); k.rise("dry, so no rain",W/2,975,72,b+.9,t,GR,"i",al="c")
    def form(k,t,c):
        k.tex("contra",W/2,400,96,ramp(t,.6,1.2)); k.rise("The same.",W/2,560,72,Q(c,0)+4.4,t,GR,"i",al="c"); u=ramp(t,Q(c,1)+.4,1); k.tex("conv",W/2,740,96,u); k.rise("Something else.",W/2,900,72,Q(c,1)+2.6,t,RD,"i",al="c")
    return [S("cold",None,"four",(1.0,1.07,0,0),pre=1.2,post=1.2,gap=.7),S("title",T_("logic"),"four",(1.07,1.11,0,0),(.05,.4),pre=5.0,post=0),S("task",task,gap=.8,post=3.4),S("trap",trap,gap=.9),S("worlds",worlds,gap=.8,post=1.4),S("rain",rain,gap=.9),S("form",form,gap=.9),S("close",closing("Look for the card","that could prove you wrong.",870),"fourb",(1.0,1.07,0,0),lambda t:.15+.35*ramp(t,2.5,1.5),post=2.4)]
# ------------------------------------------------------------------ proof
@film("proof",["Formula with 41: Euler, 18th century. The argument about primes: Euclid, Elements, book IX.",SRC3,MU])
def _():
    E=[n*n+n+41 for n in range(41)]; pr=lambda n:all(n%d for d in range(2,int(n**.5)+1)); assert all(map(pr,E[:40])) and E[40]==41*41
    def cold(k,t,c):
        for i,n in enumerate((1,2,3)): u=ramp(t,Q(c,1)+[0,1.9,3.8][i]); y=390+i*150; k.text(f"{n} · {n} + {n} + 41",820,y,92,INK,"s",u,"r"); k.text("=",880,y,92,MUT,"s",u,"c"); k.text(str(E[n]),950,y,104,OR,"s",ramp(t,Q(c,1)+[.8,2.7,4.6][i])); k.text("prime",1190,y,54,GR,"i",ramp(t,Q(c,1)+6))
        k.rise("n · n + n + 41",W/2,210,96,Q(c,0)+1.2,t,MUT,"i",al="c")
    def euler(k,t,c):
        k.head("Prime, prime, prime …",.3,t); n=int(1+39*ramp(t,.4,Q(c,1)-.2)) if t<Q(c,2) else 41
        for i in range(n):
            x=140+i%8*208; y=270+i//8*108; b=i==40; a=1 if not b else ramp(t,Q(c,2)+.3); k.rect(x,y-52,190,76,RD if b else GR,(.16 if not b else .35)*a,10); k.text(f"{E[i]:,}",x+95,y+4,46,INK if b else (.80,.87,.78),"s",a,"c")
        k.rise("Would you believe it?",W/2+160,810,76,Q(c,1)+.1,t,OR,"i",end=Q(c,2)-.2); k.text("1,681 = 41 · 41",560,838,92,RD,"s",ramp(t,Q(c,2)+2.4)); k.rise("Forty examples. And false.",140,975,84,Q(c,3)+.1,t)
    from math import comb
    def circle(k,t,c):
        n=2+sum(t>Q(c,1)+v for v in(1.0,2.0,3.0))+(t>Q(c,2)); P=1+comb(n,2)+comb(n,4); cx,cy,R_=640,570,360; k.head("How many pieces?",.3,t); T0=[.6,Q(c,1)+1.0,Q(c,1)+2.0,Q(c,1)+3.0,Q(c,2)][n-2]; g=ramp(t,.5); k.dot(cx,cy,R_,(.11,.12,.13),g); k.ring(cx,cy,R_,INK,3,g)
        jit=[0,.17,-.21,.13,-.10,.24]; A=[2*math.pi*(i/n)+jit[i]*(3/n if n<6 else .8)-1.2 for i in range(n)]; Z=[(cx+R_*math.cos(a),cy+R_*math.sin(a)) for a in A]; [k.part([p,q],ramp(t,T0+.04*j,.5),BL,3) for j,(p,q) in enumerate(combinations(Z,2))]; [k.dot(*p,12,OR,ramp(t,T0)) for p in Z]
        for i in range(5):
            m=i+2; v=1+comb(m,2)+comb(m,4); u=ramp(t,[Q(c,1),Q(c,1)+1.0,Q(c,1)+2.0,Q(c,1)+3.0,Q(c,2)+3.6][i]); y=290+i*130; k.text(f"{m} points",1220,y,46,MUT,"m",u); k.text(str(v),1640,y+8,104 if i<4 else 130,INK if i<4 else RD,"s",u,"r")
        u=ramp(t,Q(c,2)+1.2)*(1-ramp(t,Q(c,2)+3.0,.4)); k.text("6 points",1220,810,46,MUT,"m",u); k.text("32?",1690,818,104,MUT,"s",u,"r")
    def stones(k,t,c):
        n=1+sum(t>Q(c,1)+v for v in(1.1,3.0,4.6)); n+=int(6*ramp(t,Q(c,3),2.6)); u_=min(96,700/max(4,n)); x0,y0=230,900; T0=[0,Q(c,1)+1.1,Q(c,1)+3.0,Q(c,1)+4.6]; k.head("Always a square",Q(c,1)+6,t)
        for i in range(n):
            for j in range(n): m=max(i,j); a=ramp(t,T0[m]+.05*min(i,j),.4) if m<4 else 1; k.bead(x0+u_*i,y0-u_*j,u_*.38,(OR if m%2 else BL) if m<n-1 or n>4 else (.86,.33,.24),a*ramp(t,.4))
        for i in range(4): u=ramp(t,T0[i]) if i else ramp(t,Q(c,1)); k.text(" + ".join(str(2*j+1) for j in range(i+1)),1150,330+i*115,64,MUT,"s",u*(1-.35*ramp(t,Q(c,2)))); k.text(f"= {(i+1)**2}",1740,330+i*115,76,INK,"s",u,"r")
        k.text(f"{n} · {n} = {n*n}",1740,840,104,OR,"s",ramp(t,Q(c,3)-.2),"r")
    def domino(k,t,c): k.text("1",130,130,96,OR,"s",ramp(t,Q(c,1)),sh=True); k.rise("The first one falls.",200,130,72,Q(c,1)+.1,t,sh=True); k.text("2",130,240,96,OR,"s",ramp(t,Q(c,1)+1.6),sh=True); k.rise("Each knocks over the next.",200,240,72,Q(c,1)+1.7,t,sh=True)
    def euclid(k,t,c):
        k.head("Do the primes end?",.3,t); L=[2,3,5,7]; a=Q(c,1)
        for i,p in enumerate(L): k.rect(230+i*230,270,150,150,BL,.18*ramp(t,a+.3+.25*i),16); k.text(str(p),305+i*230,375,104,BL,"s",ramp(t,a+.3+.25*i),"c"); k.text("·",420+i*230,372,80,MUT,"s",ramp(t,a+2)*(i<3),"c")
        k.text("+ 1",1140,375,104,OR,"s",ramp(t,a+3.0)); k.text("= 211",1370,375,120,INK,"s",ramp(t,a+3.8))
        for i,p in enumerate(L): u=ramp(t,Q(c,2)+.3+.45*i); k.text(f"211 = {211//p} · {p} + 1",230+(i%2)*760,560+i//2*110,72,INK,"s",u)
        k.rise("A prime that is not on the list.",W/2,850,88,Q(c,2)+4.4,t,OR,"i",al="c"); k.rise("Whatever the list.",W/2,970,72,Q(c,3),t,al="c")
    return [S("cold",cold,None,pre=1.0,post=1.2,gap=.7),S("title",T_("proof"),"dominoes",(1.0,1.06,0,0),(.05,.3),pre=5.4,post=0),S("euler",euler,gap=.8,post=1.4),S("circle",circle,gap=.8,post=1.6),S("stones",stones,gap=.8,post=1.4),S("domino",domino,"dominob",(1.0,1.08,0,0),(.0,.25),gap=.8,post=1.4),S("euclid",euclid,gap=.8,post=1.4),S("close",closing("Only a reason","can make you certain."),"dominoes",(1.10,1.0,0,0),lambda t:.2+.35*ramp(t,2.5,1.5),post=2.4)]
# ------------------------------------------------------------------ functions
@film("functions",["Numbering of the fractions and the changed diagonal: Georg Cantor, 1870s to 1890s. Places in the list are calculated by the program of the lesson.",SRC3,MU])
def _():
    C_=["India","France","Kenya"]; K_=["New Delhi","Paris","Nairobi"]; L_=["Hindi","English","Swahili","French"]
    def nodes(k,L,x,a,al,y0=330,dy=165): [k.text(s,x,y0+i*dy+18,60,INK,"s",a,al) for i,s in enumerate(L)]
    def promise(k,t,c):
        k.head("Exactly one",.3,t); e=1-ramp(t,Q(c,2)-.4); a=ramp(t,Q(c,1)-.2)*e; nodes(k,C_,640,ramp(t,Q(c,1)-.2),"r"); nodes(k,K_,1270,a,"l")
        for i in range(3): k.arrow(690,330+i*165,690+540*max(.02,ramp(t,Q(c,1)+.4+.35*i,.8)),330+i*165,BL,5,a,26)
        k.rise("a function",W/2,880,80,Q(c,1)+2.0,t,GR,"i",al="c",end=Q(c,2)-.5); b=ramp(t,Q(c,2)); nodes(k,L_,1270,b,"l",290,130)
        for j,(p,q) in enumerate(((0,0),(0,1),(1,3),(2,1),(2,2))): u=ramp(t,Q(c,2)+.4+.25*j,.8); k.arrow(690,330+p*165,690+540*max(.02,u),330+p*165+(290+q*130-330-p*165)*max(.02,u),RD if p!=1 else BL,5,b,26)
        k.rise("not a function",W/2,880,80,Q(c,2)+2.2,t,RD,"i",al="c")
    def back(k,t,c):
        k.head("And back?",.3,t); m=0 if t<Q(c,2)-.3 else 1; f=[1,0,0,3] if not m else [2,0,3,1]; T0=.5 if not m else Q(c,2)-.3; g=ramp(t,T0,.5); X0,X1=560,1360; Y=lambda i:300+i*160
        for i in range(4):
            v=f[i]; sh=f.count(v)>1; col=RD if sh and t>Q(c,1) else BL if not m else GR; u=ramp(t,T0+.2+.15*i,.8); k.arrow(X0+60,Y(i),X0+60+(X1-X0-130)*max(.02,u),Y(i)+(Y(v)-Y(i))*max(.02,u),col,5,g,26); fig(k,X0,Y(i),84,INK,g)
        for i in range(4):
            e=i not in f; w=ramp(t,Q(c,1)+2.6) if e else 0; col=mix(MUT,RD,w); x,y=X1,Y(i); k.rect(x-34,y+2,68,12,col,g,4); k.rect(x+24,y-52,10,60,col,g,4); k.rect(x-32,y+12,9,40,col,g,3); k.rect(x+24,y+12,9,40,col,g,3)
            if e: k.text("empty",x+70,y+14,46,RD,"i",w)
        k.rise("As many chairs as people.",W/2,985,72,Q(c,2)+5.6,t,OR,"i",al="c")
    order=[]; seen=set(); s=2
    while len(order)<400:
        for a in range(1,s):
            q=Fraction(a,s-a)
            if q not in seen: seen.add(q); order.append((a,s-a))
        s+=1
    no={p:i+1 for i,p in enumerate(order)}; assert no[(3,7)]==29 and no[(22,7)]==263
    def list_(k,t,c):
        k.head("Every fraction gets a number",Q(c,1)-.2,t); g=ramp(t,.3); X=lambda b:210+(b-1)*190; Y=lambda a:285+(a-1)*118; n=int(1+30*ramp(t,Q(c,1)+.6,Q(c,2)-Q(c,1)-.6)); D_=[p for p in order[:n]]
        for a in range(1,7):
            for b in range(1,9): r=math.gcd(a,b)>1; on=(a,b) in no and no[(a,b)]<=n; k.text(f"{a}/{b}",X(b),Y(a)+16,54,INK if on else MUT,"s",g*(.25 if r else 1 if on else .55),"c"); (k.text(str(no[(a,b)]),X(b)+50,Y(a)-18,25,OR,"b",1,"l") if on else None)
        for d in range(2,9):
            Z=[(X(d-a),Y(a)) for a in range(1,d) if a<7]; q=[no[(a,d-a)] for a in range(1,d) if (a,d-a) in no]
            if len(Z)>1 and q[0]<=n: k.line([Z[0],Z[-1]],BL,2,.3)
        u=ramp(t,Q(c,2)); k.ring(X(7),Y(3)-2,56,OR,5,u); k.text("3/7",1700,430,76,INK,"s",u,"r") if 0 else None; k.text("3/7: number 29",100,1015,56,OR,"s",u); k.text("22/7: number 263",620,1015,56,OR,"s",ramp(t,Q(c,2)+2.6)); k.rise("As many as 1, 2, 3 …",1810,1015,64,Q(c,3)+1.6,t,INK,"i",al="r")
    M=[[int(v) for v in r] for r in ("0000000000","1111111111","0101010101","1101001100","0010011010","1000001110","0110110001","1011100101")]
    def cantor(k,t,c):
        k.head("The row that is missing",Q(c,2)-.2,t); g=ramp(t,.3); X=lambda j:300+j*118; Y=lambda i:270+i*78; b,d=Q(c,2),Q(c,3)
        for i,r in enumerate(M):
            u=ramp(t,Q(c,1)+.15*i); k.text(str(i+1),180,Y(i)+16,32,MUT,"m",u,"c")
            for j,v in enumerate(r): on=i==j and t>b+.3*i; k.text(str(v),X(j),Y(i)+18,58,OR if on else INK,"s",u*(1 if on or t<b else .5),"c"); (k.ring(X(j),Y(i),32,OR,3.5,ramp(t,b+.3*i,.3)) if i==j else None)
            k.text("…",X(10),Y(i)+18,58,MUT,"s",u)
        k.line([(160,896),(1560,896)],LN,2,ramp(t,b+1))
        for j in range(8): u=ramp(t,b+1.6+.3*j,.4); k.text(str(1-M[j][j]),X(j),980,72,OR,"s",u,"c")
        k.text("…",X(8),980,72,OR,"s",ramp(t,b+4.2)); [(k.line([(1620,Y(i)-8),(1660,Y(i)-8)],RD,4,v),k.line([(1620,Y(i)+8),(1660,Y(i)+8)],RD,4,v),k.line([(1630,Y(i)+22),(1650,Y(i)-22)],RD,4,v)) for i in range(8) for v in (ramp(t,d+.7+.75*i if i<3 else d+2.6+.12*i,.3),)]; k.rise("On no list.",1810,980,72,d+6.4,t,RD,"i",al="r")
    return [S("cold",None,"coatb",(1.0,1.06,0,0),pre=1.2,post=1.2,gap=.7),S("title",T_("functions"),"coats",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("promise",promise,gap=.8,post=1.3),S("back",back,gap=.8,post=1.4),S("list",list_,gap=.8,post=1.4),S("cantor",cantor,gap=.9,post=1.4),S("close",closing("Some infinities can be counted.","And some are larger."),"coats",(1.06,1.0,0,0),lambda t:.35+.3*ramp(t,1.5,1.5),post=2.4)]
# ------------------------------------------------------------------ counting
@film("counting",["Königsberg: Leonhard Euler, 1736. Degrees and walks are checked by the program of the lesson. The model of the city is simplified.","Birthdays: 365 equally likely days.",MU])
def _():
    from math import comb,factorial
    P=dict(n=(700,270),i=(500,570),s=(700,870),e=(1050,570)); B_=[("n","i",-70),("n","i",70),("s","i",-70),("s","i",70),("n","e",0),("s","e",0),("i","e",0)]
    def curve(a,b,q,n=24):
        (x0,y0),(x1,y1)=P[a],P[b]; L=math.dist(P[a],P[b]); nx,ny=-(y1-y0)/L,(x1-x0)/L; return [((1-u)**2*x0+2*u*(1-u)*((x0+x1)/2+nx*q)+u*u*x1,(1-u)**2*y0+2*u*(1-u)*((y0+y1)/2+ny*q)+u*u*y1) for u in [i/n for i in range(n+1)]]
    def graph(k,a,E=B_,gr=1,hl=None):
        for a_,b,q in E: k.part(curve(a_,b,q),gr,BL,8,a)
        for m,(x,y) in P.items(): k.dot(x,y,44,OR if not hl or m not in hl else hl[m],a)
    def forget(k,t,c):
        u=ramp(t,Q(c,2)-.6,1.6); k.rect(0,0,W,H,BG,u*.94); graph(k,u,gr=ramp(t,Q(c,2),2)); k.rise("Leonhard Euler, 1736",110,170,64,Q(c,0)+3.8,t,sh=True,end=Q(c,1)-.3)
        for i,s in enumerate(("the houses","the length","the shape")): x=110; y=700+i*95; a=ramp(t,Q(c,1)+[.6,2.1,4.4][i])*(1-u); w=k.text(s,x,y,76,INK,"i",a,sh=True); k.line([(x,y-22),(x+w*ramp(t,Q(c,1)+[1.3,3.0,5.3][i],.5),y-22)],RD,6,a*(t>Q(c,1)+[1.3,3.0,5.3][i]))
        k.text("4 points",1330,500,96,OR,"s",ramp(t,Q(c,2)+1.4)); k.text("7 lines",1330,630,96,BL,"s",ramp(t,Q(c,2)+2.2))
    deg=lambda E:{m:sum(m in e[:2] for e in E) for m in P}; assert deg(B_)==dict(n=3,i=5,s=3,e=3)
    def odd(k,t,c):
        k.head("In and out",.3,t,end=Q(c,2)-.4); graph(k,1); x,y=P["i"]; ph=(t*.55)%1; a=1-ramp(t,Q(c,1)-.2)
        if t>.8: Z=curve("i","n",-70)[::-1]+curve("i","e",0)[1:]; z=Z[min(len(Z)-1,int(ph*len(Z)))]; k.bead(*z,17,INK,a)
        k.text("in",330,470,54,INK,"i",a*ramp(t,1.4)); k.text("out",330,540,54,INK,"i",a*ramp(t,2.2))
        k.text("one start, one end",1300,560,58,INK,"i",ramp(t,Q(c,1)+.8)*(1-ramp(t,Q(c,2)-.3)))
        for i,(m,v) in enumerate((("n",3),("i",5),("s",3),("e",3))): u=ramp(t,Q(c,2)+.8+[0,.75,1.5,2.4][i]); k.dot(*P[m],54*u,RD,u); k.text(str(v),P[m][0],P[m][1]+24,72,INK,"s",u,"c")
        k.text("4 odd places",1300,500,96,RD,"s",ramp(t,Q(c,2)+4.0)); k.rise("No such walk.",1300,630,84,Q(c,2)+5.6,t,INK,"i")
    N8=B_+[("n","s",760)]; 
    def euler(E,at):
        def go(p,left,w):
            if not left: return w
            for j,e in enumerate(left):
                if p in e[:2]:
                    r=go(e[1] if e[0]==p else e[0],left[:j]+left[j+1:],w+[(e,p)])
                    if r: return r
        return go(at,E,[])
    WALK=euler(N8,"i"); assert len(WALK)==8 and euler(B_,"i") is None and euler(B_,"n") is None
    def eight(k,t,c):
        k.head("One bridge more",.3,t); graph(k,1); k.part(curve(*N8[-1]),ramp(t,.5,1.4),GR,8); d=deg(N8); [k.text(str(v),P[m][0],P[m][1]+22,62,(.08,.05,.02) if v%2==0 else INK,"s",ramp(t,1.8),"c") if v%2==0 else (k.dot(*P[m],50*ramp(t,1.8),RD),k.text(str(v),P[m][0],P[m][1]+22,62,INK,"s",ramp(t,1.8),"c")) for m,v in d.items()]
        u=cl((t-Q(c,1))/(c.d-Q(c,1)-1.0))*8
        for j,(e,p) in enumerate(WALK):
            v=cl(u-j); Z=curve(*e); Z=Z if e[0]==p else Z[::-1]
            if v>0: z=k.part(Z,v,OR,9); None
        for m,v in d.items():
            if t>2.6: k.dot(*P[m],44 if v%2==0 else 50,OR if v%2==0 else RD); k.text(str(v),P[m][0],P[m][1]+22,62,(.08,.05,.02) if v%2==0 else INK,"s",1,"c")
        if 0<u<8: j=int(u); e,p=WALK[j]; Z=curve(*e); Z=Z if e[0]==p else Z[::-1]; k.bead(*Z[min(24,int((u-j)*25))],20,INK)
        k.text(f"{min(8,int(u))} of 8",1330,560,110,OR,"s",ramp(t,Q(c,1)))
    share=lambda n:1-math.prod((365-i)/365 for i in range(n))
    def birthday(k,t,c):
        k.head("A shared birthday",.3,t,end=1e9); x0,x1,y0,y1=230,1080,860,270; X=lambda n:x0+n/80*(x1-x0); Y=lambda p:y0-p*(y0-y1); g=ramp(t,Q(c,1)-.4); [(k.line([(x0,Y(v)),(x1,Y(v))],LN,1.5,g*.8),k.text(f"{v:.0%}",x0-20,Y(v)+9,26,MUT,"m",g,"r")) for v in(0,.25,.5,.75,1)]; axis(k,x0,x1,y0,range(0,81,20),X,g,"people in the room")
        k.part([(X(n),Y(share(n))) for n in range(1,81)],ramp(t,Q(c,1),4),OR,6); u=ramp(t,Q(c,1)+3.0); k.line([(X(23),y0),(X(23),Y(share(23)))],INK,2.5,u,[8,8]); k.bead(X(23),Y(share(23)),14,INK,u); k.text("23",X(23)+24,Y(.507)+66,96,INK,"s",u)
        k.text("183?",1290,300,76,MUT,"i",ramp(t,Q(c,1)+1.0)*(1-ramp(t,Q(c,2)-.3))); a=ramp(t,Q(c,2)-.2); cx,cy=1480,520; Z=[(cx+270*math.cos(6.2832*i/23),cy+270*math.sin(6.2832*i/23)) for i in range(23)]; m=int(253*ramp(t,Q(c,2)+2.0,3.5)); [k.line([Z[i],Z[j]],BL,1.6,.55*a) for i,j in list(combinations(range(23),2))[:m]]; [k.dot(*z,11,OR,a) for z in Z]; k.text(f"{m} pairs",cx,cy+390,76,INK,"s",ramp(t,Q(c,2)+2),"c")
    assert len(str(factorial(52)))==68 and comb(23,2)==253
    def cards(k,t,c):
        r=rng(8); d=r.permutation(52); g=ramp(t,.3); k.head("An order nobody has seen",Q(c,0)+2.4,t); RK="A 2 3 4 5 6 7 8 9 10 J Q K".split()
        for i,v in enumerate(d): u=out((t-.3-.025*i)/.6); x=140+i%13*127; y=250+i//13*120-(1-u)*50; k.rect(x,y,88,106,(.88,.85,.77),u,8); red=v//13%2; k.text(RK[v%13],x+44,y+(74 if v%13!=9 else 71),62 if v%13!=9 else 52,(.62,.10,.07) if red else (.06,.06,.08),"s",u,"c")
        a=ramp(t,Q(c,1)-.3); f=str(factorial(52)); n=int(68*ramp(t,Q(c,1),2.6)); s=" ".join(f"{factorial(52):,}".split(",")); s2=""; q=0
        for ch in s:
            if ch.isdigit(): q+=1
            if q>n: break
            s2+=ch
        k.text(s2,W/2 if 0 else 140,830,34,OR,"m",a); k.text("52 · 51 · 50 · … · 1",140,960,80,INK,"s",ramp(t,Q(c,1)+5.2)); 
    return [S("cold",None,"bridges",(1.0,1.08,0,0),pre=1.2,post=1.4,gap=.7),S("title",T_("counting"),"bridgeb",(1.0,1.05,0,0),(.05,.3),pre=5.2,post=0),S("forget",forget,"bridges",(1.05,1.0,0,0),(.15,.45),gap=.8,post=1.4),S("odd",odd,gap=.8,post=1.4),S("eight",eight,gap=1.0,post=3.6),S("birthday",birthday,gap=.9,post=1.6),S("cards",cards,gap=.9,post=1.6),S("close",closing("The art of counting","is knowing what you may forget."),"bridgeb",(1.07,1.0,0,0),lambda t:.3+.3*ramp(t,1.5,1.5),post=2.4)]
# ------------------------------------------------------------------ matrices
@film("matrices",["The recipes and their prices are invented; the effect of one cent is calculated by the program of the lesson.",SRC3,MU])
def _():
    CAT=[(0,0),(1,0),(1,.75),(.86,1.12),(.7,.86),(.3,.86),(.14,1.12),(0,.75)]; I_=np.eye(2)
    def grid(k,M,cx,cy,s,a=1,ar=1,clipx=None,ghost=True):
        f=lambda x,y:(cx+(M[0][0]*x+M[0][1]*y)*s,cy-(M[1][0]*x+M[1][1]*y)*s); k.c.save(); x0,x1=clipx or (0,W); k.c.rectangle(x0,200,x1-x0,840); k.c.clip()
        for i in range(-9,10): k.line([f(i,-9),f(i,9)],BL,2 if i else 3,.42*a); k.line([f(-9,i),f(9,i)],BL,2 if i else 3,.42*a)
        if ghost: k.line([(cx+x*s,cy-y*s) for x,y in CAT+CAT[:1]],MUT,2,.7*a,[8,8])
        Z=[f(*p) for p in CAT]; k.poly(Z,(.93,.90,.83),.92*a); [k.dot(*f(x,.55),s*.05,(.06,.06,.07),a) for x in(.32,.68)]; k.arrow(cx,cy,*f(1,0),RD,9,ar*a,34); k.arrow(cx,cy,*f(0,1),OR,9,ar*a,34); k.c.restore(); return f
    def path(t,L):
        """L: (start, matrix): moves softly from one matrix to the next"""
        M=np.array(L[0][1],float)
        for t0,N in L[1:]: M=M+(np.array(N,float)-M)*ramp(t,t0,1.3)
        return M
    def box_(k,M,x,y,a,z=92):
        for i in range(2):
            for j in range(2): k.text(f"{M[i][j]:.1f}".replace("-","−"),x+j*190,y+i*120,z,RD if j==0 else OR,"s",a,"r")
        for s,x_ in((1,x-170),(-1,x+225)): k.line([(x_+18*s,y-90),(x_,y-90),(x_,y+150),(x_+18*s,y+150)],INK,4,a)
    def cold(k,t,c): k.text("",0,0,10); box_(k,[[1,.7],[.2,1]],900,500,ramp(t,.8),150) if 0 else None; g=ramp(t,.6); [k.text(v,W/2+(-150 if j==0 else 190),470+i*200,170,INK,"s",g,"c") for (i,j),v in zip(((0,0),(0,1),(1,0),(1,1)),("1","0.7","0.2","1"))]; [k.line([(x+30*s,300),(x,300),(x,740),(x+30*s,740)],INK,6,g) for s,x in((1,640),(-1,1330))]; k.rise("It is a movement.",W/2,930,96,Q(c,1)+1.7,t,OR,"i",al="c")
    A1=[[1,.7],[.2,1]]
    def arrows(k,t,c): M=path(t,[(0,I_),(Q(c,1)+.2,A1)]); f=grid(k,M,560,800,300,ramp(t,.3),ramp(t,Q(c,0)+2.0),(0,1240)); k.head("Pull two arrows",Q(c,1)-.2,t); a=ramp(t,Q(c,2)-.3); box_(k,M,1510,520,a,110); k.text("right arrow",1400,360,34,RD,"b",ramp(t,Q(c,2)),"c"); k.text("up arrow",1650,360,34,OR,"b",ramp(t,Q(c,2)+2.4),"c")
    TU=[[0,-1],[1,0]]
    def moves(k,t,c):
        q=Q(c,0); L=[(0,I_),(q+.2,[[1.6,0],[0,1]]),(q+1.6,TU),(q+3.0,[[-1,0],[0,1]]),(q+4.6,[[1,.9],[0,1]]),(Q(c,1)+.6,[[1.5,.5],[0,1.4]])]
        if q+1.6<=t<q+3.0: w=ramp(t,q+1.6,1.2)*math.pi/2; M=np.array([[math.cos(w),-math.sin(w)],[math.sin(w),math.cos(w)]])*(1.6-.6*ramp(t,q+1.6,.8) if 0 else 1)
        else: M=path(t,[l for l in L if l[1] is not TU or t<q+3]) if t<q+1.6 else path(t,[(0,TU)]+L[3:])
        grid(k,M,700,800,250,1,1,(0,1300)); s=["Stretch","Turn","Mirror","Shear"][sum(t>=v for v in(q+1.6,q+3.0,q+4.6))]; k.head(s if t<Q(c,1) else "Determinant",.2 if t<Q(c,1) else Q(c,1),t); d=np.linalg.det(M); a=ramp(t,Q(c,1)); k.text("area ×",1400,470,60,MUT,"m",a); k.text(f"{d:.1f}",1400,640,190,OR,"s",a)
    def flat(k,t,c):
        M=path(t,[(0,I_),(Q(c,0)+.6,[[1,1.2],[.5,.6]])]); 
        if t>Q(c,0)+1.9: M=np.array([[1,1.2],[.5,.6]])
        grid(k,M,560,760,260,1,1,(0,1300)); k.head("Flattened",Q(c,1)-.2,t); d=abs(np.linalg.det(M)); k.text("area ×",1400,470,60,MUT,"m",ramp(t,.5)); k.text(f"{d:.1f}",1400,640,190,RD if d<.05 else OR,"s",ramp(t,.5)); k.rise("No way back.",1400,800,84,Q(c,2)+2.6,t,RD,"i")
    SH=np.array([[1,.8],[0,1]]); T1=np.array(TU,float); rot=lambda u:np.array([[math.cos(u*math.pi/2),-math.sin(u*math.pi/2)],[math.sin(u*math.pi/2),math.cos(u*math.pi/2)]]); shr=lambda u:np.array([[1,.8*u],[0,1]])
    def order(k,t,c):
        a,b=ramp(t,.6,1.3),ramp(t,2.6,1.3); grid(k,shr(b)@rot(a),500,760,210,1,1,(60,930)); grid(k,rot(b)@shr(a),1420,760,210,1,1,(990,1860)); k.head("The order counts",Q(c,1)-.2,t); k.text("turn, then push",495,1000,1,INK) if 0 else None; k.text("turn, then push",90,1060-15,50,INK,"i",ramp(t,.4)); k.text("push, then turn",1020,1045,50,INK,"i",ramp(t,1.4))
    ns=lesson("m5",3); near,pr=ns["near"],ns["price"]; pz=lambda ce:np.linalg.solve(near,near@pr+[0,0,ce/100]); assert abs(pz(1)[2]-pr[2]-1)<.01
    def prices(k,t,c):
        k.head("Three bills",.3,t); u=ramp(t,Q(c,2)+.6,1.2); p=pr+(pz(1)-pr)*u; g=ramp(t,Q(c,0)+3.0)
        for i,n in enumerate(("flour","sugar","butter")): x=330+i*430; h=[p[0],p[1],p[2]][i]*46; k.rect(x,760-h,230,h,(BL,(.86,.83,.75),OR)[i],.9*g,8); k.text(n,x+115,825,46,INK,"m",g,"c"); k.text(f"{p[i]:.2f}",x+115,735-h,72,INK,"s",g,"c")
        k.text("1.00 dearer",1480,330,54,RD,"i",ramp(t,Q(c,2)+2.4)); k.rise("One recipe is almost a mixture of the others.",330,950,56,Q(c,1)+.4,t,MUT,"i",end=Q(c,2)-.3); k.rise("One cent more on one bill",330,950,72,Q(c,2),t,RD,"i")
    return [S("cold",cold,None,pre=1.2,post=1.2,gap=.8),S("title",T_("matrices"),"paper",(1.0,1.06,0,0),(.05,.3),pre=5.4,post=0),S("arrows",arrows,gap=.9,post=1.4),S("moves",moves,gap=1.2,post=1.6),S("flat",flat,gap=.9,post=1.4),S("order",order,gap=.9,post=1.6,min=9),S("prices",prices,gap=.9,post=1.6),S("close",closing("Ask how much","it trembles.",870),"paperb",(1.0,1.07,0,0),lambda t:.2+.35*ramp(t,2.0,1.5),post=2.4)]
