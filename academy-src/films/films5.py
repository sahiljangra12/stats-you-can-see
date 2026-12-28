"""Pictures of the films shapes, downhill, science, doubt, project. Every number is calculated here, or is a number of the lesson."""
from films4 import *
def bcol(k,x,y0,w,h,c,a=1.,r=6): k.rect(x,y0-h,w,h,c,a,r)
def lesson_(i,n):
    import films2; a=films2.A_; films2.A_=R+"python/"
    try: return films2.lesson(i,n)
    finally: films2.A_=a
def paste(k,A,x,y,a=1.):
    """a coloured picture (BGRA, uint8)"""
    h,w=A.shape[:2]; k.sf.flush(); z=k.im[y:y+h,x:x+w]; z[:]=cv2.addWeighted(A,a,z,1-a,0) if a<.996 else A; k.sf.mark_dirty()
# ------------------------------------------------------------------ shapes
@film("shapes",["Horse kicks: L. von Bortkiewicz, Das Gesetz der kleinen Zahlen, 1898. Falling balls and growing amounts are simulated.",SRC3,MU])
def _():
    N=640; ROW=12; rg=rng(8); step=(rg.random((N,ROW))<.5).astype(int); pos=np.concatenate([np.zeros((N,1),int),step.cumsum(1)],1); end=pos[:,-1]; rank=np.array([(end[:i]==end[i]).sum() for i in range(N)])
    def add(k,t,c):
        x0,y0,dx,dy=960,150,58,33; a=ramp(t,.2); T1=c.d-1.5; [k.dot(x0+(j-i/2)*dx,y0+i*dy,4.2,MUT,a) for i in range(ROW) for j in range(i+1)]
        base=985; u_=3.1; rel=lambda i:.6+(T1-2.6)*((i/N)**.62); fall=1.7
        cnt=np.zeros(ROW+1,int)
        for i in range(N):
            q=(t-rel(i))/fall
            if q<0: break
            if q>=1: cnt[end[i]]+=1; continue
            s=q*(ROW+1); r=min(ROW,int(s)); f=s-r; xa=x0+(pos[i,r]-r/2)*dx; xb=x0+(pos[i,min(ROW,r+1)]-min(ROW,r+1)/2)*dx; h=-14*math.sin(math.pi*f) if r<ROW else 0; y=y0+r*dy+dy*f+h-10 if r<ROW else y0+ROW*dy+(base-cnt[end[i]]*u_-y0-ROW*dy)*f*f; k.bead(xa+(xb-xa)*ez(f),y,7.5,OR,a)
        for j in range(ROW+1): k.rect(x0+(j-ROW/2)*dx-24,base-cnt[j]*u_,48,cnt[j]*u_,OR if t<Q(c,2) else mix(OR,(1,.85,.5),.15),.92,4)
        k.line([(x0-7*dx,base),(x0+7*dx,base)],MUT,2.5,a); e=t-Q(c,1); 
        if e>0: y_=ramp(t,Q(c,1)+.3); p=[(x0,y0-14)]+[(x0+(i/2)*dx+10,y0+i*dy-10) for i in range(1,ROW+1)]; k.part(p,ez((t-Q(c,1)-.3)/2.2),RD,6,1-ramp(t,Q(c,2),.8)); k.rise("12 times to the right",1450,470,48,Q(c,1)+1.4,t,RD,"i",end=Q(c,2)); k.text("1 in 4,096",1450,545,60,INK,"s",ramp(t,Q(c,1)+2.4)*(1-ramp(t,Q(c,2),.6)))
        k.rise("Adding makes a bell.",1400,520,60,Q(c,2)+1.2,t,OR,"i")
    M=1400; z=rng(4).random((M,81))<.5; s0=rng(14).uniform(-.1,.1,(M,1)); lg=np.concatenate([s0,s0+np.where(z,np.log(1.1),np.log(.9)).cumsum(1)],1); X_=np.exp(lg)
    XV=lambda v:170+v*165; XL=lambda v:1010+v*300; nb_=58; yb=930
    def stack(xs,w,d,cap=99):
        """dots become columns"""
        c={}; o=np.zeros((len(xs),2))
        for i in np.argsort(xs): q=round(xs[i]/w); n=c.get(q,0); c[q]=n+1; o[i]=(q*w,yb-8-(n)*d)
        return o
    G_=[stack(XV(X_[:,s]),11,5.0) for s in range(81)]
    def multiply(k,t,c):
        k.head("Times 1.1 or times 0.9",.3,t); s=int(80*cl((t-1.2)/(c.e[0]+1.6-1.2))); a=ramp(t,.2); k.line([(XV(0),yb),(XV(10.2),yb)],MUT,2.5,a); [(k.line([(XV(v),yb),(XV(v),yb+9)],MUT,2,a),k.text(str(v),XV(v),yb+46,28,MUT,"m",a,"c")) for v in range(0,11,2)]
        P=G_[s]; big_=X_[:,s].argmax(); hot=ramp(t,Q(c,1)+1.6)
        for i,(x,y) in enumerate(P):
            if x<1900 and y>170: k.dot(x,y,4.4,OR if i!=big_ or hot<.05 else RD,a*.9)
        k.text(f"{s} steps",1880,230,54,INK,"s",ramp(t,1.0),"r"); md,mn=np.median(X_[:,s]),X_[:,s].mean(); v=ramp(t,Q(c,1)-.2); k.line([(XV(md),yb),(XV(md),215),(XV(1.8),285)],BL,4,v,[10,9]); k.text(f"half are below {md:.2f}",XV(1.9),300,46,BL,"i",v)
        mx=X_[:,80].max(); x=XV(min(10.3,mx)); k.text(f"the largest: {mx:.1f}",min(1870,x+30),700,56,RD,"i",ramp(t,Q(c,1)+2.0),"r"); k.arrow(min(1800,x-40),725,min(1850,x),yb-40,RD,5,ramp(t,Q(c,1)+2.2)) ; k.rise("Not a mistake.",1870,560,64,Q(c,2)+3.4,t,INK,"i",al="r")
    PL=stack(XL(np.log10(X_[:,80])),11,5.0)
    def log(k,t,c):
        u=ez((t-1.6)/3.4); a=ramp(t,.1); P=G_[80]*(1-u)+PL*u; k.head("The logarithm",Q(c,0)+.1,t); k.line([(150,yb),(1870,yb)],MUT,2.5,a)
        for v in range(0,11,2): k.text(str(v),XV(v),yb+46,28,MUT,"m",a*(1-ramp(t,1.6,.8)),"c")
        for v,s in((-1,"0.1"),(0,"1"),(1,"10")): k.text(s,XL(v),yb+46,28,MUT,"m",ramp(t,3.8),"c")
        for x,y in P:
            if x<1905: k.dot(x,max(150,y),4.4,mix(OR,BL,u),a*.9)
        m,s=np.log10(X_[:,80]).mean(),np.log10(X_[:,80]).std(); h=M*11/300/s/2.5066*5.0; k.part([(XL(m+q*s/12),yb-8-h*math.exp(-(q/12)**2/2)) for q in range(-40,41)],ez((t-4.6)/1.6),INK,5)
    from math import factorial,exp as ex
    sn=[109,65,22,3,1]; po=[200*ex(-.61)*.61**i/factorial(i) for i in range(5)]; assert [round(v,1) for v in po]==[108.7,66.3,20.2,4.1,.6] and sum(i*v for i,v in enumerate(sn))==122
    def kick(k,t,c):
        XB=lambda i:330+i*300; YB=lambda v:900-v*5.9; k.head("Horse kicks, 1875 to 1894",.4,t); a=ramp(t,.4); k.line([(200,900),(1700,900)],MUT,2.5,a)
        for i,v in enumerate(sn): g=out((t-Q(c,0)-3.2-.4*i)/.9); k.rect(XB(i)-85,900-v*5.9*g,170,v*5.9*g,BL,.9,8); k.text(str(v),XB(i)-50,YB(v)-22 if v<40 else YB(v)+62,54,INK if v<40 else (.04,.05,.07),"s",ramp(t,Q(c,0)+3.8+.4*i),"c"); k.text(f"{i} deaths" if i!=1 else "1 death",XB(i),950,34,MUT,"m",a,"c")
        for i,v in enumerate(po): q=ramp(t,Q(c,1)+2.4+.25*i,.6); k.ring(XB(i)+50,YB(v),17,OR,7,q)
        if t>Q(c,1)+3.4: k.part([(XB(i)+50,YB(v)) for i,v in enumerate(po)],ez((t-Q(c,1)-2.4)/1.8),OR,2.5,.7)
        k.text("rings: chance alone",1700,330,42,OR,"i",ramp(t,Q(c,1)+3.0),"r"); k.text("counted 109",1700,480,64,INK,"s",ramp(t,Q(c,2)+.6),"r"); k.text("expected 108.7",1700,560,64,OR,"s",ramp(t,Q(c,2)+3.0),"r")
    pf=1-(1-(1-sum(ex(-.61)*.61**i/factorial(i) for i in range(4))))**200; assert round(pf,2)==.51
    sd_=next(s for s in range(500) if (rng(s).poisson(.61,(20,200)).max(1)>=4).sum()==10); W20=rng(sd_).poisson(.61,(20,200))
    def four(k,t,c):
        u=ez((t-Q(c,1)+.2)/1.6); co=lambda n:((.20,.20,.21),(.33,.42,.48),(.46,.62,.72),(.85,.60,.25),RD)[min(4,n)]; one=np.array([4]+[3]*3+[2]*22+[1]*65+[0]*109); one=one[rng(2).permutation(200)]
        if u<1:
            for i,n in enumerate(one): x=310+i%20*66; y=190+i//20*76; hot=n==4; k.rect(x,y,56,64,co(n),(1-u)*ramp(t,.2+.004*i)*(1 if hot or t<Q(c,0)+1.4 else .45),8); k.text(str(n),x+28,y+46,36,INK if n else MUT,"s",(1-u)*(n>0)*ramp(t,.4),"c")
        if u>0:
            for j in range(20):
                X0=170+j%5*325; Y0=215+j//5*205; hit=W20[j].max()>=4; q=ramp(t,Q(c,1)+.8+.13*j,.4)
                if hit: k.rect(X0-14,Y0-14,300,178,RD,.20*q,14); k.rect(X0-14,Y0-14,300,178,RD,.9*q,14,3)
                for i,n in enumerate(W20[j]): k.rect(X0+i%20*13.7,Y0+i//20*15,11.5,12.5,co(n),u*(.95),2)
            k.head("Twenty armies, by chance alone",Q(c,1)+.3,t); k.rise("In 10 of 20 there is a “four”.",1770,150,56,Q(c,1)+3.9,t,RD,"i",al="r")
    return [S("cold",None,"board",(1.0,1.09,0,-14),(.05,.0),pre=1.4,post=1.3,gap=.9),S("title",T_("shapes"),"board",(1.09,1.13,0,0),(.0,.35),pre=5.0,post=0),S("add",add,gap=1.0,post=2.4),S("multiply",multiply,gap=1.0,post=1.8),S("log",log,gap=1.4,post=2.0),S("kick",kick,gap=1.0,post=1.8),S("four",four,gap=1.2,post=2.2),S("close",closing("Nobody knows the next one.","But chance has a shape.",400),"boardb",(1.0,1.08,0,0),lambda t:.10+.40*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ downhill
@film("downhill",["The landscapes are drawn from formulas, and every way is calculated by gradient descent. A million directions: program of the lesson.",SRC3,MU])
def _():
    H=lambda x,y:1.9-1.55*np.exp(-((x-1.25)**2/1.1+(y+.55)**2/.7))-.62*np.exp(-((x+1.7)**2/.8+(y-.75)**2/.8))+.10*(x*x*.35+y*y)+.05*np.sin(2.1*x+1)*np.cos(1.8*y); g=lambda p:np.array([(H(p[0]+1e-4,p[1])-H(p[0]-1e-4,p[1]))/2e-4,(H(p[0],p[1]+1e-4)-H(p[0],p[1]-1e-4))/2e-4])
    MW,MH=1300,812; sx=MW/6.4; PX=lambda x:MW/2+x*sx; PY=lambda y:MH/2-y*sx
    def mp():
        yy,xx=np.mgrid[0:MH,0:MW].astype(np.float64); h=H((xx-MW/2)/sx,(MH/2-yy)/sx); u=(h-h.min())/(h.max()-h.min()); gx,gy=np.gradient(h*70); sh=np.clip(.72+.28*(gx*.7+gy*.7)*1.6,.45,1.25); lo,hi=np.array([.16,.34,.47]),np.array([.72,.66,.55]); C=(lo+(hi-lo)*u[...,None]**1.05)*sh[...,None]*.62; L=h/.105; d=np.abs(L-np.round(L)); q=np.hypot(*np.gradient(L)); li=np.clip(1.4-d/np.maximum(q,1e-6),0,1)[...,None]; C=C*(1-.55*li)+np.array([.93,.90,.82])*.55*li; return np.dstack([(C[...,::-1]*255).clip(0,255).astype(np.uint8),np.zeros((MH,MW),np.uint8)])
    MAP=keep("hill5",mp); OX,OY=96,190
    P0=np.array([1.62,.45]); W_=[np.array([-1.0,1.55])]; W_=[np.array([.55,1.35])]
    for _ in range(46): W_.append(W_[-1]-.15*g(W_[-1]))
    def feel(k,t,c):
        z=2.05; cx,cy=PX(P0[0]),PY(P0[1]); w,h=int(MW/z),int(MH/z); x0,y0=int(cx-w/2),int(cy-h/2); A=_crop.setdefault("a",cv2.resize(MAP[y0:y0+h,x0:x0+w],(MW,MH),interpolation=cv2.INTER_CUBIC)); paste(k,A,OX,OY,ramp(t,.2)*.8); X=OX+MW/2; Y=OY+MH/2; G=g(P0); G_=G/np.hypot(*G)
        q1=pulse(t,Q(c,0)+1.4,Q(c,0)+5.2,.6); q2=pulse(t,Q(c,0)+7.0,Q(c,0)+10.4,.6); s1=ramp(t,Q(c,1)+.2,.8); L=235; e1=L*G[0]/np.hypot(*G); e2=-L*G[1]/np.hypot(*G)
        k.arrow(X,Y,X+150*q1+0*1,Y,INK,7,q1*(1-s1),30); k.arrow(X,Y,X,Y-150*q2,INK,7,q2*(1-s1),30)
        k.arrow(X,Y,X+e1*s1,Y,BL,9,s1,32); k.arrow(X+e1*s1*1,Y,X+e1,Y+e2*s1,BL,9,ramp(t,Q(c,1)+1.0,.8),32); u=ramp(t,Q(c,1)+2.6,1.0); k.arrow(X,Y,X+e1*u,Y+e2*u,RD,14,u,44); k.bead(X,Y,20,OR,ramp(t,.4))
        k.text("to the east",1450,360,40,MUT,"m",ramp(t,Q(c,0)+2.4)); k.text(f"{G[0]:+.2f}".replace("-","−"),1450,455,104,INK,"s",ramp(t,Q(c,0)+3.4)); k.text("to the north",1450,560,40,MUT,"m",ramp(t,Q(c,0)+7.6)); k.text(f"{G[1]:+.2f}".replace("-","−"),1450,655,104,INK,"s",ramp(t,Q(c,0)+8.6)); k.text("the gradient",1450,800,64,RD,"i",ramp(t,Q(c,1)+4.4)); k.text("steepest upward",1450,870,50,INK,"i",ramp(t,Q(c,2)+1.4))
    yy,xx=np.mgrid[0:MH//4,0:MW//4].astype(np.float32); _crop={}
    def down(k,t,c):
        n=cl((t-Q(c,0)-1.2)/(c.e[1]-.2-Q(c,0)-1.2))*46; i=min(45,int(n)); f=ez((n-i)/.62); p=W_[i]+(W_[i+1]-W_[i])*f; cx,cy=PX(p[0]),PY(p[1]); lift=ramp(t,c.e[1]+.5,2.0); m=np.exp(-(((xx*4-cx)**2+(yy*4-cy)**2)/(2*92.**2)))*(1-lift)+lift; m=np.maximum(m,.0); fogc=np.float32([.135,.122,.115]); A=cv2.resize(m,(MW,MH),interpolation=cv2.INTER_LINEAR)[...,None]; B=np.empty_like(MAP); B[...,:3]=np.clip(MAP[...,:3]*A+fogc*255*(1-A),0,255).astype(np.uint8); B[...,3]=0; paste(k,B,OX,OY,ramp(t,.2))
        k.line([(OX+PX(q[0]),OY+PY(q[1])) for q in W_[:i+1]]+[(OX+cx,OY+cy)],OR,5,.95); [k.dot(OX+PX(q[0]),OY+PY(q[1]),5,OR) for q in W_[:i+1]]; G=g(p); r=np.hypot(*G); 
        if r>.02: L=40+90*min(1,r); k.arrow(OX+cx,OY+cy,OX+cx-G[0]/r*L,OY+cy+G[1]/r*L,RD,8,1-lift,28)
        k.bead(OX+cx,OY+cy,16,INK); k.head("Against the arrow",Q(c,0)+.8,t); k.text("height",1450,420,40,MUT,"m",ramp(t,.6)); k.text(f"{H(*p):.2f}",1450,530,130,INK,"s",ramp(t,.6)); k.text(f"step {i if n<46 else 46}",1450,620,50,OR,"i",ramp(t,.6))
    def step(k,t,c):
        for j,(r_,s,co,t0,sp) in enumerate(((.012,"too short",BL,Q(c,1),.20),(.30,"right",GR,Q(c,0)+1.2,.55),(1.045,"too long",RD,Q(c,2),.62))):
            x0=340+j*620; X=lambda v:x0+v*225; Y=lambda v:860-v*v*360; a=ramp(t,.3+.2*j); k.line([(X(v/40),Y(v/40)) for v in range(-50,51)],MUT,5,a); n=max(0,(t-t0-.5)/sp); i=int(n); f=n-i; q=1-2*r_; v0=-.95 if j<2 else -.42; i=min(i,60); v=v0*q**i; w=v0*q**(i+1); e=ez(f/.75); vv=v+(w-v)*e; hop=(-90*math.sin(math.pi*min(1,f/.75))*min(1,abs(w-v)*1.1) if t>t0+.5 else 0)
            for b in range(max(0,i-9),i+1): u=v0*q**b; abs(u)<1.27 and k.dot(X(u),Y(u),6,co,.75*a*(t>t0))
            on=abs(vv)<1.32; ybl=Y(vv)+hop-16; on and k.bead(X(vv),ybl,17,co,a); k.text(s,x0,975,60,co,"i",ramp(t,t0+.4),"c")
        k.head("How long is a step?",Q(c,0)+1.6,t)
    F1=lambda x:.125*(x*x-4)**2+.42*x+1.1
    def two(k,t,c):
        X=lambda v:960-v*330 if 0 else 960+v*320; Y=lambda v:930-v*205; a=ramp(t,.2); pts=[(X(-3+i*.05),Y(F1(-3+i*.05))) for i in range(121)]; k.poly(pts+[(X(3),1040),(X(-3),1040)],(.10,.105,.115),a); k.line(pts,MUT,6,a); W2=[2.86]
        for _ in range(60): x=W2[-1]; W2.append(x-.055*(.5*x*(x*x-4)+.42))
        n=max(0,(t-.9)/.13); i=min(59,int(n)); x=W2[i]+(W2[i+1]-W2[i])*cl(n-i); k.bead(X(x),Y(F1(x))-22,22,OR,a); xm=W2[-1]; k.rise("“I have arrived.”",X(xm)+20,Y(F1(xm))+130-20,58,Q(c,0)+4.4,t,OR,"i",al="c"); r=np.roots([.5,0,-2,.42]).real.min(); assert F1(r)<F1(xm); q=ramp(t,Q(c,1)+.5); k.line([(X(r),Y(F1(r))-30),(X(r),Y(F1(xm)))],RD,5,q,[12,10]); k.line([(X(r)-90,Y(F1(xm))),(X(xm),Y(F1(xm)))],MUT,2.5,q*.8,[6,10]); k.text("deeper",X(r),Y(F1(r))+85,62,RD,"i",q,"c"); k.text("level ground",X(xm)+20,Y(F1(xm))-120,46,MUT,"i",pulse(t,Q(c,0)+2.2,Q(c,0)+4.4),"c")
    rm=rng(0); a_=rm.uniform(.5,1.5,1_000_000); p_=rm.normal(size=1_000_000); ER=[float((a_*p_**2).sum())]; g0=(2*a_*p_)[:400]
    for _ in range(12): p_-=.5*(2*a_*p_); ER.append(float((a_*p_**2).sum()))
    assert round(ER[0])==999408 and f"{ER[5]:.1f}"=="89.5"; del a_,p_
    def million(k,t,c):
        f_="  ".join; q=ez((t-Q(c,1)-2.6)/2.6); k.rise("height = error",W/2-60,330,92,Q(c,0)+2.2,t,OR,"i",al="r",end=Q(c,1)-.2); k.rise("directions = settings",W/2+60,330,92,Q(c,0)+3.8,t,BL,"i",end=Q(c,1)-.2)
        a=ramp(t,Q(c,1)-.1); out_=1-ramp(t,Q(c,2)-.3,.8); n=int(2+398*q**2.2); cols=20; k.text("arrow",120,190,54,RD,"i",a*out_)
        for i in range(n): e=1-min(1,n/90); s=mix((0,),(1,),0)[0]; big_=q<.02; z=84 if big_ else 27; x=430+i*330 if big_ else 150+i%cols*84; y=560 if big_ else 260+i//cols*36; k.text((f"{g0[i]:+.1f}" if abs(g0[i])>=.05 else "+0.1").replace("-","−"),x,y,z,INK if i<2 else (.72,.70,.66),"s" if big_ else "m",a*out_*(1 if big_ else min(1,(n-i)/20+.2)))
        k.text("… and 999,600 more",1880,1030,46,OR,"i",ramp(t,Q(c,1)+5.4)*out_,"r")
        b=ramp(t,Q(c,2)+.1); X=lambda i:300+i*115; Y=lambda v:900-math.log10(v)*105
        if b>0:
            k.line([(300,900),(1700,900)],MUT,2.5,b); [(k.line([(300,900-e*105),(1700,900-e*105)],LN,1.3,b*.5),k.text(["1","100","10,000","1,000,000"][e//2],275,910-e*105,30,MUT,"m",b,"r")) for e in(0,2,4,6)]; k.text("error",275,190,34,MUT,"m",b,"r"); P=[(X(i),Y(v)) for i,v in enumerate(ER) if v>=1]; e=k.part(P,ez((t-Q(c,2)-.6)/2.6),OR,8,b); k.bead(*e,15,OR,b); [k.text(str(i),X(i),950,30,MUT,"m",b,"c") for i in range(0,11,2)]; k.text("steps",1700,1000,34,MUT,"m",b,"r"); k.text("one million directions",1700,300,56,INK,"i",ramp(t,Q(c,2)+1.4),"r")
    return [S("cold",None,"fog_",(1.0,1.08,0,0),(.05,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("downhill"),"fog_",(1.08,1.12,0,0),(.0,.40),pre=5.2,post=0),S("feel",feel,gap=1.1,post=2.0),S("down",down,gap=1.0,post=3.4),S("step",step,gap=1.0,post=2.2),S("two",two,gap=1.0,post=2.0),S("million",million,gap=1.0,post=2.0),S("close",closing("You do not need to see the valley.","You need to feel the slope.",330),"fogb",(1.0,1.08,0,0),lambda t:.0+.18*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ science
YR=[1841,1842,1843,1844,1845,1846]; A1=[(3036,237),(3287,518),(3060,274),(3157,260),(3492,241),(4010,459)]; A2=[(2442,86),(2659,202),(2739,164),(2956,68),(3241,66),(3754,105)]
@film("science",["Births and deaths 1841 to 1846: Semmelweis’ table, as reprinted by Sinclair, 1909. The year 1848: Loudon, 2013.","The months before the washing: Stang, Standl and Poole, European Journal of Epidemiology, 2022.",SRC3,MU])
def _():
    r1=[d/b*100 for b,d in A1]; r2=[d/b*100 for b,d in A2]; t1=1989/20042*100; t2=691/17791*100; assert sum(d for _,d in A1)==1989 and sum(b for b,_ in A2)==17791 and round(100/t1)==10 and round(100/t2)==26 and round(45/3556*100,1)==1.3
    def door(k,x,y,w,h,c,a): r=w/2; k.c.new_path(); k.c.move_to(x,y+h); k.c.line_to(x,y+r); k.c.arc(x+r,y+r,r,math.pi,0); k.c.line_to(x+w,y+h); k.c.close_path(); k.col(c,.10*a); k.c.fill_preserve(); k.col(c,.9*a); k.c.set_line_width(5); k.c.stroke()
    def table(k,t,c):
        rg=rng(3); src=Q(c,0)
        for j,(x,co,n,s) in enumerate(((300,RD,10,"1 in 10"),(1080,BL,26,"1 in 26"))):
            a=ramp(t,.3+.2*j); door(k,x,170,540,760,co,a); L=n*(10 if j==0 else 4) if 0 else 104; cols=13; hot=set(range(5,104,n)) if j==0 else {9,31,60,87}
            for i in range(104): t0=src+.8+i*.045+(.02*j); q=ramp(t,t0,.5); X=x+52+i%cols*36.4; Y=460+i//cols*56; h=ramp(t,Q(c,1)+(.8 if j==0 else 4.6)+.1*(i%7)) if i in hot else 0; k.c.save(); fig(k,X,Y-(1-q)*60,30,mix((.62,.60,.56),co,h),a*q*(1 if h else .8)); k.c.restore()
            k.text(["First clinic","Second clinic"][j],x+270,300,50,INK,"i",a,"c"); k.text(s,x+270,398,96,co,"s",ramp(t,Q(c,1)+(2.4 if j==0 else 5.0)),"c")
    X=lambda y:300+(y-1841)*185; Y=lambda v:900-v*40
    def ax(k,a,last=1846): k.line([(260,900),(X(last)+40,900)],MUT,2.5,a); [k.text(str(y),X(y),948,32,MUT,"m",a,"c") for y in range(1841,last+1)]; [(k.line([(260,Y(v)),(X(last)+40,Y(v))],LN,1.3,a*.5),k.text(f"{v}%",240,Y(v)+10,30,MUT,"m",a,"r")) for v in(0,5,10,15)]
    def ideas(k,t,c):
        o=1-ramp(t,Q(c,2)-.3,.8); u=ramp(t,Q(c,1)-.2,.9); a=ramp(t,.2)*o*(1-u); ax(k,a); k.part([(X(y),Y(v)) for y,v in zip(YR,r1)],ez((t-.5)/1.6),RD,8,a); k.part([(X(y),Y(v)) for y,v in zip(YR,r2)],ez((t-.8)/1.6),BL,8,a); k.text("first",X(1846)+24,Y(r1[-1])+10,44,RD,"i",a*ramp(t,2)); k.text("second",X(1846)+24,Y(r2[-1])+10,44,BL,"i",a*ramp(t,2))
        k.rise("Bad air?",1870,260,76,Q(c,0)+.2,t,INK,"i",al="r",end=Q(c,1)-.3); s=ramp(t,Q(c,0)+3.6,.5)*(1-ramp(t,Q(c,1)-.3,.4)); w=k.wd("Bad air?",76,"i"); k.line([(1870-w,238),(1870-w+w*s,238)],RD,8,s)
        b=u*o; XB=lambda n:300+(n-2300)*.72; k.line([(300,900),(1560,900)],MUT,2.5,b); [k.text(f"{n:,}",XB(n),948,32,MUT,"m",b,"c") for n in(2500,3000,3500,4000)]; k.text("births in a year",1560,1000,34,MUT,"m",b,"r"); [(k.line([(300,Y(v)),(1560,Y(v))],LN,1.3,b*.5),k.text(f"{v}%",280,Y(v)+10,30,MUT,"m",b,"r")) for v in(0,5,10,15)]
        for i in range(6): k.bead(XB(A1[i][0]),Y(r1[i]),15,RD,b*ramp(t,Q(c,1)+.2+.1*i)); f=ramp(t,Q(c,1)+2.6); hot=i==5; k.bead(XB(A2[i][0]),Y(r2[i]),15+7*f*hot,BL,b*ramp(t,Q(c,1)+.4+.1*i))
        k.text("full, and not deadly",XB(3754),Y(r2[5])-48,44,BL,"i",b*ramp(t,Q(c,1)+2.8),"c"); k.rise("Too crowded?",1870,260,76,Q(c,1)+.1,t,INK,"i",al="r",end=Q(c,2)-.4); w=k.wd("Too crowded?",76,"i"); s=ramp(t,Q(c,1)+4.4,.5)*(1-ramp(t,Q(c,2)-.4,.4)); k.line([(1870-w,238),(1870-w+w*s,238)],RD,8,s)
        k.rise("If you were true,",W/2,470,120,Q(c,2)+3.4,t,INK,al="c"); k.rise("what would we have to see?",W/2,610,120,Q(c,2)+4.8,t,OR,"i",al="c")
    def wash(k,t,c):
        ax(k,1,1848); q=ramp(t,Q(c,0)+.2); k.rect(X(1847.37),180,X(1848.25)-X(1847.37),720,GR,.16*q,10); k.text("washing",X(1847.81),160,46,GR,"i",q,"c"); k.line([(X(y),Y(v)) for y,v in zip(YR,r1)],RD,8); k.line([(X(y),Y(v)) for y,v in zip(YR,r2)],BL,8); u=ez((t-Q(c,0)-4.4)/3.0); k.part([(X(1846),Y(r1[-1])),(X(1848),Y(1.27))],u,RD,8); k.part([(X(1846),Y(r2[-1])),(X(1848),Y(1.33))],u,BL,8); u>=1 and (k.dot(X(1848),Y(1.27),16,RD),k.ring(X(1848),Y(1.33),24,BL,5))
        k.text("11.4%",X(1846)-10,Y(r1[-1])-36,60,RD,"s",1,"c"); k.text("1.3%",X(1848)+44,Y(1.3)+18,96,RD,"s",ramp(t,Q(c,0)+7.4),"l"); k.text("first clinic",X(1843.1),Y(11.0),46,RD,"i",1); k.text("second clinic",X(1844),Y(3.9),46,BL,"i",1)
    def doubt(k,t,c):
        k.head("The first clinic",.3,t); B_=[("before",11.3,"1840 to October 1846"),("five months",4.9,"still without washing"),("1848",1.27,"with washing")]
        for i,(s,v,d) in enumerate(B_): a=ramp(t,[.5,Q(c,0)+2.8,.9][i]); x=170+i*330; h=v*52*out((t-[.5,Q(c,0)+2.8,.9][i])/.9); k.rect(x,890-h,220,h,RD if i!=1 else OR,.9*a,10); k.text(f"{v:.1f}%",x+110,890-h-24,64,INK,"s",a,"c"); k.text(d,x+110,940,28,MUT,"m",a,"c")
        q=ramp(t,Q(c,1)-.1); k.text("The second door",1240,150,72,BL,"s",q)
        for i,(v,d) in enumerate(((105/3754*100,"1846"),(1.33,"1848"))): x=1290+i*270; h=v*52*out((t-Q(c,1)-.3-.3*i)/.9); k.rect(x,890-h,200,h,BL,.9*q,10); k.text(f"{v:.1f}%",x+100,890-h-24,64,INK,"s",ramp(t,Q(c,1)+.8+.3*i),"c"); k.text(d,x+100,940,28,MUT,"m",q,"c")
        k.line([(130,890),(1130,890)],MUT,2.5); k.line([(1250,890),(1800,890)],MUT,2.5,q)
    return [S("cold",None,"doors",(1.0,1.08,0,0),(.08,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("science"),"doors",(1.08,1.12,0,0),(.0,.42),pre=5.4,post=0),S("table",table,gap=1.0,post=2.2),S("ideas",ideas,gap=1.1,post=2.2),S("hands",None,"basin",(1.0,1.10,0,0),(.0,.0),gap=1.2,post=1.8),S("wash",wash,gap=1.0,post=2.2),S("doubt",doubt,gap=1.1,post=2.0),S("close",closing("A good question","is one that the world can answer with no.",420),"doors",(1.12,1.02,0,0),lambda t:.20+.34*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ doubt
@film("doubt",["The law: S. Newcomb, American Journal of Mathematics, 1881. Populations 2022: the table countries_2022.csv of the lesson.","Invented numbers and heights are simulated.",SRC3,MU])
def _():
    ns=lesson_("t2",3); RL,MK=ns["real"],ns["made_up"]; EX=np.log10(1+1/np.arange(1,10))*218; assert RL.tolist()==[68,37,29,19,24,16,9,9,7] and round(EX[0])==66
    P=pd.read_csv(R+"python/countries_2022.csv").population.dropna().astype(int).tolist(); D_=[int(str(v)[0]) for v in P]; X=lambda d:300+(d-1)*165; yb=930; U=9.4
    def base(k,a,n=9): k.line([(200,yb),(1740,yb)],MUT,2.5,a); [k.text(str(d),X(d),yb+62,56,INK,"s",a,"c") for d in range(1,10)]
    def law(k,t0,t,a=1.,u=U):
        k.part([(X(i+1),yb-v*u) for i,v in enumerate(EX)],ez((t-t0)/1.8),OR,3,.8*a); [k.ring(X(i+1),yb-v*u,16,OR,7,a*ramp(t,t0+.18*i)) for i,v in enumerate(EX)]
    od=rng(5).permutation(218); rk=[0]*218; cc={}
    for i in od: rk[i]=cc.get(D_[i],0); cc[D_[i]]=rk[i]+1
    def world(k,t,c):
        base(k,ramp(t,.3)); t0=Q(c,0)+2.6; sp=(Q(c,1)-.2-t0)/218; r=rng(9); sh=0
        for n,i in enumerate(od):
            q=(t-t0-n*sp)/.8; x=X(D_[i]); y=yb-(rk[i]+.5)*U
            if q>=1: k.rect(x-52,y-U/2+.7,104,U-1.4,BL,.9,3)
            elif q>0: e=ez(q); xs=430+(n*347)%1060; s=f"{P[i]:,}"; k.text(s,xs+(x-xs)*e,230+(y-230)*e*e,46-16*e,INK,"s",min(1,q*4),"c")
        [k.text(str(RL[d-1]),X(d),yb-RL[d-1]*U-(26 if d==1 else 66),56,INK,"s",ramp(t,Q(c,1)+.2+.08*d),"c") for d in(1,9) if d==1 or t>Q(c,2)]; law(k,Q(c,1)+2.4,t); k.text("the law of 1881",X(3)+30,yb-EX[1]*U-20,50,OR,"i",ramp(t,Q(c,1)+3.4))
    def fake(k,t,c):
        a=ramp(t,.2); base(k,a); [k.rect(X(d+1)-52,yb-v*U*out((t-.5-.10*d)/.9),104,v*U*out((t-.5-.10*d)/.9),mix(BL,RD,ramp(t,Q(c,1)+.3)),.9,6) for d,v in enumerate(MK)]; law(k,Q(c,1)-.6,t); k.head("Invented",.4,t); k.rise("Caught.",1740,330,110,Q(c,1)+1.0,t,RD,"i",al="r")
    HT=[int(v) for v in rng(5).normal(170,9,218).round()]; 
    def alarm(k,t,c):
        u=3.35; a=ramp(t,.2); base(k,a); n1=sum(str(v)[0]=="1" for v in HT); assert n1>=216; g=out((t-.6)/1.6); k.rect(X(1)-52,yb-n1*u*g,104,n1*u*g,RD,.92,6); law(k,1.6,t,1,u); k.head("Heights in centimetres",.4,t); z=ramp(t,Q(c,1)+.2)
        for i in range(60): q=ramp(t,Q(c,1)+.4+.05*i,.5); s=str(HT[i]); x=700+i%10*108; y=330+i//10*78; w=k.wd("1",48); k.text("1",x,y,48,OR,"s",q); k.text(s[1:],x+w,y,48,INK,"s",q)
        k.rise("Look. Do not judge yet.",1740,815,64,Q(c,2)+1.2,t,INK,"i",al="r")
    ap=ns["after"]; assert round(ap(.4,20),2)==.93 and round(ap(.1,20),2)==.69
    def dose(k,t,c):
        o=1-ramp(t,Q(c,1)-.2,.8); r=rng(1); T_1=np.arange(1000)<300; pm=rng(12).permutation(1000)
        for j,(x,s,n,l,t0) in enumerate(((190,"believes everything",700,"false things believed",Q(c,0)+.2),(1030,"doubts everything",300,"true things missed",Q(c,0)+2.6))):
            a=ramp(t,.2+.2*j)*o; k.text(s,x,210,60,INK,"i",a)
            for i in range(1000): tr=pm[i]<300; bad=(not tr) if j==0 else tr; h=ramp(t,t0+.6+.0008*i,.5) if bad else 0; k.dot(x+i%40*17.6,260+i//40*20.5,6,mix((.36,.37,.38),RD if j==0 else BL,h),a)
            k.text(f"{n}",x,900,120,(RD,BL)[j],"s",a*ramp(t,t0+1.2)); k.text(l,x+230,900,42,MUT,"m",a*ramp(t,t0+1.4))
        b=ramp(t,Q(c,1)+.1); X0,Wd=760,900
        for i,(s,p) in enumerate((("The neighbour has a dog",.4),("A new drug works",.1),("A stone floats in the air",1e-6))):
            y=330+i*220; q=ez((t-Q(c,1)-2.6-.5*i)/1.4); v=ap(p,1+19*q) if q<1 else ap(p,20); a=ramp(t,Q(c,1)+.2+.25*i); k.text(s,700,y+36,50,INK,"s",a,"r"); k.rect(X0,y,Wd,48,LN,.5*a,10); k.rect(X0,y,max(3,Wd*v),48,OR,a,10); k.line([(X0+Wd*p,y-14),(X0+Wd*p,y+62)],BL,5,a); k.text(f"{v*100:.0f}%" if v>.005 else f"{v*100:.3f}%",X0+Wd+30,y+40,54,OR,"s",a)
        k.text("The same evidence for all three, 20 times as likely if true",X0,1000,34,MUT,"m",ramp(t,Q(c,1)+3.0))
    return [S("cold",None,"tables",(1.0,1.10,0,0),(.05,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("doubt"),"tables",(1.10,1.14,0,0),(.0,.35),pre=5.2,post=0),S("why",None,"tablesb",(1.0,1.09,0,0),(.0,.0),gap=1.0,post=1.8),S("world",world,gap=1.4,post=2.0,gaps={1:4.2}),S("fake",fake,gap=1.0,post=2.2),S("alarm",alarm,gap=1.0,post=2.2),S("dose",dose,gap=1.2,post=2.4),S("close",closing("Doubt the claim.","And then, doubt yourself.",420),"tablesb",(1.10,1.02,0,0),lambda t:.15+.45*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ project
@film("project",["The bakery is invented: 730 simulated days, the model learns from 550 and is judged on the 180 after them. Program of the lesson.",SRC3,MU])
def _():
    ns=lesson("d1",3); T_n=ns["t"]; CV=ns["clever"]; WK=ns["plain"]; MD=ns["model"]; AS=ns["asked"]; er=ns["earned"]; e1=np.abs(T_n-CV).mean(); e2=np.abs(T_n-WK).mean(); assert round(e1,1)==10.0 and round(e2,1)==13.7
    X=lambda i:225+i*37.5; Y=lambda v:900-v*4.0; off=1
    def ax(k,a,n=42): k.line([(200,900),(X(n)+10,900)],MUT,2.5,a); [(k.line([(200,Y(v)),(X(n)+10,Y(v))],LN,1.3,a*.5),k.text(str(v),180,Y(v)+10,30,MUT,"m",a,"r")) for v in(0,50,100,150)]
    wd=(np.arange(550,730))%7
    def days(k,t,c):
        ax(k,ramp(t,.2)); k.text("loaves asked for",200,250,36,MUT,"m",ramp(t,.4))
        for i in range(42): g=out((t-.5-.05*i)/.7); s=wd[i]; hot=ramp(t,Q(c,0)+2.0) if s==5 else ramp(t,Q(c,0)+3.6) if s==6 else 0; k.rect(X(i)+3,900-T_n[i]*4*g,31.5,T_n[i]*4*g,mix(BL,OR if s==5 else (.35,.42,.47),hot),.9,5)
        k.part([(X(i)+20,Y(CV[i])) for i in range(42)],ez((t-Q(c,0)-5.0)/2.6),INK,5); k.text("Saturdays",X(5)-20,190,46,OR,"i",ramp(t,Q(c,0)+2.0)); 
        k.text("model 10.0",1890,140,60,INK,"s",ramp(t,Q(c,1)+.4),"r"); k.text("as a week ago 13.7",1890,215,60,MUT,"s",ramp(t,Q(c,1)+4.0),"r")
    def loaf(k,x,y,s,c,a): k.c.save(); k.c.translate(x,y); k.c.scale(s,s*.56); k.c.new_path(); k.c.arc(0,0,60,math.pi,0); k.c.arc(40,0,20,0,math.pi/2); k.c.arc(-40,0,20,math.pi/2,math.pi); k.c.close_path(); k.col(c,a); k.c.fill(); k.c.restore(); [k.line([(x-30*s+q*28*s,y-22*s),(x-20*s+q*28*s,y-6*s)],(.12,.07,.03),4*s,a*.55) for q in(0,1,2)]
    BR=(.80,.50,.20)
    def decide(k,t,c):
        k.rise("What the model says?",W/2,190,84,Q(c,0),t,INK,"s",al="c",end=Q(c,1)-.1); s=ramp(t,Q(c,0)+2.0,.5)*(1-ramp(t,Q(c,1)-.1,.4)); w=k.wd("What the model says?",84); k.line([(W/2-w/2,166),(W/2-w/2+w*s,166)],RD,9,s)
        a=ramp(t,Q(c,1)-.1); b=ramp(t,Q(c,1)+2.4); k.text("one too many",500,290,64,MUT,"i",a,"c"); loaf(k,500,450,1.7,BR,a); k.text("costs 1",500,575,84,INK,"s",ramp(t,Q(c,1)+.9),"c"); h=90*out((t-Q(c,1)-1)/.8); k.rect(400,890-h,200,h,BL,.9*a,8)
        k.text("one too few",1420,290,64,MUT,"i",b,"c"); loaf(k,1420,450,1.7,(.22,.21,.20),b); k.text("costs 3",1420,575,84,RD,"s",ramp(t,Q(c,1)+3.4),"c"); h=270*out((t-Q(c,1)-3.4)/.9); k.rect(1320,890-h,200,h,RD,.9*b,8); k.line([(300,892),(1620,892)],MUT,2.5,a)
        k.rise("Not the most accurate number.",W/2,1000,72,Q(c,2)+2.6,t,OR,"i",al="c")
    x_=np.arange(-15,36); E_=[er(CV+v,T_n) for v in x_]; assert round(E_[15],1)==331.5 and round(E_[23],1)==334.2; XE=lambda v:960+v*22; YE=lambda v:900-(v-312)*28
    def eight(k,t,c):
        k.head("Money per day",.3,t); k.line([(600,900),(1760,900)],MUT,2.5,ramp(t,.3)); [k.text(f"{v:+d}".replace("-","−") if v else "forecast",XE(v),952,32,MUT,"m",ramp(t,.4),"c") for v in(-10,0,10,20,30)]; k.part([(XE(v),YE(e)) for v,e in zip(x_,E_) if e>312],ez((t-.5)/1.5),BL,7); u=ez((t-Q(c,0)-.2)/2.4)*8; e=float(np.interp(u,x_,E_)); a=ramp(t,.9); k.line([(XE(u),900),(XE(u),YE(e))],OR,3,a,[8,9]); k.bead(XE(u),YE(e),20,OR,a); k.text(f"+{u:.0f}",420,430,170,OR,"s",a,"c"); k.text("loaves",420,490,40,MUT,"m",a,"c"); k.text(f"{e:.1f}",420,680,130,INK,"s",a,"c"); k.text("a day",420,740,40,MUT,"m",a,"c")
    lt=ns["late"]; LV=er(lt,T_n); BT=max(er(CV+v,T_n) for v in(7.8,8)); assert round(LV,1)==305.2
    def late(k,t,c):
        k.line([(300,330),(1620,330)],MUT,5,ramp(t,.2)); XC=lambda h:300+(h-3)*330; [(k.line([(XC(h),310),(XC(h),350)],MUT,4,ramp(t,.3)),k.text(f"{h}:00",XC(h),410,44,MUT,"m",ramp(t,.3),"c")) for h in range(3,8)]; a=ramp(t,Q(c,0)+2.0); k.dot(XC(6),330,20,RD,ramp(t,Q(c,0)+1.0)); k.text("the forecast",XC(6),270,56,RD,"i",ramp(t,Q(c,0)+1.0),"c"); k.dot(XC(4),330,20,OR,ramp(t,Q(c,0)+3.2)); k.text("the dough",XC(4),270,56,OR,"i",ramp(t,Q(c,0)+3.2),"c")
        for i,(s,v,co,t0) in enumerate((("in time",334.2,OR,.6),("two hours late",305.2,RD,Q(c,1)+.2),("without any model",305.2,MUT,Q(c,1)+1.4))): q=ramp(t,t0); y=530+i*150; w=(v-250)*11*out((t-t0)/1.0); k.text(s,640,y+52,52,INK,"s",q,"r"); k.rect(680,y,w,72,co,.9*q,10); k.text(f"{v:.1f}",680+w+24,y+54,60,INK,"s",q)
        k.text("money per day, the bars begin at 250",680,1000,28,MUT,"m",ramp(t,.8))
    MV=T_n*.7
    def shop(k,t,c):
        ax(k,1); m=(t-Q(c,0)-1.6)/3.0; sw=lambda i:ramp(t,Q(c,0)+1.6+.03*(i-14),.8) if i>=14 else 0; look_=Q(c,1)+4.8
        for i in range(42):
            d=T_n[i]*(1-.3*sw(i)); fix=ramp(t,look_+.2+.03*(i-28),.6) if i>=28 else 0; b=(CV[i]+8)*(1-.3*fix); s_=min(b,d); k.rect(X(i)+3,Y(s_),31.5,s_*4,BL,.9,4); b>d and k.rect(X(i)+3,Y(b),31.5,(b-d)*4,RD,.75*(ramp(t,Q(c,0)+2.5) if i>=14 else .35),4)
        q=ramp(t,Q(c,0)+.8); k.line([(X(14),170),(X(14),900)],OR,4,q,[12,10]); k.text("the new shop",X(14)+16,210,54,OR,"i",q); q=ramp(t,look_); k.line([(X(28),170),(X(28),900)],GR,4,q,[12,10]); k.text("somebody looks",X(28)+16,210,54,GR,"i",q); k.text("red: baked for nobody",200,1000,40,RD,"i",ramp(t,Q(c,1)+.8))
    return [S("cold",None,"bread",(1.0,1.08,0,0),(.05,.0),pre=1.6,post=1.4,gap=1.0),S("title",T_("project"),"bread",(1.08,1.12,0,0),(.0,.42),pre=5.0,post=0),S("days",days,gap=1.0,post=2.0),S("decide",decide,gap=1.0,post=2.0),S("eight",eight,gap=1.0,pre=2.4,post=2.4),S("late",late,gap=1.0,post=2.2),S("shop",shop,gap=1.0,post=2.4),S("close",closing("Do not begin with the data.","Begin with four in the morning.",380),"breadb",(1.0,1.08,0,0),lambda t:.10+.42*ramp(t,.4,1.5),post=2.4)]
