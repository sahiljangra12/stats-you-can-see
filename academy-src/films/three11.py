"""3D pictures of the films sharks, nile, pipes, street, shadows.  python3 three11.py name [scale samples]"""
from three10 import *
from three import bike
from three4 import _water
from three2 import stars
S11={}
def scene(f): S11[f.__name__]=f; return f
def sheet(m,pts,loc=(0,0,0),t=.012):
    o=mesh(m,pts,[tuple(range(len(pts)))],loc,smooth=False); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=t; q.offset=0; return o
# ---- under water, and the boats in the harbour
def _shark(m,be,loc,rz,s,bend=0,pitch=0):
    n=44; K=28; vs=[];fs=[]
    for i in range(n+1):
        u=i/n; x=-1.35+2.6*u; r_=.255*sin(pi*min(1,u**1.38))**.88+.018*(1-u)+.010; y0=bend*.32*(1-u)**2*sin(1.0+2.2*(1-u))
        for j in range(K): a=2*pi*j/K; vs.append((x,y0+r_*.74*cos(a),r_*sin(a)*(.98 if sin(a)>0 else .86)+.02*u))
    fs=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(n) for j in range(K)]; b=mesh(m,vs,fs,smooth=True); y1=bend*.32*sin(3.2)
    O=[b,sheet(m,[(.18,0,.24),(-.02,0,.36),(-.27,0,.62),(-.24,0,.36),(-.30,0,.24)]),sheet(m,[(-.86,0,.10),(-.98,0,.19),(-1.0,0,.08)]),sheet(m,[(-1.22,y1,.03),(-1.50,y1*1.2,.30),(-1.78,y1*1.4,.56),(-1.58,y1*1.3,.12),(-1.52,y1*1.25,-.02),(-1.66,y1*1.3,-.32),(-1.40,y1*1.1,-.12)])]
    for sg in(-1,1): O+=[sheet(m,[(.38,sg*.16,-.10),(.18,sg*.42,-.19),(-.22,sg*.80,-.30),(-.10,sg*.40,-.19),(-.02,sg*.16,-.12)]),sheet(m,[(-.55,sg*.08,-.12),(-.72,sg*.24,-.20),(-.74,sg*.07,-.12)]),ball(be,(1.02,sg*.105,.065),.018)]+[box(be,(.50+k*.045,sg*.205,-.02),(.008,.02,.12),(0,.15,0),bevel=0) for k in range(4)]
    e=group(O,loc,rz,s); e.rotation_euler=(0,pitch,rz); return e
def _under(b):
    world((.010,.055,.085),1); r=random.Random(5); m=mat((.17,.215,.235),.45,noise=(5,(.115,.150,.17),(1,1,1),.06)); be=mat((.01,.012,.014),.3); fm=[mat(c,.25,.55) for c in((.42,.50,.54),(.30,.40,.46),(.52,.56,.54))]
    _shark(m,be,(.70,2.3,1.55),2.62,1.12,.9,-.10); _shark(m,be,(-2.9,5.6,2.9),.45,1.0,-.8,.06); _shark(m,be,(3.5,8.5,3.6),2.9,1.1,.8)
    pr=[]
    for q in range(3):
        o=_inst_fish(fm[q]); pr.append(o.data)
    def fish(x,y,z,a,s): o=bpy.data.objects.new("f",pr[r.randrange(3)]); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,r.uniform(-.2,.2),a); o.scale=(s,s,s)
    for i in range(520):
        t=r.random(); a=r.gauss(0,1); x=-3.2+5.2*t+.35*a; y=3.8+2.6*sin(t*3)+r.gauss(0,.45); z=.55+1.2*sin(t*2.4)*.55+r.gauss(0,.26); 
        if (x-.7)**2/1.9+(y-2.3)**2/.8+(z-1.55)**2/.35>1: fish(x,y,z,.25+.5*cos(t*3)+r.gauss(0,.18),r.uniform(.7,1.15))
    sand=mat((.13,.17,.16),.95,noise=(5,(.08,.115,.11),(1,1,1),.4)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=160,size=50); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.5*nz.noise(V((x*.22,y*.22,0)))+.05*nz.noise(V((x*2,y*2,1)))
    put(g,sand,(0,16,-1.0),smooth=True)
    for x,y,p,w in((-2.6,3.6,1700,9),(-.6,5.4,2100,7),(1.9,3.4,1700,8),(4.2,6.8,2200,9),(.6,2.0,900,12)): spot((x+1.6,y+.5,9),(x-.9,y-.2,0),p*1.5,(.62,.95,1),w,.7,.25)
    area((1.0,4,10),(0,3,0),8,900,(.45,.86,1)); area((-3.2,-2.2,1.6),(.6,2.2,1.4),1.6,110,(.55,.85,1)); mo=mat((.6,.75,.78),.5,em=.3); [ball(mo,(r.uniform(-3.5,3.5),r.uniform(-1.2,6),r.uniform(-.4,4)),r.uniform(.003,.008)) for _ in range(150)]; fog(.055,40,(.35,.78,.92))
def _inst_fish(m):
    vs=[];fs=[];n=12;K=10
    for i in range(n+1):
        u=i/n; h=.045*sin(pi*u**.75)**.8+.002; vs+=[(-.13+.26*u,h*.38*cos(2*pi*j/K),h*sin(2*pi*j/K)) for j in range(K)]
    fs=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(n) for j in range(K)]; k=len(vs); vs+=[(-.12,0,0),(-.19,0,.05),(-.17,0,0),(-.19,0,-.05),(.02,0,.040),(-.05,0,.066),(-.06,0,.034)]; fs+=[(k,k+1,k+2),(k,k+2,k+3),(k+4,k+5,k+6)]; o=mesh(m,vs,fs,(0,-60,-20),smooth=True); return o
@scene
def deep(): _under(0); cam((-.75,-2.2,.95),(.12,3,1.62),30,5,(.6,2.2,1.5))
def _boat(cm,tr,wd,loc,rz,s,mast=1,tilt=0):
    n=30; K=13; vs=[]
    W=lambda u:.56*(sin(pi*min(1,(u*.86+.14)))**.55)*(1-.25*(u>.8)*(u-.8)*5); ze=lambda u:.52+.34*(2*u-1)**2+.10*(u>.5)*(2*u-1)**2
    for i in range(n+1):
        u=i/n; w=max(.02,W(u)) if 0<i<n else .02; x=-1.7+3.4*u
        for j in range(K): a=pi*j/(K-1); vs.append((x*(1+.05*abs(cos(a))),w*cos(a)*(1-.12*(1-abs(cos(a)))),-.12+(ze(u)+.12)*(1-sin(a)**.75)))
    fs=[(i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j) for i in range(n) for j in range(K-1)]; h=mesh(cm,vs,fs,smooth=True); q=h.modifiers.new("s","SOLIDIFY"); q.thickness=.03
    O=[h,tube(cm,[(1.70,0,-.10),(1.76,0,.55),(1.785,0,1.00)],.040),tube(cm,[(-1.70,0,-.10),(-1.76,0,.45),(-1.785,0,.90)],.040)]+[tube(tr,[vs[i*K+j] for i in range(n+1)],.028) for j in(0,K-1)]+[tube(tr,[(x*1.0,y*.985,z-.13) for x,y,z in(vs[i*K+j] for i in range(1,n))],.012) for j in(0,K-1)]+[box(wd,(x,0,.36),(.20,2*W((x+1.7)/3.4)*.92,.03),bevel=.005) for x in(-.95,-.1,.75)]+[box(wd,(-.05,0,.08),(2.4,.62,.03),bevel=0)]
    if mast: O+=[cyl(wd,(.35,0,1.45),.032,2.5),tube(wd,[(-1.05,.05,1.02),(.95,-.02,1.62)],.024),lathe(mat((.62,.50,.36),.9,noise=(8,(.50,.38,.26),(1,1,1),.5)),[(.001,-.95),(.045,-.9),(.085,-.5),(.075,0),(.09,.4),(.05,.85),(.001,.92)],(-.04,.02,1.40),24,(0,1.28,0)),tube(tr,[(.35,0,2.68),(1.72,0,.98)],.006),tube(tr,[(.35,0,2.68),(-1.6,0,.95)],.006)]
    e=group(O,loc,rz,s); e.rotation_euler=(tilt,0,rz); return e
def _pal(): return [mat(c,.45,noise=(6,tuple(v*.7 for v in c),(1,1,8),.10),coat=.15) for c in((.10,.22,.30),(.42,.07,.045),(.50,.42,.28),(.09,.20,.12))],mat((.62,.58,.48),.6),wood((.17,.09,.045),(.28,.16,.08),.6)
@scene
def boats():
    world((.30,.42,.62),1.0); C,tr,wd=_pal(); put(_water(90,.045),mat((.012,.026,.034),.06),(0,34,0),smooth=True); r=random.Random(3)
    for i,(x,y,a) in enumerate(((-2.35,3.3,1.42),(-.55,3.55,1.50),(1.25,3.35,1.60),(3.1,3.7,1.52))): _boat(C[(i*3+1)%4],tr,wd,(x,y,.02),a+pi,1,1,r.uniform(-.03,.03))
    st=mat((.20,.18,.16),.9,noise=(4,(.13,.12,.11),(1,1,1),.5)); box(st,(0,7.2,.0),(60,2.6,1.3),bevel=.05); rp=mat((.45,.36,.24),.9)
    for x in(-3.2,-1.4,.4,2.2,4.0): cyl(mat((.05,.05,.055),.4,.6),(x,6.3,.82),.10,.36,bevel=.03); tube(rp,[(x,6.2,.86),(x+.35,5.7,.62),(x+.6,5.25,.92)],.014)
    hs=[mat(c,.9) for c in((.42,.33,.24),(.48,.26,.18),(.52,.44,.32),(.36,.30,.26))]; ro=mat((.24,.09,.055),.9); gl=mat((.05,.06,.07),.2); lw=mat((1,.70,.36),.5,em=5)
    x=-15
    for i in range(16):
        w=r.uniform(1.5,2.4); h=r.uniform(2.0,3.6); box(hs[i%4],(x+w/2,10,.6+h/2),(w-.03,2,h),bevel=.01); box(ro,(x+w/2,9.95,.65+h+.05),(w+.08,2.25,.14),bevel=.01)
        for z in range(int(h/1.0)):
            for q in(-.28,.28): box(lw if r.random()<.18 else gl,(x+w/2+q*w,8.985,1.25+z*1.0),(.26,.03,.48),bevel=0)
        x+=w
    sun(3.4,(1.22,0,-1.0),(1,.70,.45),.03); area((6,-3,5),(0,4,.5),6,160,(.65,.80,1)); fog(.0035,80,(1,.90,.80)); cam((-1.55,-1.55,1.35),(.45,5,.95),32,4.5,(-.4,2.6,.7))
# ---- the river
def _palm(tk,lf,x,y,z,h,r):
    lean=r.uniform(-.25,.25); P=[(x+lean*(t/8)**2*h*.5,y,z+h*t/8) for t in range(9)]; tube(tk,P,.055*h/2.6); X,Y,Z=P[-1]
    for k in range(17):
        a=k*2.4; up=.75-.075*k; L=.95*h/2.6*r.uniform(.85,1.1); Q=[]
        for t in range(8): u=t/7; Q.append((X+cos(a)*L*u,Y+sin(a)*L*u,Z+L*(up*u-.85*u*u)))
        vs=[];fs=[]; nx,ny=-sin(a),cos(a)
        for t,(p,q_,s_) in enumerate(Q): w=.13*sin(pi*min(1,.12+t/7.6))*h/2.6; vs+=[(p+nx*w,q_+ny*w,s_-w*.7),(p,q_,s_),(p-nx*w,q_-ny*w,s_-w*.7)]
        fs=[(3*t+i,3*t+i+1,3*t+i+4,3*t+i+3) for t in range(7) for i in(0,1)]; mesh(lf,vs,fs,smooth=False)
def _nile(b):
    low=.55 if b else 0; world((.44,.50,.62) if not b else (.16,.20,.34),.75 if not b else .7); r=random.Random(9); put(_water(140,.035 if not b else .015),mat((.018,.045,.055),.07),(0,50,-low),smooth=True)
    sa=mat((.52,.34,.17),.95,noise=(1.2,(.62,.42,.22),(1,1,1),.25)); mu_=mat((.20,.145,.085),.9,noise=(3,(.13,.095,.06),(1,1,1),.5))
    def far(x,y): return max(0,(abs(x-1.2-.9*sin(y*.12))-(2.3+.12*y)))
    for m,k in((sa,0),(mu_,1)):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=300,y_subdivisions=300,size=90); g=bpy.context.object
        for v in g.data.vertices: x,y,_=v.co; Y=y+42; d=far(x,Y); e_=.6*nz.noise(V((x*.3,Y*.3,3))); v.co.z=(-1.0+.55*min(d+e_*.5,2.2)+(0 if d<1.6 else (1-math.exp(-(d-1.6)*.14))*(3.4+2.2*nz.noise(V((x*.06,Y*.06,1)))))) if not k else (-1.15+.62*min(d+.5+e_,1.75))
        put(g,m,(0,42,0),smooth=True)
    tk=mat((.13,.085,.05),.95,noise=(9,(.08,.05,.03),(1,1,6),.7)); lf=mat((.045,.095,.028),.7); hl=lambda x,y:-1.0+.55*min(far(x,y),2.2)+(0 if far(x,y)<1.6 else (1-math.exp(-(far(x,y)-1.6)*.14))*3)
    for i in range(34): s=1 if i%2 else -1; y=r.uniform(5,30); x=1.2+.9*sin(y*.12)+s*(2.3+.12*y+r.uniform(1.0,3.4)); _palm(tk,lf,x,y,hl(x,y)-.1,r.uniform(2.0,3.4),r)
    C,tr,wd=_pal(); wh=mat((.80,.74,.62),.85)
    def felucca(x,y,rz,s,z=0,tilt=0,sail=1):
        n=14; S_=[(-1.15,.0,.70),(1.0,0,.92),(-.28,0,4.0)]; vs=[]; 
        for i in range(n+1):
            for j in range(n+1): u,v=i/n,j/n; p=[S_[0][k]*(1-u)+(S_[1][k]*(1-v)+S_[2][k]*v)*u for k in range(3)]; vs.append((p[0],.42*sin(pi*u)*sin(pi*v)**.8+.10*u,p[2]))
        O=[_boat(C[0],tr,wd,(0,0,0),0,1,0)]
        if sail: O+=[mesh(wh,vs,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)],smooth=True)]
        O+=[cyl(wd,(.30,0,1.2),.035,2.2),tube(wd,[(1.12,.02,.80),(-.34,.02,4.15)],.028)]; e=group(O,(x,y,z),rz,s); e.rotation_euler=(tilt,0,rz)
    if not b: felucca(.35,5.6,.35,1.0,.02,.05); felucca(3.4,13,2.8,1.0); felucca(-.6,21,.3,1.0); sun(4.2,(1.30,0,.55),(1,.62,.34),.02); area((-7,-4,6),(0,5,1),7,420,(.60,.74,1)); fog(.0030,130,(1,.85,.70)); cam((-1.5,-2.6,1.05),(.85,7,1.75),30,5.6,(.3,5.4,1.2))
    else: felucca(-.95,4.3,.55,1.0,-.46,.42,0); felucca(3.3,15,2.8,1.0,-low); sun(1.6,(1.2,0,-.8),(.62,.72,1),.03); mo=mat((.95,.93,.86),.5,em=7); ball(mo,(12,60,15),1.5); stars(300,80,70,8,40); point((-.75,4.2,.35),60,(1,.66,.34),.08); fog(.006,130,(.66,.78,1)); cam((-1.9,-1.9,.65),(.35,6,.95),32,4.5,(-.8,4.2,.1))
@scene
def river(): _nile(0)
@scene
def riverb(): _nile(1)
# ---- pipes below the street, and the pump
def _stones(sm,x0,x1,y0,y1,r,z=-.035):
    j=0; y=y0
    while y<y1:
        x=x0+(j%2)*.145
        while x<x1: box(sm[r.randrange(3)],(x+r.uniform(-.01,.01),y+r.uniform(-.01,.01),z+r.uniform(-.010,.010)),(.265,.275,.09),(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(-.03,.03)),bevel=.028); x+=.29
        y+=.30; j+=1
def _facade(x,y,w,h,m,do,lw,gl,tm,r,side):
    box(m,(x,y+.9,h/2),(w-.02,1.8,h),bevel=.01); box(tm,(x,y-.05,h-.06),(w,.16,.10),bevel=.01); box(tm,(x,y-.03,1.62),(w,.08,.06),bevel=.005); dx=x+side*w*.27; box(tm,(dx,y-.02,.62),(.50,.07,1.26),bevel=.01); box(do,(dx,y-.05,.56),(.38,.05,1.08),bevel=.01); box(tm,(dx,y-.16,.03),(.56,.30,.07),bevel=.01); ball(mat((.8,.55,.2),.2,1),(dx+.13,y-.085,.55),.02)
    for wx,z in((x-side*w*.20,.80),(x-w*.24,2.25),(x+w*.24,2.25)): box(tm,(wx,y-.015,z),(.50,.06,.80),bevel=.008); box(lw if r.random()<.6 else gl,(wx,y-.05,z),(.40,.02,.70),bevel=0); box(tm,(wx,y-.065,z),(.024,.02,.70),bevel=0); box(tm,(wx,y-.065,z+.05),(.40,.02,.024),bevel=0); box(tm,(wx,y-.07,z-.42),(.58,.14,.05),bevel=.006)
@scene
def trench():
    world((.022,.032,.055),1); r=random.Random(4); sm=[mat(c,.35,noise=(7,tuple(v*.6 for v in c),(1,1,1),.25),coat=.35) for c in((.10,.10,.11),(.13,.125,.125),(.08,.08,.09))]; so=mat((.115,.070,.040),1,noise=(4,(.060,.038,.024),(1,1,1.6),.9)); cl=mat((.20,.13,.075),1,noise=(5,(.13,.085,.05),(1,1,1),.8))
    box(so,(0,2.2,-.92),(40,3.0,1.70),bevel=0); box(cl,(0,1.4,-1.72),(40,3,.12),bevel=0); box(cl,(0,-3.2,-1.9),(40,8,.12),bevel=0); _stones(sm,-6.4,6.4,.80,2.45,r); 
    for i in range(170): x=r.uniform(-6,6); z=r.uniform(-1.6,-.15); rock(sm[i%3],(x,.70,z),r.uniform(.03,.10),(1,.8,.8),sub=2,amp=.4,seed=i)
    bad=mat((.18,.085,.040),.55,.55,noise=(5,(.30,.12,.045),(1,1,1),.45)); good=mat((.30,.36,.42),.32,.9,noise=(8,(.22,.28,.34),(1,1,1),.12)); bt=mat((.10,.09,.08),.4,.8)
    def main_(m,y,z,R_):
        cyl(m,(0,y,z),R_,14,(0,pi/2,0),n=64)
        for i in range(8): x=-5.6+i*1.6+(.35 if m is good else 0); [cyl(m,(x+d,y,z),R_*1.28,.055,(0,pi/2,0),n=64,bevel=.008) for d in(-.032,.032)]; [cyl(bt,(x,y+R_*1.14*cos(a),z+R_*1.14*sin(a)),.018,.17,(0,pi/2,0),n=8) for a in [k*pi/4 for k in range(8)]]
    main_(bad,.28,-.62,.155); main_(good,.40,-1.18,.155)
    hm=[mat(c,.9,noise=(14,tuple(v*.72 for v in c),(1,1,3),.35)) for c in((.20,.10,.070),(.26,.20,.14),(.17,.085,.065),(.23,.17,.13))]; do=[mat(c,.35,coat=.4) for c in((.03,.07,.06),(.20,.03,.025),(.03,.04,.09))]; lw=mat((1,.68,.34),.5,em=4.5); gl=mat((.03,.04,.05),.12); tm=mat((.46,.43,.38),.7)
    for i in range(8):
        x=-5.6+i*1.6; k=(0,1,1,0,1,0,0,1)[i]; _facade(x,2.55,1.6,3.7+.25*(i%3),hm[i%4],do[i%3],lw,gl,tm,r,1 if i%2 else -1); m=(bad,good)[k]; y0,z0=((.28,-.62),(.40,-1.18))[k]; X=x+(.38 if i%2 else -.38); tube(m,[(X,y0,z0),(X,y0,-.24),(X,y0+.05,-.17),(X,y0+.13,-.13),(X,2.5,-.13)],.045); cyl(bt,(X,y0,z0+.17),.075,.06,n=24); lathe(bt,[(.001,.03),(.05,.03),(.05,-.03),(.001,-.03)],(X,y0-.055,-.34),24,(pi/2,0,0)); box(bt,(X,y0-.10,-.34),(.13,.02,.025))
    ip=mat((.02,.022,.024),.4,.7); lm=mat((1,.76,.42),.4,em=34)
    for x in(-2.7,2.4): cyl(ip,(x,1.05,1.05),.035,2.1); cyl(ip,(x,1.05,.14),.08,.28,bevel=.02); [tube(ip,[(x+.09*cos(a),1.05+.09*sin(a),2.1),(x+.13*cos(a),1.05+.13*sin(a),2.40)],.008) for a in(.78,2.35,3.92,5.5)]; ball(lm,(x,1.05,2.24),.06,(1,1,1.4)); cone(ip,(x,1.05,2.47),.17,.14,(0,0,0)); point((x+.25,.75,2.15),120,(1,.70,.38),.06)
    spot((-3.0,-4.0,1.3),(.2,.3,-.8),760,(1,.80,.56),44,.8,.15); area((3.8,-3.2,1.5),(.3,.3,-.6),1.8,80,(.55,.70,1)); fog(.010,50,(1,.88,.74)); cam((-1.05,-3.9,.62),(.10,.8,-.02),33,5,(0,.3,-.7))
@scene
def pump():
    world((.05,.075,.12),1); r=random.Random(6); sm=[mat(c,.30,noise=(7,tuple(v*.6 for v in c),(1,1,1),.25),coat=.5) for c in((.09,.09,.10),(.12,.115,.115),(.07,.07,.08))]; box(mat((.02,.02,.022),.5),(0,4,-.09),(30,30,.08),bevel=0); _stones(sm,-5.2,5.2,-2.2,6.4,r)
    ir=mat((.035,.050,.045),.35,.5,noise=(9,(.06,.055,.045),(1,1,1),.15),coat=.35); wd=wood((.24,.13,.065),(.36,.21,.11),.5); st=mat((.42,.43,.45),.3,1); wa=mat((.75,.88,.92),.02,trans=1,ior=1.33)
    lathe(ir,[(.001,0),(.24,0),(.24,.07),(.17,.11),(.135,.16),(.125,.55),(.15,.58),(.15,.63),(.12,.66),(.115,1.10),(.15,1.13),(.165,1.18),(.165,1.36),(.14,1.41),(.10,1.46),(.055,1.56),(.05,1.60),(.07,1.63),(.045,1.69),(.001,1.72)],(0,1.2,0),72)
    tube(ir,[(0,1.1,.98),(0,.95,.99),(0,.83,.96),(0,.79,.88),(0,.785,.80)],.045); ring(ir,(0,.785,.80),.046,.012); tube(ir,[(.14,1.2,1.28),(.30,1.2,1.33),(.44,1.18,1.24),(.52,1.16,1.02),(.56,1.15,.72),(.62,1.14,.58)],.022); ball(ir,(.625,1.14,.565),.036)
    x,y=.0,.785; lathe(wd,[(.001,.0),(.135,.0),(.165,.30),(.150,.30),(.125,.03),(.001,.03)],(x,y,.02),40); [ring(st,(x,y,.02+z),q,.008) for z,q in((.05,.143),(.23,.160))]; tube(st,[(x-.165*cos(a),y,.32+.19*sin(a)) for a in [pi*i/12 for i in range(13)]],.007,(0,-.0,0)); lathe(wa,[(.001,.262),(.155,.262)],(x,y,.0),40); tube(wa,[(x,y,.80),(x+.004,y,.6),(x-.002,y,.4),(x,y,.27)],.014)
    hm=[mat(c,.9,noise=(14,tuple(v*.72 for v in c),(1,1,3),.35)) for c in((.20,.10,.070),(.26,.20,.14),(.17,.085,.065))]; lw=mat((1,.68,.34),.5,em=5); gl=mat((.03,.04,.05),.12); tm=mat((.40,.37,.33),.7); do=[mat(c,.35) for c in((.03,.07,.06),(.20,.03,.025),(.03,.04,.09))]
    for i in range(6): _facade(-5+i*1.95,6.2,1.95,4+.3*(i%3),hm[i%3],do[i%3],lw,gl,tm,r,1 if i%2 else -1)
    spot((-2.3,-1.6,2.9),(0,1,.7),430,(1,.78,.52),38,.8,.10); area((2.8,-1.8,2.2),(0,1,.7),1.6,60,(.55,.72,1)); setattr(area((.6,4.6,3),(0,1.2,.8),2,130,(1,.80,.58)),'visible_camera',False); fog(.02,40,(.85,.88,1)); cam((-1.15,-2.35,1.15),(.35,1.2,.78),35,3.6,(0,.9,.8))
# ---- two villages and the street
def _hut(wa,ro,x,y,z,a,s,r):
    w,d,h=r.uniform(.8,1.1),r.uniform(.65,.8),r.uniform(.45,.6); vs=[(-w/2-.06,-d/2-.07,h-.03),(w/2+.06,-d/2-.07,h-.03),(w/2+.06,d/2+.07,h-.03),(-w/2-.06,d/2+.07,h-.03),(-w/2-.06,0,h+.42),(w/2+.06,0,h+.42)]; o=mesh(ro,vs,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],smooth=False); g=mesh(wa,[(-w/2-.005,-d/2,h-.02),(-w/2-.005,d/2,h-.02),(-w/2-.005,0,h+.36),(w/2+.005,-d/2,h-.02),(w/2+.005,d/2,h-.02),(w/2+.005,0,h+.36)],[(0,2,1),(3,4,5)],smooth=False); dk=mat((.05,.05,.06),.4)
    group([box(wa,(0,0,h/2),(w,d,h),bevel=.008),o,g,box(wa,(w*.25,.10,h+.40),(.12,.12,.28),bevel=.004)]+[box(dk,(q,-d/2-.004,h*.55),(.13,.012,.17),bevel=0) for q in(-.24,.24)],(x,y,z),a,s)
def _vill(b):
    world((.34,.42,.56),.9); r=random.Random(11); wa=mat((.72,.67,.58),.85); ro=[mat((.66,.22,.045),.7),mat((.055,.20,.42),.7)]; hot=[mat((1,.42,.08),.5,em=.9),mat((.12,.46,1),.5,em=.9)]
    gr=mat((.105,.150,.055),.95,noise=(1.6,(.165,.20,.075),(1,1,1),.35)); tr=[mat(c,.95) for c in((.040,.085,.030),(.055,.105,.035),(.075,.110,.030))]
    H=(lambda x,y:.10*nz.noise(V((x*.4,y*.4,0)))) if not b else (lambda x,y:.105*(x*x+y*y)+.05*nz.noise(V((x*.6,y*.6,0))))
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=260,size=60 if not b else 11.4); g=bpy.context.object
    if b: g.data.transform(mu.Matrix.Identity(4)); import bmesh; bm=bmesh.new(); bm.from_mesh(g.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x**2+v.co.y**2>5.5**2 or v.co.y<-1.55],context="VERTS"); bm.to_mesh(g.data); bm.free()
    for v in g.data.vertices: v.co.z=H(v.co.x,v.co.y)
    put(g,gr,smooth=True); P=[]
    if b: q=g.modifiers.new('s','SOLIDIFY'); q.thickness=.22; q.offset=-1; q.material_offset=1; g.data.materials.append(mat((.13,.075,.04),1,noise=(4,(.08,.045,.025),(1,1,1),.6)))
    def free(x,y,d): return all((x-p)**2+(y-q)**2>d*d for p,q in P)
    if not b:
        rd=mat((.60,.56,.48),.9,noise=(6,(.52,.48,.40),(1,1,1),.15)); n_=V((cos(.42),sin(.42),0)); t_=V((-sin(.42),cos(.42),0)); N=80; vs=[]
        for i in range(N+1):
            for s in(-1,1): p=t_*(-26+52*i/N)+n_*s*.78; vs.append((p.x,p.y,H(p.x,p.y)+.022))
        mesh(rd,vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)],smooth=True); wl=mat((.86,.84,.78),.8); [box(wl,tuple(t_*(-20+i*.9)+V((0,0,H(*(t_*(-20+i*.9)).xy)+.032))),(.05,.42,.012),(0,0,.42),bevel=0) for i in range(46)]
        side=lambda x,y:x*n_.x+y*n_.y; K=[(-1.32,.9,1),(-1.32,-1.7,1),(1.34,.0,0)]
        for d,t,c in K: p=n_*d+t_*t; P.append((p.x,p.y)); _hut(wa,ro[c],p.x,p.y,H(p.x,p.y),.42+pi/2,.72,r)
        k=0
        while k<44:
            c=k%2; x,y=(r.gauss(-3.6 if c else 3.6,1.45),r.gauss(.2 if c else .9,2.2)); d=side(x,y)
            if (d<-1.75 if c else d>1.75) and free(x,y,.98) and y>-3.6: P.append((x,y)); _hut(wa,ro[c],x,y,H(x,y)-.01,r.uniform(-.6,.6),r.uniform(.62,.78),r); k+=1
        k=0
        while k<230:
            x,y=r.uniform(-16,16),r.uniform(-4.4,22)
            if abs(side(x,y))>1.3 and free(x,y,.75): h=r.uniform(.35,.85); [ball(tr[k%3],(x+r.uniform(-.1,.1),y+r.uniform(-.1,.1),H(x,y)+h*(.45+.2*q)),h*(.36-.06*q),(1,1,1.1)) for q in range(3)]; k+=1
        sun(4.6,(.98,0,-.75),(1,.84,.62),.02); area((-5,-7,7),(0,0,0),6,260,(.70,.82,1)); fog(.006,70,(1,.93,.84)); cam((-1.9,-7.3,5.2),(.15,.55,0),35,7,(0,-.6,.2))
    else:
        k=0
        while k<11:
            a,d=r.uniform(0,6.28),1.75*r.random()**.5; x,y=d*cos(a),d*sin(a)
            if free(x,y,.86) and y>-1.15: P.append((x,y)); _hut(wa,ro[0],x,y,H(x,y)-.02,r.uniform(-.6,.6),.62,r); k+=1
        for i in range(20): a=2*pi*i/20+r.uniform(-.05,.05); d=4.55+r.uniform(-.25,.35); x,y=d*cos(a),d*sin(a); y>-1.1 and (P.append((x,y)),_hut(wa,ro[1],x,y,H(x,y)-.10,a+pi/2,.68,r))
        gl=mat((.72,.90,.95),.03,trans=1,ior=1.12); box(gl,(0,1.0,1.22),(8.4,5.9,.03),bevel=.006); ed=mat((.55,.85,.95),.3,em=1.2); [box(ed,p,q,bevel=0) for p,q in(((0,-1.95,1.22),(8.42,.02,.034)),((4.2,1.0,1.22),(.02,5.9,.034)),((-4.2,1.0,1.22),(.02,5.9,.034)))]
        k=0
        while k<60:
            a,d=r.uniform(0,6.28),r.uniform(2.3,5.3); x,y=d*cos(a),d*sin(a)
            if free(x,y,.62) and y>-1.25: h=r.uniform(.3,.6); P.append((x,y)); [ball(tr[k%3],(x,y,H(x,y)+h*(.4+.2*q)),h*(.34-.06*q)) for q in range(3)]; k+=1
        world((.020,.024,.034),1); _tb=mat((.030,.030,.034),.35); box(_tb,(0,0,-.35),(80,80,.1),bevel=0); spot((-9,-8,12),(0,0,.8),5200,(1,.82,.58),38,.8,.25); area((9,-8,7),(0,0,1),5,900,(.55,.70,1)); setattr(area((0,11,6),(0,0,1),5,700,(1,.90,.78)),'visible_camera',False); cam((-2.3,-10.4,3.7),(.1,.2,1.15),36,8,(0,-1.5,1))
@scene
def twovill(): _vill(0)
@scene
def bowl(): _vill(1)
# ---- a bicycle and its shadow
def _bike(b):
    world((.010,.011,.013),1); wl=mat((.62,.57,.50),.95,noise=(5,(.56,.51,.44),(1,1,1),.12)); fl=wood((.15,.080,.042),(.23,.13,.07),.40); box(wl,(0,2.3,2),(18,.1,6),bevel=0); [box(fl,(-7+i*.42,0,-.03),(.412,7,.05),bevel=.004) for i in range(36)]; box(mat((.42,.38,.33),.7),(0,2.22,.09),(18,.05,.18),bevel=.01)
    m=mat((.62,.055,.035),.28,.1,coat=.6); t=mat((.02,.02,.022),.6); c=mat((.70,.71,.74),.2,1); st=mat((.09,.09,.10),.4,.7)
    if not b: bike(m,(0,.55,.02),pi/2+.02,t,c,1.35); spot((0,-7.2,1.15),(0,2.2,.75),2600,(1,.84,.62),24,.35,.012); cam((-2.55,-2.5,1.30),(.05,1.0,.72),35,4.5,(-.1,.1,.75))
    else: bike(m,(.85,-1.0,.02),.0,t,c,1.25); spot((4.0,-7.2,.82),(-.55,2.2,.95),3600,(1,.84,.62),31,.35,.012); cam((-.55,-4.9,1.50),(-.10,1.0,.86),31,5,(.6,-1.0,.75))
    area((4,-3,3.4),(0,1,.6),2,26,(.50,.66,1)); fog(.012,30,(1,.9,.78))
@scene
def shade(): _bike(0)
@scene
def shadeb(): _bike(1)
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S11[n](); render(n if k>1 else "t_"+n,k,sp)
