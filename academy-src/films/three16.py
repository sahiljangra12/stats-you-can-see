"""3D pictures of the films writing, objects, pipelines, failure, genes.  python3 three16.py name [scale samples]"""
from three15 import *
from three15 import _open,_lamp
import numpy as np
S16={}
def scene(f): S16[f.__name__]=f; return f
# ---- the old oak where the path divides
def _oak(m,x,y,h,seed,lf=None):
    r=random.Random(seed); O=[]; tips=[]
    def br(p,d,l,w,k):
        q=p+d*l; mid=p+d*l*.5+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.3,.3)))*l*.10; o=tube(m,[tuple(p),tuple(mid),tuple(q)],w); O.append(o)
        if k<=1: tips.append(q)
        if k==0: return
        for i in range(3 if k>2 or r.random()<.6 else 2): a=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.15,.65))).normalized(); br(q,(d*.55+a*.95).normalized(),l*r.uniform(.66,.86),w*.66,k-1)
    base=V((x,y,-.1)); O.append(lathe(m,[(h*.115,0),(h*.075,h*.03),(h*.054,h*.09),(h*.050,h*.18),(h*.056,h*.25)],(x,y,-.05),20)); 
    for i in range(6): a=i*pi/3+.3; br(V((x,y,h*.22)),V((cos(a)*.95,sin(a)*.95,.55)).normalized(),h*.17,h*.026,4)
    br(V((x,y,h*.20)),V((.05,.05,1)),h*.18,h*.036,4)
    if lf:
        for p in tips:
            for _ in range(16): q=p+V((r.gauss(0,.6),r.gauss(0,.6),r.gauss(0,.5)))*h*.055; ball(r.choice(lf),tuple(q),h*r.uniform(.006,.013),(1,1,.45),(r.uniform(-.6,.6),r.uniform(-.6,.6),0))
    return O
@scene
def oak():
    world((.34,.37,.42),.9); r=random.Random(21); bk=mat((.075,.055,.040),.95,noise=(5,(.13,.10,.072),(1,1,1),.6)); gr=mat((.060,.075,.028),.97,noise=(1.2,(.11,.085,.035),(1,1,1),.4)); pt=mat((.30,.235,.155),.95,noise=(3,(.22,.165,.105),(1,1,1),.3)); lf=[mat(c,.8) for c in((.42,.20,.030),(.50,.29,.045),(.30,.15,.03),(.24,.20,.05))]
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=220,size=70); g=bpy.context.object; hh=lambda x,y:.30*nz.noise(V((x*.14,y*.14,0)))+.05*nz.noise(V((x*.9,y*.9,3)))
    for v in g.data.vertices: v.co.z=hh(v.co.x,v.co.y+20)
    put(g,gr,(0,20,0),smooth=True)
    def path(P,w0,w1):
        vs=[]; n=70; Q_=[tuple((1-u)**2*P[0][j]+2*u*(1-u)*P[1][j]+u*u*P[2][j] for j in(0,1)) for u in [i/n for i in range(n+1)]]
        for i,(x,y) in enumerate(Q_):
            a,b=Q_[max(0,i-1)],Q_[min(n,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); w=w0+(w1-w0)*i/n; w*=1+.10*nz.noise(V((i*.3,w0,0)))
            for s in(-1,-.5,0,.5,1): px,py=x-dy/l*w*s,y+dx/l*w*s; vs.append((px,py,hh(px,py)+.035-.03*abs(s)))
        mesh(pt,vs,[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(n) for j in range(4)])
    path(((.1,-4),(.2,1),(-.15,4.6)),.62,.50); path(((-.1,4.2),(-1.2,7),(-7.5,15)),.50,.40); path(((-.1,4.2),(1.4,7),(6.5,17)),.48,.36)
    _oak(bk,.15,7.6,6.4,7,lf)
    for i in range(34):
        x=r.uniform(-17,17); y=r.uniform(12,34)
        if abs(x-.15)<2.4 and y<16 or abs(x+7.5*(y-4)/11)<1.6 and y<16 or abs(x-6.5*(y-4)/13)<1.5 and y<18: continue
        _oak(bk,x,y,r.uniform(5,7.5),i+30,None)
    for i in range(420): x,y=r.gauss(.1,3.4),r.uniform(-2.5,13); ball(r.choice(lf),(x,y,hh(x,y)+.03),.055,(1,.7,.12),(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,6)))
    sun(5.5,(1.16,0,-.85),(1,.70,.40),.03); area((-4,-4,6),(0,5,1.5),6,260,(.66,.78,1)); fog(.013,60,(1,.86,.70)); cam((-.55,-3.6,1.55),(.12,7,2.15),27,9,(.15,7.0,1.6))
# ---- a manuscript with a red pencil
@scene
def script():
    world((.018,.020,.026),1); r=random.Random(3); tb=wood((.085,.042,.020),(.15,.078,.038),.3); box(tb,(0,1,-.05),(10,6,.1),bevel=0); pa=mat((.86,.83,.75),.85); ink=mat((.05,.05,.06),.7); rd=mat((.72,.035,.025),.6); br=mat((.80,.56,.22),.22,1)
    [box(pa,(r.uniform(-.02,.02),r.uniform(-.02,.02),.004+k*.0045),(1.10,1.50,.004),(0,0,r.uniform(-.05,.05)),bevel=0) for k in range(14)]
    O=[box(pa,(0,0,.069),(1.10,1.50,.004),bevel=0)]; z=.0725; L=[.80,.84,.62,0,.84,.80,.82,.48,0,.82,.84,.78,.83,.40]
    for k,w in enumerate(L):
        if not w: continue
        x=-.42; y=.42-k*.082
        while x<-.42+w: d=min(r.uniform(.035,.11),-.42+w-x); d>.012 and O.append(box(ink,(x+d/2,y,z),(d,.024,.0012),bevel=0)); x+=d+.022
    O.append(text(ink,"The old oak",(-.42,.55,z),.13,(0,0,0),al="LEFT")); wav=lambda x0,x1,y,a=.012:tube(rd,[(x0+(x1-x0)*i/24,y+a*sin(i*1.7),z+.004) for i in range(25)],.0052); O+=[wav(-.40,.22,.330),wav(-.30,.36,.004),tube(rd,[(.12+.17*cos(a*pi/14),-.245+.055*sin(a*pi/14),z+.004) for a in range(30)],.0055),tube(rd,[(.30,-.23,z+.004),(.40,-.12,z+.004),(.44,.06,z+.004),(.34,.12,z+.004)],.0055),tube(rd,[(.385,.085,z+.004),(.34,.12,z+.004),(.395,.148,z+.004)],.0055),text(rd,"?",(.475,.36,z+.002),.22)]; group(O,(0,0,0),0,1)
    pen=[cyl(rd,(0,0,0),.026,.72,(0,pi/2,0),n=6),cone(mat((.70,.50,.30),.7),(-.415,0,0),.026,.11,(0,-pi/2,0)),cone(rd,(-.452,0,0),.010,.036,(0,-pi/2,0)),cyl(br,(.375,0,0),.027,.04,(0,pi/2,0))]; e=group(pen,(.60,-.42,.105),-.65,1.0)
    _lamp(br,mat((.03,.10,.06),.3,coat=.6),-.98,.62,0,1.25); lathe(mat((.75,.76,.78),.25,coat=.6),[(.001,.01),(.10,.01),(.125,.06),(.128,.21),(.118,.21),(.112,.06),(.001,.04)],(1.02,.70,0),48); lathe(mat((.10,.05,.025),.15,coat=.6),[(.001,.16),(.116,.16)],(1.02,.70,0),48)
    spot((-2.4,-2.2,3.0),(0,0,0),300,(1,.80,.54),34,.9,.12); area((2.8,-1.8,2.4),(0,0,0),1.6,60,(.46,.62,1)); fog(.014,14,(1,.92,.80)); cam((-.48,-1.92,1.55),(.10,.02,.02),40,3.6,(.05,-.1,.07))
# ---- a workshop wall
def _hammer(wd,st,x,z,s=1,a=0): return group([cyl(wd,(0,0,-.30),.026,.62),box(st,(0,0,.02),(.20,.075,.075),bevel=.012),cyl(st,(-.12,0,.02),.046,.05,(0,pi/2,0),bevel=.006),cone(st,(.14,0,.02),.036,.13,(0,pi/2,0))],(x,0,z),0,s)
def _saw(wd,st,x,z):
    n=26; P=[(0,.10),(.92,.03),(.92,-.05)]+[(.92-.92*(i+(.5 if j else 0))/n,(-.05-.13*(i+(.5 if j else 0))/n)+(.0 if j else -.018)) for i in range(n) for j in(0,1)]+[(0,-.18)]
    v=[(x_,d,z_) for d in(-.004,.004) for x_,z_ in P]; m=len(P); b=mesh(st,v,[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],smooth=False)
    e=group([b,box(wd,(-.10,0,-.04),(.24,.035,.30),bevel=.03),cyl(mat((.02,.02,.02),.9),(-.11,-.012,-.04),.055,.04,(pi/2,0,0))],(x,0,z),0,1); e.rotation_euler=(0,1.45,0); return e
@scene
def workshop():
    world((.022,.024,.030),1); r=random.Random(5); wd=wood((.24,.13,.06),(.36,.21,.10),.55); pg=wood((.13,.085,.050),(.18,.12,.072),.7); st=mat((.50,.51,.54),.28,.9); wh=wood((.36,.20,.085),(.50,.30,.14),.4); rh=mat((.42,.045,.030),.4,coat=.4); bh=mat((.045,.13,.25),.4,coat=.4); dk=mat((.012,.012,.014),.95)
    box(pg,(0,.10,1.75),(7.4,.08,2.7),bevel=0); [cyl(dk,(-3.6+i*.15,.055,.55+j*.15),.010,.01,(pi/2,0,0),n=10) for i in range(49) for j in range(17)]
    tb=wood((.17,.095,.046),(.27,.155,.078),.45); box(tb,(0,-.55,.30),(8,1.4,.12),bevel=.01); box(mat((.030,.032,.036),.9),(0,.3,-.8),(9,.1,2.2),bevel=0)
    for i in range(6): e=_hammer((wh,rh,wh,bh,wh,rh)[i],st,-3.05+i*.33,2.50-.03*i,1.12-.07*i); e.location.y=-.02
    for i in range(3): e=_saw(wh,st,-.72+i*.44,2.62-.02*i); e.location.y=-.02
    for i in range(7): h=.34-.02*i; x=.95+i*.20; cyl((rh,bh)[i%2],(x,-.02,2.42),.034,.22,bevel=.01); box(st,(x,-.02,2.31-h/2),(.018+.010*i,.012,h),bevel=0)
    for i in range(5): R_=.085+.022*i; x=2.62+(i%2)*.36+.10*(i//2); z=2.42-.36*(i//2); O=[tube(st,[(R_*cos(a*pi/12),0,R_*sin(a*pi/12)) for a in range(3,22)],.016),box(st,(-0-R_*.0,0,-R_-.17),(.045,.024,.36),bevel=.008)]; group(O,(x,-.02,z),0,1)
    for i in range(5): x=-2.9+i*.42; cyl(wh,(x,-.02,1.33),.020,.26); box(st,(x,-.02,1.17),(.055,.03,.07),bevel=.006); box(mat((.10,.065,.04),.95),(x,-.02,1.075),(.05+.024*i,.028,.13),bevel=.008)
    for i in range(6): x=.25+i*.27; cyl(st,(x,-.02,1.36),.012+.003*i,.30); tube(st,[(x-.06-.008*i,-.02,1.51),(x+.06+.008*i,-.02,1.51)],.013); cone(st,(x,-.02,1.17),.014+.003*i,.08,(pi,0,0))
    for i in range(4): x=2.35+i*.33; O=[cyl((rh,bh)[i%2],(0,0,0),.05,.06),lathe(st,[(.001,-.03),(.12,-.028),(.12,-.018),(.001,-.02)],(0,0,0),48)]; e=group(O,(x,-.02,1.38),0,1); e.rotation_euler=(pi/2,0,0)
    for i in range(26): t=tube(wh,[(-.6+r.gauss(0,.5),-.55+r.gauss(0,.22),.375),(-.55+r.gauss(0,.5),-.50+r.gauss(0,.2),.40),(-.5+r.gauss(0,.5),-.5+r.gauss(0,.2),.372)],.004)
    box(wh,(1.6,-.55,.43),(1.5,.28,.07),(0,0,.12),bevel=.01); e=_hammer(wh,st,0,0); e.location=(-1.5,-.62,.42); e.rotation_euler=(pi/2,0,.9)
    la=mat((1,.82,.55),.4,em=14); lathe(mat((.05,.09,.07),.4,.3),[(.04,.24),(.08,.22),(.30,.02),(.31,.0),(.08,.19),(.04,.20)],(-.6,-1.0,3.05),64); ball(la,(-.6,-1.0,3.08),.07); spot((-.6,-1.0,3.0),(-.6,.0,1.4),420,(1,.78,.48),130,.8,.08); area((3.8,-3.2,3.0),(.6,0,1.6),2,150,(.52,.68,1)); fog(.014,18,(1,.92,.80)); cam((-.75,-4.5,1.62),(.10,0,1.45),25,5,(0,0,1.8))
# ---- the box for one kind of work
@scene
def toolbox():
    world((.018,.020,.026),1); r=random.Random(9); tb=wood((.085,.044,.022),(.15,.080,.040),.35); box(tb,(0,1,-.05),(10,6,.1),bevel=0); rb=mat((.42,.045,.028),.35,coat=.5); st=mat((.55,.56,.58),.28,.9); wh=wood((.38,.21,.09),(.52,.31,.15),.4); bl=mat((.05,.13,.24),.4,coat=.4); hr=mat((.55,.42,.24),.95); ye=mat((.70,.42,.05),.5)
    O=[box(rb,(0,sy*.34,.21),(1.60,.03,.42),bevel=.008) for sy in(-1,1)]+[box(rb,(sx*.80,0,.30),(.035,.71,.60),bevel=.012) for sx in(-1,1)]+[box(rb,(0,0,.02),(1.60,.68,.04),bevel=0),cyl(wh,(0,0,.555),.032,1.60,(0,pi/2,0))]; group(O,(0,0,0),.22,1)
    B=[]
    for i,(x,y,a,w,m) in enumerate(((-.52,.10,.16,.15,wh),(-.30,-.12,-.10,.10,bl),(-.10,.14,.05,.20,wh))): B.append((x,y,a,w,m))
    for x,y,a,w,m in B: O=[cyl(m,(0,0,.62),.026,.36,bevel=.008),box(st,(0,0,.42),(w,.045,.12),bevel=.008),box(hr,(0,0,.29),(w*.96,.040,.17),bevel=.006)]; e=group(O,(x,y,.12),.22,1); e.rotation_euler=(a*.4,a,.22)
    for x,y,a in((.18,-.05,.20),(.34,.16,-.14)): e=group([cyl(bl if x<.3 else ye,(0,0,.62),.045,.26,bevel=.012),cyl(st,(0,0,.32),.013,.40)],(x,y,.06),.2,1); e.rotation_euler=(a*.5,a,0)
    e=group([torus_ for torus_ in [ring(ye,(0,0,.0),.15,.035),ring(ye,(0,0,.035),.15,.035),ring(ye,(0,0,.07),.15,.035)]],(-1.28,-.42,.04),0,1)
    tin=lathe(st,[(.001,.0),(.21,.0),(.21,.40),(.22,.41),(.20,.41),(.195,.30),(.001,.30)],(1.38,.34,0),64); lathe(mat((.10,.30,.42),.15,coat=.8),[(.001,.31),(.196,.31)],(1.38,.34,0),64); lathe(mat((.10,.30,.42),.3,coat=.6),[(.2125,.12),(.2125,.30)],(1.38,.34,0),64)
    cl_=mat((.62,.60,.54),.95); vs=[]; n=26
    for i in range(n+1):
        for j in range(n+1): x,y=-.36+.72*i/n,-.26+.52*j/n; vs.append((x,y,.018+.035*(nz.noise(V((x*5,y*5,1)))+.6)+.025*sin(x*17+y*6)**2))
    e=mesh(cl_,vs,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)]); e.location=(.95,-.72,0); e.rotation_euler=(0,0,.4)
    [ball(mat((.10,.30,.42),.2,coat=.7),(1.0+r.gauss(0,.22),-.22+r.gauss(0,.10),.002),.02*r.uniform(.5,1.4),(1,1,.18)) for _ in range(9)]
    spot((-2.8,-2.6,3.4),(0,0,.3),420,(1,.79,.52),34,.9,.12); area((3.2,-1.8,2.6),(.3,0,.3),1.8,95,(.46,.62,1)); area((0,4,2.6),(0,0,.4),3,80,(.60,.75,1)); fog(.014,16,(1,.92,.80)); cam((-.85,-3.25,1.65),(.16,0,.30),42,4,(0,-.2,.4))
# ---- three o'clock at night
@scene
def bedside():
    world((.010,.014,.026),1); wa=mat((.055,.070,.105),.92); box(wa,(0,2.0,1.6),(12,.1,6),bevel=0); tb=wood((.090,.046,.024),(.15,.080,.042),.35); box(tb,(-.2,.45,-.05),(2.9,1.6,.10),bevel=.02); go=mat((.80,.55,.21),.2,1); fa=mat((.86,.82,.70),.5,em=.10); ink=mat((.035,.035,.04),.5); rd=mat((.62,.05,.04),.5)
    R_=.40; O=[lathe(go,[(R_-.01,-.16),(R_+.02,-.15),(R_+.03,.0),(R_+.045,.02),(R_+.02,.05),(R_-.02,.04),(R_-.02,.02)],(0,0,0),96),cyl(fa,(0,0,.005),R_-.01,.02,n=96)]
    for k in range(60): a=k*pi/30; big=k%5==0; O.append(box(ink,((R_-.045)*sin(a),(R_-.045)*cos(a),.017),(.010 if big else .004,.042 if big else .020,.002),(0,0,-a),bevel=0))
    O+=[text(ink,str(h),((R_-.108)*sin(h*pi/6),(R_-.108)*cos(h*pi/6)-.028,.016),.092) for h in range(1,13)]
    for a,l,w in((pi/2,.20,.024),(0,.285,.016)): O.append(box(ink,(sin(a)*l*.42,cos(a)*l*.42,.026),(w,l*1.15,.005),(0,0,-a),bevel=.002))
    O+=[box(rd,(sin(3.9)*.10,cos(3.9)*.10,.032),(.005,.30,.003),(0,0,-3.9),bevel=0),cyl(go,(0,0,.034),.018,.015,n=32)]; e=group(O,(-.32,.20,.50),0,1); e.rotation_euler=(pi/2-.05,0,.16)
    for s in(-1,1): c=ball(go,(-.32+s*.215,.24,.99),.125,(1,1,.72),(0,s*.45,.16)); tube(go,[(-.32+s*.27,.26,.12),(-.32+s*.36,.24,.0)],.022); cyl(go,(-.32+s*.17,.24,.90),.012,.10,(0,s*.45,0))
    tube(go,[(-.40,.24,1.05),(-.37,.24,1.16),(-.27,.25,1.16),(-.24,.25,1.05)],.014); cyl(go,(-.32,.24,1.0),.012,.16)
    gl=mat((.90,.96,1),.03,trans=1,ior=1.2); lathe(gl,[(.001,.012),(.095,.012),(.115,.36),(.108,.36),(.090,.03),(.001,.03)],(.58,.12,0),48); lathe(mat((.88,.95,1),.02,trans=1,ior=1.33),[(.001,.032),(.090,.032),(.102,.23),(.001,.23)],(.58,.12,0),48); [box(mat(c,.6),(.62+.02*k,.60,.035+.06*k),(.62,.44,.055),(0,0,.10+.10*k),bevel=.006) for k,c in enumerate(((.10,.03,.028),(.03,.06,.10),(.12,.09,.045)))]
    fr=mat((.10,.11,.13),.6); sk=mat((.030,.060,.135),.5,em=1.0); box(sk,(1.55,1.93,1.42),(1.7,.02,2.1),bevel=0); [box(fr,(1.55+x,1.90,1.42),(.07,.07,2.2),bevel=0) for x in(-.88,0,.88)]; [box(fr,(1.55,1.90,1.42+z),(1.8,.07,.07),bevel=0) for z in(-1.07,.1,1.07)]; ball(mat((.95,.93,.82),.5,em=7),(1.16,1.915,1.98),.15,(1,.05,1)); r=random.Random(6); [ball(mat((1,1,1),.5,em=5),(1.55+r.uniform(-.8,.8),1.915,1.42+r.uniform(-1,1)),r.uniform(.002,.006)) for _ in range(26)]
    spot((2.9,-1.2,3.2),(-.2,.2,.45),420,(.52,.68,1),34,.8,.15); spot((-2.4,-2.2,1.7),(-.3,.2,.5),95,(1,.74,.44),32,.9,.10); area((0,-3,3),(0,.4,.5),2.5,22,(.55,.68,1)); fog(.018,14,(.70,.82,1)); cam((-.55,-2.75,.82),(.20,.4,.72),40,3.4,(-.32,.15,.5))
# ---- rows of green lamps, and one that is wrong
@scene
def lamps():
    world((.010,.012,.015),1); r=random.Random(4); pn=mat((.060,.070,.074),.42,.5,noise=(16,(.072,.082,.086),(1,1,1),.05)); st=mat((.55,.56,.58),.25,1); la=mat((.74,.72,.64),.7); ink=mat((.03,.03,.034),.6); bl=mat((.012,.013,.015),.35,coat=.3)
    O=[box(pn,(0,0,0),(6.6,3.4,.08),bevel=0)]; N=["fetch","weather","stock","clean","clean 2","join","totals","forecast","report"]
    for i in range(9):
        for j in range(4):
            x,y=-2.56+i*.64,1.10-j*.70; g=mat((.012,.42,.10),.25,em=1.7,coat=.4); O+=[lathe(st,[(.115,.04),(.150,.05),(.150,.075),(.118,.09),(.110,.06)],(x,y,0),48),ballh(g,(x,y,.055),.108,(1,1,.62))]
            if j==0: O+=[box(la,(x,y+.27,.045),(.50,.13,.012),bevel=0),text(ink,N[i],(x,y+.245,.053),.082)]
    for i in range(6): x=-2.3+i*.92; O+=[cyl(bl,(x,-1.44,.07),.085,.07,bevel=.01),box(la,(x+.0,-1.44+.045,.108),(.012,.075,.004),bevel=0)]
    [O.append(cyl(st,(sx*3.12,sy*1.54,.045),.045,.02,n=6)) for sx in(-1,1) for sy in(-1,1)]
    e=group(O,(0,0,1.45),0,1); e.rotation_euler=(1.22,0,0)
    sh=mat((.86,.83,.75),.85); box(mat((.050,.052,.056),.4,.3),(0,-1.15,-.12),(8,1.6,.10),bevel=.01); g=[box(sh,(0,0,.002),(.72,.95,.004),bevel=0)]+[box(ink,(-.05,.30-k*.085,.0055),(.46 if k%4!=3 else .28,.016,.001),bevel=0) for k in range(8)]+[tube(mat((.72,.04,.03),.6),[(.11+.13*cos(a*pi/12),-.125+.045*sin(a*pi/12),.009) for a in range(26)],.006)]; group(g,(1.05,-1.10,-.065),-.22,1)
    lathe(mat((.70,.71,.73),.3,coat=.6),[(.001,.01),(.10,.01),(.125,.06),(.128,.21),(.118,.21),(.112,.06),(.001,.04)],(-1.35,-1.05,-.07),48)
    spot((-3.4,-3.6,4.0),(0,0,1.2),240,(1,.80,.55),44,.9,.12); spot((.4,-2.8,3.4),(1.05,-1.1,0),60,(1,.84,.62),24,.8,.10); area((3.4,-3,3),(0,0,1),2,50,(.50,.66,1)); fog(.030,16,(.72,1,.84)); cam((-1.15,-5.2,2.0),(.12,0,1.02),30,5,(0,-.4,1.0))
# ---- two ropes over an edge
def _rope(ms,P,R_=.055,tw=26):
    """a kernmantle rope: a smooth core and strands that wind around it"""
    n=len(P); O=[]; T=[(V(P[min(n-1,i+1)])-V(P[max(0,i-1)])).normalized() for i in range(n)]; U=[]; u=V((0,0,1)).cross(T[0]); u=u if u.length>.1 else V((1,0,0)); u.normalize()
    for t in T: u=(u-t*u.dot(t)).normalized(); U.append(u.copy())
    O.append(tube(ms[0],[tuple(p) for p in P],R_*.93)); L=0; A=[0]
    for i in range(1,n): L+=(V(P[i])-V(P[i-1])).length; A.append(L)
    for s in(-1,1):
        for q in range(8): O.append(tube(ms[1] if q%4==0 else ms[0],[tuple(V(P[i])+(U[i]*cos(s*A[i]*tw+q*pi/4)+T[i].cross(U[i])*sin(s*A[i]*tw+q*pi/4))*R_*.90) for i in range(n)],R_*.20))
    return O
def _curve(C,n=150):
    P=[]; m=len(C)
    for k in range(m-1):
        p0,p1,p2,p3=[V(C[min(m-1,max(0,k+d))]) for d in(-1,0,1,2)]
        for i in range(n//(m-1)): u=i/(n//(m-1)); P.append(tuple(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)))
    return P+[tuple(C[-1])]
def _biner(m,g,loc,rot,s=1):
    P=[(.17*cos(a),.17*sin(a)+.17) for a in np.linspace(0,pi,14)]+[(-.17-.03*u,.17-.36*u) for u in(.3,.6,1)]+[(-.20*cos(a)+.03*0,-.19-.15*sin(a)) for a in np.linspace(.2,pi-.2,12)]; O=[tube(m,[(x,0,z) for x,z in P],.030),tube(g,[(.175,0,.15),(.196,0,-.21)],.024),cyl(g,(.188,0,-.06),.038,.15)]; e=group(O,loc,0,s); e.rotation_euler=rot; return e
def _cliff(b):
    world((.16,.22,.34),1.0); r=random.Random(8); rk=mat((.20,.185,.17),.95,noise=(3,(.31,.29,.265),(1,1,1),.9)); O=[mat((.72,.16,.035),.8),mat((.85,.78,.62),.8)]; B_=[mat((.045,.20,.42),.8),mat((.80,.72,.20),.8)]; al=mat((.70,.72,.75),.2,1); re=mat((.62,.05,.035),.3,.6,coat=.4); st=mat((.62,.63,.65),.25,1)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=200,y_subdivisions=200,size=1); g=bpy.context.object
    for v in g.data.vertices:
        u,w=v.co.x+.5,v.co.y+.5; x=-4.5+u*9; s=w*4.2
        y,z=((-.35-s*.05+.0,-3.2+s*1.62) if s<1.95 else (-.35-.0975+(s-1.95)*1.9,-.041+.05*(s-1.95)))
        n_=nz.noise(V((x*.8,y*.8,z*.8)))*.30+nz.noise(V((x*2.6,y*2.6,z*2.6)))*.11+nz.noise(V((x*8,y*8,z*8)))*.028; v.co=(x,y-n_*.55*(s<2.3),z+n_*(.6 if s>1.9 else .1))
    put(g,rk,(0,0,0),smooth=True)
    h=.17; X1,X2=-.26,.26
    A1=[(X1*.7,2.35,.55),(X1*.8,1.5,.36),(X1,.45,h+.10),(X1,-.22,h+.03),(X1-.02,-.56,-.12),(X1-.03,-.64,-.8),(X1-.05,-.66,-2.0),(X1-.05,-.66,-3.2)]; A2=[(X2*.7,2.35,.55),(X2*.9,1.5,.36),(X2,.45,h+.08),(X2,-.22,h+.02),(X2+.02,-.58,-.12),(X2+.03,-.66,-.8),(X2+.05,-.68,-2.0),(X2+.05,-.68,-3.2)]
    _rope(O,_curve(A1,168)); _rope(B_,_curve(A2,168))
    for x,m in((-.19,re),(.19,al)): box(st,(x,2.66,.60),(.15,.022,.24),bevel=.01); cyl(st,(x,2.645,.66),.036,.03,(pi/2,0,0),n=6); _biner(m,st,(x,2.42,.50),(-1.22,0,.1 if x<0 else -.1),.85)
    gr=mat((.10,.13,.19),.95)
    for j,(y,a,hh) in enumerate(((26,3.2,-3.5),(44,5.5,-3.0),(70,9.5,-2.5))):
        m=mat(((.055,.075,.11),(.11,.145,.21),(.20,.25,.35))[j],.95); vs=[]; n=660
        for i in range(n+1): x=-220+440*i/n; z=hh+a*(1-abs(nz.noise(V((x*.045,j*7,0))))*2)*.8+a*.22*nz.noise(V((x*.21,j*3,1)))+a*.07*nz.noise(V((x*.8,j,2))); vs+=[(x,y,-30),(x,y,z)]
        mesh(m,vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],smooth=False)
    [box(mat(tuple(p*(1-u)+w*u for p,w in zip((1,.62,.36),(.17,.28,.50))),.5,em=1.5*(1-u)+.7*u),(0,95+.1*i,-14+i*1.4),(1400,.05,1.42),bevel=0) for i in range(60) for u in((min(1,max(0,(i-9)/22)))**.7,)]
    sun(3.6,(1.12,0,-1.0),(1,.74,.48),.02); area((3,-4,3),(0,0,0),3,170,(.60,.74,1)); fog(.0035,120,(1,.86,.74))
@scene
def ropes(): _cliff(0); cam((-2.15,-3.15,.95),(.42,.55,-.10),32,3.6,(0,-.4,.0))
@scene
def ropesb(): _cliff(1); cam((1.75,-2.35,.62),(-.30,.15,.02),40,3.6,(0,-.45,.05))
# ---- the double spiral
@scene
def helix():
    world((.012,.018,.032),1); r=random.Random(2); a_=mat((.10,.32,.62),.28,.1,coat=.6); b_=mat((.80,.50,.14),.28,.1,coat=.6); K=[mat(c,.35,coat=.5) for c in((.62,.10,.08),(.12,.45,.30),(.78,.62,.20),(.45,.30,.62))]
    n=300; H=11.; f=1.75; R_=.92; pt=lambda i,p:(R_*cos(i/n*H*f+p),R_*sin(i/n*H*f+p),i/n*H-H/2); O=[]
    for p,m in((0,a_),(2.35,b_)): O.append(tube(m,[pt(i,p) for i in range(n+1)],.115)); O+=[ball(m,pt(i,p),.165) for i in range(0,n+1,5)]
    for i in range(0,n+1,5):
        A,B=V(pt(i,0)),V(pt(i,2.35)); q=r.randrange(4); M=A+(B-A)*(.55 if q%2 else .45); O+=[tube(K[q],[tuple(A),tuple(M)],.062),tube(K[(q+2)%4],[tuple(M),tuple(B)],.062)]
    e=group(O,(.55,1.2,0),0,1); e.rotation_euler=(.25,1.05,.12)
    [ball(mat((.35,.55,.85),.4,em=2.2),(r.uniform(-7,7),r.uniform(2,10),r.uniform(-3.5,3.5)),r.uniform(.008,.028)) for _ in range(140)]
    spot((-4.2,-3.8,4.2),(.3,1,0),1100,(1,.82,.60),42,.9,.2); area((4.4,-2.2,-1.0),(0,1,0),2.5,260,(.35,.58,1)); area((0,6,3.5),(0,1,0),4,420,(.40,.64,1)); fog(.020,24,(.70,.84,1)); cam((-.35,-5.6,.45),(.12,1,.05),40,3.2,(0,.6,0))
# ---- small round blue cells
@scene
def cells():
    world((.020,.026,.045),1); r=random.Random(17); mb=mat((.30,.42,.86),.22,trans=.85,ior=1.10,coat=.3); nu=mat((.10,.07,.36),.45,coat=.3,noise=(7,(.19,.12,.50),(1,1,1),.5)); mr=mat((.92,.42,.20),.22,trans=.85,ior=1.10,coat=.3); nr=mat((.52,.13,.04),.45,coat=.3,noise=(7,(.70,.24,.07),(1,1,1),.5)); P=[(0,0,0,.62)]
    for _ in range(9000):
        if len(P)>=88: break
        x,y,z,q=r.uniform(-5.2,5.2),r.uniform(-1.2,6),r.uniform(-2.8,2.8),r.uniform(.46,.68)
        if all((x-a)**2+(y-b)**2+(z-c)**2>((q+d)*.90)**2 for a,b,c,d in P): P.append((x,y,z,q))
    for k,(x,y,z,q) in enumerate(P):
        s=(r.uniform(.92,1.08),r.uniform(.92,1.08),r.uniform(.92,1.08)); hot=k==0; ball(mr if hot else mb,(x,y,z),q,s); ball(nr if hot else nu,(x+r.uniform(-.06,.06),y+.03,z+r.uniform(-.06,.06)),q*.70,s)
    spot((-4.0,-4.4,4.2),(0,0,0),1100,(1,.88,.72),44,.9,.2); area((4.2,-3.0,-1.5),(0,0,0),2.5,240,(.40,.60,1)); area((0,8,2),(0,0,0),6,900,(.42,.58,1)); fog(.030,22,(.62,.72,1)); cam((-.55,-5.4,.7),(.35,0,.05),46,2.8,(0,-.4,0))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S16[n](); render(n if k>1 else "t_"+n,k,sp)
