"""Pictures of the films tools, trust, cluster, stream, land. Every number is calculated here, or is a number of the lesson."""
import re,cv2
from math import pi
from films13 import *
def blit(k,A,x,y,a=1.):
    """a picture of numbers between 0 and 1 (rows, columns, red green blue), directly into the frame"""
    if a<=.004: return
    k.sf.flush(); h,w=A.shape[:2]; V_=k.im[y:y+h,x:x+w,:3]; V_[:]=np.clip(V_*(1-a)+A[...,::-1]*255*a,0,255).astype(np.uint8); k.sf.mark_dirty()
def lane(good,look,want,n=100,steps=20):
    """n tasks of 20 steps each. The first starting number with which exactly the share of the lesson goes right"""
    for s in range(4000):
        r=rng(s); F_=np.full(n,99); fix=[[] for _ in range(n)]
        for i in range(n):
            for j in range(steps):
                ok=r.random()<good; t=0
                while not ok and t<3 and r.random()<look: ok=r.random()<good; t+=1
                if t and ok: fix[i].append(j)
                if not ok: F_[i]=j; break
        if (F_==99).sum()==want: return F_,fix
# ------------------------------------------------------------------ tools
@film("tools",["Alice’s Adventures in Wonderland, Lewis Carroll 1865, Project Gutenberg. The map of words is a sketch.",SRC3,MU])
def _():
    n=lesson("a8",1); P=n["parts"]; assert len(P)==546; q="What does the Caterpillar smoke?"; top=n["search"](q); hit=[i for i in top if "hookah" in P[i]][0]; W_=[("does",n["rare"]["does"]),("what",n["rare"]["what"]),("the",n["rare"]["the"]),("caterpillar",n["rare"]["caterpillar"])]; W_=[W_[1],W_[0],W_[2],W_[3]]; j=P[hit].index("hookah");
    def cards(k,t,c):
        T1=Q(c,1); k.text("“"+q+"”",120,140,84,INK,"i",ramp(t,.4)); g=ramp(t,T1+7.0)
        for i in range(546):
            x,y=120+i%39*28,240+i//39*48; a=ramp(t,.8+.0025*i); on=i in top; f=ramp(t,T1+6.0)*on; co=mix((.24,.26,.29),OR,f); co=mix(co,GR,g) if i==hit else co; z=1+.0*f; k.rect(x,y,21,38,co,a*(1-.55*g*(not on)),3)
        k.text("546 passages",120,980,64,MUT,"i",ramp(t,T1+.2))
        for i,(w,v) in enumerate(W_): y=300+i*150; b=ramp(t,T1+2.2+.25*i); k.text(w,1290,y,62,INK if v>2 else MUT,"i",b); k.rect(1290,y+22,v/5.2*500*out((t-T1-2.6-.25*i)/.9),34,OR if v>2 else DK,1,6)
        k.text("how much a word says",1290,215,54,MUT,"i",ramp(t,T1+2.4)); k.text("a hookah",1290,985,96,GR,"i",g)
    ST=[("paint",430,430,OR),("painting",560,520,OR),("brush",330,560,OR),("colour",520,330,OR),("smoke",1370,360,BL),("hookah",1530,450,BL),("pipe",1330,520,BL),("tea",1290,820,GR),("cup",1450,870,GR),("butter",1180,900,GR)]
    def words(k,t,c):
        T1=Q(c,1); u=1-ramp(t,T1-.3); k.text("paint",300,520,230,INK,"s",ramp(t,Q(c,0)+1.6)*u); k.text("painting",1010,520,230,INK,"s",ramp(t,Q(c,0)+3.0)*u); k.text("≠",905,515,170,RD,"m",ramp(t,Q(c,0)+5.0)*u,"c"); k.text("two different words",960,760,90,RD,"i",ramp(t,Q(c,0)+5.3)*u,"c")
        for i,(w,x,y,co) in enumerate(ST): a=ramp(t,T1+.3+.12*i); s=1-ez((t-T1-.3-.12*i)/1.6); X_=x+(960-x)*s*.6; Y_=y+(540-y)*s*.6; k.bead(X_,Y_,15,co,a); k.text(w,X_+28,Y_+18,62,co if i<2 else INK,"i",a)
        z=ramp(t,T1+2.6); k.line([(430,430),(560,520)],OR,5,z); k.text("close together: a similar meaning",120,1000,60,MUT,"i",z)
    ND=[("think",960,215),("act",1420,540),("look",960,865),("think again",500,540)]
    def loop(k,t,c):
        a=ramp(t,.3); R=325; [k.ring(960,540,R,DK,10,a)]; T0=Q(c,0)+1.6; ph=max(0,(t-T0)/1.15); 
        for i,(w,_,_) in enumerate(ND[:3]): th=-pi/2+i*2*pi/3; x,y=960+R*math.cos(th),540+R*math.sin(th); on=1-min(1,abs(((ph-i+1.5)%3)-1.5)*2.2) if t>T0 else 0; k.dot(x,y,92,mix((.13,.145,.165),(OR,BL,GR)[i],.25+.75*on),ramp(t,T0+.62*i)); k.text(w,x,y+20,66,INK if on<.5 else BG,"i",ramp(t,T0+.62*i),"c")
        th=-pi/2+ph*2*pi/3; t>T0 and k.bead(960+R*math.cos(th),540+R*math.sin(th),24,INK,1); k.text("search",1540,360,64,BL,"i",ramp(t,T0+1.4)); k.text("calculate",1540,460,64,BL,"i",ramp(t,T0+1.7)); k.text("write",1540,560,64,BL,"i",ramp(t,T0+2.0)); k.text("an agent",120,560,110,INK,"i",ramp(t,c.e[0]-1.0))
    L1=keep("lane14b",lambda:(lane(.95,0,36),lane(.95,.9,90)))
    def chain(k,t,c):
        T1,T2=Q(c,1),Q(c,2); b=t>=T2; F_,fx=L1[1 if b else 0]; T0=Q(c,0)+5.4 if not b else T2+.7; sp=20/((T1+.9-T0) if not b else (c.e[2]-.6-T0)); s=max(0,min(20,(t-T0)*sp)); a=ramp(t,.4); O_=np.argsort(-F_,kind="stable")
        for r_,i in enumerate(O_):
            y=70+r_*9.5; e=min(s,F_[i]+.6); bad=s>F_[i]; X=lambda v:140+v*58; co=RD if bad else GR if s>=20 else BL; k.line([(X(0),y),(X(20),y)],DK,1.5,a); k.line([(X(0),y),(X(e),y)],co,4.6,a*(.55 if bad else 1)); bad and k.dot(X(e),y,5.5,RD,a); [k.dot(X(j+.5),y,5,OR,a) for j in fx[i] if j+.5<s and j<F_[i]]
        k.text("20 steps",140,1066,54,MUT,"i",a); num=int((F_>s).sum()); k.text("36" if not b else "90",1800,430,330,GR if b else RD,"s",ramp(t,T1+.7)*(1-ramp(t,T2-.2,.3)) if not b else ramp(t,c.e[2]-.7),"r"); k.text("of 100 reach the end",1800,530,60,INK,"i",ramp(t,T1+1.0),"r"); k.text("95%",1800,820,170,BL,"s",ramp(t,Q(c,0)+1.4),"r"); k.text("for each step",1800,900,60,INK,"i",ramp(t,Q(c,0)+1.7),"r"); k.text("yellow: noticed",1800,1010,54,OR,"i",ramp(t,T2+1.6),"r")
    def order(k,t,c):
        a=ramp(t,.3); k.rect(230,110,760,860,(.90,.87,.79),a,10); r=rng(5); T0=Q(c,0)+4.0; g=ramp(t,T0)
        for i in range(13):
            y=200+i*58
            if i==7: k.text("Give me the keys.",300,y+16,60,mix((.55,.52,.47),RD,g),"i",a)
            else: x=300; e=300+r.uniform(520,610)*(1 if i%5!=4 else .5); k.line([(x,y),(e,y)],(.58,.55,.50),7,a)
        u=cl((t-1.4)/(T0+1.2-1.4)); y=170+u*720; k.rect(230,y-34,760,68,OR,.20*a*(u<1)); q=ramp(t,T0+1.8); k.text("To the machine:",1120,330,64,MUT,"i",q); [k.text(w,1120,460+i*110,104,INK,"m",ramp(t,T0+2.1+.35*i)) for i,w in enumerate(("text","text","text"))]; k.text("For us: an order.",1120,860,84,RD,"i",ramp(t,T0+3.4))
    return [S("cold",None,"reading",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("tools"),"reading",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("search",cards,gap=1.0,pre=1.0,post=2.6),S("words",words,gap=1.2,pre=1.0,post=2.8),S("loop",loop,pre=1.0,post=2.8),S("chain",chain,gap=1.6,pre=1.0,post=3.0),S("order",order,pre=1.0,post=3.0),S("close",closing("Let it read everything.","But keep the keys yourself.",230),"postbox",(1.0,1.07,0,0),lambda t:.20+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ trust
@film("trust",["Handwritten digits: Alpaydin and Kaynak, UCI Repository, CC BY 4.0. The network is that of the lesson. The two machines are calculated.",SRC3,MU])
def _():
    n=lesson("a10",3); X_,te,tt,no,run=n["X"],n["te"],n["t"],n["no"],n["run"]; sure,ok=n["sure"],n["ok"]; PN=run(no)[1]; PD=n["P"]; assert round(ok.mean()*100)==92 and round((PN.max(1)>.9).mean()*100)==48
    y=tt[te]; pk=[int(np.flatnonzero((y==d)&ok&(sure>.97)&(PN.max(1)>.95))[0]) for d in(2,3,5,8,0)]
    def pic(k,v,x,y0,s,a): [k.rect(x+j%8*s,y0+j//8*s,s-1.5,s-1.5,mix((.13,.14,.155),(.96,.94,.88),v[j]),a,2) for j in range(64)]
    def ink(k,t,c):
        T1=Q(c,1); g=ez((t-T1-.8)/2.0); r=rng(4)
        for q,i in enumerate(pk):
            x0=120+q*345; a=ramp(t,.4+.12*q); s=35
            if g<=0 or g>=1: pic(k,X_[te][i] if g<=0 else no[i],x0,220,s,a)
            else:
                A=X_[te][i].reshape(8,8); 
                k.rect(x0,220,8*s,8*s,(.13,.14,.155),a); B=no[i].reshape(8,8); left=list(range(8)); mp=[]
                for u in range(8): v=next(v for v in left if np.array_equal(B[u],A[v])); left.remove(v); mp.append((v,u))
                for v,u in mp: [k.rect(x0+j*s,220+(v+(u-v)*g)*s,s-1.5,s-1.5,mix((.13,.14,.155),(.96,.94,.88),A[v,j]),a,2) for j in range(8) if A[v,j]>.02]
            P_,co=(PD,GR) if t<T1+.4 else (PN,RD); b=ramp(t,Q(c,0)+1.0+.12*q)*(1-ramp(t,T1,.3)) if t<T1+.4 else ramp(t,T1+3.4+.15*q); k.text(str(P_[i].argmax()),x0+140,680,170,co,"s",b,"c"); k.text(("over 99% sure" if P_[i].max()>.99 else f"{int(P_[i].max()*100)}% sure"),x0+140,750,50,INK,"i",b,"c")
        k.text("92 of 100 are right",120,960,110,GR,"i",ramp(t,Q(c,0)+2.0)*(1-ramp(t,T1,.3))); k.text("no digits at all",120,960,110,INK,"i",ramp(t,T1+2.6)); k.text("48% with more than 90% certainty",1800,960,76,RD,"i",ramp(t,c.e[1]-2.0),"r")
    cs=np.linspace(0,.995,200); f=lambda w:np.array([(ok&(sure>=c_)).mean()-w*(~ok&(sure>=c_)).mean() for c_ in cs]); f0,f4=f(0),f(4); assert round(f4[0],2)==.62; j4=int(np.argmax([f4[i] if abs(cs[i]-.8)<.004 else -9 for i in range(200)]))
    def guess(k,t,c):
        X=lambda v:260+v*1420; Y=lambda v:900-(v-.5)/.55*720; a=ramp(t,.3); T1=Q(c,1); k.line([(260,900),(1700,900)],MUT,3,a); [k.text(s,X(v),965,48,MUT,"m",a,"c") for v,s in((0,"0%"),(.5,"50%"),(.8,"80%"),(1,"100%"))]; k.text("answers only if it is so certain",1700,1035,52,MUT,"i",a,"r"); k.text("points",120,140,56,MUT,"i",a)
        u=cl((t-Q(c,0)-5.0)/2.4); m=max(2,int(200*u)); u>0 and k.line([(X(p),Y(q)) for p,q in zip(cs[:m],f0[:m])],BL,9); k.text("a mistake costs nothing: always guess",290,Y(.985),62,BL,"i",ramp(t,Q(c,0)+7.0)); k.bead(X(0),Y(f0[0]),20,BL,ramp(t,Q(c,0)+7.4))
        u=cl((t-T1-.2)/2.2); m=max(2,int(200*u)); u>0 and k.line([(X(p),Y(q)) for p,q in zip(cs[:m],f4[:m])],RD,9); k.text("a mistake costs 4 points",290,Y(.56),62,RD,"i",ramp(t,T1+1.0)); q=ramp(t,T1+3.2); k.line([(X(.8),Y(f4[j4])),(X(.8),900)],OR,5,q,[14,12]); k.bead(X(.8),Y(f4[j4]),22,OR,q); k.text("silent",X(.8)-30,860,76,OR,"i",q,"r"); k.text("answers",X(.8)+30,860,76,OR,"i",q)
    a_,b_=.80,.78; p11=a_*b_+.6*(b_-a_*b_); s50=math.sqrt(50*((a_-p11)+(b_-p11)-(a_-b_)**2)); D_=1+s50*rng(3).normal(size=6000); D_=np.quantile(D_,(np.arange(300)+.5)/300); assert round((D_>0).mean()*100)in(64,65,66)
    def test(k,t,c):
        X=lambda v:960+v*92; T0=Q(c,0)+5.2; a=ramp(t,.3); cnt={}; o_=rng(9).permutation(300); g=ramp(t,T0+3.0); k.line([(X(0),150),(X(0),880)],INK,3,a,[14,12]); 
        for i,v in enumerate(D_): b=round(v*2.2)/2.2; h=cnt.get(b,0); cnt[b]=h+1; q=ramp(t,T0+.010*o_[i],.4); k.dot(X(b)+0,865-h*21-(1-q)*60,9.4,mix(BL,RD,g*(v<=0)),q)
        k.text("80%",1790,240,150,BL,"s",ramp(t,Q(c,0)+1.6),"r"); k.text("78%",130,240,150,RD,"s",ramp(t,Q(c,0)+3.0)); k.text("behind",X(0)-40,970,76,RD,"i",g,"r"); k.text("ahead",X(0)+40,970,76,BL,"i",ramp(t,T0+1.4)); k.text("each dot: a test with 50 questions",960,1045,50,MUT,"i",ramp(t,T0+.6),"c")
    H=n["H"]; order=n["order"]; act=H[y==8].mean(0); act=act/act.max(); hit=n["hit"]; h3=n["h3"]; push=n["push"]; soft=n["soft"]; w=n["w"]; V=[round(100*hit(list(order[:m]),8)) for m in(0,3,10)]; assert V==[93,69,5],V; Z=[0,.25,.5,.75,1]; C8=[round(100*(soft((h3+z*push)@w[2]+w[3]).argmax(1)==8).mean()) for z in Z]; assert C8[-1]==89; i8=int(np.flatnonzero((y==8)&ok&(sure>.95))[0]); s3=soft((h3+push)@w[2]+w[3]); g3=[i for i in range(len(h3)) if s3[i].argmax()==8 and run(X_[te][y==3][i:i+1])[1].argmax()==3][0]
    def inside(k,t,c):
        T1,T2=Q(c,1),Q(c,2); b=t>=T2-.2; o=ramp(t,T2-.2,.3) if b else 1
        pic(k,X_[te][i8] if not b else X_[te][y==3][g3],130,330,48,ramp(t,.3) if not b else o); off=0 if t<T1+1.4 else 3 if t<T1+3.4 else 10
        if not b:
            for j in range(48): x,yy=700+j%8*86,230+j//8*100; rk=int(np.flatnonzero(order==j)[0]); dead=rk<off; k.arrow; k.dot(x,yy,34,mix(DK,OR,.06+.94*act[j]) if not dead else (.05,.055,.062),ramp(t,.8+.02*j)); dead and k.ring(x,yy,34,RD,4,1)
            v=V[0 if off==0 else 1 if off==3 else 2]; t0=Q(c,0)+2.0 if off==0 else T1+1.4 if off==3 else T1+3.4; k.text(str(v),1800,480,300,GR if v>80 else OR if v>50 else RD,"s",ramp(t,t0,.4),"r"); k.text("of 100 eights are recognised",1800,1010,64,INK,"i",ramp(t,Q(c,0)+2.4),"r"); k.text("switched off: "+str(off),700,880,64,RD,"i",ramp(t,T1+1.4))
        else:
            u=ez((t-T2-1.8)/2.6); z=u; k.text("the picture stays a 3",130,820,64,MUT,"i",o); k.arrow(720,520,720+420*max(.02,u),520,OR,16,o,54); k.text("a push towards 8",720,440,64,OR,"i",ramp(t,T2+1.0)); k.text("3" if u<.55 else "8",1560,650,460,GR if u<.55 else RD,"s",ramp(t,T2+.4)*(abs(u-.55)*8 if .43<u<.67 else 1),"c"); k.text("89 of 100 threes become an eight",1800,980,70,INK,"i",ramp(t,c.e[2]-1.4),"r")
    return [S("cold",None,"signpost",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("trust"),"signpost",(1.07,1.11,0,0),(.05,.60),pre=5.2,post=0),S("ink",ink,gap=1.2,pre=1.0,post=2.8),S("guess",guess,gap=1.0,pre=1.0,post=2.8),S("test",test,pre=1.0,post=2.8),S("inside",inside,gap=1.2,pre=1.0,post=3.0),S("close",closing("The most important answer is sometimes:","I do not know.",800),"signpostb",(1.0,1.07,0,0),lambda t:.25+.40*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ cluster
@film("cluster",["Alice’s Adventures in Wonderland, Lewis Carroll 1865, Project Gutenberg. Machines, delays and failures are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n=lesson("e5",1); boxes=[sum(x.values()) for x in n["boxes"]]; assert n["a"]==27327 and n["b"]==7101; PAL=[BL,OR,GR,RD,(.62,.50,.86),(.30,.74,.76),(.90,.72,.42),(.62,.66,.72)]; r=rng(6); own=[n["owner"](w) for w in re.findall(r"[a-z]+",n["book"][:3000].lower())]; CH=[[own[(m*37+i)%len(own)] for i in range(24)] for m in range(8)]; cntm=[0]*8; GO=[]
    for i in range(24):
        for m in range(8): o=CH[m][i]; GO.append((m,i,o,cntm[o])); cntm[o]+=1
    def share(k,t,c):
        T1,T2=Q(c,1),Q(c,2); X=lambda m:190+m*200; g=ramp(t,T2-.1)
        for m in range(8): a=ramp(t,.4+.1*m); k.rect(X(m)-8,120,156,56,(.12,.135,.155),a,10); k.text(str(m+1),X(m)+70,163,42,MUT,"m",a,"c")
        for m,i,o,p in GO:
            a=ramp(t,Q(c,0)+1.2+.10*i+.02*m)*(1-g); x0,y0=X(m)+(i%3)*48,215+i//3*30; col=p%3; x1,y1=X(o)+col*48,960-(p//3)*30; u=ez((t-T1-.3-.075*i-.03*m)/1.5); f=ramp(t,T1-.1); k.rect(x0+(x1-x0)*u,y0+(y1-y0)*u-math.sin(pi*u)*30,42,22,mix((.45,.48,.52),PAL[o],f),a,4)
        if g>.004:
            for m in range(8): h=boxes[m]/5319*560*out((t-T2-.1*m)/1.0); k.rect(X(m),980-h,140,h,PAL[m],g,8); k.text(f"{boxes[m]:,}",X(m)+70,980-h-22,44,INK,"m",ramp(t,T2+.7+.1*m),"c")
        k.text("each one: its own lines",190,1050,60,MUT,"i",ramp(t,Q(c,0)+2.0)*(1-ramp(t,T1))); k.text("each word: one owner",190,1050,60,OR,"i",ramp(t,T1+2.4)*(1-g)); k.text("together 27,327 words, not one missing",190,1050,60,GR,"i",ramp(t,T2+2.0))
    def first(k,t,c):
        a=ramp(t,.3); g=ez((t-Q(c,0)-2.4)/2.0); oo=rng(2).permutation(273)
        for i in range(273): keep_=oo[i]<71; k.rect(130+i%21*52,190+i//21*58,43,46,OR if keep_ else mix(BL,DK,g),a*(1 if keep_ else 1-.72*g),6)
        k.text("each box: 100 parcels",130,1010,54,MUT,"i",a); k.text("27,327",1800,420,190,BL if g<.5 else MUT,"s",a,"r"); k.text("each word on its own",1800,500,58,INK,"i",a,"r"); q=ramp(t,Q(c,0)+3.4); k.text("7,101",1800,780,230,OR,"s",q,"r"); k.text("added up first",1800,860,58,INK,"i",q,"r")
    h1=.9+.2*rng(8).random(100); sl=63
    def last(k,t,c):
        T0=Q(c,0)+4.4; T1=Q(c,1); X=lambda i:130+i*16.7; u=(t-Q(c,0)-.4)/3.2; g=ramp(t,T1+1.4); a=ramp(t,.3); k.line([(120,960),(1810,960)],MUT,3,a); SC=78
        for i in range(100):
            v=h1[i] if i!=sl else 9.8; e=min(v,max(0,(t-Q(c,0))*1.35)); full=v*(1-g)+2.2*g if i==sl else v; k.rect(X(i),960-min(e,full)*SC,13,min(e,full)*SC,RD if i==sl and e>1.3 else BL,a,3); 
        i=sl; g>0 and k.rect(X(i)+16.7,960-1.2*SC-SC*g,13,SC*g,GR,1,3)
        z=ramp(t,T0); yy=960-(9.8*(1-g)+2.2*g)*SC; k.line([(120,yy),(1810,yy)],INK,3,z,[14,12]); k.text("finished",130,yy-18,60,INK,"i",z); k.text("63",1800,560,330,RD,"s",ramp(t,c.e[0]-1.4)*(1-g),"r"); k.text("of 100 jobs meet a slow one",1800,650,60,INK,"i",ramp(t,c.e[0]-1.1)*(1-g),"r"); k.text("a second try",X(sl)+60,700,84,GR,"i",ramp(t,T1+2.0)); k.text("1% more work",1800,240,96,GR,"i",ramp(t,c.e[1]-.8),"r")
    n3=lesson("e5",3); fin=n3["finish"]; BA,LP=fin("begin again"),fin("lost piece"); assert [round(v,1) for v in BA]==[5.4,19.0] and round(LP[0],1)==2.1
    def breaks(k,t,c):
        T1,T2=Q(c,1),Q(c,2); g=ramp(t,T1-.3); dead=int((t-Q(c,0)-1.4)*0)
        if g<1:
            pos=rng(12).permutation(1000)[:7]; d=max(0,(t-Q(c,0)-2.2)/1.0)
            for i in range(1000): j=list(pos).index(i) if i in pos else 99; f=ramp(t,Q(c,0)+2.4+.75*j,.3) if j<99 else 0; k.rect(130+i%50*33.4,190+i//50*36,26,27,mix((.20,.30,.42),RD,f),(1-g)*ramp(t,.3+.0004*i),4)
            k.text(f"day {min(7,max(1,int(d/.75)+1))}",130,140,84,INK,"i",ramp(t,Q(c,0)+2.2)*(1-g)); k.text("one a day",1800,1010,84,RD,"i",ramp(t,c.e[0]-.8)*(1-g),"r")
        if g>0:
            X=lambda h:130+h/19.6*1640; k.line([(130,900),(1790,900)],MUT,3,g); [k.text(f"{h}",X(h),960,46,MUT,"m",g,"c") for h in(0,5,10,15,19)]; k.text("hours",1790,1030,50,MUT,"i",g,"r")
            for y,nm,(lo,hi),co,t0 in((200,"nothing breaks",(2,2),BL,T1),(430,"begin again each time",BA,RD,T1+1.0),(660,"bake only the lost piece again",LP,GR,T2+1.4)): q=ramp(t,t0); u=out((t-t0)/1.2); k.text(nm,130,y,64,INK,"i",q); k.rect(130,y+26,(X(lo)-130)*u,86,co,g*(q>0),8); hi>lo+.5 and k.rect(X(lo),y+26,(X(hi)-X(lo))*out((t-t0-2.4)/1.2),86,co,.38*ramp(t,t0+2.4),8); k.text(f"{lo:.1f}",X(lo)+20,y+96,76,INK,"s",ramp(t,t0+.9)); hi>lo+.5 and k.text(f"{hi:.0f}",X(hi)-18,y+96,76,INK,"s",ramp(t,t0+3.2),"r")
    return [S("cold",None,"hall",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("cluster"),"hall",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("share",share,gap=1.4,pre=1.0,post=2.8),S("first",first,pre=1.0,post=2.6),S("last",last,gap=1.0,pre=1.0,post=2.8),S("breaks",breaks,gap=1.2,pre=1.0,post=3.0),S("close",closing("Do not hope that nothing breaks.","Work so that it does not matter.",500),"hallb",(1.0,1.07,0,0),lambda t:.20+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ stream
@film("stream",["Carbon dioxide on Mauna Loa: Keeling and Whorf, from the data sets of statsmodels. Messages and visitors are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n=lesson("e6",3); V=n["c"]; N=len(V); M=np.cumsum(V)/np.arange(1,N+1); E=[V[0]]; 
    for v in V: E.append(E[-1]+.2*(v-E[-1]))
    E=np.array(E[1:]); assert round(M[-1],1)==343.7 and round(E[-1],1)==370.1 and round(V[-1],1)==371.0
    def push(k,t,c):
        T1,T2=Q(c,1),Q(c,2); X=lambda i:170+i/N*1330; Y=lambda v:930-(v-315)/60*790; u=cl((t-Q(c,0)-1.0)/(c.e[1]-Q(c,0)-2.4))**1.35; m=max(2,int(N*u)); a=ramp(t,.4); k.line([(170,930),(1540,930)],MUT,3,a); [k.text(str(y_),X((y_-1965)*12),990,46,MUT,"m",a,"c") for y_ in(1965,1975,1985,1995)]; k.line([(X(i),Y(V[i])) for i in range(m)],(.55,.60,.68),4,a); k.line([(X(i),Y(M[i])) for i in range(m)],RD,9,a); k.bead(X(m-1),Y(V[m-1]),13,INK,a); k.bead(X(m-1),Y(M[m-1]),17,RD,a); m<N and k.line([(X(m-1),Y(V[m-1])),(X(m-1),Y(M[m-1]))],RD,3,.6*a,[8,10])
        k.text("average",190,150,56,MUT,"i",ramp(t,Q(c,0)+2.0)); k.text(f"{M[m-1]:.1f}",190,250,100,RD,"s",ramp(t,Q(c,0)+2.0)); k.text("how many",520,150,56,MUT,"i",ramp(t,Q(c,0)+3.2)); k.text(str(m),520,250,100,INK,"s",ramp(t,Q(c,0)+3.2))
        k.text("344",1560,Y(M[-1])+34,110,RD,"s",ramp(t,c.e[1]-3.0)); k.text("371",1560,Y(371)+10,110,INK,"s",ramp(t,c.e[1]-.8)); z=cl((t-T2-.3)/2.0); z>0 and k.line([(X(i),Y(E[i])) for i in range(max(2,int(N*z)))],GR,8); k.text("forgets a little",1560,Y(371)+100,60,GR,"i",ramp(t,T2+1.4))
    def late_(k,t,c):
        T0=Q(c,0); X=lambda m:200+m*300; a=ramp(t,.3); T1=Q(c,1)
        for m in range(5): k.rect(X(m)+4,560,292,150,mix(DK,OR,.55*ramp(t,T1+.4)*(m==0)),a,10); k.text(f"12:0{m}",X(m)+150,790,56,MUT,"m",a,"c")
        u=cl((t-T0-2.6)/3.6); x=X(.5)+u*(X(4.15)-X(.5)); k.c.new_path(); q=ramp(t,T0+1.6); k.rect(X(.35),250,X(3.95)-X(.35),190,(.10,.10,.11),q,90); k.rect(X(.35),250,X(3.95)-X(.35),190,(.42,.38,.34),q,90,12); inside_=X(.35)<x<X(3.95); k.bead(x,345,30,OR,ramp(t,T0+.6)*(.35 if inside_ and u>0 else 1)); k.text("pressed",X(.5),180,64,OR,"i",ramp(t,T0+.8),"c"); k.dot(X(.5),635,20,OR,ramp(t,T0+1.0)); k.line([(X(.5),440),(X(.5),610)],OR,4,ramp(t,T0+1.0),[10,10]); k.text("arrives",X(4.15)+60,180,64,INK,"i",ramp(t,T0+6.0),"c"); k.dot(X(4.15),635,20,INK,ramp(t,T0+6.0)); k.line([(X(4.15),440),(X(4.15),610)],INK,4,ramp(t,T0+6.0),[10,10]); z=ramp(t,T1+1.2); k.arrow(X(4.05),880,X(.6),880,OR,8,z,34); k.text("belongs here",X(.5)-100,970,76,OR,"i",z); k.text("already counted",1700,970,76,RD,"i",ramp(t,c.e[1]-1.2),"r")
    d=n["comes"]-(n["when"]//60+1)*60; ws=np.concatenate([np.arange(0,10,.5),np.arange(10,601,2)]); cv=np.array([(d<=q).mean()*100 for q in ws]); g_=lambda q:float((d<=q).mean()*100); assert round(g_(5),2)==96.89 and round(g_(120),2)==99.39
    def wait(k,t,c):
        X=lambda w:220+math.sqrt(w/600)*1480; Y=lambda v:900-(v-92)/8.3*740; a=ramp(t,.3); k.line([(220,900),(1720,900)],MUT,3,a); k.line([(220,Y(100)),(1720,Y(100))],INK,3,a,[14,12]); k.text("all",1740,Y(100)+18,60,INK,"i",a); [k.text(s,X(w),965,48,MUT,"m",a,"c") for w,s in((0,"0"),(5,"5 s"),(30,"30 s"),(120,"2 min"),(600,"10 min"))]; u=cl((t-Q(c,0)-.6)/(c.e[0]-Q(c,0)-1.4)); mx=(u**1.0)*math.sqrt(600); P_=[(X(w),Y(v)) for w,v in zip(ws,cv) if math.sqrt(w)<=mx]; len(P_)>1 and k.line(P_,BL,10); k.text("messages in the result",220,140,56,MUT,"i",a)
        for w,s,t0,dy in((5,"97",Q(c,0)+2.2,140),(120,"99.4",Q(c,0)+5.4,150)): q=ramp(t,t0); k.bead(X(w),Y(g_(w)),20,OR,q); k.text(s,X(w)+30,Y(g_(w))+dy,130,OR,"s",q)
        k.text("quick",240,840,84,GR,"i",ramp(t,Q(c,1))); k.text("complete",1700,840,84,GR,"i",ramp(t,Q(c,1)+.8),"r")
    coin=n["coin"]; ALL="Anna Ben Carla Dmitri Emma Farid Grace Hana Ivan Jonas Kira Leo Maya Noah Olga Paul Rosa Sami Tara Uma Vera Will Yara Zoe Amir Bela Chen Dora Elif Finn".split(); rl=lambda w:next(j for j in range(40) if not coin(w)>>j&1); bst=max(ALL,key=rl); NM=[bst if j==3 else w for j,w in enumerate([w for w in ALL if w!=bst][:6])]; TS=[[(coin(s)>>j)&1 for j in range(12)] for s in NM]; big=n["big"]; gs=n["guess"](big,10); assert round(gs)==186046
    def coins(k,t,c):
        T1=Q(c,1); g=ramp(t,T1-.3); 
        for i,s in enumerate(NM):
            y=190+i*135; a=ramp(t,.4+.15*i)*(1-g); k.text(s,130,y+20,78,INK,"i",a); run=0
            for j,v in enumerate(TS[i]): v0=all(TS[i][:j+1]); run+=v0; q=ramp(t,Q(c,0)+1.6+.12*j+.1*i)*(1-g); k.bead(470+j*88,y,32,OR if v0 else (.40,.43,.47) if v else (.20,.22,.25),q); k.text("H" if v else "T",470+j*88,y+15,38,BG if v0 else INK,"b",q*.85,"c")
            k.text(str(run),1680,y+24,90,OR,"s",ramp(t,Q(c,0)+3.4+.1*i)*(1-g),"c")
        k.text("heads in a row",1810,90,50,MUT,"i",ramp(t,Q(c,0)+3.2)*(1-g),"r")
        if g>0:
            r=rng(4); 
            for i in range(1024): z=min(1,BX[i]/18); k.rect(130+i%32*30,130+i//32*27,26,23,mix((.12,.135,.155),OR,z*cl((t-T1-.2-.0014*i)/.5)),g,3)
            k.text("1,024 small numbers",130,1055,56,MUT,"i",g); k.text("200,000",1810,300,170,INK,"s",ramp(t,T1+1.6),"r"); k.text("visitors",1810,370,58,MUT,"i",ramp(t,T1+1.8),"r"); k.text("186,046",1810,600,170,OR,"s",ramp(t,T1+3.0),"r"); k.text("estimated, 7% too few",1810,670,58,MUT,"i",ramp(t,T1+3.2),"r"); k.text("50,000 come again:",1810,860,64,INK,"i",ramp(t,c.e[1]-2.2),"r"); k.text("186,046",1810,980,120,GR,"s",ramp(t,c.e[1]-1.0),"r")
    def _bx():
        b=[0]*1024
        for w in big: x=coin(w); j=x%1024; b[j]=max(b[j],51-(x>>10).bit_length())
        return b
    BX=keep("hll14",_bx)
    return [S("cold",None,"stream",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("stream"),"stream",(1.07,1.11,0,0),(.05,.60),pre=5.2,post=0),S("push",push,gap=1.0,pre=1.0,post=2.8),S("late",late_,gap=1.2,pre=1.0,post=2.8),S("wait",wait,gap=1.0,pre=1.0,post=2.8),S("coins",coins,gap=1.2,pre=1.0,post=3.0),S("close",closing("You cannot keep the river.","But you can know how high it stands.",800),"tunnel",(1.0,1.10,0,0),lambda t:.15+.40*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ land
@film("land",["Corn: Anselin and others, ASU GeoDa Center, by way of agridat. The valley is simulated. Globe: Natural Earth.",SRC3,MU])
def _():
    n=lesson("p5",3); a9=n["a"]; d=n["d"]; ex,no_,cn=a9.east.to_numpy(),a9.north.to_numpy(),a9.corn.to_numpy(); LT=n["light"]; gx=n["green"]; IR=(.78,.30,.62)
    def light(k,t,c):
        T0=Q(c,0); T1=Q(c,1); g=ramp(t,T1-.3); o=1-g; leaf=[(960+abs(math.sin(u*pi))**.8*(300 if s else -300)*(1-.25*u),930-u*560) for s in(0,1) for u in((np.linspace(0,1,40) if s==0 else np.linspace(1,0,40)))]
        if g<1:
            k.poly(leaf,(.20,.46,.22),ramp(t,.4)*o); k.line([(960,1000),(960,380)],(.36,.62,.32),8,ramp(t,.5)*o); [k.line([(960,900-j*95),(960+s*(190-j*18),820-j*95)],(.36,.62,.32),4,ramp(t,.6)*o) for j in range(5) for s in(-1,1)]
            for j in range(3): x=560+j*70; u=out((t-T0-3.0-.15*j)/1.2); z=ramp(t,T0+3.0)*o; k.arrow(x-60,110,x-60+u*230,110+u*480,RD,11,z*(u>.03),36)
            k.text("red: swallowed",130,430,76,RD,"i",ramp(t,T0+3.4)*o)
            for j in range(3): x=1000+j*62; u=out((t-T0-6.2-.15*j)/1.0); v=out((t-T0-7.6-.15*j)/1.2); z=ramp(t,T0+6.2)*o; k.line([(x,110),(x+u*40,110+u*470)],IR,9,z*(u>.03)); v>.03 and k.arrow(x+40,580,x+40+v*430,580-v*430,IR,11,z,36)
            k.text("beyond red: thrown back",1800,1010,76,IR,"i",ramp(t,T0+7.8)*o,"r")
        if g>0:
            L=[("water","water",BL),("bare dry soil","earth",(.66,.46,.30)),("young corn","young corn",(.52,.72,.30)),("dense corn","dense corn",GR)]; k.line([(640,130),(640,960)],MUT,3,g)
            for i,(q,nm,co) in enumerate(L): v=gx(*LT[q]); y=170+i*205; t0=T1+1.4+.95*i; k.text(nm,600 if v>0 else 262,y+90,76,INK,"i",ramp(t,t0),"r"); w=v*1050*out((t-t0)/.8); k.rect(640+min(0,w),y,abs(w),124,co,ramp(t,t0,.3),10); k.text(f"{v:.2f}".replace("-","−"),640+max(0,w)+26,y+94,92,co if v>0 else BL,"s",ramp(t,t0+.5))
            k.text("one number for green",1800,1020,64,MUT,"i",ramp(t,c.e[1]-1.6),"r")
    lo_,hi_=np.quantile(cn,.03),np.quantile(cn,.97); cc=[mix((.30,.24,.13),(.62,.88,.36),cl((v-lo_)/(hi_-lo_))) for v in cn]; pl=a9.place.to_numpy(); o_=np.argsort(ex); rk=np.empty(len(ex)); rk[o_]=np.arange(len(ex)); PX=lambda e:130+e*2.45; PY=lambda q:760-(q-no_.min())*2.45
    def gain(y,p): g=d[(d.year==y)&(d.place==p)]; tp=g.nitrogen.max(); return (g[g.nitrogen==tp].corn.mean()-g[g.nitrogen==0].corn.mean())*6.85-tp*.4348
    PL=("low ground","east slope","west slope","hilltop"); GN={y:[gain(y,p) for p in PL] for y in(1999,2001)}; assert [round(v) for v in GN[1999]]==[-6,-12,8,26] and max(GN[2001])<0
    def field(k,t,c):
        T1=Q(c,1); g=ramp(t,T1+4.6); hl=ramp(t,T1+.2)-ramp(t,T1+1.9); hh=ramp(t,T1+1.9)-ramp(t,T1+4.0)
        if g<1:
            for i in range(len(ex)): q=ramp(t,Q(c,0)+.6+rk[i]*.0022,.3); f=1-.75*max(hl*(pl[i]!="low ground"),hh*(pl[i]!="hilltop")); k.dot(PX(ex[i]),PY(no_[i]),7.2,cc[i],q*f*(1-g))
            k.text("low ground: 71",130,980,100,GR,"i",hl*(1-g)); k.text("hilltop: 53",130,980,100,(.86,.66,.36),"i",hh*(1-g)); k.text("bright: much corn",1800,980,56,MUT,"i",ramp(t,Q(c,0)+2.0)*(1-g),"r")
        if g>0:
            Y=lambda v:520-v*11.5; k.text("dollars a hectare, after paying for the fertiliser",130,110,56,MUT,"i",g); k.line([(130,520),(1790,520)],MUT,3,g)
            for j,yr in enumerate((1999,2001)):
                t0=T1+4.9+j*(c.e[1]-T1-4.9)*.62
                for i,v in enumerate(GN[yr]): x=150+j*860+i*190; h=v*11.5*out((t-t0-.12*i)/.9); k.rect(x,520-max(0,h),150,abs(h),GR if v>0 else RD,ramp(t,t0,.3),8); k.text(f"{v:+.0f}".replace("-","−"),x+75,(520-h-20) if v>0 else 520-h+66,64,GR if v>0 else RD,"s",ramp(t,t0+.7+.12*i),"c"); k.text(("valley","east","west","hill")[i],x+75,960,50,INK,"i",ramp(t,t0),"c")
                k.text(str(yr),150+j*860+360,1040,60,MUT,"m",ramp(t,t0),"c")
    M=n["M"].astype(float); bs=np.array((.30,.235,.17)); gs_=np.array((.36,.70,.34)); V_=[]; FD=[]
    for px in(5,10,30,100,250):
        kk=px//5; m=600//kk*kk; s=M[:m,:m].reshape(m//kk,kk,m//kk,kk).mean((1,3)); f=gx(.25+(.04-.25)*s,.30+(.48-.30)*s)>.45; B=np.kron(f,np.ones((kk,kk),bool)); FD.append(round(100*(B&(M[:m,:m]>0)).sum()/M[:m,:m].sum())); S_=np.kron(s,np.ones((kk,kk))); F_=np.zeros((600,600)); G_=np.zeros((600,600)); F_[:m,:m]=B; G_[:m,:m]=S_; J=cv2.resize(np.where(F_>0,1,.38*G_),(860,860),interpolation=cv2.INTER_NEAREST); V_.append(bs+(gs_-bs)*J[...,None])
    assert FD[1:]==[99,84,37,3],FD
    def pixel(k,t,c):
        T1=Q(c,1); L=c.e[1]-T1; TT=[-9,Q(c,0)+2.6,T1+.1,T1+.9,T1+1.8]; j=max(i for i in range(5) if t>=TT[i]); q=ramp(t,TT[j],.35); j and blit(k,V_[j-1],130,110,ramp(t,.3)); blit(k,V_[j],130,110,(q if j else 1)*ramp(t,.3)); v=("a valley, 3 kilometres wide","10 metres","30 metres","100 metres","250 metres")[j]; k.text(v,1090,240,84,INK,"i",q if j else ramp(t,.5)); 
        if j: k.text(f"{FD[j]}%",1800,640,330,GR if j<3 else OR if j==3 else RD,"s",q,"r"); k.text("of the field land is found",1800,740,60,INK,"i",ramp(t,TT[1]),"r")
        k.text("they are all still there",1800,960,72,RD,"i",ramp(t,T1+4.4),"r")
    lot,strips=n["lot"],n["strips"]
    def test(k,t,c):
        T1=Q(c,1); b=t>=T1-.1; h=(lot==3) if not b else (strips==2); q2=ramp(t,Q(c,0)+3.4) if not b else ramp(t,T1+.4)
        for i in range(len(ex)): q=ramp(t,.3+rk[i]*.0008,.3); k.dot(PX(ex[i]),PY(no_[i]),7.2,mix(cc[i],(.10,.11,.125),q2*h[i]),q); h[i] and k.ring(PX(ex[i]),PY(no_[i]),6.5,OR if not b else RD,2.2,q2)
        k.text("hidden: single places",130,980,80,OR,"i",ramp(t,Q(c,0)+3.6)*(not b)); k.text("hidden: a whole strip",130,980,80,RD,"i",ramp(t,T1+.8)*b); k.text("70%" if not b else "39%",1800,1000,300,GR if not b else RD,"s",ramp(t,Q(c,0)+2.0) if not b else ramp(t,c.e[1]-.7),"r")
    return [S("cold",None,"orbit",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("land"),"orbit",(1.07,1.11,0,0),(.0,.60),pre=5.2,post=0),S("light",light,gap=1.2,pre=1.0,post=2.8),S("field",field,gap=1.2,pre=1.0,post=3.0),S("pixel",pixel,gap=1.0,pre=1.0,post=3.0),S("test",test,gap=1.4,pre=1.0,post=2.8),S("close",closing("The satellite sees every field.","The farmer knows hers.",500),"cornfield",(1.0,1.07,0,0),lambda t:.25+.40*ramp(t,.4,1.5),post=2.4)]
