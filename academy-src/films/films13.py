"""Pictures of the films robust, adapt, trying, speed, people. Every number is calculated here, or is a number of the lesson."""
from films12 import *
def hand(k,x,y,s,c,a=1.): k.rect(x-.30*s,y-.05*s,.60*s,.55*s,c,a,.16*s); [k.rect(x+(-.30+.155*j)*s,y-(.42,.52,.48,.36)[j]*s,.125*s,.55*s,c,a,.06*s) for j in range(4)]; k.line([(x-.26*s,y+.32*s),(x-.46*s,y+.06*s)],c,.13*s,a)
# ------------------------------------------------------------------ robust
@film("robust",["Football referees: Silberzahn and others 2018. Job programme: National Supported Work, by way of Dehejia and Wahba. Chance worlds are simulated.",SRC3,MU])
def _():
    R_=sorted(lesson("r11",1)["R"],key=lambda r:r[3]); assert round(R_[0][3])==-635; lot=[r for r in R_ if r[0]=="drawn by lot"]; sv=[r for r in R_ if r[0]!="drawn by lot"]
    def teams(k,t,c):
        g=rng(3).permutation(29); yes=set(g[:20].tolist()); T1=Q(c,1)
        for i in range(29):
            x,y=190+i%10*112,240+i//10*230; a=ramp(t,.4+.06*i); on=i in yes; j=list(g).index(i); q=ramp(t,(T1+.2+.05*j) if on else T1+2.0+.09*(j-20)); co=mix(BL,GR if on else RD,q); [k.bead(x+dx,y+dy,17,co,a) for dx,dy in((-24,14),(24,14),(0,-16))]
        k.text("20",1800,400,260,GR,"s",ramp(t,T1+.6),"r"); k.text("found it",1800,480,60,INK,"i",ramp(t,T1+.8),"r"); k.text("9",1800,790,260,RD,"s",ramp(t,T1+2.4),"r"); k.text("did not",1800,870,60,INK,"i",ramp(t,T1+2.6),"r"); k.text("one table, one question",150,130,64,INK,"i",ramp(t,Q(c,0)+1.4))
    def ways(k,t,c):
        Y=lambda v:640-v/4300*470; a=ramp(t,.3); k.line([(150,Y(0)),(1780,Y(0))],INK,3,a,[14,12]); k.text("nothing",150,Y(0)+58,50,MUT,"i",a); T0=Q(c,0)+1.4; T1=Q(c,1)+.2; T2=Q(c,1)+3.0; ix=rng(6).permutation(30).tolist()
        for grp,x0,co,t1 in((lot,210,BL,T1),(sv,1010,OR,T2)):
            for i,(g,p,q_,e,tv) in enumerate(grp):
                n=(i if grp is lot else 15+i); u=ez((t-T1+.6)/1.4); xs=210+ix[n]*53; x=xs+(x0+i*49-xs)*u; s=abs(e/tv); A=ramp(t,T0+.07*ix[n]); f=ramp(t,t1); cc=mix(MUT,co,f); k.line([(x,Y(e-1.96*s)),(x,Y(e+1.96*s))],cc,5,.45*A); k.dot(x,Y(e),13,cc,A)
        k.text("drawn by lot",210,980,72,BL,"i",ramp(t,T1)); k.text("a survey",1010,980,72,OR,"i",ramp(t,T2)); k.text("30 ways",150,140,72,INK,"i",ramp(t,T0)*(1-ramp(t,T1-.3))); k.text("+1,563 to +2,156",210,130,64,BL,"i",ramp(t,T1+.8)); k.text("−635 to +2,057",1010,130,64,OR,"m" if 0 else "b",ramp(t,T2+.8))
    def hidden(k,t,c):
        T1=Q(c,1)+2.6; a=ramp(t,.4); s=52
        for j,(x0,n0,nm) in enumerate(((210,90,"smokers"),(1130,10,"others"))):
            k.text(nm,x0,170,80,INK,"i",a)
            for i in range(100): q=ramp(t,T1+(1.4 if j else 0)+.012*i)*(i<n0); k.bead(x0+26+i%10*s,250+i//10*s,17,mix((.30,.34,.38),OR,q),a)
        k.text("90",720,868,130,OR,"s",ramp(t,T1+1.0),"r"); k.text("of 100 carry it",210,850,64,INK,"i",ramp(t,T1+1.2)); k.text("10",1640,868,130,OR,"s",ramp(t,T1+2.2),"r"); k.text("of 100 carry it",1130,850,64,INK,"i",ramp(t,T1+2.4)); q=ramp(t,Q(c,0)+1.6); k.text("a hidden cause?",960,1010,84,OR,"i",q*(1-ramp(t,T1+2.8)),"c"); k.text("nine times as frequent",960,1010,84,RD,"i",ramp(t,T1+3.4),"c")
    n3=lesson("r11",3); T_v=n3["T"]; first=[abs(v) for v in T_v[:20]]; w=(abs(T_v.reshape(-1,20)).max(1)>2); assert round(100*w.mean())==60 and int(np.argmax(first))==4
    def seed(k,t,c):
        g=ramp(t,Q(c,1)-.2); X=lambda i:200+i*78; Y=lambda v:800-v*200; a=ramp(t,.4)*(1-g)
        if a>.004:
            k.line([(170,800),(1760,800)],MUT,3,a); k.line([(170,Y(2)),(1760,Y(2))],RD,4,a,[14,12]); k.text("“something was found”",1760,Y(2)-26,56,RD,"i",a,"r")
            for i in range(20): u=out((t-Q(c,0)-1.6-.13*i)/.5); b=ramp(t,Q(c,0)+4.9); k.rect(X(i)-26,Y(first[i]*u),52,first[i]*200*u,mix(BL,OR if i==4 else DK,b),a,6); k.text(str(i),X(i),870,44,MUT,"m",a,"c")
            k.text("starting number",960,960,56,MUT,"i",a,"c")
        if g>.004:
            for i in range(100): x,y=190+i%10*82,130+i//10*82; f=bool(w[i]) if w.sum()==60 else None; f=i in FND; k.rect(x,y,68,68,mix(DK,OR,ramp(t,Q(c,1)+.4+.012*i)*f),g,8)
            k.text("60",1790,520,340,OR,"s",ramp(t,Q(c,1)+1.4),"r"); k.text("of 100 find something",1790,630,64,INK,"i",ramp(t,Q(c,1)+1.7),"r"); k.text("there is nothing",1790,740,84,GR,"i",ramp(t,c.e[1]-1.2),"r"); k.text("still wrong",1790,900,96,RD,"i",ramp(t,c.e[2]-.9),"r")
    FND=set(rng(8).permutation(100)[:60].tolist())
    return [S("cold",None,"bridge",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("robust"),"bridge",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("teams",teams,gap=1.0,pre=1.0,post=2.6),S("ways",ways,gap=1.2,pre=1.0,post=3.2),S("hidden",hidden,gap=1.0,pre=1.0,post=3.0),S("seed",seed,gap=1.2,pre=1.0,post=2.8),S("close",closing("If you do not attack your result,","somebody else will.",230),"bridgec",(1.0,1.07,0,0),lambda t:.12+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ adapt
@film("adapt",["Handwritten digits: Alpaydin and Kaynak, UCI Repository, CC BY 4.0. The slope is made by pushing lines. The network is that of the lesson.",SRC3,MU])
def _():
    n3=lesson("a7",3); X_,SL_,big,full,lo,run,tt,te=n3["X"],n3["slanted"],n3["big"],n3["full"],n3["lora"],n3["run"],n3["t"],n3["test"]; W1=[big[0]]
    def grid(k,A,x,y,s,a=1.,col=None):
        A=np.asarray(A)
        for i in range(A.shape[0]):
            for j in range(A.shape[1]): k.rect(x+j*s,y+i*s,s-max(1.,s*.06),s-max(1.,s*.06),col(A[i,j]) if col else mix((.13,.14,.155),(.96,.94,.88),A[i,j]),a,s*.08)
    p0=run(X_[te],big)[1].argmax(1); p1=run(SL_[te],big)[1].argmax(1); y=tt[te]; ok=np.flatnonzero((p0==y)&(p1!=y)); pk=[]; 
    for d in(1,3,4,7,9): 
        z=[i for i in ok if y[i]==d]; z and pk.append(z[0])
    z=[i for i in ok if i not in pk]; pk=(pk+z)[:5]; assert [round(100*n3["right"](X_,big)),round(100*n3["right"](SL_,big))]==[93,56]
    def task(k,t,c):
        g=ez((t-Q(c,0)-5.0)/1.4); 
        for q,i in enumerate(pk): a=ramp(t,.4+.12*q); grid(k,(X_[te][i]*(1-g)+SL_[te][i]*g).reshape(8,8),120+q*232,250,27,a); k.text(str(p0[i] if g<.5 else p1[i]),120+q*232+108,630,150,GR if g<.5 else RD,"s",ramp(t,Q(c,0)+1.0+.12*q)*abs(1-2*g) if 0<g<1 else ramp(t,Q(c,0)+1.0+.12*q),"c")
        k.text("93",1800,470,300,GR,"s",ramp(t,Q(c,0)+2.0)*(1-ramp(t,Q(c,0)+5.6)),"r"); k.text("56",1800,470,300,RD,"s",ramp(t,c.e[0]-.7),"r"); k.text("of 100 are right",1800,570,62,INK,"i",ramp(t,Q(c,0)+2.4),"r"); k.text("the network says",120,760,56,MUT,"i",ramp(t,Q(c,0)+1.0))
    mx=np.quantile(abs(big[0]),.97); wc=lambda v:mix((.10,.11,.125),(.72,.74,.76) if v>0 else (.42,.46,.50),min(1,abs(v)/mx))
    A2=rng(4).normal(size=(64,1)); B2=rng(5).normal(size=(1,64))
    def slip(k,t,c):
        s=12; x0,y0=380,130; a=ramp(t,.3); lock=ramp(t,Q(c,0)+3.6)
        for i in range(64):
            for j in range(64): k.rect(x0+j*s,y0+i*s,s-1,s-1,wc(big[0][i,j]),a*(1-.45*lock))
        q=ramp(t,Q(c,0)+6.0); u=ramp(t,Q(c,1)); f=lambda v,i:mix(OR,(1,.92,.70),.5+.5*math.sin(v*9+t*3.5*u+i))
        for i in range(64): k.rect(x0-52,y0+i*s,34,s-1,f(A2[i,0],i),q*(.55+.45*min(1,abs(A2[i,0]))),2); k.rect(x0+i*s,y0+64*s+18,s-1,34,f(B2[0,i],i),q*(.55+.45*min(1,abs(B2[0,i]))),2)
        k.text("stays",x0+768+50,300,84,MUT,"i",lock); k.text("202",1800,560,220,OR,"s",ramp(t,Q(c,1)+1.4),"r"); k.text("instead of 4,810 numbers",1800,650,58,INK,"i",ramp(t,Q(c,1)+2.0),"r"); k.text("78",1800,900,220,GR,"s",ramp(t,c.e[1]-.9),"r"); k.text("of 100 right",1800,985,58,INK,"i",ramp(t,c.e[1]-.6),"r")
    U_,S_,V_=n3["u"],n3["s"],n3["v"]; D_=n3["D"]; dm=np.quantile(abs(D_),.985); dc=lambda v:mix((.10,.11,.125),OR if v>0 else BL,min(1,abs(v)/dm)); assert round(100*n3["share"][3])==76
    def why(k,t,c):
        s=7.6; T1=Q(c,1); a=ramp(t,.4)
        for i in range(64):
            for j in range(64): k.rect(130+j*s,170+i*s,s-.8,s-.8,dc(D_[i,j]),a)
        k.text("the whole change",130,140,58,INK,"i",a); L=0
        for q in range(4):
            M=S_[q]*np.outer(U_[:,q],V_[q]); z=ramp(t,Q(c,0)+4.0+.5*q); x,y_=760+q%2*265,170+q//2*265
            if z>.004:
                for i in range(0,64,2):
                    for j in range(0,64,2): k.rect(x+j*3.75,y_+i*3.75,7,7,dc(M[i:i+2,j:j+2].mean()*1.6),z)
        k.text("4 directions",760,140,58,INK,"i",ramp(t,Q(c,0)+4.2)); 
        for q in range(16): h=(S_[q]**2)/(S_**2).sum()*1500*out((t-T1-.05*q)/.6); k.rect(1330+q*29,690-h,22,h,OR if q<4 else DK if q>7 else (.45,.40,.32),1,3)
        k.text("76%",1330,900,190,OR,"s",ramp(t,T1+1.2)); k.text("in four of 64",1330,985,58,INK,"i",ramp(t,T1+1.5))
    rg,rt=n3["rough"],n3["right"]; BT=[32,8,4,3,2]; acc=[round(100*rt(X_,big if b==32 else [rg(big[0],b,False),big[1],rg(big[2],b,False),big[3]])) for b in BT]; assert acc==[93,93,93,92,37],acc
    def bits(k,t,c):
        p=c.e[0]-Q(c,0); TT=[.6,Q(c,0)+p*.60,Q(c,0)+p*.70,Q(c,0)+p*.78,Q(c,1)+.7]; j=max([0]+[i for i in range(5) if t>=TT[i]]); w=big[0][20:28,10:22]; b=BT[j]; R2=w if b==32 else rg(big[0],b,False)[20:28,10:22]; m=abs(big[0]).max()
        for y_ in range(8):
            for x in range(12): v=R2[y_,x]; k.rect(130+x*70,170+y_*84,66,80,dc(v/m*dm*1.5),ramp(t,.4),6); k.text("0" if abs(v)<.005 else f"{v:+.2f}".replace("-","−"),130+x*70+33,170+y_*84+50,23,INK,"m",ramp(t,.5)*.85,"c")
        k.text(f"{b} bits",130,130,72,INK,"i",ramp(t,.6)); q=ramp(t,TT[j],.35); k.text(str(acc[j]),1790,520,340,GR if acc[j]>80 else RD,"s",q,"r"); k.text("of 100 are right",1790,620,64,INK,"i",ramp(t,.9),"r")
        for i in range(j+1): h=acc[i]*2.3; k.rect(1190+i*122,960-h,104,h,GR if acc[i]>80 else RD,.9*ramp(t,TT[i]),6); k.text(str(BT[i]),1242+i*122,1010,42,MUT,"m",ramp(t,TT[i]),"c")
    VV=[.31,-.42,.18,.55,-.27,.40,-.12,.48,-.36,.22]; 
    def wild(k,t,c):
        g=ez((t-Q(c,0)-.4)/1.2); u=ez((t-Q(c,0)-3.4)/1.0); Y=lambda v:600-v*(430*(1-g)+31*g*1.0)/.6*.6/.6*.6; sc=lambda v:v*(620*(1-g)+33*g); a=ramp(t,.4); top=12.
        for i,v in enumerate(VV): q=round(v/top*7)/7*top if g>.5 else v; w=v*(1-u)+q*u; k.rect(230+i*120,600-max(0,sc(w)),86,max(abs(sc(w)),3 if u>.5 else 1),BL if u<.5 else MUT,a,5); k.text("0" if u>.5 else f"{v:.2f}".replace("-","−"),273+i*120,980,38 if u<=.5 else 50,RD if u>.5 else INK,"m",a,"c")
        h=sc(top)*1.0; g>.02 and k.rect(1500,600-min(480,h if g>.5 else 480*g),110,min(480,h if g>.5 else 480*g),RD,g,6); k.text("12",1555,980,50,INK,"m",g,"c"); k.line([(200,600),(1640,600)],MUT,3,a); [k.line([(200,600-sc(top)*q/7),(1640,600-sc(top)*q/7)],MUT,1.5,.5*ramp(t,Q(c,0)+2.6),[8,12]) for q in range(1,8) if g>.99]; k.text("one wild value",1460,110,64,RD,"i",g,"r"); k.text("all others: zero",230,860,84,RD,"i",ramp(t,Q(c,0)+4.0))
    return [S("cold",None,"volumes",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("adapt"),"volumes",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("task",task,pre=1.0,post=2.6),S("slip",slip,gap=1.0,pre=1.0,post=3.0),S("why",why,gap=1.0,pre=1.0,post=2.8),S("bits",bits,gap=1.2,pre=1.4,post=2.8),S("wild",wild,pre=1.2,post=3.0),S("close",closing("You do not have to print the book again.","A slip of paper will do.",860),"volumesb",(1.0,1.07,0,0),lambda t:.20+.40*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ trying
@film("trying",["Learners, machines and points are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n2=lesson("a9",2); H_,L_=4,12
    def runs(careful,games=400):
        step=n2["step"]; U=n2["U"]; k_=[7 if careful else 3]; Q_=np.zeros((4,12,4)); P=[]; V=[]
        def ch(p): k_[0]+=1; return int(U[k_[0],1]*4) if U[k_[0],0]<.1 else int(Q_[p].argmax())
        for g in range(games):
            p,end=(3,0),False; m=ch(p); tr=[p]
            while not end:
                q,pay,end=step(p,m); n=ch(q); Q_[p][m]+=.5*(pay+(0 if end else Q_[q][n] if careful else Q_[q].max())-Q_[p][m]); 
                if pay<-1: tr.append((3,p[1]+(1 if p[0]==3 else 0)) if 0 else (3,p[1] if p[0]==2 else p[1]+1)); tr.append(None)
                p,m=q,n; tr.append(p)
            P.append(tr); V.append(Q_.max(2).copy())
        return P,V,n2["path"](Q_)
    P1,V1,B1=runs(False); P2,V2,B2=runs(True); assert len(B1)==14 and len(B2)>=16; assert round(np.mean(n2["s"][-100:]))==-29
    FIRST=[z for g in P1[:12] for z in g+["x"]]; FIRST=FIRST[max(0,next(i for i,z in enumerate(FIRST) if z is None)-40):]; EX=np.array([[-(11-x+3-y) if y<3 else (-13. if x==0 else 0.) for x in range(12)] for y in range(4)]); KN_=lambda V:np.where(abs(V-EX)<.2,EX,0.)
    sz=128; X0,Y0=192,250; XY=lambda p:(X0+(p[1]+.5)*sz,Y0+(p[0]+.5)*sz)
    def field(k,a,V=None,lo=-14):
        for i in range(4):
            for j in range(12): ed=i==3 and 0<j<11; go=(i,j)==(3,11); v=0 if V is None or V[i,j]==0 else cl((V[i,j]-lo)/-lo); k.rect(X0+j*sz+3,Y0+i*sz+3,sz-6,sz-6,RD if ed else GR if go else mix(DK,BL,.62*v),a*(.80 if ed else 1),9)
        k.text("the cliff",960,Y0+4*sz+70,64,RD,"i",a,"c"); k.text("goal",X0+11.5*sz,Y0+4*sz+70,56,GR,"i",a,"c"); k.text("start",X0+.5*sz,Y0+4*sz+70,56,INK,"i",a,"c")
    def cliff(k,t,c):
        a=ramp(t,.3); T0=Q(c,0)+4.0; T1=Q(c,1)+.2; gi=[0,1,2]; 
        if t<T1:
            field(k,a,V1[0]*0); tr=FIRST; u=max(0,t-T0)*16; n=min(len(tr)-1,int(u)); seg=[q for q in tr[max(0,n-14):n+1]]; L=[]
            for q in seg+[None]:
                if q is None or q=="x": len(L)>1 and k.line([XY(z) for z in L],OR,7,.75); L=[]
                else: L.append(q)
            q=next(z for z in reversed(tr[:n+1]) if z not in(None,"x")); k.bead(*XY(q),30,OR,a); f=sum(z is None for z in tr[:n+1]); k.text(f"falls: {f}",192,170,84,RD,"i",ramp(t,T0))
        else:
            G=[0,1,2,4,7,11,16,24,40,80,200,399]; j=min(len(G)-1,int((t-T1-1.0)/((c.d-T1-2.2)/len(G)))) if t>T1+1 else 0; field(k,1,KN_(V1[G[max(0,j)]])); k.text(f"game {G[max(0,j)]+1}",192,170,84,INK,"i",1); k.text("blue: knows how far the goal is",1728,170,56,BL,"i",ramp(t,T1+.8),"r"); q=ramp(t,c.d-1.9); k.line([XY(z) for z in B1],OR,9,q)
    def two(k,t,c):
        field(k,1,V1[-1]*0); 
        for B,co,t0,nm,s,y in((B1,OR,Q(c,0)+2.2,"right along the edge",-40,-1),(B2,GR,Q(c,1)+.8,"the longer way",-29,0)):
            u=cl((t-t0)/2.2); u>0 and k.part([(x+(0 if co is OR else 0),yy) for x,yy in map(XY,B)],u,co,11,1); u>0 and k.bead(*k.part([XY(z) for z in B],u,co,11,1),24,co)
        k.text("−40 points a game",192,150,80,OR,"i",ramp(t,Q(c,0)+5.2)); k.text("−29 points a game",1728,150,80,GR,"i",ramp(t,Q(c,1)+3.0),"r")
    n1=lesson("a9",1); W_=[round(n1["play"](e,f)[0]) for e,f in((0,False),(.5,False),(1,True))]; assert W_==[552,610,696],W_
    def try_(k,t,c):
        a=ramp(t,.3); X=lambda v:560+(v-400)/341*1100; TT=[Q(c,0)+2.6,Q(c,0)+4.2,Q(c,1)+1.6]
        for i,(v,nm,co) in enumerate(zip(W_,("never try","always try a lot","a lot, then less"),(BL,RD,GR))): y=230+i*210; q=ramp(t,TT[i]); k.text(nm,520,y+75,72,INK,"i",q,"r"); k.rect(560,y,(X(v)-560)*out((t-TT[i])/1.0),110,co,.92*q,10); k.text(str(v),X(v)-26,y+80,84,(.05,.055,.06),"s",ramp(t,TT[i]+.6),"r")
        x=X(741); k.line([(x,190),(x,800)],OR,5,a,[14,12]); k.text("whoever knew it all",x+20,880,54,OR,"i",a,"r"); k.text("coins won, of a thousand",560,140,56,MUT,"i",a)
    n4=lesson("a9",3); r_=rng(7); lin=n4["line"]; tt=1+8*np.sqrt(r_.random(700)); base=np.column_stack([tt*np.cos(tt),tt*np.sin(tt)])/9*1.5; ns=r_.normal(size=(700,2)); S_=n4["S"]
    x=S_[0]*r_.normal(size=(700,2)); TR=[x]
    for s,z in zip(S_,S_[1:]): x=x+(z/s-1)*(x-n4["clean"](x,s,.05)); TR.append(x)
    XX=lambda p:(960+p[0]*250,540-p[1]*250)
    def noise(k,t,c):
        T0=Q(c,0)+2.0; T1=Q(c,1)
        if t<T1: s=3*cl((t-T0)/(T1-T0-.3))**2.2; P=base+ns*s; co=mix(OR,(.55,.58,.62),cl(s/1.5))
        else: u=cl((t-T1-.6)/(c.d-T1-3.2))*59; i=min(58,int(u)); f=u-i; P=TR[i]*(1-f)+TR[i+1]*f; co=mix((.55,.58,.62),GR,cl((u-20)/32))
        for q in range(700): x,y=XX(P[q]); -20<x<1940 and -20<y<1100 and k.dot(x,y,6.5,co,.85*ramp(t,.4))
        k.text("strew noise",100,150,84,OR,"i",ramp(t,T0)*(1-ramp(t,T1-.2))); k.text("the way back",100,150,84,GR,"i",ramp(t,T1+.4))
    dat=n4["data"]; mk=n4["make"]; ex=keep("spiral13",lambda:(mk(260,1e-4),mk(260,.05))); 
    def copy(k,t,c):
        for j,(P,nm,pc,co,t0) in enumerate(((ex[0],"remembers perfectly",73,RD,Q(c,0)+1.6),(ex[1],"forgets a little",14,GR,Q(c,0)+4.8))):
            cx=500+j*920; f=lambda p:(cx+p[0]*245,470-p[1]*245); [k.ring(*f(p),8,MUT,2,.55*ramp(t,.4)) for p in dat]; a=ramp(t,t0-.4); d=np.sqrt(((P[:,None]-dat)**2).sum(2)).min(1)
            for q,p in enumerate(P): x,y=f(p); k.dot(x,y,6,RD if d[q]<.015 else GR,a*ramp(t,t0-.4+.004*q))
            k.text(nm,cx,890,68,INK,"i",a,"c"); k.text(f"{pc}% copies",cx,1000,96,co,"i",ramp(t,t0+1.0),"c")
        k.text("ring: a learned point",960,80,48,MUT,"i",ramp(t,.6),"c")
    return [S("cold",None,"edge",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("trying"),"edge",(1.07,1.11,0,0),(.0,.50),pre=5.2,post=0),S("cliff",cliff,gap=1.4,pre=1.0,post=3.4),S("two",two,gap=1.2,pre=1.0,post=3.0),S("try",try_,gap=1.0,pre=1.0,post=2.8),S("noise",noise,gap=1.2,pre=1.2,post=4.4),S("copy",copy,pre=1.2,post=3.2),S("close",closing("It learns what you reward.","So think well about what you reward.",230),"spiral",(1.0,1.07,0,0),lambda t:.14+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ speed
@film("speed",["Trips, steps and hands are counted by the programs of the lesson. Times on real machines differ.",SRC3,MU])
def _():
    n3=lesson("c10",3); fa=n3["faster"]; assert round(fa(1024,.05),1)==19.6 and n3["till"](True)==12507
    def store(k,x,y,s,a,lit=None,rows=8):
        for i in range(rows*8): f=lit(i) if lit else 0; k.rect(x+i%8*s,y+i//8*s,s-5,s-5,mix(DK,BL,f),a,6)
    def fetch(k,t,c):
        a=ramp(t,.3); T1=Q(c,1); store(k,1180,190,78,a,lambda i:.35); k.text("far away",1492,150,60,MUT,"i",a,"c"); k.rect(170,430,330,330,(.09,.10,.115),a,16); k.rect(170,430,330,330,MUT,a,16,4); k.text("calculates",335,400,60,INK,"i",a,"c"); [k.rect(100-0,470+i*70,70,14,(.80,.62,.30),a,3) for i in range(4)]
        if t<T1: u=((t-1.2)%3.4)/3.4; 
        if t<T1 and t>1.2:
            p=u*2; go=p<1; x=520+(1160-520)*(p if go else 2-p); k.line([(520,595),(1160,595)],MUT,3,.5,[10,14]); k.dot(x,595,16,INK if go else BL); 
            if not go: k.rect(x-34,561,68,68,BL,1,6)
        else:
            if t>=T1:
                u=cl((t-T1-.8)/2.6); k.line([(520,595),(1160,595)],MUT,3,.5,[10,14]); [k.rect(1180+j*78+(560-1180-j*78+j*66)*ez(u),190+3*78+(560-190-3*78)*ez(u),66,66,OR if j==2 else BL,1,6) for j in range(8)] if u<1 else [k.rect(560+j*66-0,560,60,66,OR if j==2 else BL,1,6) for j in range(8)]
        k.text("eight at once",820,760,84,OR,"i",ramp(t,T1+3.0),"c"); k.text("waiting…",335,860,60,RD,"i",ramp(t,2.4)*(1-ramp(t,T1+3.2)),"c")
    def rows(k,t,c):
        T0=Q(c,0)+.4; T1=Q(c,0)+(c.e[0]-Q(c,0))*.52; s=74
        for j,(x0,nm,co,t0) in enumerate(((180,"row by row",GR,T0),(1060,"column by column",RD,T1))):
            u=max(0,(t-t0)*(17 if j==0 else 10)); n=min(64,int(u)); have=set(); trips=0; ord_=[(q//8,q%8) for q in range(64)] if j==0 else [(q%8,q//8) for q in range(64)]
            for q in range(n):
                r,cx=ord_[q]; 
                if j==0: trips+=cx==0
                else: trips+=1
            for i in range(64):
                r,cx=divmod(i,8); d=ord_.index((r,cx))<n; near=(j==0 and n and r==ord_[n-1][0]) or (j==1 and n and r==ord_[n-1][0]); k.rect(x0+cx*s,230+r*s,s-6,s-6,co if d else mix(DK,BL,.55) if near else DK,ramp(t,.3),6)
            k.text(nm,x0,180,76,INK,"i",ramp(t,.4)); k.text(str(trips),x0+585,1000,170,co,"s",ramp(t,t0),"r"); k.text("trips",x0,985,66,INK,"i",ramp(t,t0))
        k.text("7 times as slow",960,90,72,RD,"i",ramp(t,Q(c,1)+1.2),"c")
    n2=lesson("c10",2); assert round(n2["A"]/n2["B"])==53
    def guess(k,t,c):
        a=ramp(t,.4); T1=Q(c,1); P=[("read",.9,BL),("clean",1.4,BL),("search",98.4,RD),("report",.2,BL)]; P=[("clean",1.4,BL),("search",98.4,RD),("report",.2,BL)]
        for i,(nm,v,co) in enumerate(P): y=230+i*180; g=out((t-T1-.1*i)/1.0); k.text(nm,470,y+70,80,INK,"i",a,"r"); k.rect(510,y,1240*.30*(1-g)*a+1240*v/100*g+3,100,mix(MUT,co,g),.92*a,8); k.text(("?" if g<.5 else f"{v}%"),(510+1240*v/100*g+24) if i!=1 else 640 if g<.5 else 1720,y+72,72,INK if i!=1 or g<.5 else (.05,.055,.06),"m",a,"l" if i!=1 else "r")
        u=ramp(t,T1+3.6); k.text("53 times as fast",510,890,120,GR,"i",u); k.text("the others: nothing gained",510,985,60,MUT,"i",ramp(t,c.e[1]-1.4))
    def hands_(k,t,c):
        T1=Q(c,1); g=ramp(t,T1-.2)
        if g<1:
            o=1-g; w=1180; al=.22
            for i in range(8): y=200+i*92; q=ramp(t,.4+.1*i)*o; hand(k,230,y+36,64,INK if i==0 else MUT,q); u=cl((t-1.2)/1.6); v=cl((t-Q(c,0)-3.6)/2.4); i==0 and k.rect(330,y,w*al*u,66,RD,q,6); k.rect(330+w*al,y,w*(1-al)*v*.9,66,BL,q,6); i and k.rect(330,y,w*al*u,66,MUT,.16*q,6)
            k.text("all others wait",330+30,1010,72,RD,"i",ramp(t,Q(c,0)+2.4)*o)
        if g>0:
            X=lambda h:220+math.log2(h)/10*1480; Y=lambda v:880-v/24*720; a=g; k.line([(220,880),(1720,880)],MUT,3,a); [k.text(f"{h:,}",X(h),945,46,MUT,"m",a,"c") for h in(1,4,16,64,256,1024)]; k.text("hands",1720,1015,50,MUT,"i",a,"r"); k.text("times as fast",220,120,56,INK,"i",a); H=np.logspace(0,10,160,base=2); u=cl((t-T1-.6)/2.4); m=max(2,int(160*u)); k.line([(X(h),Y(fa(h,.05))) for h in H[:m]],BL,9); k.line([(220,Y(20)),(1720,Y(20))],OR,4,ramp(t,T1+2.4),[14,12]); k.text("20",1750,Y(20)+22,84,OR,"s",ramp(t,T1+2.6)); u=cl((t-T1-5.4)/2.2); u>0 and k.line([(X(h),Y(fa(h,.05,.002))) for h in H[:max(2,int(160*u))]],RD,9); k.text("and they talk",X(180),Y(5.0),64,RD,"i",ramp(t,T1+7.0))
    def till(k,t,c):
        T=[Q(c,0)+f*(c.e[0]-Q(c,0)) for f in(.12,.32,.48,.66,.80)]; a=ramp(t,.4); k.rect(760,360,400,270,(.10,.115,.13),a,18); k.rect(760,360,400,270,OR,a,18,5); v="101" if t>T[3]+.6 else "100"; k.text(v,960,550,170,OR,"s",a,"c"); k.text("the till",960,320,64,INK,"i",a,"c")
        for j,x in enumerate((360,1560)):
            hand(k,x,300,150,BL if j==0 else GR,a); q=ramp(t,T[1]+.3*j); k.text("100" if t<T[2]+.2 else "101",x,620,150,INK,"s",q,"c"); k.text("+ 1",x,740,84,BL if j==0 else GR,"i",ramp(t,T[2]-.1),"c"); s=1 if j==0 else -1; k.arrow(760-20 if j==0 else 1180,440,x+s*150,440,MUT,6,q*(1-ramp(t,T[2])),26); k.arrow(x+s*150,560,740 if j==0 else 1180,560,BL if j==0 else GR,8,ramp(t,T[3]+.25*j),30)
        k.text("should be 102",960,760,84,RD,"i",ramp(t,T[4]),"c"); k.text("20,000 coins put in, 12,507 in the till",960,960,76,INK,"i",ramp(t,c.e[0]+.2),"c")
    return [S("cold",None,"wire",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("speed"),"wire",(1.07,1.11,0,0),(.0,.50),pre=5.2,post=0),S("fetch",fetch,gap=1.0,pre=1.0,post=2.8),S("rows",rows,gap=1.6,pre=1.0,post=2.8),S("guess",guess,gap=.9,pre=1.0,post=2.6),S("hands",hands_,gap=1.2,pre=1.2,post=3.0),S("till",till,pre=1.2,post=3.4),S("close",closing("First right. Then clear.","Then quick, and only where it counts.",230),"wireb",(1.0,1.07,0,0),lambda t:.16+.44*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ people
@film("people",["All pupils, answers, schools and teachers are simulated by the programs of the lesson.",SRC3,MU])
def _():
    r=rng(12); N=420; T_r=r.normal(size=N); E=r.normal(size=N); ln=-.4; XY=lambda a,b:(620+a*215,520-b*150)
    def cloud(k,t,s,a=1,col=1.):
        x0,y0=XY(ln,ln); k.line([(60,y0),(1180,y0)],INK,3,a*col,[14,12]); k.line([(x0,60),(x0,980)],INK,3,a*col*.6,[14,12]); bf=bp=0
        for i in range(N):
            b=T_r[i]+s*E[i]; x,y=XY(T_r[i],b); f=T_r[i]>=ln and b<ln; p=T_r[i]<ln and b>=ln; bf+=f; bp+=p; co=RD if f else OR if p else BL; k.dot(x,max(50,min(1000,y)),9 if (f or p) and col>.5 else 7,mix(BL,co,col),a*(1 if (f or p) else .75)*(ramp(t,.4+.0025*i)))
        return bf,bp
    def dots(k,t,c):
        T1=Q(c,1); g=ramp(t,T1); cloud(k,t,.9,1,g); k.text("what he can do",1180,1045,54,INK,"i",ramp(t,Q(c,0)+2.4),"r"); k.arrow(800,1030,860 if 0 else 860,1030,INK,4,0); k.c.save(); k.c.translate(66,300); k.c.rotate(-math.pi/2); k.text("what the test says",0,0,54,INK,"i",ramp(t,Q(c,0)+4.2),"c"); k.c.restore()
        k.text("fail, although",1290,640,76,RD,"i",ramp(t,T1+1.4)); k.text("they can do it",1290,720,76,RD,"i",ramp(t,T1+1.6)); k.text("pass, although",1290,330,76,OR,"i",ramp(t,T1+3.2)); k.text("they cannot",1290,410,76,OR,"i",ramp(t,T1+3.4))
    def more(k,t,c):
        u=ez((t-Q(c,0)-.4)/3.4); s=.9*(1-u)+.22*u; q=5*(.9/s)**2; cloud(k,9,s,1); k.text(f"{q:.0f}",1790,480,260,GR,"s",ramp(t,.6),"r"); k.text("questions",1790,570,72,INK,"i",ramp(t,.6),"r"); x0,y0=XY(ln,ln); k.ring(x0,y0,120,INK,5,ramp(t,Q(c,0)+5.0)); k.text("luck decides here",1790,860,76,INK,"i",ramp(t,Q(c,0)+5.4),"r")
    WQ=["I say please and thank you.","I let others speak.","I greet my teachers.","I hold the door open.","I wait for my turn."]
    def wrong(k,t,c):
        a=ramp(t,.4); g=ramp(t,Q(c,0)+4.4)
        for i,s in enumerate(WQ): y=170+i*150; q=ramp(t,.5+.25*i); k.rect(130,y,860,112,DK,q*.8,14); k.text(s,170,y+74,58,INK,"i",q); [k.ring(1080+j*70,y+56,22,MUT,3,q) for j in range(5)]; k.dot(1080+(4,4,3,4,4)[i]*70,y+56,17,BL,ramp(t,1.6+.2*i))
        k.text("and five more",170,970,52,MUT,"i",ramp(t,1.9)); k.text("fit together",1800,330,60,INK,"i",ramp(t,Q(c,0)+2.6),"r"); k.text("0.80",1800,490,190,GR,"s",ramp(t,Q(c,0)+2.8),"r"); k.text("fit the question",1800,700,60,INK,"i",g,"r"); k.text("0.25",1800,860,190,RD,"s",ramp(t,Q(c,0)+5.0),"r")
    n2=lesson("p6",2); sz,gn,g2=n2["size"],n2["gain"],n2["gain2"]; top=list(n2["top"](gn)); low=np.argsort(gn)[:30].tolist(); assert round(gn[top].mean(),2)==.44 and round(g2[top].mean(),2)==.32
    def schools(k,t,c):
        X=lambda v:200+(v-30)/370*1500; Y=lambda v:520-v*400; a=ramp(t,.3); u=ez((t-Q(c,1)-.4)/2.0); q1=ramp(t,Q(c,0)+3.4)*1; q2=ramp(t,Q(c,0)+6.0); k.line([(180,520),(1720,520)],MUT,3,a,[14,12]); k.text("small schools",200,1010,60,MUT,"i",a); k.text("large ones",1700,1010,60,MUT,"i",a,"r")
        for i in range(300): v=gn[i]*(1-u)+g2[i]*u; tp=i in top; lw=i in low; k.dot(X(sz[i]),max(50,min(960,Y(v))),6+sz[i]*.028,mix(BL,GR if tp else RD if lw else BL,q1 if tp else q2),ramp(t,.4+.004*i)*(1 if tp else 1-.6*u))
        k.text("top of the list",1720,130,76,GR,"i",q1,"r"); k.text("the bottom",1720,930,76,RD,"i",q2*(1-ramp(t,Q(c,1))),"r"); z=ramp(t,Q(c,1)+2.0); k.text("+0.44, a year later +0.32",1720,215,60,INK,"i",z,"r")
    n3=lesson("p6",3); ch,su,tk=n3["choose"],n3["subject"],n3["trick"]; HH=[(ch(w)) for w in np.linspace(0,1,41)]; TS=[.5*su(10-h)+tk(h) for h in HH]; KN=[su(10-h) for h in HH]; assert round(TS[-1],2)==4.11 and round(KN[-1],2)==1.22
    def money(k,t,c):
        X=lambda i:220+i/40*1300; Y=lambda v:880-v/4.6*720; a=ramp(t,.3); k.line([(220,880),(1540,880)],MUT,3,a); k.text("money for good results",220,955,56,MUT,"i",a); k.arrow(760,938,980,938,MUT,4,a,20); u=cl((t-Q(c,0)-1.2)/2.8); m=max(2,int(41*u)); k.line([(X(i),Y(TS[i])) for i in range(m)],GR,10); k.text("the test",1570,Y(TS[-1])+20,84,GR,"i",ramp(t,Q(c,0)+3.4)); u=cl((t-Q(c,1)-.2)/2.2); u>0 and k.line([(X(i),Y(KN[i])) for i in range(max(2,int(41*u)))],RD,10); k.text("what they",1570,Y(KN[-1])-22,72,RD,"i",ramp(t,Q(c,1)+1.4)); k.text("can do",1570,Y(KN[-1])+52,72,RD,"i",ramp(t,Q(c,1)+1.6))
    return [S("cold",None,"classroom",(1.0,1.07,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("people"),"classroom",(1.07,1.11,0,0),(.0,.55),pre=5.2,post=0),S("dots",dots,gap=1.0,pre=1.0,post=2.8),S("more",more,pre=1.0,post=2.8),S("wrong",wrong,pre=1.0,post=2.8),S("schools",schools,gap=1.2,pre=1.0,post=3.0),S("money",money,gap=.9,pre=1.0,post=3.0),S("close",closing("Measure, if it helps.","But never forget whom you are measuring.",230),"classroomb",(1.0,1.07,0,0),lambda t:.20+.42*ramp(t,.4,1.5),post=2.4)]
