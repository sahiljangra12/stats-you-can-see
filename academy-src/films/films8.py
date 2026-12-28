"""Pictures of the films chance, envelope, workbench, examples, surprise. Every number is calculated here, or is a number of the lesson."""
from films7 import *
import hashlib
def cup(k,x,y,s,c,a=1.,milk=None):
    k.c.new_path(); k.c.move_to(x-s,y-s*.55); k.c.line_to(x+s,y-s*.55); k.c.curve_to(x+s,y+s*.35,x+s*.45,y+s*.75,x,y+s*.75); k.c.curve_to(x-s*.45,y+s*.75,x-s,y+s*.35,x-s,y-s*.55); k.c.close_path(); k.col(c,a); k.c.fill()
    k.c.new_path(); k.c.arc(x+s*1.02,y-s*.12,s*.30,-1.5,1.7); k.c.set_line_width(s*.13); k.col(c,a); k.c.stroke(); k.line([(x-s*1.25,y+s*.92),(x+s*1.25,y+s*.92)],c,s*.09,a*.8)
def envl(k,x,y,w,c,a=1.,seal=1.,n=None):
    h=w*.64; k.rect(x-w/2,y-h/2,w,h,c,a,5); k.line([(x-w/2+3,y-h/2+4),(x,y+h*.06),(x+w/2-3,y-h/2+4)],(.10,.09,.08),3,a*.8); seal>0 and k.dot(x,y+h*.06,w*.075,RD,a*seal); n and k.text(n,x,y+h*.40,w*.17,(.10,.09,.08),"i",a,"c")
CE=(.72,.62,.45)
# ------------------------------------------------------------------ chance
@film("chance",["The tea: R. A. Fisher, The Design of Experiments, 1935. The thousand ideas and the many studies are simulated by the programs of the lesson.",SRC3,MU])
def _():
    from math import comb; ns=lesson("s7",3); n2=lesson("s7",2); p,tr,z=n2["p"],n2["true"],n2["z"]; naive=p<.05; bon=p<.05/1000; assert naive.sum()==123 and (naive&~tr).sum()==47 and (tr&~bon).sum()==92 and not (bon&~tr).any()
    W4=list(combinations(range(8),4)); assert len(W4)==70; GOOD=(1,2,4,7); gi=W4.index(GOOD)
    def cups(k,t,c):
        pk=Q(c,0)+1.2; o=1-ramp(t,Q(c,1)-.3,.7)
        for i in range(8):
            m=i in GOOD; x=300+i*188; a=ramp(t,.3+.10*i)*o; cup(k,x,480,64,mix((.62,.60,.56),OR if m else BL,ramp(t,pk+.18*i)),a); k.text("milk" if m else "tea",x,620,48,OR if m else BL,"i",ramp(t,pk+.18*i)*o,"c")
        k.text("first",300,690,40,MUT,"i",ramp(t,pk+.6)*o,"c")
        if t>Q(c,1)-.4:
            for q,w in enumerate(W4):
                x=205+q%14*113; y=250+q//14*140; a=ramp(t,Q(c,1)+.2+.028*q); h=ramp(t,Q(c,1)+4.0) if q==gi else 0; f=1-.55*ramp(t,Q(c,1)+4.0)*(q!=gi)
                for i in range(8): k.dot(x+(i%4)*22-33,y+(i//4)*26,8,mix((.30,.31,.32),mix(BL,OR,h),1 if i in w else 0),a*f)
                h and k.rect(x-54,y-26,108,78,OR,h,12,st=4)
            k.text("70 ways to choose four of eight",150,1000,64,INK,"i",ramp(t,Q(c,1)+1.4)); k.text("1 is right",1750,1000,64,OR,"i",ramp(t,Q(c,1)+4.4),"r")
    def idea(k,t,c):
        V=[comb(4,j)*comb(4,4-j) for j in range(5)]; a=ramp(t,.3); k.head("Suppose there is nothing",Q(c,0)+1.4,t); k.line([(260,870),(1660,870)],MUT,3,a)
        for j,v in enumerate(V): x=300+j*270; h=v*15.5*out((t-1.0-.15*j)/1.0); hot=j==4; u=ramp(t,Q(c,1)-.3); k.rect(x,870-h,210,h,OR if hot else BL,(.92 if hot else .92-.6*u)*a,8); k.text(f"{v}",x+105,870-h-24,72,OR if hot else INK,"s",ramp(t,1.6+.15*j)*(1 if hot else 1-.6*u),"c"); k.text(f"{j} right",x+105,930,44,MUT,"i",a,"c")
        k.rise("1 of 70",1700,470,150,Q(c,1)+.1,t,OR,"s",al="c")
    rs=next(s for s in range(500) if (q:=rng(s).random((100,20))<.05).any(1).sum()==64 and q[0].sum()==1); QQ=rng(rs).random((100,20))<.05
    def twenty(k,t,c):
        u=ramp(t,Q(c,1)-.2,.9); o=1-u
        for i in range(20): x=250+i%10*158; y=380+i//10*250; h=ramp(t,Q(c,0)+4.6) if QQ[0][i] else 0; a=ramp(t,.3+.05*i)*o; k.dot(x,y,50,mix((.20,.21,.22),RD,h),a); k.text("found!" if h>.05 else "",x,y+100,44,RD,"i",h*o,"c"); k.text(str(i+1),x,y+15,42,mix(MUT,(.05,.05,.05),h),"s",a,"c")
        k.text("twenty useless ideas",150,215,72,INK,"i",ramp(t,.5)*o)
        if u>0:
            for q in range(100):
                x=150+q%10*158; y=215+q//10*66; any_=QQ[q].any(); a=ramp(t,Q(c,1)+.1+.018*q)
                for i in range(20): k.dot(x+(i%10)*13,y+(i//10)*15,4.6 if not QQ[q][i] else 7,RD if QQ[q][i] else (.30,.31,.32),a)
            k.text("100 laboratories, twenty useless ideas each",150,160,50,INK,"i",ramp(t,Q(c,1)+.2)); k.rise("64 of them have a “discovery”",1750,960,84,Q(c,1)+2.6,t,RD,"i",al="r")
    jx=rng(3).random(1000); order=rng(4).permutation(1000)
    def thousand(k,t,c):
        from scipy.stats import norm
        T=ez((t-Q(c,1)-.6)/2.2); b0,b1=1.96,norm.isf(.05/2000); bar=b0+(b1-b0)*T; Y=lambda v:905-min(v,6.4)*112; a=ramp(t,.3); k.line([(150,905),(1300,905)],MUT,2.5,a); show=ramp(t,Q(c,0)+1.9)
        for q,i in enumerate(order): az=abs(z[i]); up=az>bar; co=GR if tr[i] else RD if up else BL; s=ramp(t,.3+.0016*q,.4); k.dot(165+jx[i]*1120,Y(az),7.5 if up else 5,mix(BL,co,show) if tr[i] or up else BL,s*(1 if up else .45+.4*(tr[i]*show)))
        k.line([(150,Y(bar)),(1300,Y(bar))],OR,5,ramp(t,Q(c,0)+3.6),[16,12]); k.text("found",1318,Y(bar)+13,46,OR,"i",ramp(t,Q(c,0)+3.8)); k.text("easy to explain by luck",725,975,44,MUT,"i",a,"c"); d=1-ramp(t,Q(c,1)-.2,.6)
        if d>0: k.text("123",1840,360,170,INK,"s",ramp(t,Q(c,0)+5.4)*d,"r"); k.text("found",1840,430,54,INK,"i",ramp(t,Q(c,0)+5.4)*d,"r"); k.text("47",1840,680,170,RD,"s",ramp(t,Q(c,0)+7.4)*d,"r"); k.text("are nothing",1840,750,54,RD,"i",ramp(t,Q(c,0)+7.4)*d,"r")
        k.text("0",1840,360,170,RD,"s",ramp(t,Q(c,1)+2.0),"r"); k.text("false",1840,430,54,RD,"i",ramp(t,Q(c,1)+2.0),"r"); k.text("92",1840,680,170,GR,"s",ramp(t,Q(c,1)+3.4),"r"); k.text("true ones lost",1840,750,54,GR,"i",ramp(t,Q(c,1)+3.4),"r")
    r=rng(6)
    def power(k,t,c):
        k.head("A small effect, really there",.3,t)
        for j,(n,s,t0) in enumerate(((20,16,Q(c,0)+4.2),(175,81,Q(c,1)-.2))):
            x0=190+j*900; hit=set(rng(j+1).permutation(100)[:s].tolist()); 
            for i in range(100): x=x0+i%10*68; y=290+i//10*52; h=ramp(t,t0+.012*i) if i in hit else 0; k.dot(x,y,17+4*h,mix((.23,.24,.25),OR,h),ramp(t,(.6 if j==0 else Q(c,1)-1.2)+.006*i))
            a=ramp(t,t0-1.4 if j==0 else Q(c,1)-1.0); k.text(f"{n} people in each group",x0-20,880,54,INK,"i",a); k.text(f"{s}%",x0-20,1010,120,OR,"s",ramp(t,t0+1.0)); k.text("notice it",x0+k.wd(f"{s}%",120)+10,1010,54,MUT,"i",ramp(t,t0+1.2))
    return [S("cold",None,"teacups",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("chance"),"teacups",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("cups",cups,gap=1.6,post=2.4),S("idea",idea,gap=1.4,pre=1.2,post=2.2),S("twenty",twenty,gap=1.6,pre=1.0,post=2.4),S("thousand",thousand,gap=1.8,pre=1.2,post=2.6),S("power",power,gap=1.8,post=2.4),S("close",closing("Chance is generous.","Count how often you have asked it.",300),"teacupsb",(1.0,1.07,0,0),lambda t:.10+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ envelope
@film("envelope",["The trial: Medical Research Council, British Medical Journal, 30 October 1948. The other patients are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n2=lesson("r5",2); assert round(sum(n2["ways"][:5])/math.comb(107,18)*100,1)==.6; r=rng(5); ill=r.normal(size=60); gd=ill+r.normal(0,.6,60)<0; gc=rng(16).random(60)<.5
    sd=next(s for s in range(400) if abs(ill[(g:=rng(s).random(60)<.5)].mean()-ill[~g].mean())<.04 and g.sum()==30); gc=rng(sd).random(60)<.5
    ci=lambda v:mix(BL,RD,cl((v+1.6)/3.2)); st=np.argsort(ill)
    def slots(g):
        P={}; n=[0,0]
        for i in range(60): j=0 if g[i] else 1; q=n[j]; n[j]+=1; P[i]=(300+j*840+q%8*70,390+q//8*110)
        return P
    P0={i:(240+q%20*76,330+q//20*150) for q,i in enumerate(rng(2).permutation(60).tolist())}; PD,PC=slots(gd),slots(gc)
    def two(k,t,P1,t0,lab):
        for i in range(60): u=ez((t-t0-.018*i)/1.1); x=P0[i][0]+(P1[i][0]-P0[i][0])*u; y=P0[i][1]+(P1[i][1]-P0[i][1])*u; fig(k,x,y,74,ci(ill[i]),ramp(t,.2+.008*i))
        a=ramp(t,t0+1.6); k.text("treated",300-28,300,60,INK,"i",a); k.text("not treated",1140-28,300,60,INK,"i",a)
    def leg(k,a): [k.rect(1430+i*3,165,3.4,18,ci(-1.6+i/110*3.2),a) for i in range(110)]; k.text("less ill",1415,182,34,MUT,"i",a,"r"); k.text("very ill",1830,182,34,MUT,"i",a) if 0 else k.text("more",1775,182,34,MUT,"i",a)
    md=[ill[g].mean() for g in(gd,~gd)]; mc=[ill[g].mean() for g in(gc,~gc)]
    def bars2(k,t,m,t0,lab,co):
        a=ramp(t,t0); 
        for j in range(2): x=300+j*840; w=560; v=cl((m[j]+1.4)/2.8); k.rect(x-28,890,w,34,(.17,.18,.19),a,8); k.rect(x-28,890,w*v*out((t-t0)/1.0),34,ci(m[j]),a,8); k.text("how ill on average",x-28,970,40,MUT,"i",a)
        k.rise(lab,960,1035,60,t0+.8,t,co,"i",al="c")
    def doctor(k,t,c): leg(k,ramp(t,.4)); k.head("The doctor chooses",.3,t); two(k,t,PD,Q(c,0)+2.4,""); bars2(k,t,md,Q(c,1)+.4,"healthier from the start",RD)
    def coin(k,t,c): leg(k,ramp(t,.4)); k.head("The coin chooses",.3,t); two(k,t,PC,Q(c,0)+1.0,""); bars2(k,t,mc,Q(c,0)+4.2,"alike, except for luck",GR)
    def envelopes(k,t,c):
        T=[Q(c,0)+3.6+j*1.5 for j in range(4)]; 
        for j in range(12):
            x=330+j%6*252; y=330+j//6*230; op=ramp(t,T[j],.5) if j<4 else 0; a=ramp(t,.3+.08*j); s="SCCS"[j%4]; envl(k,x,y+0,200,CE,a*(1-.35*op),1-op,str(41+j) if op<.1 else None)
            if op>0: k.rect(x-70,y-60-34*op,140,96,(.93,.90,.82),op,4); k.text(s,x,y+8-34*op,84,(.08,.08,.10),"s",op,"c")
        for j in range(4): q=ramp(t,T[j]-1.1); u=ez((t-T[j]+.2)/.9); fig(k,150+(180+j*252)*u if 0 else 330+j*252,860,130*(.8+.2*u),mix(MUT,OR if "SCCS"[j]=="S" else BL,u),q); k.text("accepted",330+j*252,985,40,MUT,"i",q*(1-u*.4),"c")
        k.rise("Nobody knows the next one.",1840,900,64,Q(c,1)+.2,t,INK,"i",al="r")
    def result(k,t,c):
        o=1-ramp(t,Q(c,1)-.2,.8)
        for j,(n,m,co,s,t0) in enumerate(((55,4,OR,"streptomycin",Q(c,0)+1.4),(52,14,BL,"bed rest alone",Q(c,0)+4.6))):
            x0=190+j*880; dead=set(rng(j+4).permutation(n)[:m].tolist())
            for i in range(n): h=ramp(t,t0+1.2) if i in dead else 0; fig(k,x0+i%11*66,330+i//11*112,76,mix(co,(.27,.27,.28),h),ramp(t,t0-.8+.01*i)*o)
            k.text(s,x0-28,235,60,INK,"i",ramp(t,t0-.6)*o); k.text(f"{m} of {n}",x0-28,985,130,RD,"s",ramp(t,t0+1.6)*o); k.text("have died",x0-28+k.wd(f"{m} of {n}",130)+24,985,52,INK,"i",ramp(t,t0+1.8)*o)
        if t>Q(c,1)-.3:
            w=np.array(n2["ways"],float); w/=w.sum(); a=ramp(t,Q(c,1)); k.head("If only the envelopes had decided",Q(c,1)+.1,t); k.line([(240,860),(1700,860)],MUT,2.5,a)
            for q in range(19): x=250+q*76; h=w[q]*2700*out((t-Q(c,1)-.6-.05*q)/.9); hot=q<=4; k.rect(x,860-h,60,h,OR if hot else BL,.92*a,5); k.text(str(q),x+30,905,34,OR if q==4 else MUT,"m",a,"c")
            k.text("of the 18 who died, so many in the first group",1700,965,40,MUT,"i",a,"r"); q=ramp(t,Q(c,1)+3.4); k.arrow(580,650,580,840,OR,6,q,30); k.text("4",580,625,110,OR,"s",q,"c"); k.text("0.6%",330,470,130,OR,"s",ramp(t,c.e[1]-2.2),"c"); k.text("of all ways",330,530,48,INK,"i",ramp(t,c.e[1]-2.0),"c")
    def lock(k,x,y,s,co,op,a):
        k.c.save(); k.c.new_path(); k.c.set_line_width(s*.16); k.c.translate(x,y-s*.42); k.c.arc(s*.0+(-s*.0),-s*.28*op,s*.34,math.pi,2*math.pi); k.c.line_to(s*.34,s*.05-s*.28*op+(s*.22 if op<.5 else 0)); k.c.move_to(-s*.34,-s*.28*op); k.c.line_to(-s*.34,s*.1); k.col(co,a); k.c.stroke(); k.c.restore(); k.rect(x-s*.55,y-s*.36,s*1.1,s*.9,co,a,s*.12); k.dot(x,y+s*.02,s*.10,(.06,.06,.07),a); k.rect(x-s*.035,y+s*.02,s*.07,s*.24,(.06,.06,.07),a)
    def locks_(k,t,c):
        N=[("the lot",Q(c,0)+1.8),("the envelope",Q(c,0)+2.7),("the blindfold",Q(c,0)+3.9)]
        for j,(s,t0) in enumerate(N): x=420+j*540; a=ramp(t,.3+.2*j); op=ez((t-Q(c,1)-.4)/.8) if j else 0; lock(k,x,420,190,mix(GR,RD,op),op,a); k.text(s,x,650,70,INK,"i",ramp(t,t0-.4),"c")
        for i in range(50): x=230+i%25*61; y=800+i//25*66; hot=i%5==2; k.dot(x,y,20,mix((.25,.26,.27),RD,ramp(t,Q(c,1)+3.6+.02*i)) if hot else (.25,.26,.27),ramp(t,Q(c,1)+1.2+.01*i))
        k.text("every fifth trial reports a success that is none",960,1005,60,RD,"i",ramp(t,Q(c,1)+4.4),"c")
    return [S("cold",None,"envelopes",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.2),S("title",T_("envelope"),"envelopes",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("doctor",doctor,gap=1.6,pre=1.2,post=2.6),S("coin",coin,gap=1.0,pre=1.2,post=2.4),S("envelopes",envelopes,gap=1.6,pre=1.2,post=2.2),S("result",result,gap=1.8,pre=1.4,post=2.8),S("locks",locks_,gap=1.6,pre=1.2,post=2.2),S("close",closing("The coin does not know more than the doctor.","That is why one can trust it.",300),"envelopesb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ workbench
@film("workbench",["Programs run again: A. Trisovic and others, Scientific Data, 2022. That each package breaks something with 3% a year is an assumption.","The fingerprints are real ones, calculated as Git does.",SRC3,MU])
def _():
    n3=lesson("c8",3); a0,a1=float(np.std(n3["ages"])),float(np.std(n3["ages"],ddof=1)); assert round(a0,2)==9.04 and round(a1,2)==9.90; r=rng(8)
    def nine(k,t,c):
        bad=set(rng(5).permutation(100)[:74].tolist()); T=Q(c,1)
        for i in range(100): x=170+i%20*82; y=250+i//20*118; h=ramp(t,T-.4+.02*i,.4); b=i in bad; a=ramp(t,.4+.012*i); k.rect(x,y,62,84,mix((.24,.26,.28),RD if b else GR,h*.9),a,6); [k.line([(x+11,y+18+q*13),(x+11+(18+(i*7+q*11)%24),y+18+q*13)],(.06,.06,.07) if h>.5 else MUT,3.4,a*.8) for q in range(4)]
        k.text("9,000 programs",150,185,72,INK,"i",ramp(t,.6)); k.text("74%",1770,1005,150,RD,"s",ramp(t,T+1.8),"r"); k.text("stopped with an error",1770-k.wd("74%",150)-30,1005,60,INK,"i",ramp(t,T+2.0),"r")
    br=[[(yr if (q:=np.flatnonzero(rng(100+j).random(5)<.03)).size and (yr:=int(q[0])) is not None else 9)] [0] for j in range(400)]
    sel=[j for j in range(400) if br[j]<9][:9]+[j for j in range(400) if br[j]==9][:51]; sel=[sel[i] for i in rng(3).permutation(60)]; assert len(sel)==60
    def rot(k,t,c):
        T=Q(c,1)+2.6; yr=cl((t-T)/4.0)*5; bw=1250/20
        for i in range(60): x=335+i%20*bw; y=800-(i//20)*96; b=br[sel[i]]; h=ramp(yr,b+.4,.4) if b<9 else 0; a=ramp(t,.5+.02*i); dy=0; k.rect(x,y,bw-8,84,mix(BL,RD,h),a*.92,6)
        n=sum(1 for i in sel if br[i]<9 and yr>br[i]+.6); f=ez(cl(n-.5)); a=ramp(t,1.6); k.c.save(); k.c.translate(960,430); k.c.rotate(-.10*f); k.rect(-290,-86,580,172,mix((.90,.87,.80),(.45,.20,.16),f),a,12); k.c.restore(); k.text("your program",960,450,68,(.07,.07,.08) if f<.5 else INK,"i",a,"c")
        k.text("60 packages",960,960,52,MUT,"i",ramp(t,Q(c,0)+5.0),"c"); k.text(["today","1 year","2 years","3 years","4 years","5 years"][min(5,int(yr+.02))],1840,250,84,OR,"i",ramp(t,T-.5),"r"); k.text(f"{.97**(60*yr)*100:.0f}%",150,300,150,mix(GR,RD,cl(yr/1.5)),"s",ramp(t,T-.5)); k.text("chance that it still runs",150,365,46,MUT,"i",ramp(t,T-.4))
    F1=[n3["finger"]("blob",s) for s in("hello world\n","hello World\n")]; assert F1[0].startswith("3b18e512dba7")
    def finger(k,t,c):
        T=Q(c,0); 
        for j,(s,h,t0) in enumerate((("hello world",F1[0],.4),("hello World",F1[1],T+6.2))):
            y=330+j*380; a=ramp(t,t0); k.text(s,170,y,96,INK,"m",a); j and k.rect(170+k.wd("hello ",96,"m")-4,y-88,k.wd("W",96,"m")+8,112,RD,.35*a,8)
            for q in range(40): b=ramp(t,(T+3.2 if j==0 else t0+.7)+.03*q,.35); v=int(h[q],16); x=170+q*39.6; k.rect(x,y+52,34,96,mix((.16,.20,.25),OR if j==0 else RD,v/15),b,4); k.text(h[q],x+17,y+200,34,MUT,"m",b,"c")
        k.rise("one letter, another fingerprint",1770,1010,72,T+8.0,t,RD,"i",al="r")
    LB=["raw data","one error less","one person more","a figure","the text"]
    def ch(first):
        h="";o=[]
        for i,s in enumerate(LB): h=hashlib.sha1(f"commit {s} {first if i==0 else ''} {h}".encode()).hexdigest(); o.append(h)
        return o
    CA,CB=ch("28"),ch("27")
    def chain(k,t,c):
        T=Q(c,1)+1.2
        for i in range(5):
            x=130+i*344; a=ramp(t,.5+.45*i); u=ramp(t,T+(0 if i==0 else 1.2+.45*i),.5); co=mix(GR,RD,u); k.rect(x,330,270,330,(.13,.14,.155),a,14); k.rect(x,330,270,330,co,a,14,st=4); k.text(LB[i],x+135,390,42,INK,"i",a,"c"); h=(CB if u>.5 else CA)[i]
            for q in range(16): k.rect(x+27+q%8*27.5,430+q//8*52,23,44,mix((.16,.20,.25),co,int(h[q],16)/15),a,4)
            k.text(h[:7],x+135,610,46,co,"m",a,"c")
            if i: k.line([(x-68,495),(x-8,495)],co if u<.05 or u>.95 else MUT,9,a,None if u<.5 else [10,16])
        k.text("28",265,820,110,INK,"s",ramp(t,1.2)*(1-ramp(t,T-.3,.4)),"c"); k.text("27",265,820,110,RD,"s",ramp(t,T,.4),"c"); k.text("in the first version",265,880,40,MUT,"i",ramp(t,1.4),"c"); k.rise("none of the later ones fits",1770,860,80,T+2.2,t,RD,"i",al="r")
    def std(k,t,c):
        A=n3["ages"]; X=lambda v:330+(v-24)*43; a=ramp(t,.4); k.line([(270,360),(1650,360)],MUT,3,a); [(k.bead(X(v),360,22,BL,ramp(t,.6+.12*i)),k.text(f"{v:.0f}",X(v),440,46,INK,"s",ramp(t,.6+.12*i),"c")) for i,v in enumerate(A)]
        for j,(s,v,f,t0,co) in enumerate((("numpy","9.04","divided by 6",Q(c,0)+5.0,OR),("pandas","9.90","divided by 5",Q(c,0)+7.6,GR))): x=560+j*800; q=ramp(t,t0); k.text(s,x,590,60,MUT,"m",q,"c"); k.text(v,x,790,220,co,"s",q,"c"); k.text(f,x,880,60,INK,"i",ramp(t,Q(c,1)+.4+.5*j),"c")
        k.text("standard deviation",960,250,72,INK,"i",ramp(t,Q(c,0)+3.0),"c")
    return [S("cold",None,"desk",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.6,gap=1.2),S("title",T_("workbench"),"desk",(1.07,1.11,0,0),(.0,.62),pre=5.2,post=0),S("nine",nine,gap=1.4,pre=1.2,post=2.6),S("rot",rot,gap=1.2,pre=1.2,post=2.6),S("finger",finger,gap=1.0,pre=1.4,post=2.6),S("chain",chain,gap=1.6,pre=1.4,post=2.8),S("std",std,gap=1.4,pre=1.2,post=2.6),S("close",closing("The stranger is often you.","Two years later.",740),"deskb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ examples
@film("examples",["The chicken: B. Russell, The Problems of Philosophy, 1912. The examples and the coins are simulated by the programs of the lesson.",SRC3,MU])
def _():
    lesson("d4",3); r=rng(21); wv=lambda x:.45*np.sin(3*x); P=r.uniform(-1,1,(200,2)); ins=P[:,1]>wv(P[:,0]); y_=np.where(r.random(200)<.15,~ins,ins); GX_,GY_=192,96; gx,gy=np.meshgrid((np.arange(GX_)+.5)/GX_*2-1,(np.arange(GY_)+.5)/GY_*2-1); GP=np.column_stack([gx.ravel(),gy.ravel()]); o_=np.argsort(((GP[:,None]-P[None])**2).sum(2),1)
    MAPS={}
    for q in(1,15,199): MAPS[q]=(y_[o_[:,:q]].mean(1)>.5).reshape(GY_,GX_)
    X0,Y0,WW,HH=150,180,1240,740; X=lambda v:X0+(v+1)/2*WW; Y=lambda v:Y0+HH-(v+1)/2*HH
    def bgr(m):
        A=np.zeros((GY_,GX_,4),np.uint8); a,b=[[int(255*v) for v in reversed(c)]+[255] for c in(mix((.035,.035,.035),RD,.34),mix((.035,.035,.035),BL,.30))]; A[m]=a; A[~m]=b; return cv2.resize(A[::-1],(WW,HH),interpolation=cv2.INTER_NEAREST)
    IM={q:bgr(m) for q,m in MAPS.items()}
    def pts(k,a,t=None,hl=None):
        for i in range(200): k.bead(X(P[i,0]),Y(P[i,1]),10,RD if y_[i] else BL,a if t is None else ramp(t,.3+.012*i))
    def wave_(k,a,s=0,co=INK): k.line([(X(-1+i/50),Y(float(wv(-1+i/50-s)))) for i in range(101) if abs(wv(-1+i/50-s))<1],co,5,a,[16,12])
    def tally(k,t,c):
        n=int(cl((t-.3)/2.2)*1000); 
        for i in range(n): g=i//5; x=130+g%40*42; y=190+g//40*148; j=i%5; (k.line([(x+j*7.5,y),(x+j*7.5-1,y+92)],INK,2.6,.72) if j<4 else k.line([(x-6,y+80),(x+30,y+12)],INK,2.6,.72))
        k.text(f"{n:,}",150,1010,120,INK,"s",ramp(t,.4)); k.text("mornings with grain",150+k.wd("1,000",120)+30,1010,56,MUT,"i",ramp(t,.6)); q=ramp(t,Q(c,0)+1.6); k.text("1,001",1780,1010,150,RD,"s",q,"r")
    qp=(-.32,-.06); near=np.argsort(((P-np.array(qp))**2).sum(1))[:5]
    def ask(k,t,c):
        pts(k,1,t); T=Q(c,0)+3.8; q=ramp(t,T-.6); k.ring(X(qp[0]),Y(qp[1]),24,INK,5,q); k.text("?",X(qp[0]),Y(qp[1])+15,44,INK,"s",q,"c"); [k.line([(X(qp[0]),Y(qp[1])),(X(P[i,0]),Y(P[i,1]))],OR,5,ramp(t,T+.4+.25*j)) for j,i in enumerate(near)]; [k.ring(X(P[i,0]),Y(P[i,1]),18,OR,5,ramp(t,T+.5+.25*j)) for j,i in enumerate(near)]; m=int(y_[near].sum()); k.text("five neighbours",1840,420,56,OR,"i",ramp(t,T+.6),"r"); k.text(f"{m} red, {5-m} blue",1840,520,64,INK,"i",ramp(t,T+1.8),"r")
    def side(k,t,v,lab,co,t0,y,o=1): k.text(v,1840,y,150,co,"s",ramp(t,t0)*o,"r"); k.text(lab,1840,y+62,46,INK,"i",ramp(t,t0)*o,"r")
    def heart(k,t,c): paste(k,IM[1],X0,Y0,ramp(t,.8,1.0)); pts(k,1); wave_(k,ramp(t,Q(c,1)-.4)); side(k,t,"100%","in the old cases",OR,Q(c,0)+2.6,400); side(k,t,"72%","in new ones",RD,Q(c,1)+1.0,680); k.text("1 neighbour",X0,1000,72,INK,"i",ramp(t,.6))
    def more(k,t,c):
        u=ramp(t,.5,1.2); v=ramp(t,Q(c,1)+.2,1.2); paste(k,IM[1],X0,Y0,1.); u>0 and paste(k,IM[15],X0,Y0,u); v>0 and paste(k,IM[199],X0,Y0,v); pts(k,1-.5*v); wave_(k,1); k.text("15 neighbours",X0,1000,72,INK,"i",ramp(t,.6)*(1-v)); k.text("all neighbours",X0,1000,72,INK,"i",v); side(k,t,"81%","in new ones",GR,Q(c,0)+3.0,540,1-v); side(k,t,"50%","in new ones, a coin",RD,Q(c,1)+3.4,540)
    sl_=next(q for q in range(200) if rng(q).binomial(50,.5,100000).max()==40); lk=rng(sl_); b50=lk.binomial(50,.5,100000)/50; b5=lk.binomial(5000,.5,100000)/5000; assert .78<=b50.max()<=.84 and b5.max()<.54; h50=np.bincount(np.round(b50*50).astype(int),minlength=51); 
    def luck(k,t,c):
        u=ez((t-Q(c,1)-.4)/1.8); XX=lambda v:200+(v-.2)*2500; a=ramp(t,.3); k.line([(200,860),(1700,860)],MUT,3,a); [k.text(f"{int(v*100)}%",XX(v),915,38,MUT,"m",a,"c") for v in(.2,.3,.4,.5,.6,.7,.8)]; k.text("right on the old cases",1700,975,40,MUT,"i",a,"r"); k.head("100,000 coins",.3,t)
        g=out((t-.6)/1.4)
        for j in range(51): v=j/50; sq=.5+(v-.5)*(1-.90*u); h=h50[j]/h50.max()*560*g; h50[j] and k.rect(XX(sq)-20*(1-.9*u),860-max(3,h),40*(1-.9*u),max(3,h),BL,.9*a,4*(1-u))
        q=ramp(t,Q(c,0)+4.2); bx=XX(.5+(b50.max()-.5)*(1-u)+(b5.max()-.5)*u); k.dot(bx,850,13,OR,q); k.arrow(bx,690,bx,825,OR,6,q,30); k.text(f"{b50.max()*100:.0f}%" if u<.5 else f"{b5.max()*100:.0f}%",bx+(0 if u<.5 else 24),665,120,OR,"s",q*(1 if abs(u-.5)>.4 else abs(u-.5)/.4),"c" if u<.5 else "l"); k.text("on 50 cases",1700,330,60,INK,"i",ramp(t,Q(c,0)+5.0)*(1-u),"r"); k.text("on 5,000 cases",1700,330,60,INK,"i",u,"r")
    def shift(k,t,c):
        paste(k,IM[15],X0,Y0,1.); s=ez((t-Q(c,0)-2.6)/2.8); m=MAPS[15]; S_=s*1.0; tt=gy>wv(gx-S_); acc=.15+.7*(m==tt).mean(); k.text("yesterday’s rule",X0,1000,72,INK,"i",ramp(t,.4)); wave_(k,1,S_,OR); k.text("the world",X0+WW,1000,72,OR,"i",ramp(t,.6),"r"); k.text(f"{acc*100:.0f}%",1840,540,150,mix(GR,RD,s),"s",ramp(t,.8),"r"); k.text("right",1840,602,46,INK,"i",ramp(t,.8),"r")
    return [S("cold",None,"henhouse",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("examples"),"henhouse",(1.07,1.11,0,0),(.0,.60),pre=5.2,post=0),S("tally",tally,gap=1.6,pre=2.6,post=1.8),S("ask",ask,gap=1.0,pre=1.6,post=3.0),S("heart",heart,gap=1.2,pre=1.4,post=2.2),S("more",more,gap=1.6,pre=1.2,post=2.2),S("luck",luck,gap=1.6,pre=1.4,post=2.2),S("shift",shift,gap=1.0,pre=1.2,post=2.6),S("close",closing("Do not only count the mornings.","Ask why the man comes.",500),"henhouseb",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ surprise
@film("surprise",["Letters: 211,010 of them, counted in the lessons of this academy. Alphabet: the international Morse code of today; the first American one differed a little.","The story of the type cases was written down long afterwards.",SRC3,MU])
def _():
    n3=lesson("m12",3); cnt,p,T,best,MO=n3["count"],n3["p"],n3["T"],n3["best"],n3["morse"]; L=sorted(cnt,key=lambda q:-cnt[q]); ix={q:i for i,q in enumerate(cnt)}; m_=lambda v:float((p*v).sum()); assert round(T.mean(),1)==11.2 and round(m_(T),1)==9.0 and round(m_(best),1)==8.6 and round(n3["H"](p),2)==4.16
    def sign(k,s,x,y,z,co,a,al="c"):
        w=sum(z if q=="." else 3*z for q in s)+(len(s)-1)*z; x-=w/2 if al=="c" else 0
        for q in s: l=z if q=="." else 3*z; k.rect(x,y,l,z,co,a,z/2); x+=l+z
    def drawers(k,t,c):
        r=rng(1); T1=Q(c,0)+5.0
        for q,s in enumerate(L):
            x=140+q%9*186; y=200+q//9*262; a=ramp(t,.3+.03*q); hot=s=="e"; h=ramp(t,T1-1.0) if hot else 0; k.rect(x,y,168,196,(.22,.145,.09),a,8); k.rect(x+8,y+8,152,180,(.075,.055,.045),a,5); n=round(cnt[s]/27684*70)+ (1 if cnt[s]>300 else 0)
            for i in range(n): g=ramp(t,.6+.03*q+.012*i,.3); k.rect(x+16+i%7*20.4,y+168-i//7*15.6,17,12.5,mix((.52,.53,.55),OR,h),g*a,2)
            k.text(s,x+84,y+240,46,mix(INK,OR,h),"s",a,"c")
        q=ramp(t,c.e[0]-1.3); k.dot(140+84,200-22-8,0,OR,0); k.text("e",1690,860,150,OR,"s",q,"r"); k.dot(1750,832,22,OR,q)
    def bit(k,t,c):
        a=ramp(t,Q(c,1)+.1); 
        def tree(x0,w,d,t0,co,hot):
            for lv in range(d+1):
                for j in range(2**lv):
                    x=x0+w*(j+.5)/2**lv; y=300+lv*165; on=(hot>>(d-lv))==j; q=ramp(t,t0+.5*lv)
                    if lv: px=x0+w*((j//2)+.5)/2**(lv-1); k.line([(px,y-165),(x,y)],co if on else MUT,7 if on else 2.5,q*(1 if on else .5))
                    k.bead(x,y,24 if on else 15,co if on else (.36,.37,.38),q)
        tree(190,420,1,Q(c,1)+.3,BL,1); k.text("1 bit",400,640,100,BL,"s",ramp(t,Q(c,1)+1.4),"c"); tree(800,960,3,Q(c,1)+4.6,OR,5); k.text("3 bits",1280,985,110,OR,"s",ramp(t,Q(c,1)+6.2),"c"); k.text("a coin",400,240,56,INK,"i",a,"c"); k.text("once in eight times",1280,240,56,INK,"i",ramp(t,Q(c,1)+4.4),"c"); o=1-ramp(t,Q(c,1)-.4,.6); k.rise("News is what you did not expect.",W/2,560,110,Q(c,0)+4.2,t,INK,"i",al="c",end=Q(c,1)-.5)
    def entropy(k,t,c):
        u=ez((t-c.e[0]+3.6)/1.8); H0,H1=math.log2(26),n3["H"](p); a=ramp(t,.4); k.line([(150,880),(1390,880)],MUT,2.5,a)
        for q,s in enumerate(L): v=(1/26)+(p[ix[s]]-1/26)*u; h=v*4200*out((t-.5-.02*q)/.8); x=155+q*47.4; k.rect(x,880-h,38,h,mix(BL,OR,u*(p[ix[s]]>1/26)),.92*a,5); k.text(s,x+19,930,38,MUT,"s",a,"c")
        k.text(f"{H0+(H1-H0)*u:.2f}".rstrip("0") if u in(0,) else f"{H0+(H1-H0)*u:.2f}",1840,480,190,INK,"s",ramp(t,Q(c,0)+4.4),"r"); k.text("bits for each letter",1840,550,48,MUT,"i",ramp(t,Q(c,0)+4.4),"r"); k.text("all alike" if u<.5 else "as they are",1840,300,60,BL if u<.5 else OR,"i",ramp(t,Q(c,0)+3.0)*(abs(u-.5)*2),"r")
    cs,ds=n3["coast"],n3["desert"]; NM=["sun","cloud","rain","snow"]; klv=float(n3["kl"](cs,ds)); Hc=float(n3["H"](cs)); assert round(klv,1)==2.3
    def belief(k,t,c):
        a=ramp(t,.4); 
        for j,(ti,v,x0,co,t0) in enumerate((("what he expects",ds,170,OR,1.8),("what comes",cs,840,BL,3.8))):
            q=ramp(t,Q(c,0)+t0-.4); k.text(ti,x0,250,60,co,"i",q); k.line([(x0,760),(x0+560,760)],MUT,2.5,q)
            for i in range(4): h=v[i]*480*out((t-Q(c,0)-t0+.2-.1*i)/.8); k.rect(x0+8+i*142,760-max(3,h),118,max(3,h),co,.92*q,7); k.text(NM[i],x0+67+i*142,815,44,INK,"i",q,"c")
        z=ramp(t,Q(c,1)-.6); s=175; k.text("needed",170,930,44,MUT,"i",z); w1=Hc*s; g=out((t-Q(c,1)+.2)/1.2); k.rect(400,890,w1*g,56,BL,.92*z,8); w2=klv*s; g2=out((t-Q(c,1)-.8)/1.2); k.rect(400+w1+4,890,w2*g2,56,RD,.95*ramp(t,Q(c,1)+.6),8); k.text("wasted",400+w1+w2/2,932,42,(.06,.06,.07),"i",ramp(t,Q(c,1)+1.4),"c"); k.text(f"{klv:.1f} bits",1840,560,130,RD,"s",ramp(t,Q(c,1)+.4),"r"); k.text("a day",1840,625,52,INK,"i",ramp(t,Q(c,1)+.6),"r"); k.text("KL divergence",1840,1010,64,RD,"i",ramp(t,c.e[1]-1.6),"r")
    def morse(k,t,c):
        o=ramp(t,Q(c,1)-.3,.8); hot=ez((t-Q(c,1)-1.6)/.8); a=ramp(t,.3)
        for q,s in enumerate(L[:13]):
            for j in range(1): x=170; y=178+q*63; b=ramp(t,.4+.06*q); O_=s=="o"; h=hot if O_ else 0; k.text(s,190,y+22,54,mix(INK,RD,h),"s",b,"c"); k.rect(240,y-8,cnt[s]/27684*330,32,mix(BL,RD,h),.85*b,5); sign(k,MO[s],620,y-2,20,mix(OR,RD,h),b,"l")
        for j,(s,v,co,t0) in enumerate((("dealt by lot",T.mean(),MUT,Q(c,0)+3.2),("the alphabet",m_(T),OR,Q(c,0)+7.6),("the best possible",m_(best),GR,Q(c,0)+9.8))): y=330+j*230; q=ramp(t,t0); k.rect(1130,y,float(v)*52*out((t-t0)/1.0),70,co,.92*q,8); k.text(s,1130,y-22,52,INK,"i",q); k.text(f"{v:.1f}",1130+float(v)*52+24,y+58,84,co,"s",ramp(t,t0+.7))
        k.text("units of time for each letter",1130,960,42,MUT,"i",ramp(t,Q(c,0)+3.4))
    return [S("cold",None,"typecase",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("surprise"),"typecase",(1.07,1.11,0,0),(.0,.58),pre=5.2,post=0),S("drawers",drawers,gap=1.0,pre=2.0,post=2.6),S("bit",bit,gap=1.6,pre=.8,post=2.4),S("entropy",entropy,gap=1.0,pre=1.0,post=2.8),S("belief",belief,gap=1.4,pre=1.0,post=2.4),S("morse",morse,gap=1.6,pre=1.4,post=2.6),S("close",closing("What is frequent should be short.","What is rare may take its time.",220),"telegraph",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
