"""Pictures of the films regression, production. Every number is calculated here, or is a number of the lesson."""
from films16 import *
from films16 import lesson as _l16
def lesson(i,n):
    """as in films15, with the files of the older episodes 26 and 28"""
    a=films2.A_; w=tempfile.mkdtemp(); [os.symlink(p,w+"/"+p.name) for p in [*pathlib.Path(a).iterdir(),*[pathlib.Path(R)/q for q in("episode-1/diamonds.csv","episode-26/orings.csv","episode-28/fish.csv")]]]; films2.A_=w+"/"
    try: return films2.lesson(i,n)
    finally: films2.A_=a
# ------------------------------------------------------------------ regression
@film("regression",["Shuttle: 23 flights before January 1986, after Dalal and others 1989. Nets: Bailey and others 2009. The cart is invented.",SRC3,MU])
def _():
    n=lesson("s8",3); sg=lambda e:1/(1+np.exp(-e)); lg=math.log; b1=(lg(.85/.15)-lg(.35/.65))/10; yn=lambda t_:sg(lg(.35/.65)+b1*(t_-20)); cn=lambda t_:20*4**((t_-20)/10); assert round(cn(15),6)==10
    def bend(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ramp(t,T1-.3); o=1-g; be=ez((t-T0-L*.60)/2.0)
        if o>.004:
            for i,(nm,f0,f1,t0) in enumerate((("how much?",lambda x:.18+.62*x,lambda x:.18+.62*x,.0),("yes or no?",lambda x:-.12+1.24*x,lambda x:float(sg(9*(x-.5))),.09),("how many?",lambda x:-.18+1.05*x,lambda x:.05*math.exp(2.95*x),.17))):
                x0=150+i*560; a=ramp(t,T0+L*t0)*o; k.text(nm,x0+240,200,76,INK,"i",a,"c"); y=lambda v:770-v*460; k.line([(x0,y(0)),(x0+480,y(0))],MUT,3,a); i==1 and k.line([(x0,y(1)),(x0+480,y(1))],LN,3,a,[12,10]); li=ramp(t,T0+L*.34)*o; P=[(x0+480*u,y(f0(u)*(1-be)+f1(u)*be)) for u in np.linspace(0,1,70)]; k.line([(x0+480*u,y(f0(u))) for u in(0,1)],MUT,3,li*be*.7,[10,10]); k.line(P,(BL,OR,GR)[i],10,li)
            k.text("the same straight line inside",960,1000,72,MUT,"i",ramp(t,T0+L*.40)*o*(1-be),"c"); k.text("only the last step bends it",960,1000,72,INK,"i",be*o,"c")
        if g>.004:
            X=lambda v:330+(v-12)*62; Y=lambda v:800-v*6.6; k.line([(300,Y(0)),(1640,Y(0))],MUT,3,g); [k.text(f"{v}°",X(v),1000,56,MUT,"m",g,"c") for v in(15,20,25,30)]; k.line([(X(v),Y(-20+6*(v-13.33)-0)) for v in(13.4,30.5)],RD,6,g*.8,[18,14]) if 0 else k.line([(X(v),Y(20+6*(v-20))) for v in(13.6,31.5)],RD,6,g*.8,[18,14]); k.line([(X(v),Y(cn(v))) for v in np.linspace(12,31,90)],GR,11,g); [k.bead(X(v),Y(q),22,INK,g) for v,q in((20,20),(30,80))]
            q=ramp(t,T1+.9); k.bead(X(15),Y(10),24,GR,q); k.text("10",X(15)-30,Y(10)-50,170,GR,"s",q,"r"); k.ring(X(15),Y(-10),20,RD,6,g); k.text("−10",X(15)+44,Y(-10)+34,96,RD,"s",g); k.text("customers",1640,170,64,MUT,"i",g,"r")
    d=n["rings"]; X_=lambda v:260+(v-28)*27.5; Y_=lambda p:850-p*4.0; TT=np.linspace(28,83,140); XX=np.column_stack([np.ones(140),TT]); EE=XX@n["bent"]; HS=1.96*np.sqrt(np.einsum("ij,jk,ik->i",XX,n["V"],XX)); ST=100*(XX@n["straight"]); assert len(d)==23 and d.damage.sum()==7 and d.temp_f.min()==53 and round(float(100*(np.array([1,31])@n["straight"])))==175
    JT=[(sum((d.temp_f.values[:i]==v)&(d.damage.values[:i]==y_))) for i,(v,y_) in enumerate(zip(d.temp_f,d.damage))]
    def rings(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; M=c.e[1]-T1; a=ramp(t,.3); k.line([(230,Y_(0)),(1770,Y_(0))],MUT,3,a); k.line([(230,Y_(100)),(1770,Y_(100))],LN,3,a,[12,10]); k.text("100%",205,Y_(100)+14,44,MUT,"m",a,"r"); k.text("0%",205,Y_(0)+14,44,MUT,"m",a,"r"); [k.text(f"{v} °F",X_(v),1005,48,MUT,"m",a,"c") for v in(53,65,80)]
        h=ramp(t,T1+M*.62); hb=ramp(t,T1+M*.40)
        P=[(X_(v),Y_(100*float(sg(q)))) for v,q in zip(TT,EE+HS)]+[(X_(v),Y_(100*float(sg(q)))) for v,q in zip(TT[::-1],(EE-HS)[::-1])]; h>.004 and k.poly(P,BL,.24*h)
        for i,(v,y_) in enumerate(zip(d.temp_f,d.damage)): q=ramp(t,.5+.05*i if not y_ else T0+L*.30+.12*i); k.bead(X_(v)+0,Y_(100*y_)-JT[i]*27+(0 if y_ else 0),13,RD if y_ else GR,q)
        z=ramp(t,T0+L*.82); k.line([(X_(31),120),(X_(31),Y_(0))],OR,6,z,[16,12]); k.text("31 °F",X_(31),1005,60,OR,"b",z,"c")
        u=cl((t-T1-.3)/1.6); w=[(X_(v),Y_(p)) for v,p in zip(TT,ST)][::-1]; u>0 and k.part(w,u,RD,7); k.text("175%",X_(31)+130,Y_(ST[int(np.argmin(abs(TT-31)))])+14,120,RD,"s",ramp(t,T1+1.8)); u2=cl((t-T1-M*.40)/1.4); u2>0 and k.part([(X_(v),Y_(100*float(sg(q)))) for v,q in zip(TT,EE)][::-1],u2,BL,11)
        k.text("damaged",1770,Y_(100)-120,60,RD,"i",ramp(t,T0+L*.30)*(1-ramp(t,T1)),"r"); k.text("from 48% upwards",X_(31)+30,Y_(13),76,BL,"i",ramp(t,T1+M*.72))
    F_=n["fish"]; ZN=[]
    for lo,hi in((800,1600),(1600,2500),(2500,9999)): _,f,ph,tr,ca=n["change"](F_[(F_.depth_m>=lo)&(F_.depth_m<hi)]); ZN.append((f,tr,ca))
    assert [round((1-z[0])*100) for z in ZN]==[44,57,-9] and [round(float(v),2) for v in ZN[2][1]]==[1.02,1.17] and [round(float(v),2) for v in ZN[2][2]]==[.73,1.64]
    def fishes(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; M=c.e[1]-T1; X=lambda v:1240+math.log2(v)*360; r_=rng(4)
        for j,(nm,co) in enumerate((("where the boats fish",(.10,.24,.33)),("the zone below",(.065,.165,.245)),("the deepest zone",(.04,.10,.16)))):
            y=110+j*290; a=ramp(t,.3+.2*j); k.rect(130,y,1660,270,co,a,14); k.text(nm,170,y+74,64,INK,"i",a)
            f,tr,ca=ZN[j]; q=ramp(t,(T0+L*.44,T0+L*.76,T1+M*.16)[j]); s=round((f-1)*100)
            k.text(f"{'−' if s<0 else '+'}{abs(s)}%",170,y+220,130,(RD if j<2 else GR) if t<T1+M*.60 or j<2 else mix(GR,MUT,ramp(t,T1+M*.60)),"s",q)
            if j<2: k.line([(X(ca[0]),y+150),(X(ca[1]),y+150)],RD,14,q); k.bead(X(f),y+150,20,INK,q)
            else: q2=ez((t-T1-M*.58)/1.6); lo_,hi_=[float(tr[i]+(ca[i]-tr[i])*q2) for i in(0,1)]; k.line([(X(lo_),y+150),(X(hi_),y+150)],mix(GR,OR,q2),14,q); k.bead(X(f),y+150,20,INK,q); k.text("we do not know",1750,y+236,72,OR,"i",ramp(t,c.e[1]-1.3),"r")
        g=ramp(t,.9); k.line([(X(1),100),(X(1),970)],INK,4,g,[16,12]); k.text("as many as before",X(1),1040,56,INK,"i",g,"c")
    return [S("cold",None,"cart",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=1.8),S("title",T_("regression"),"cart",(1.08,1.12,0,0),(.0,.60),pre=5.2,post=0),S("bend",bend,gap=1.0,pre=1.0,post=2.8),S("rings",rings,gap=1.2,pre=1.0,post=3.0),S("fish",fishes,gap=1.2,pre=1.0,post=3.2),S("close",closing("The line may be straight.","The answer has to be possible.",850),"net",(1.0,1.07,0,0),lambda t:.16+.42*ramp(t,.4,1.5),post=2.4)]
# ------------------------------------------------------------------ production
@film("production",["The app, the bridge, the clock and the island are simulated by the programs of the lesson.",SRC3,MU])
def _():
    n=lesson("e10",1); L_,C_=n["L"],n["C"]; i0=next(i for i in range(200) if L_.crowd[i]!=C_.crowd[i] and L_.km[i]>4 and L_.orders[i]>C_.orders[i]+12); RW=[("distance",f"{L_.km[i0]:.1f}",f"{C_.km[i0]:.1f}"),("clock",f"{n['hour'][i0]}:00",f"{n['hour'][i0]-1}:00"),("orders this hour",str(int(L_.orders[i0])),str(int(C_.orders[i0])))]; EQ=[("rain",np.isclose(L_.rain,C_.rain)),("clock",np.isclose(L_.crowd,C_.crowd)),("orders",np.isclose(L_.orders,C_.orders)),("distance",np.isclose(L_.km,C_.km))]; assert [round(q.mean()*100) for _,q in EQ]==[100,66,6,0]
    def kitchens(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ramp(t,T1-.3); o=1-g
        if o>.004:
            for s,(x,nm,v,co,t0) in enumerate(((470,"in the laboratory","2.0",GR,T0+L*.08),(1350,"at the counter","9.7",RD,T0+L*.26))):
                a=ramp(t,.3+.2*s)*o; k.text(nm,x,170,72,INK,"i",a,"c"); k.rect(x-290,215,580,520,(.10,.115,.135),a,20)
                for j,(q,u,w) in enumerate(RW): y=330+j*160; h=ramp(t,(T0+L*.58,T0+L*.70,T0+L*.84)[j])*o; k.text((u,w)[s],x,y+30,104,mix(INK,RD,h*s) if s else INK,"s",a,"c")
                k.text(v,x,930,200,co,"s",ramp(t,t0)*o,"c"); k.text("minutes off",x,1010,56,MUT,"i",ramp(t,t0)*o,"c")
            for j,(q,*_) in enumerate(RW): k.text(q,910,350+j*160,46,MUT,"i",ramp(t,.8)*o,"c")
        if g>.004:
            for j,(nm,q) in enumerate(EQ):
                x0=150+j*420; k.text(nm,x0+170,190,68,INK,"i",g,"c")
                for i in range(200): z=ramp(t,T1+.3+.008*i,.3); k.rect(x0+i%14*24.6,240+i//14*36,19,28,mix((.2,.23,.27),GR if q[i] else RD,z),g,4)
                k.text(f"{q.mean():.0%}",x0+170,900,120,GR if q.mean()>.9 else OR if q.mean()>.5 else RD,"s",ramp(t,T1+2.2+.2*j),"c")
            k.text("equal in both kitchens",960,1010,68,MUT,"i",ramp(t,T1+1.4),"c")
    n2=lesson("e10",2); Y0,_,_=n2["year"](lambda w,o,s:False); YW,tw,_=n2["year"](lambda w,o,s:True); YG,tg,s0=n2["year"](lambda w,o,s:o>1.25*s,True); assert (round(float(Y0[-1]),1),tw,tg,round(float(YW.mean()),1),round(float(YG.mean()),1))==(13.2,52,10,3.3,2.5)
    X=lambda w:220+w*29.5; Y=lambda v:880-v*52
    def base(k,a): k.line([(200,Y(0)),(1760,Y(0))],MUT,3,a); k.line([(200,Y(s0)),(1760,Y(s0))],LN,3,a,[12,10]); [k.text(str(v),180,Y(v)+16,46,MUT,"m",a,"r") for v in(0,5,10)]; k.text("minutes off",200,110,58,MUT,"i",a); k.text("52 weeks",1760,960,54,MUT,"i",a,"r")
    def year(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; M=c.e[1]-T1; base(k,ramp(t,.3)); g=ramp(t,T1); u=cl((t-T0-.4)/(L-1.2)); P=[(X(w),Y(v)) for w,v in enumerate(Y0)]; q=ramp(u*51,30,.8); k.rect(X(30)-12,150,24,Y(0)-150,OR,.35*q*(1-.6*g)); k.text("the bridge",X(30)-30,210,60,OR,"i",q*(1-g),"r"); u>0 and k.part(P,u,RD,10,1-.72*g); k.text("13",1770,Y(13.2)-30,150,RD,"s",ramp(t,c.e[0]-1.0)*(1-g),"r")
        v=cl((t-T1-M*.22)/(M*.72)); PW=[(X(w),Y(q_)) for w,q_ in enumerate(YW)]; v>0 and k.part(PW,v,OR,10); z=ramp(v*51,40.5,.8); k.rect(X(41)-12,150,24,Y(0)-150,RD,.35*z); k.text("the clock",X(41)-30,200,66,RD,"i",z,"r"); k.text("every week",230,Y(3.4),66,OR,"i",ramp(t,T1+M*.26))
    def gate(k,t,c):
        T0=Q(c,0); L=c.e[0]-T0; a=ramp(t,.3); base(k,a); k.line([(X(w),Y(v)) for w,v in enumerate(YW)],OR,7,.40*a); u=cl((t-T0-.3)/(L*.46)); u>0 and k.part([(X(w),Y(v)) for w,v in enumerate(YG)],u,BL,11); 
        for j,(nm,nn,m_,co,t0) in enumerate((("every week","52",YW.mean(),OR,T0+L*.70),("tested first","10",YG.mean(),BL,T0+L*.60))): y=275+(1-j)*150; q=ramp(t,t0); k.text(nm,240,y,72,co,"i",q); k.text(nn,760,y+6,120,co,"s",q,"r"); k.text(f"{m_:.1f} min",860,y+4,96,co,"s",ramp(t,c.e[0]-1.3))
        k.text("new models",760,155,44,MUT,"i",ramp(t,T0+L*.60),"r"); k.text("on average",860,155,44,MUT,"i",ramp(t,c.e[0]-1.3))
    def canary(k,t,c):
        T0,T1=Q(c,0),Q(c,1); L=c.e[0]-T0; g=ez((t-T1-.8)/1.6); r_=rng(5); od=r_.permutation(967); kp=[413,560]; t0=T0+L*.34
        for i in range(967):
            x,y=180+i%47*27.2,190+i//47*33; q=ramp(t,t0+.0026*od[i],.3); al=1 if i in kp else 1-g; k.dot(x,y,11,RD,q*al); g>0 and i not in kp and k.dot(x,y,3.5,(.28,.31,.36),g)
        k.text("the new one for all",180,130,68,INK,"i",ramp(t,T0+L*.32)*(1-g)); k.text("one in twenty first",180,130,68,GR,"i",g); k.text("967",1790,500,230,RD,"s",ramp(t,T0+L*.56)*(1-g),"r"); k.text("2",1790,500,300,GR,"s",ramp(t,c.e[1]-.7),"r"); k.text("angry people",1790,590,60,INK,"i",ramp(t,T0+L*.56),"r"); k.text("nobody left to compare with",180,1010,72,MUT,"i",ramp(t,c.e[0]-1.4)*(1-g)); k.text("and nineteen in twenty to compare with",180,1010,72,GR,"i",ramp(t,T1+2.2))
    return [S("cold",None,"party",(1.0,1.08,0,0),(.0,.0),pre=1.6,post=2.0),S("title",T_("production"),"party",(1.08,1.12,0,0),(.0,.66),pre=5.2,post=0),S("kitchens",kitchens,gap=1.2,pre=1.0,post=3.0),S("year",year,gap=1.0,pre=1.0,post=2.8),S("gate",gate,pre=1.0,post=3.0),S("canary",canary,gap=1.2,pre=1.0,post=2.8),S("close",closing("A model is not a statue.","It is a garden.",230),"garden",(1.0,1.08,0,0),lambda t:.10+.36*ramp(t,.4,1.5),post=3.0)]
