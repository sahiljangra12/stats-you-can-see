"""3D pictures of the films tools, trust, cluster, stream, land.  python3 three14.py name [scale samples]"""
from three13 import *
from three4 import _water
from math import sqrt
S14={}
def scene(f): S14[f.__name__]=f; return f
# ---- an open book under a lamp, shelves behind it
def _open(pa,co,ink,loc,rz,s,r):
    O=[box(co,(0,0,.012),(1.30,.92,.024),bevel=.008)]
    for d in(-1,1):
        n=22; vs=[]; 
        for i in range(n+1):
            u=i/n; x=d*(.004+.60*u); z=.030+.085*sin(min(1,u*2.1)*pi*.5)*(1-u*.80)
            vs+=[(x,-.42,z),(x,.42,z),(x,-.42,.026),(x,.42,.026)]
        f=[]
        for i in range(n): a=4*i; f+=[(a,a+4,a+5,a+1),(a,a+2,a+6,a+4),(a+1,a+5,a+7,a+3)]
        a=4*n; f.append((a,a+1,a+3,a+2)); O.append(mesh(pa,vs,f,smooth=False))
        for k in range(19):
            y=.34-k*.037; w=r.uniform(.40,.47) if k%6!=5 else r.uniform(.12,.3); P=[]
            for i in range(9): u=.13+(w/.60)*i/8; P.append((d*(.004+.60*u) if d>0 else -.604+.60*(u-.02)+.0,y,.0335+.085*sin(min(1,(u if d>0 else 1.006-u+.02)*2.1)*pi*.5)*(1-(u if d>0 else 1.006-u+.02)*.80)))
            O.append(tube(ink,P,.0042))
    return group(O,loc,rz,s)
def _shelves(y,r,z1=5,x0=-6,x1=6):
    sh=wood((.075,.036,.018),(.14,.070,.034),.4); L=[mat(c,.5,coat=.2) for c in((.13,.030,.025),(.030,.050,.085),(.035,.070,.048),(.16,.10,.045),(.09,.045,.030),(.12,.11,.09))]; go=mat((.75,.52,.20),.3,1)
    q=0
    while q*.62<z1:
        z=q*.62; box(sh,(0,y,z),(x1-x0,.5,.04),bevel=0); x=x0
        while x<x1:
            w=r.uniform(.05,.12); h=r.uniform(.38,.54); m=r.choice(L); box(m,(x+w/2,y-.05,z+.02+h/2),(w-.006,.34,h),(0,r.choice((0,0,0,.05)),0),bevel=.006); r.random()<.5 and box(go,(x+w/2,y-.222,z+.02+h*.8),(w*.7,.004,.012),bevel=0); x+=w
        q+=1
def _lamp(br,gl,x,y,z=0,s=1):
    group([lathe(br,[(.001,0),(.17,0),(.175,.02),(.12,.045),(.03,.06),(.018,.10),(.016,.62),(.03,.64),(.001,.66)],(0,0,0),48),lathe(gl,[(.05,.72),(.12,.70),(.30,.56),(.31,.55),(.12,.685),(.05,.705)],(0,0,0),64)],(x,y,z),0,s)
    point((x,y,z+.55*s),38*s*s,(1,.70,.36),.05)
@scene
def reading():
    world((.016,.018,.026),1); r=random.Random(12); tb=wood((.075,.036,.018),(.14,.072,.036),.28); box(tb,(0,.6,-.05),(9,3.6,.1),bevel=.01); _shelves(4.6,r); br=mat((.72,.50,.20),.25,1); gl=mat((.03,.22,.12),.2,coat=.8); _lamp(br,gl,.92,.55,0,1.35)
    pa=mat((.86,.80,.68),.8); _open(pa,mat((.16,.035,.030),.5),mat((.09,.07,.06),.8),(-.05,-.10,0),.10,1.15,r)
    L=[mat(c,.45,coat=.25) for c in((.030,.055,.095),(.13,.030,.025),(.035,.075,.050))]
    for i,(rz,m) in enumerate(((.22,L[0]),(-.10,L[1]),(.35,L[2]))): group([box(m,(0,0,.075),(.80,.56,.15),bevel=.02),box(pa,(.02,0,.075),(.79,.53,.115),bevel=0)],(-1.45,.55,i*.15),rz,1)
    spot((-3.0,-2.6,3.6),(-.1,0,0),130,(1,.80,.55),34,.9,.15); area((3.0,1.2,3.2),(0,4.6,1.6),3,330,(.46,.60,1)); point((-2.4,3.4,2.5),26,(1,.62,.30),.2); fog(.022,18,(1,.88,.72)); cam((-.55,-3.35,1.75),(.02,.45,.42),38,4,(0,-.35,.1))
@scene
def postbox():
    world((.030,.034,.044),1); r=random.Random(3); tb=wood((.085,.040,.020),(.155,.078,.038),.28); box(tb,(0,1,-.05),(12,8,.1),bevel=0); pa=mat((.84,.78,.66),.85,noise=(40,(.74,.67,.54),(1,1,1),.05)); wx=mat((.52,.030,.022),.35,coat=.5); br=mat((.80,.56,.22),.22,1); ink=mat((.08,.06,.07),.8)
    def env(x,y,rz,open_=0): 
        O=[box(pa,(0,0,.006),(1.10,.70,.012),bevel=.004),mesh(mat((.80,.73,.60),.85),[(-.55,.35,.014),(.55,.35,.014),(0,-.05,.017)],[(0,1,2)],smooth=False),lathe(wx,[(.001,.018),(.070,.018),(.076,.026),(.066,.034),(.050,.030),(.001,.031)],(0,-.05,0),40)]; return group(O,(x,y,0),rz,1)
    env(-.72,.42,.18); env(.95,1.05,-.32); env(-1.5,1.5,.5)
    group([box(pa,(0,0,.008),(.92,1.18,.004),(0,0,0),bevel=0)]+[tube(ink,[(-.36+.72*i/14*(1 if k%5!=4 else .5),.44-k*.072+.010*sin(i*2.1+k),.0125) for i in range(15)],.0045) for k in range(12)],(.30,-.32,.0),-.12,1)
    K=[ring(br,(0,0,0),.105,.020),cyl(br,(.33,0,0),.018,.46,(0,pi/2,0)),box(br,(.50,-.055,0),(.035,.10,.024),bevel=.004),box(br,(.44,-.045,0),(.030,.08,.024),bevel=.004),ball(br,(.115,0,0),.030)]; group(K,(-.35,-.62,.026),.42,1.5)
    spot((-3.0,-2.8,3.2),(0,-.1,0),330,(1,.79,.52),34,.9,.12); area((3.2,-1.4,2.4),(0,0,0),1.8,70,(.44,.62,1)); area((0,5,3),(0,.5,0),3,90,(.7,.8,1)); fog(.014,18,(1,.92,.82)); cam((-.25,-2.65,1.62),(.02,.02,.0),42,3.4,(-.1,-.5,.03))
# ---- a signpost in the fog
def _post(b):
    world((.42,.47,.55),1.7); r=random.Random(7); ea=mat((.060,.070,.038),.95,noise=(3,(.095,.085,.050),(1,1,1),.4)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=220,size=60); g=bpy.context.object
    f=lambda x,y:.30*nz.noise(V((x*.16,y*.16,3)))+.05*nz.noise(V((x*1.3,y*1.3,1)))-.10*max(0,1-abs(x-1.0*sin(y*.22)-.35*y*(.3 if y>0 else 0))/.75)
    for v in g.data.vertices: x,y,_=v.co; y+=22; v.co.z=f(x,y)
    put(g,ea,(0,22,0),smooth=True)
    wd=wood((.17,.12,.080),(.27,.20,.14),.75); ink=mat((.045,.040,.036),.8); z=f(-1.0,1.6); O=[cyl(wd,(0,0,1.35),.062,2.9,n=16),cone(wd,(0,0,2.86),.075,.12,(0,0,0))]
    def arm(z,d,L,t,rz,ti):
        h=.27; s=1 if d>0 else -1; P=[(0,-h/2),(L*.86,-h/2),(L,0),(L*.86,h/2),(0,h/2)]; P=[(s*(x-.16),q) for x,q in P]; vs=[(x,-.022,q) for x,q in P]+[(x,.022,q) for x,q in P]; n=5; fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        o=mesh(wd,vs,fs,smooth=False); T=[o]; 
        if t: T.append(text(ink,t,(s*(L*.45-.16),-.026,-.055),.19,(pi/2,0,0)))
        e=group(T,(0,-.075,z),0,1); e.rotation_euler=(0,ti,rz); return e
    if not b: E=[arm(2.42,1,1.25,"certainly",-.16,.02),arm(2.02,-1,1.15,"perhaps",.14,-.03),arm(1.62,1,.95,"",.35,.04)]
    else: E=[arm(2.42,1,1.25,"",-.16,.02),arm(2.02,-1,1.45,"I do not know",.10,-.02)]
    e=group(O,(-1.0,1.6,z),0,1)
    for a in E: a.parent=e
    gr=mat((.10,.115,.055),.9)
    GV,GF=[],[]
    for _ in range(9000):
        x,y=r.uniform(-4.5,4.5),r.uniform(-2.2,8); 
        if abs(x-1.0*sin(y*.22)-.35*y*(.3 if y>0 else 0))<.62: continue
        h=r.uniform(.06,.22); a=r.uniform(0,pi); z_=f(x,y)-.01; n_=len(GV); GV+=[(x-.007*cos(a),y-.007*sin(a),z_),(x+.007*cos(a),y+.007*sin(a),z_),(x+r.uniform(-.35,.35)*h,y+r.uniform(-.35,.35)*h,z_+h)]; GF.append((n_,n_+1,n_+2))
    mesh(gr,GV,GF,smooth=False); bk=mat((.05,.045,.042),.9)
    for x,y,s in((3.6,12,1.),(-4.8,15,1.3),(6.5,19,1.4),(-8,24,1.6)):
        def br_(p,d,L,w,k):
            q=(p[0]+d[0]*L,p[1]+d[1]*L,p[2]+d[2]*L); tube(bk,[p,((p[0]+q[0])/2+r.uniform(-.05,.05)*L,(p[1]+q[1])/2,(p[2]+q[2])/2),q],w)
            if k: [br_(q,(lambda v:tuple(c/math.sqrt(sum(e*e for e in v)) for c in v))((d[0]+r.uniform(-.8,.8),d[1]+r.uniform(-.8,.8),d[2]+r.uniform(-.1,.45))),L*r.uniform(.62,.80),w*.62,k-1) for _ in range(3)]
        br_((x,y,f(x,y)-.1),(0,0,1),1.7*s,.14*s,4)
    sun(3.4,(.95,0,-.6),(1,.86,.68),.12); area((-5,-4,5),(-1,1.6,1.6),4,260,(1,.88,.72)); fog(.042,60,(.86,.90,.96))
    if not b: cam((.55,-3.75,1.45),(-.28,1.6,1.72),32,8,(-1,1.6,2))
    else: cam((-1.75,-2.75,1.62),(-.72,1.6,1.95),34,8,(-1,1.6,2))
@scene
def signpost(): _post(0)
@scene
def signpostb(): _post(1)
# ---- a hall full of machines
def _hall(b):
    world((.010,.014,.022),1); r=random.Random(9); fl=mat((.045,.050,.060),.16,coat=.4); box(fl,(0,14,-.05),(20,50,.1),bevel=0); jo=mat((.015,.017,.020),.5); [box(jo,(0,-4+i*.9,.001),(4,.012,.004),bevel=0) for i in range(44)]; [box(jo,(-.9+i*.9,14,.001),(.012,50,.004),bevel=0) for i in range(3)]
    ck=mat((.020,.022,.027),.35,.3); fr=mat((.050,.055,.065),.3,.6); bl=mat((.10,.45,1),.4,em=16); gn=mat((.15,1,.45),.4,em=12); am=mat((1,.55,.12),.4,em=16); rd=mat((1,.06,.03),.4,em=28); ce=mat((.75,.86,1),.5,em=5)
    for q in range(18):
        y=.2+q*.92
        for s in(-1,1):
            x=s*1.55; bad=b and s>0 and q==2; box(ck,(x+s*.45,y,1.15),(.9,.88,2.3),bevel=.012); [box(fr,(x-s*.006,y+d,1.15),(.03,.035,2.28),bevel=.003) for d in(-.42,.42)]
            for k in range(20):
                z=.18+k*.105; box(fr,(x-s*.004,y,z),(.018,.78,.082),bevel=.004)
                if q<11:
                    for j in range(r.randint(2,5)): m=rd if bad else r.choice((bl,bl,bl,gn,bl)); box(m,(x-s*.018,y-.32+j*.055+r.choice((0,.30)),z+r.choice((-.018,.018))),(.008,.018,.012),bevel=0)
                elif r.random()<.7: box(rd if bad else bl,(x-s*.018,y+r.uniform(-.3,.3),z),(.008,.05,.014),bevel=0)
            if bad: point((x-s*.35,y,1.2),30,(1,.10,.05),.3)
    for i in range(9): box(ce,(0,1+i*2.1,2.95),(.34,1.3,.03),bevel=0); point((0,1+i*2.1,2.75),16,(.72,.85,1),.3)
    box(mat((.030,.034,.040),.6),(0,14,3.05),(8,50,.05),bevel=0); fog(.030,40,(.62,.76,1)); area((-.4,-3.5,2.2),(0,1,1),1.5,22,(1,.80,.58))
    if not b: cam((-.42,-2.9,1.30),(.16,6,1.26),27,5,(0,1.8,1.2))
    else: cam((-.95,-1.35,1.45),(.95,2.4,1.12),30,4,(1.5,2,1.2))
@scene
def hall(): _hall(0)
@scene
def hallb(): _hall(1)
# ---- a river that does not end, seen from a bridge
@scene
def stream():
    world((.46,.40,.46),1.5); r=random.Random(6); wa=_water(120,.055,620); put(wa,mat((.012,.024,.030),.06),(0,56,0),smooth=True); gr=mat((.040,.060,.026),.95,noise=(2,(.075,.080,.034),(1,1,1),.5)); mid=lambda y:3.4*sin(y*.055+.2)-.55
    nx,ny=60,150
    for s in(-1,1):
        vs=[]
        for j in range(ny+1):
            y=-4+j*.62
            for i in range(nx+1): u=i/nx; d=u**1.7*26; vs.append((mid(y)+s*(2.3+.35*nz.noise(V((y*.35,s*3,0)))+d),y,-.12+.75*min(1,d*.9)**.7+.9*nz.noise(V((d*.16+s*9,y*.13,1)))*min(1,d*.25)+.05*nz.noise(V((d*2.1,y*2.1,s)))+.055*d))
        fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; mesh(gr,vs,fs,smooth=True)
    tk=mat((.040,.032,.028),.9); lf=[mat(c,.9) for c in((.045,.075,.030),(.075,.080,.028),(.13,.085,.026))]
    for _ in range(95):
        s=r.choice((-1,1)); y=r.uniform(5,82); d=r.uniform(1.2,15); x=mid(y)+s*(2.5+d); h=r.uniform(1.6,3.2); z=.55+.055*d; cyl(tk,(x,y,z+h*.25),.07,h*.6,n=8); m=r.choice(lf)
        for k in range(7): a=r.uniform(0,2*pi); rock(m,(x+cos(a)*h*.17,y+sin(a)*h*.17,z+h*(.45+.10*k)),h*(.27-.022*k),(1,1,.9),3.6,.30,4,r.randint(0,999))
    st=mat((.13,.12,.115),.9,noise=(6,(.20,.185,.17),(1,1,1),.4))
    for _ in range(24): y=r.uniform(.5,14); s=r.choice((-1,1)); rock(st,(mid(y)+s*r.uniform(1.5,2.4),y,-.02),r.uniform(.12,.34),(1,1,.6),1.4,.3,4,r.randint(0,99))
    [box(mat(tuple(p*(1-q)+w*q for p,w in zip((1,.60,.30),(.40,.34,.44))),.5,em=1.9*(1-q)+.75*q),(0,120+.1*i,-1+i*1.1),(260,.05,1.12),bevel=0) for i in range(34) for q in((min(1,i/16))**.7,)]; sun(6.5,(1.33,0,.10),(1,.62,.34),.03); area((0,-4,7),(0,6,0),6,260,(.55,.68,1)); fog(.006,130,(1,.80,.66)); cam((.25,-4.6,2.25),(-.05,8,.35),30,9,(0,5,0))
# ---- light at the end of the tunnel
@scene
def tunnel():
    world((.012,.014,.018),1); r=random.Random(5); br=mat((.105,.075,.060),.9,noise=(9,(.16,.12,.10),(1,3,1),.5)); n=20; R_=2.1; Z=1.35
    for q in range(64):
        y=-3+q*.42; k=0
        for i in range(n+1):
            a=-.35+(pi+.70)*i/n; x,z=R_*cos(a),Z+R_*sin(a); box(br,(x,y+(.21 if i%2 else 0),z),(.12,.405,.392),(0,-a,0),bevel=.018)
    lathe(mat((.03,.024,.02),.95),[(2.28,-6),(2.28,24.2)],(0,0,Z),64,(-pi/2,0,0)); gv=mat((.075,.070,.066),.95,noise=(14,(.13,.12,.11),(1,1,1),.6)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=100,y_subdivisions=400,size=1); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.05*nz.noise(V((x*34,y*250,0)))+.03*nz.noise(V((x*90,y*700,3)))
    put(g,gv,(0,16,.02),scale=(4.4,42,1),smooth=True); sl=wood((.075,.052,.036),(.12,.085,.060),.8); st=mat((.50,.50,.52),.16,1); [box(sl,(0,-3+i*.62,.075),(2.35,.24,.12),bevel=.01) for i in range(56)]
    for s in(-1,1): box(st,(s*.72,14,.215),(.07,40,.04),bevel=.008); box(st,(s*.72,14,.165),(.025,40,.09),bevel=0); box(st,(s*.72,14,.135),(.13,40,.02),bevel=0)
    sk=mat((1,.88,.68),.5,em=26); box(sk,(0,27,2.2),(9,.1,9),bevel=0); area((0,25,2.4),(0,10,.6),3.2,2300,(1,.82,.58)); la=mat((1,.60,.22),.4,em=36); [ (ball(la,(s*1.93,y,1.95),.045),point((s*1.75,y,1.95),16,(1,.60,.26),.05)) for y,s in((1.6,-1),(6.6,1),(11.6,-1))]; area((-1,-3.4,2.2),(0,1,.4),1.2,16,(.50,.66,1)); fog(.030,40,(1,.86,.68)); cam((.30,-2.55,1.18),(-.04,8,1.42),27,8,(0,3,.3))
# ---- above the Earth, and on the ground
@scene
def orbit():
    world((.0015,.002,.004),1); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=256,ring_count=128); e=put(bpy.context.object,img("earth.png",.5,0,None,"rough.png"),(0,0,0),(0,0,0),(6.4,6.4,6.4),smooth=True); e.rotation_euler=(.52,.10,-1.25); e.location=(.8,7.4,-4.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=192,ring_count=96); at=bpy.data.materials.new("air"); at.use_nodes=True; nt=at.node_tree; nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); em=nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(.22,.48,1,1); tr=nt.nodes.new("ShaderNodeBsdfTransparent"); mx=nt.nodes.new("ShaderNodeMixShader"); lw=nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.30; pw=nt.nodes.new("ShaderNodeMath"); pw.operation="POWER"; pw.inputs[1].default_value=5; ml=nt.nodes.new("ShaderNodeMath"); ml.operation="MULTIPLY"; ml.inputs[1].default_value=.75; nt.links.new(lw.outputs[1],pw.inputs[0]); nt.links.new(pw.outputs[0],ml.inputs[0]); nt.links.new(ml.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); put(bpy.context.object,at,(.8,7.4,-4.6),scale=(6.47,6.47,6.47),smooth=True)
    al=mat((.70,.71,.73),.28,1); go=mat((.90,.60,.18),.30,1,noise=(26,(.70,.42,.10),(1,1,1),.6)); bk=mat((.02,.022,.026),.3); pv=mat((.010,.022,.075),.16,coat=.8); li=mat((.40,.42,.46),.3,1); gl=mat((.02,.03,.07),.05,coat=1)
    O=[box(go,(0,0,0),(.52,.52,.72),bevel=.02),box(al,(0,0,.38),(.56,.56,.04),bevel=.006),box(al,(0,0,-.38),(.56,.56,.04),bevel=.006),cyl(bk,(0,0,-.52),.17,.26),cyl(gl,(0,0,-.655),.145,.01),ring(al,(0,0,-.65),.16,.014),lathe(al,[(.001,0),(.10,.02),(.19,.075),(.20,.08),(.19,.082),(.10,.03),(.001,.012)],(.10,.0,.47),48),cyl(al,(.10,0,.44),.012,.10),box(bk,(-.262,-.05,.12),(.01,.2,.16),bevel=0)]
    for s in(-1,1):
        O.append(cyl(al,(s*.42,0,0),.018,.34,(0,pi/2,0)))
        for j in range(3):
            X=s*(.92+j*.66); O+=[box(pv,(X,0,0),(.62,.012,.56),bevel=0),box(al,(X,.010,0),(.64,.008,.58),bevel=0)]+[box(li,(X-.31+.62*q/6,-.0075,0),(.005,.004,.56),bevel=0) for q in range(7)]+[box(li,(X,-.0075,-.28+.56*q/4),(.62,.004,.005),bevel=0) for q in range(5)]
    for q in O: q.visible_shadow=False
    e=group(O,(-.62,0,.62),0,.62); e.rotation_euler=(.35,.24,.32)
    r=random.Random(1); st=mat((1,1,1),.5,em=9)
    for _ in range(420): a,b_=r.uniform(-1.0,1.0),r.uniform(-.25,.85); ball(st,(90*sin(a),90*cos(a),90*sin(b_)),r.uniform(.03,.09))
    sun(5.2,(1.02,.12,-.75),(1,.95,.88),.004); area((-3.2,-3.4,2.6),(-.6,0,.6),1.6,150,(1,.93,.84)); area((3,-4,1),(-.6,0,.6),2,40,(.40,.60,1)); cam((.25,-4.3,.95),(.12,0,.42),38,16,(-.6,0,.6))
@scene
def cornfield():
    world((.50,.50,.60),1.5); r=random.Random(11); ea=mat((.115,.068,.040),.95,noise=(4,(.17,.105,.065),(1,1,1),.6)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=200,y_subdivisions=200,size=50); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.05*cos((x)*2*pi/.8)+.04*nz.noise(V((x*2,y*2,1)))
    put(g,ea,(0,20,0),smooth=True); gm=[mat(c,.55,coat=.12) for c in((.050,.135,.030),(.070,.150,.034),(.115,.150,.040))]; sm=mat((.10,.155,.045),.6); ta=mat((.55,.38,.14),.8); co=mat((.92,.62,.10),.45,coat=.2)
    def plant(x,y,h,near):
        tl=r.uniform(-.05,.05); P=[(x+tl*u*u*h,y,h*u) for u in(0,.35,.7,1)]; tube(sm,P,.016 if near else .02)
        for k in range(9 if near else 6):
            u=.14+.80*k/(9 if near else 6); a=(k%2)*pi+r.uniform(-.55,.55); L=h*r.uniform(.30,.42)*(1.1-.45*abs(u-.5)); vs=[]; n=9
            for i in range(n+1):
                s=i/n; w=.056*sin(pi*min(1,s*.93+.07))**.7; d=L*s; z=h*u+L*(.72*s-1.05*s*s); cx,cy=x+cos(a)*d,y+sin(a)*d; vs+=[(cx-sin(a)*w,cy+cos(a)*w,z+.010),(cx,cy,z-.006),(cx+sin(a)*w,cy-cos(a)*w,z+.010)]
            mesh(r.choice(gm),vs,[q for i in range(n) for q in((3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4))],smooth=True)
        for _ in range(6 if near else 3): a=r.uniform(0,2*pi); tube(ta,[(x+tl*h,y,h),(x+tl*h+.05*cos(a),y+.05*sin(a),h+.13),(x+tl*h+.11*cos(a),y+.11*sin(a),h+.20)],.006)
    for i in range(-9,10):
        if i==0: continue
        x=(i-.5*(1 if i>0 else -1))*.80
        y=-1.2+r.uniform(0,.2)
        while y<(16 if abs(i)<5 else 13): plant(x+r.uniform(-.04,.04),y,r.uniform(1.85,2.2)*(1-.08*(y>9)),y<4 and abs(i)<3); y+=r.uniform(.30,.40) if y<5 else r.uniform(.5,.7)
    def ear(x,y,z,rx):
        O=[]; 
        for k in range(24):
            q=.034*sqrt(max(.08,1-(k/24)**3)); O+=[ball(co,(q*cos(j*2*pi/12+k*.0),q*sin(j*2*pi/12),k*.0105),.0085) for j in range(12)]
        O+=[mesh(gm[1],[(.045*cos(a+w)*(1-s*.0)+.05*s*cos(a),.045*sin(a+w)+.05*s*sin(a),-.05+s*.24) for s in(0,.33,.66,1) for w in(-.5*(1-s),0,.5*(1-s))],[q for i in range(3) for q in((3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4))],smooth=True) for a in(.5,2.5,4.4)]
        e=group(O,(x,y,z),0,1.15); e.rotation_euler=(rx,.35,0)
    ear(.47,-.55,1.12,-.2)
    sk=mat((1,.66,.36),.5,em=2.2); box(sk,(0,60,4),(160,.5,10),bevel=0); box(mat((.42,.42,.56),.5,em=.8),(0,61,16),(160,.5,16),bevel=0); sun(9,(1.24,0,.42),(1,.66,.36),.02); area((-1.5,-4.0,2.6),(.2,0,1.1),2.4,95,(1,.86,.68)); fog(.007,70,(1,.80,.62)); cam((-.10,-2.75,1.30),(.10,2.6,1.22),32,4.5,(.47,-.55,1.2))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S14[n](); render(n if k>1 else "t_"+n,k,sp)
