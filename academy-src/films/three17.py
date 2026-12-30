"""3D pictures of the films regression, production.  python3 three17.py name [scale samples]"""
from three16 import *
from three16 import _curve,_open
S17={}
def scene(f): S17[f.__name__]=f; return f
def _wheel(rim,sp,x,y,z,R_):
    O=[ring(rim,(0,0,0),R_,.030),cyl(sp,(0,0,0),.055,.16)]+[tube(sp,[(0,0,0),(R_*cos(a),R_*sin(a),0)],.013) for a in [k*pi/6 for k in range(12)]]; e=group(O,(x,y,z),0,1); e.rotation_euler=(pi/2,0,0); return e
# ---- a juice cart on an empty square
@scene
def cart():
    world((.34,.36,.44),1.0); r=random.Random(6); C_=[mat(tuple(v*q for v in(.145,.140,.142)),.38,coat=.25) for q in(.80,.92,1.0,1.12)]; O=[]
    for j in range(46):
        for i in range(-26,27): O.append(box(r.choice(C_),(i*.36+(.18 if j%2 else 0),-3.4+j*.36,-.03+r.uniform(-.006,.006)),(.335,.335,.06),bevel=.02))
    box(mat((.05,.05,.052),.9),(0,8,-.08),(60,60,.05),bevel=0)
    tl=mat((.05,.27,.27),.4,coat=.4); cr=mat((.80,.74,.60),.55); wd=wood((.22,.115,.052),(.34,.195,.095),.4); st=mat((.55,.56,.58),.25,1); og=mat((.90,.34,.035),.45,noise=(60,(.82,.28,.03),(1,1,1),.25)); lf=mat((.10,.26,.06),.6); gl=mat((.92,.97,1),.03,trans=1,ior=1.15); ju=mat((.95,.42,.04),.2,coat=.5); pa=mat((.86,.83,.74),.85); ink=mat((.05,.05,.06),.7); rd=mat((.66,.12,.05),.6)
    O=[box(tl,(0,0,.72),(1.9,.86,.62),bevel=.02),box(wd,(0,-.02,1.06),(2.1,1.02,.06),bevel=.012)]+[box(cr,(x,-.435,.72),(.50,.012,.42),bevel=.01) for x in(-.60,0,.60)]+[tube(st,[(sx*.93,sy*.40,1.09),(sx*.93,sy*.40,2.22)],.022) for sx in(-1,1) for sy in(-1,1)]+[tube(wd,[(.95,sy*.34,.86),(1.62,sy*.32,.96)],.028) for sy in(-1,1)]+[tube(st,[(.80,sy*.30,.42),(.84,sy*.30,.0)],.026) for sy in(-1,1)]
    n=12
    for k in range(n):
        x=-1.10+k*2.2/n+1.1/n; m=cr if k%2 else rd
        for sy in(-1,1): O.append(box(m,(x,sy*.31,2.33),(2.2/n-.004,.70,.022),(-sy*.32,0,0),bevel=0)); O.append(cyl(m,(x,sy*.645,2.205),2.2/n/2,.020,(pi/2,0,0),n=24))
    for lv,(nx,ny) in enumerate(((5,4),(4,3),(3,2),(2,1))):
        for i in range(nx):
            for j in range(ny): O.append(ball(og,(-.60+(i-(nx-1)/2)*.150,.05+(j-(ny-1)/2)*.150,1.165+lv*.108),.076,(1,1,.95),(r.random()*3,r.random()*3,0)))
    O+=[ball(lf,(-.60+r.uniform(-.3,.3),-.20+r.uniform(-.06,.05),1.115),.05,(1,.45,.08),(0,.2,r.uniform(0,6))) for _ in range(5)]
    for i in range(4): x=.02+i*.145; O+=[lathe(gl,[(.001,1.095),(.040,1.095),(.052,1.265),(.048,1.265),(.037,1.105),(.001,1.105)],(x,-.24,0),40)]; O+=[lathe(ju,[(.001,1.107),(.0365,1.107),(.0455,1.228),(.001,1.228)],(x,-.24,0),40)] if i<2 else []
    O+=[lathe(st,[(.001,1.09),(.13,1.09),(.10,1.12),(.045,1.16),(.045,1.42),(.13,1.50),(.12,1.53),(.02,1.50),(.001,1.62)],(.62,.16,0),48)]; group(O,(.35,1.2,0),-.20,1)
    for x,y in((-.42,.78),(1.06,.46)): _wheel(wd,wd,x,y,.36,.36).rotation_euler=(pi/2,0,-.20)
    g=[box(pa,(0,0,.006),(.42,.30,.010),bevel=0),text(ink,"20°   20",(0,.05,.012),.062),text(ink,"30°   80",(0,-.035,.012),.062),text(rd,"15°   ?",(0,-.12,.012),.062)]; e=group(g,(.98,.70,1.115),-.20,1); e.rotation_euler=(.0,0,-.20)
    hw=[mat(c,.9) for c in((.36,.27,.20),(.42,.33,.23),(.30,.24,.22),(.40,.29,.24))]; wn=mat((.05,.06,.08),.25,coat=.5); wl=mat((1,.72,.36),.5,em=2.2); rf=mat((.16,.075,.050),.85); x=-15
    k=0
    while x<16:
        w=r.uniform(2.3,3.3); h=r.uniform(4.6,6.6); box(hw[k%4],(x+w/2,15.5,h/2),(w-.03,3,h),bevel=0); box(rf,(x+w/2,14.8,h+.12),(w+.1,3.2,.25),bevel=0)
        for i in range(int(w/.9)):
            for j in range(int((h-.6)/1.35)): box(wl if r.random()<.10 else wn,(x+.62+i*.92,13.98,1.3+j*1.35),(.46,.05,.80),bevel=0)
        x+=w; k+=1
    for x in(-5.4,6.6): cyl(mat((.03,.03,.035),.5,.5),(x,8.5,1.7),.05,3.4); ball(mat((1,.80,.50),.4,em=12),(x,8.5,3.5),.15); point((x,8.3,3.4),90,(1,.72,.40),.15)
    sun(3.0,(1.28,0,-.75),(1,.70,.42),.03); area((-4,-4,5),(0,1,1),4,240,(.62,.74,1)); fog(.016,50,(1,.84,.70)); cam((-1.15,-3.9,1.62),(.52,1.2,1.12),34,4.5,(.35,.8,1.3))
# ---- a net in the deep sea
def _fish(m,b,loc,rz,s):
    P=[]; n=18
    for i in range(n+1): u=i/n; P.append((.001+.115*(sin(pi*u**.72))**.85*(1-.10*u),u))
    o=lathe(m,P,(0,0,0),24); o.scale=(.46,1,1); O=[o,mesh(b,[(0,.02,.97),(0,.17,1.22),(0,.05,1.13),(0,-.05,1.13),(0,-.17,1.22),(0,-.02,.97)],[(0,1,2,3,4,5)],smooth=False),mesh(b,[(0,.10,.36),(0,.215,.56),(0,.085,.70)],[(0,1,2)],smooth=False)]+[ball(mat((.02,.02,.02),.2,coat=1),(sx*.032,.026,.135),.016) for sx in(-1,1)]
    e=group(O,loc,0,s); e.rotation_euler=(pi/2,0,rz); return e
@scene
def net():
    world((.004,.016,.030),1); r=random.Random(11); sd=mat((.105,.115,.115),.95,noise=(5,(.16,.165,.155),(1,1,1),.6)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=200,y_subdivisions=200,size=30); g=bpy.context.object
    for v in g.data.vertices: v.co.z=.16*nz.noise(V((v.co.x*.4,v.co.y*.4,0)))+.03*nz.noise(V((v.co.x*2.2,v.co.y*2.2,4)))
    put(g,sd,(0,8,-.02),smooth=True); rp=mat((.62,.50,.26),.85); fl=mat((.72,.22,.05),.45,coat=.4); ld=mat((.16,.165,.175),.5,.7); si=mat((.40,.50,.56),.26,.55,coat=.6); sb=mat((.26,.34,.40),.4,.3)
    W_,H_=22,12; pt=lambda u,v:(-2.5+5.0*u,1.5+1.35*sin(pi*u)+1.0*sin(pi*v*.9)*(.55+.45*sin(pi*u)),.05+1.65*v*(.72+.28*sin(pi*u))+.04*sin(u*23+v*9))
    for i in range(W_*2+1):
        for d in(-1,1):
            P=[]
            for j in range(H_+1):
                q=i/2+d*j/2
                if 0<=q<=W_: P.append(pt(q/W_,j/H_))
            len(P)>1 and tube(rp,P,.0062)
    tube(rp,[pt(i/60,1) for i in range(61)],.020); tube(rp,[pt(i/60,0) for i in range(61)],.020)
    for i in range(1,12): x,y,z=pt(i/12,1); ball(fl,(x,y,z+.02),.075,(1.3,1,1)); x,y,z=pt(i/12-.04,0); ball(ld,(x,y,z),.045)
    for k in range(26): u=r.gauss(.60,.10); v=r.uniform(.18,.80); x,y,z=pt(min(.92,max(.1,u)),v); _fish(si,sb,(x,y-.35-r.random()*.8,z),r.choice((1.35,1.7,-1.5))+r.uniform(-.35,.35),r.uniform(.30,.48))
    for k in range(3): _fish(si,sb,(-1.6+k*.8,-.2+k*.4,.55+.3*k),1.5+r.uniform(-.3,.3),.36)
    for k in range(60): ball(mat((.55,.75,.85),.4,em=.9),(r.uniform(-4,4),r.uniform(-1.5,5),r.uniform(.1,3)),r.uniform(.003,.010))
    for k in range(9): x,y=r.uniform(-3.4,3.4),r.uniform(-.4,1.2); ball(sd,(x,y,.02),r.uniform(.05,.16),(1.2,1,.6))
    spot((-2.6,-2.8,3.4),(.2,1.8,.7),700,(.70,.92,1),46,.9,.15); spot((3.0,-1.2,3.8),(.4,2.2,.6),260,(.40,.75,1),50,.9,.2); area((0,8,4),(0,2,1),5,130,(.12,.42,.62)); fog(.085,26,(.35,.72,.85)); cam((-.95,-3.3,1.02),(.28,2,.86),33,4,(.3,1.6,.8))
# ---- the morning after the party
@scene
def party():
    world((.13,.16,.22),1); r=random.Random(15); wa=mat((.40,.42,.44),.92); box(wa,(0,3.4,2),(14,.1,5),bevel=0); tb=mat((.74,.72,.66),.7); box(tb,(0,.6,-.04),(4.6,2.0,.08),bevel=.015); cl_=[mat(c,.5,coat=.3) for c in((.72,.10,.06),(.90,.55,.06),(.08,.34,.60),(.10,.48,.32),(.82,.80,.74))]
    pl=mat((.86,.86,.84),.3,coat=.6); ck=mat((.30,.135,.055),.95,noise=(18,(.40,.20,.09),(1,1,1),.4)); ic=mat((.88,.80,.70),.55); lathe(pl,[(.001,.0),(.40,.0),(.52,.03),(.525,.04),(.38,.015),(.001,.014)],(-.10,.30,0),96)
    def wedge(a0,a1,R_,z0,z1,m):
        n=48; A=[a0+(a1-a0)*i/n for i in range(n+1)]; v=[(0,0,z0),(0,0,z1)]+[(R_*cos(a),R_*sin(a),z) for a in A for z in(z0,z1)]; f=[(2+2*i,4+2*i,5+2*i,3+2*i) for i in range(n)]+[(1,3+2*i,5+2*i) for i in range(n)]+[(0,4+2*i,2+2*i) for i in range(n)]+[(0,2,3,1),(0,1,3+2*n,2+2*n)]; return mesh(m,v,f,smooth=False)
    O=[]; 
    for z0,z1,m in((.02,.10,ck),(.10,.125,ic),(.125,.205,ck),(.205,.235,ic)): O.append(wedge(-.55,3.35,.34 if m is ck else .347,z0,z1,m))
    for k in range(9): a=-.35+k*.43; O.append(ball(cl_[k%4],(.27*cos(a),.27*sin(a),.258),.030))
    cn=mat((.86,.84,.78),.5); wk=mat((.02,.02,.02),.9)
    for x,y,h in((.05,.13,.15),(-.10,.07,.10),(.16,.02,.12)): O+=[cyl(cn,(x,y,.235+h/2),.013,h),tube(wk,[(x,y,.235+h),(x+.006,y,.262+h)],.003)]
    group(O,(-.10,.30,0),0,1); [ball(ck,(.05+r.gauss(0,.14),.02+r.gauss(0,.07),.022),r.uniform(.006,.018)) for _ in range(40)]
    for k in range(420): x,y=r.uniform(-2.1,2.1),r.uniform(-.38,1.5); math.hypot(x+.1,y-.3)>.53 and box(cl_[k%5],(x,y,.004),(.030,.018,.0015),(r.uniform(-.25,.25),r.uniform(-.25,.25),r.uniform(0,3)),bevel=0)
    gl=mat((.93,.97,1),.02,trans=1,ior=1.16)
    for x,y,t in((.86,.62,0),(1.18,.36,0),(-1.10,.72,0),(1.05,-.02,1)): o=lathe(gl,[(.001,.004),(.075,.004),(.078,.010),(.010,.020),(.008,.20),(.030,.23),(.052,.32),(.050,.46),(.046,.46),(.048,.32),(.026,.236),(.001,.222)],(0,0,0),48); e=group([o],(x,y,.052 if t else 0),0,1); e.rotation_euler=(pi/2-.03,0,.9) if t else (0,0,0)
    for x,y,z,m,q in((-1.62,2.4,2.12,0,.36),(-1.18,2.7,1.62,2,.33),(1.62,2.5,.62,1,.34),(2.05,2.8,1.0,3,.31)): ball(cl_[m],(x,y,z),q,(1,1,1.16)); tube(cn,[(x,y,z-q*1.16),(x+.04,y,z-q*1.16-.3),(x-.02,y,z-q*1.16-.6)],.004)
    for q in range(3):
        P=[(-3+6*i/40,3.25,2.95-.30*sin(pi*((i/40*3)%1))) for i in range(41)]
    tube(cn,P,.006); [mesh(cl_[i%5],[(P[i][0]-.12,3.22,P[i][2]),(P[i][0]+.12,3.22,P[i][2]),(P[i][0],3.22,P[i][2]-.25)],[(0,1,2)],smooth=False) for i in range(1,40,2)]
    for x,y,a,m in((-1.0,.02,.4,1),(.62,1.05,2.1,2)): e=group([cone(cl_[m],(0,0,.17),.13,.34,(0,0,0)),ball(cl_[4],(0,0,.35),.035)],(x,y,.10),0,1); e.rotation_euler=(pi/2-.35,0,a)
    fr=mat((.80,.79,.76),.6); spot((-4.6,-1.6,3.2),(.1,.4,.1),900,(1,.84,.64),40,.6,.05); area((3.6,-2.4,2.8),(0,.4,.2),2,90,(.56,.72,1)); area((-3,2.4,3),(0,.6,.2),2.5,110,(.75,.86,1)); fog(.012,16,(1,.92,.82)); cam((-.62,-2.75,1.22),(.10,.62,.40),36,4,(-.1,.2,.2))
# ---- a garden in the morning
def _leaf(m,b,t,w,bend=.25):
    b=V(b); t=V(t); d=t-b; L=d.length; s=d.cross(V((0,0,1))); s=s.normalized() if s.length>.01 else V((1,0,0)); n=7; v=[]
    for i in range(n+1): u=i/n; p=b+d*u+V((0,0,1))*(-bend*L*u*u+bend*.5*L*u); q=w*sin(pi*min(.98,u*.94+.05))**.8; v+=[tuple(p-s*q+V((0,0,.15*q))),tuple(p),tuple(p+s*q+V((0,0,.15*q)))]
    return mesh(m,v,[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(n) for j in range(2)])
@scene
def garden():
    world((.36,.44,.52),1.0); r=random.Random(19); so=mat((.085,.050,.030),.97,noise=(9,(.14,.085,.050),(1,1,1),.7)); gr=mat((.055,.12,.030),.95,noise=(3,(.09,.16,.045),(1,1,1),.5)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=360,y_subdivisions=360,size=26); g=bpy.context.object
    for v in g.data.vertices: v.co.z=.10*abs(sin(v.co.y*2.6))+.05*nz.noise(V((v.co.x*3,v.co.y*3,0)))+.02*nz.noise(V((v.co.x*11,v.co.y*11,3)))
    put(g,so,(0,5.2,-.06),smooth=True); box(gr,(0,26,-.1),(80,30,.1),bevel=0); G_=[mat(c,.55,coat=.25) for c in((.10,.30,.055),(.15,.38,.075),(.075,.24,.06),(.20,.40,.12))]; rd=mat((.72,.06,.035),.3,coat=.7); wd=wood((.24,.14,.075),(.36,.22,.12),.6)
    for j in range(5):
        y=.55+j*1.208
        for i in range(-6,7):
            x=i*.62+r.uniform(-.06,.06); m=G_[r.randrange(4)]
            if j%2==0:
                for k in range(15): a=k*2.4; q=.12+.018*k; h=.36-.018*k; _leaf(G_[(k+i)%4],(x,y,.06),(x+q*cos(a),y+q*sin(a),.06+h),.055+.004*k,.22)
            else:
                H_=r.uniform(.75,1.05); tube(wd,[(x+.05,y+.05,0),(x+.05,y+.05,1.2)],.010); tube(G_[0],[(x,y,0),(x+.02,y,H_*.5),(x,y+.02,H_)],.012)
                for k in range(11): a=k*2.4; z=.14+(H_-.1)*k/11; q=.26-.012*k; _leaf(G_[(k+i)%4],(x,y,z),(x+q*cos(a),y+q*sin(a),z+.10),.055,.35)
                for k in range(4): a=k*2+r.random(); z=.25+.16*k; ball(rd,(x+.10*cos(a),y+.10*sin(a)-.03,z),.045,(1,1,.9))
    zi=mat((.52,.55,.56),.30,.9,noise=(7,(.62,.65,.66),(1,1,1),.2)); O=[lathe(zi,[(.001,.0),(.23,.0),(.235,.015),(.225,.03),(.21,.42),(.215,.435),(.20,.435),(.195,.03),(.001,.02)],(0,0,0),72),tube(zi,[(.20,0,.08),(.42,0,.30),(.62,0,.56)],.032),lathe(zi,[(.001,.0),(.085,.0),(.085,.012),(.035,.07),(.030,.09)],(0,0,0),40),tube(zi,[(-.20,0,.10),(-.40,0,.22),(-.40,0,.42),(-.12,0,.62),(.06,0,.58),(.14,0,.43)],.020)]; O[2].location=(.665,0,.62); O[2].rotation_euler=(0,-2.3,0); group(O,(-.52,-.38,.02),-.42,1.05)
    hd=mat((.18,.19,.20),.45,.8); e=group([cyl(wd,(0,0,.62),.018,1.25),box(hd,(0,-.05,.02),(.17,.015,.15),(.5,0,0),bevel=.004)],(1.08,-.22,.05),0,1); e.rotation_euler=(-.26,.30,0)
    for k in range(26): x=-12+k; box(wd,(x*.42,7.2,.55),(.16,.03,1.1+.06*(k%2)),bevel=0)
    for z in(.35,.85): box(wd,(0,7.24,z),(12,.03,.07),bevel=0)
    tk=mat((.07,.05,.035),.95)
    for x,y,s in((-7,16,5),(-2.5,20,6),(4,17,5.5),(9,21,6.5)): tree(tk,x,y,s,int(x*3+50)); [ball(G_[2],(x+r.gauss(0,.8),y+r.gauss(0,.8),s*.72+r.gauss(0,.6)),r.uniform(.5,1.0)) for _ in range(16)]
    sun(5.0,(1.12,0,-.95),(1,.78,.50),.02); area((-3,-4,4),(0,1,.4),4,170,(.66,.80,1)); fog(.016,60,(1,.90,.74)); cam((-1.30,-2.75,1.10),(.22,1.6,.38),32,5,(-.2,.0,.35))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S17[n](); render(n if k>1 else "t_"+n,k,sp)
