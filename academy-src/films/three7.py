"""3D pictures of the films sample, watching, leaks, charts, optimum.  python3 three7.py name [scale samples]"""
from three6 import *; from three4 import _water
S7={}
def scene(f): S7[f.__name__]=f; return f
def _table(c=((.045,.022,.011),(.085,.043,.021)),r=.36): return box(wood(*c,r),(0,1,-.05),(14,9,.1),bevel=0)
# ---- ballots
@scene
def ballots():
    world((.012,.012,.015),1); _table(); r=random.Random(4); pa=[mat(c,.86,noise=(26,tuple(v*.93 for v in c),(1,1,1),.03)) for c in((.74,.69,.57),(.70,.65,.53),(.78,.74,.64))]; ink=mat((.05,.045,.05),.7); red=mat((.55,.05,.04),.6); band=mat((.42,.27,.13),.75)
    def stack(x,y,rz,n,top=1,s=1):
        O=[box(pa[r.randrange(3)],(r.gauss(0,.006),r.gauss(0,.006),.004+i*.0078),(.98,.64,.0062),(0,0,r.gauss(0,.012)),bevel=0) for i in range(n)]; z=.005+n*.0078
        if top: O+=[text(ink,"SECRET BALLOT",(0,.22,z),.088,ext=.0004),box(ink,(0,.165,z),(.80,.004,.0006),bevel=0)]+[q for i,t in enumerate(("for one","for the other")) for q in(text(ink,t,(-.17,.05-i*.17,z),.092,(0,0,0),"InstrumentSerif-Italic.ttf",ext=.0004,al="LEFT"),*[box(ink,(-.32+dx,.05-i*.17+dy,z),(a,b,.0006),bevel=0) for dx,dy,a,b in((0,.05,.1,.005),(0,-.05,.1,.005),(.05,0,.005,.1),(-.05,0,.005,.1))])]+[box(red,(-.32,-.12,z+.001),(.115,.010,.0008),(0,0,a),bevel=0) for a in(.8,-.75)]
        else: O.append(box(band,(0,0,n*.0039),(1.0,.12,n*.0078+.012),bevel=.002))
        return group(O,(x,y,0),rz,s)
    stack(-.30,-.55,.10,34); stack(.98,-.10,-.08,62,0); stack(-1.45,.12,-.06,88,0); stack(-.15,.62,.04,120,0); stack(1.15,1.05,.10,150,0); stack(-1.35,1.35,.03,170,0); stack(.05,1.85,-.05,205,0); stack(1.5,2.2,.04,180,0); stack(-1.75,2.5,.07,230,0); stack(-.4,3.1,.02,250,0); stack(1.0,3.4,-.03,260,0); stack(2.45,1.3,.0,120,0); stack(2.7,2.9,.05,220,0); stack(-2.9,1.6,.05,140,0)
    for i in range(16): group([box(pa[i%3],(0,0,0),(.98,.64,.005),bevel=0)],(r.uniform(.2,1.8),r.uniform(-1.35,-.75),.006+i*.004),r.uniform(-1.4,1.4))
    spot((-3.2,-2.6,4.4),(0,.5,.3),760,(1,.79,.52),52,.8,.14); area((3.4,-2.6,2.8),(0,.6,.3),2,52,(.47,.62,1)); area((0,5,3.6),(0,2,.5),2.4,60,(.75,.85,1)); cam((-.55,-3.35,1.95),(.12,.75,.38),36,4.5,(-.3,-.55,.27))
@scene
def soup():
    world((.012,.011,.011),1); _table(); r=random.Random(6); co=mat((.62,.27,.12),.24,1,noise=(3,(.50,.20,.09),(1,1,1),.02)); br=mat((.78,.55,.24),.25,1); inn=mat((.62,.60,.57),.3,1); sp=mat((.58,.20,.035),.18,noise=(6,(.48,.15,.02),(1,1,1),.04),coat=.4); wd=wood((.24,.13,.06),(.38,.22,.11),.5)
    lathe(co,[(0,0),(.92,0),(.99,.05),(1.0,.12),(1.0,.98),(1.03,1.0),(1.03,1.03)],(0,0,0),96); lathe(inn,[(1.03,1.03),(.97,1.02),(.965,.12),(0,.1)],(0,0,0),96); bpy.ops.mesh.primitive_circle_add(vertices=160,radius=.966,fill_type="TRIFAN"); g=bpy.context.object; put(g,sp,(0,0,.80))
    for sx in(-1,1): tube(br,[(sx*1.0,-.2,.80),(sx*1.16,-.2,.84),(sx*1.2,-.12,.86),(sx*1.2,.12,.86),(sx*1.16,.2,.84),(sx*1.0,.2,.80)],.032)
    C_=[(.80,.32,.05),(.20,.36,.07),(.82,.66,.30),(.70,.10,.05)]; M=[mat(c,.4,coat=.3) for c in C_]
    for i in range(70):
        a=r.uniform(0,6.28); q=.9*r.random()**.5; m=i%4; X,Y=q*cos(a),q*sin(a)
        if math.hypot(X-.18,Y+.25)<.30: continue
        [cyl(M[0],(X,Y,.803),.075,.03,(r.uniform(-.2,.2),r.uniform(-.2,.2),0),n=24,bevel=.006),ball(M[1],(X,Y,.805),.045),box(M[2],(X,Y,.80),(.11,.10,.06),(r.uniform(-.3,.3),.1,a),bevel=.012),cyl(M[1],(X,Y,.806),.05,.02,(0,.1,a),n=16)][m] if 0 else (cyl(M[0],(X,Y,.803),.075,.03,(r.uniform(-.2,.2),r.uniform(-.2,.2),0),n=24,bevel=.006) if m==0 else ball(M[1],(X,Y,.805),.045) if m==1 else box(M[2],(X,Y,.80),(.11,.10,.06),(r.uniform(-.3,.3),.1,a),bevel=.012) if m==2 else box(M[3],(X,Y,.803),(.10,.03,.02),(0,0,a),bevel=.006))
    ball(wd,(.18,-.25,1.00),.19,(1,.78,.42)); ball(sp,(.18,-.25,1.045),.155,(1,.76,.28)); cyl(M[0],(.14,-.22,1.09),.05,.022,(.2,.1,0),n=24,bevel=.005); ball(M[1],(.25,-.28,1.085),.034); tube(wd,[(.34,-.30,1.01),(.8,-.50,1.24),(1.35,-.74,1.52),(1.9,-.98,1.80)],.030)
    st=mat((.85,.87,.9),1); 
    lf=mat((.05,.17,.03),.5); [box(lf,(-1.75+r.uniform(-.25,.25),-.75+r.uniform(-.2,.2),.02+.02*r.random()),(.12,.05,.004),(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3)),bevel=0) for _ in range(28)]; on=mat((.42,.17,.05),.35,coat=.4); [lathe(on,[(0,.42),(.03,.40),(.04,.34),(.13,.29),(.20,.18),(.17,.06),(.05,.01),(0,0)],(x,y,0)) for x,y in((-1.55,.35),(-1.95,.05))]; ca=mat((.80,.28,.05),.5); [cone(ca,(1.55+i*.18,-1.05+i*.10,.07),.075,.8,(pi/2,0,.9+i*.2)) for i in range(3)]
    spot((-2.6,-2.6,4.2),(0,0,.7),680,(1,.80,.55),46,.8,.14); area((3,-2.2,2.8),(0,0,.8),1.8,46,(.50,.65,1)); area((0,3.4,2.6),(0,0,.8),2,60,(.85,.9,1)); cam((-.35,-3.15,2.75),(.18,-.05,.72),38,4,(.18,-.25,1.0))
# ---- the questionnaire
def _asked(b):
    world((.011,.012,.015),1); _table(((.05,.028,.015),(.09,.052,.027))); r=random.Random(5); bd=wood((.13,.065,.03),(.22,.12,.055),.45); pa=mat((.80,.77,.67),.86,noise=(20,(.76,.73,.63),(1,1,1),.02)); ink=mat((.05,.05,.07),.7); blu=mat((.05,.09,.28),.6); mt=mat((.60,.61,.63),.24,.95); ln=mat((.42,.40,.36),.8)
    O=[box(bd,(0,0,.018),(1.55,2.15,.03),bevel=.012)]+[box(pa,(r.uniform(-.008,.008),-.05+r.uniform(-.006,.006),.036+i*.0022),(1.38,1.86,.0017),(0,0,r.uniform(-.006,.006)),bevel=0) for i in range(12)]+[box(mt,(0,.94,.075),(.52,.12,.03),bevel=.01),cyl(mt,(0,.99,.095),.035,.44,(0,pi/2,0)),box(mt,(0,.86,.066),(.44,.05,.012),bevel=.004)]; z=.064
    O.append(text(ink,"Questions for patients",(-.60,.70,z),.115,ext=.0003,al="LEFT"))
    Q=[("Age","61"),("Illness","lung"),("Have you ever smoked?","yes"),("How many a day?","25"),("Since what age?","17"),("Did you stop?","no")]
    for i,(q,a) in enumerate(Q): y=.47-i*.225; O+=[text(ink,q,(-.60,y,z),.078,ext=.0003,al="LEFT"),box(ln,(0,y-.055,z),(1.22,.003,.0005),bevel=0),text(blu,a,(.36,y+.008,z+.0006),.115,(0,0,.04),"InstrumentSerif-Italic.ttf",ext=.0003,al="LEFT")]
    group(O,(-.42,-.05,0),.13); pen=[cyl(mat((.02,.022,.03),.22,coat=.7),(0,0,0),.036,.72,(0,pi/2,0),bevel=.008),cone(mat((.80,.58,.25),.2,1),(-.44,0,0),.032,.17,(0,-pi/2,0)),ring(mat((.80,.58,.25),.2,1),(.03,0,0),.037,.006,(0,pi/2,0))]; e=group(pen,(.62,-.72,.10),0); e.rotation_euler=(0,.05,.55)
    gl=mat((.9,.96,.96),.03,trans=1,ior=1.45); as_=mat((.55,.62,.60),.06,trans=.8,ior=1.45); lathe(as_,[(0,.03),(.30,.03),(.34,.13),(.40,.14),(.42,.10),(.40,.0),(0,.0)],(1.08,.62,.0)); pw=mat((.88,.87,.83),.8); fl=mat((.70,.38,.14),.8,noise=(40,(.80,.50,.22),(1,1,1),0)); gr=mat((.16,.16,.16),1,noise=(20,(.34,.33,.32),(1,1,1),.6)); em=mat((1,.22,.03),.6,em=9)
    def cig(loc,rot,L=.46,lit=0): e=group([cyl(pw,(0,0,0),.033,L*.62,(0,pi/2,0)),cyl(fl,(-L*.45,0,0),.0335,L*.28,(0,pi/2,0)),cyl(gr,(L*.36,0,0),.032,L*.12,(0,pi/2,0))]+([cyl(em,(L*.306,0,0),.0332,.010,(0,pi/2,0))] if lit else []),loc); e.rotation_euler=rot; return e
    cig((1.17,.42,.19),(0,-.22,2.2),.62,1); cig((1.02,.68,.07),(0,.0,.4),.3); cig((1.15,.74,.075),(.1,.1,1.5),.26); [ball(gr,(1.06+r.uniform(-.14,.14),.64+r.uniform(-.12,.12),.045),r.uniform(.012,.034),(1,1,.5)) for _ in range(40)]
    if not b: sm=[(1.03+.05*sin(k*.45)*k/14+.012*k,.64+.03*cos(k*.6)*k/14,.26+k*.062) for k in range(24)]
    st=mat((.02,.021,.024),.4,.8); dr=mat((.80,.79,.75),.5); box(pa,(-1.55,.75,.02),(1.0,1.3,.03),(0,0,-.25),bevel=0); [box(pa,(-1.58+r.uniform(-.03,.03),.78+r.uniform(-.03,.03),.045+i*.012),(1.0,1.3,.009),(0,0,-.25+r.uniform(-.05,.05)),bevel=0) for i in range(14)]; tube(mat((.03,.03,.032),.3,coat=.4),[(-1.75,-.72,.05),(-1.95,-.95,.05),(-2.35,-.80,.05),(-2.38,-.35,.05),(-2.02,-.05,.05)],.028); ring(mt,(-1.62,-.62,.055),.13,.022); cyl(mt,(-1.62,-.62,.04),.125,.03)
    if b: 
        ch=[cyl(st,(0,0,.02),.30,.04)]
    spot((-2.4,-1.6,3.4),(.1,.1,0),430,(1,.80,.54),50,.8,.12); area((3,-2,2.4),(0,.1,0),1.8,34,(.47,.62,1)); area((.4,3,2.4),(.2,.2,0),1.6,26,(.75,.85,1))
@scene
def asked(): _asked(0); cam((.02,-2.75,2.05),(.12,.10,.02),40,4,(-.35,-.05,.06))
@scene
def askedb(): _asked(1); cam((1.75,-1.35,.92),(.55,.42,.08),46,2.6,(1.1,.55,.15))
# ---- the X-ray
def _xr(b):
    world((.008,.009,.012),1); bx=mat((.20,.21,.22),.35,.6); box(mat((.035,.04,.045),.8,noise=(2,(.05,.055,.06),(1,1,1),.02)),(0,.4,1.5),(12,.1,6),bevel=0); box(mat((.12,.125,.13),.3),(0,-.6,-.05),(9,2,.1),bevel=.01)
    fr=[box(bx,(0,.18,1.55),(4.5,.26,2.75),bevel=.03),box(mat((.42,.52,.62),.5,em=.55),(0,.045,1.55),(4.25,.01,2.5),bevel=0)]+[box(bx,(0,.02,z),(4.4,.06,.07),bevel=.01) for z in(.28,2.84)]
    m=img("xray.png",.25,1.35); [pic(m,1.86,2.24,(x,.028,1.53),(pi/2,0,a)) for x,a in((-1.02,0),)]; m2=img("xray.png",.25,1.2); pic(m2,1.86,2.24,(1.03,.027,1.51),(pi/2,.012,0)); [box(mat((.03,.03,.035),.4),(x,.0,2.72),(.16,.05,.10),bevel=.008) for x in(-1.6,-.45,.45,1.6)]
    cu=mat((.80,.80,.78),.25,coat=.5); lathe(cu,[(0,.02),(.15,.02),(.17,.05),(.19,.36),(.18,.36),(.16,.05),(0,.05)],(-1.75,-.75,0)); ring(cu,(-1.95,-.75,.19),.085,.018,(pi/2,0,0)); pa=mat((.62,.62,.58),.85); [box(pa,(1.3+.02*i,-.78,.01+i*.012),(.95,.68,.01),(0,0,.14+.03*i),bevel=0) for i in range(6)]; tube(mat((.03,.05,.12),.3,coat=.4),[(1.05,-.98,.10),(1.5,-.82,.10)],.02)
    area((0,-.1,1.6),(0,-3,1.0),2.4,20,(.70,.83,1)); area((-3.4,-3,3),(0,0,1),1.6,26,(1,.80,.58)); area((3.5,-2.6,1.6),(0,0,.6),1.4,12,(.5,.65,1))
@scene
def xray(): _xr(0); cam((-.75,-3.9,1.45),(.02,0,1.42),34,5,(-.6,0,1.5))
@scene
def xrayb(): _xr(1); cam((-1.10,-2.15,2.05),(-.62,0,2.14),42,3.2,(-.4,0,2.3))
# ---- two pillars
def _pil(b):
    lev=0 if b else 4.80; world((.10,.16,.24),1); w=_water(120,.035 if not b else .07); put(w,mat((.010,.045,.060),.06),(0,24,lev),smooth=True); st=mat((.36,.33,.29),.9,noise=(1.6,(.22,.20,.18),(1,1,1),.35)); wet=mat((.075,.085,.07),.45,noise=(4,(.03,.05,.03),(1,1,1),.6)); r=random.Random(3)
    for x,H in((-1.35,4.94),(1.35,5.34)):
        n=14 if H<5 else 15
        for i in range(n):
            z=i*H/n; h=H/n; m=wet if z+h/2<4.80 and b else st; o=box(m,(x+r.uniform(-.012,.012),0,z+h/2),(1.05,1.05,h-.012),(0,0,r.uniform(-.012,.012)),bevel=.035)
        box(st,(x,0,H+.03),(1.20,1.20,.06),bevel=.03)
    if b:
        rk=mat((.10,.10,.09),.85,noise=(3,(.05,.06,.05),(1,1,1),.5)); [rock(rk,(r.uniform(-7,7),r.uniform(-2.2,6),-.12),r.uniform(.25,.75),(1,1,.6),seed=i,sub=4) for i in range(18)]
    hz=mat((.10,.15,.21),1); [rock(hz,(x,75,lev-1),s,(2.6,1,.55),seed=i+40,sub=4) for i,(x,s) in enumerate(((-38,6),(-22,4),(30,7),(46,5)))]
    s=bpy.data.lights.new("s","SUN"); s.energy=2.6; s.color=(1,.66,.38); s.angle=.03; o=bpy.data.objects.new("s",s); bpy.context.collection.objects.link(o); o.rotation_euler=(1.05,0,-.95); area((-6,-8,8+lev),(0,0,lev+1),6,520,(.55,.70,1)).visible_glossy=False
    n=bpy.context.scene.world.node_tree; tc=n.nodes.new("ShaderNodeTexCoord"); sx=n.nodes.new("ShaderNodeSeparateXYZ"); cr=n.nodes.new("ShaderNodeValToRGB"); n.links.new(tc.outputs["Generated"],sx.inputs[0]); n.links.new(sx.outputs["Z"],cr.inputs[0]); n.links.new(cr.outputs[0],n.nodes["Background"].inputs[0]); E=cr.color_ramp.elements; E[0].position=0; E[0].color=(.62,.36,.20,1); E[1].position=.45; E[1].color=(.045,.085,.17,1); q=E.new(.10); q.color=(.42,.33,.31,1); n.nodes["Background"].inputs[1].default_value=.9
@scene
def pillars(): _pil(0); cam((-.9,-6.6,5.32),(.05,0,5.06),50,16,(0,0,5))
@scene
def pillarsb(): _pil(1); cam((-1.6,-15.5,2.5),(.05,0,2.55),44,16,(0,0,2.5))
# ---- the larder
def _lard(b):
    world((.012,.011,.011),1); r=random.Random(8); _table(((.10,.055,.028),(.17,.10,.052)),.5); wl=mat((.10,.09,.075),.95,noise=(1.4,(.07,.062,.052),(1,1,1),.15)); box(wl,(0,2.2,2),(14,.1,5),bevel=0)
    sk=mat((.62,.53,.38),.95,noise=(60,(.54,.45,.31),(1,1,1),.35)); import numpy as np; from scipy.interpolate import PchipInterpolator as PI; Z_=np.array([0,.03,.12,.45,.80,1.00,1.10,1.20,1.27]); R_=PI(Z_,[.46,.55,.60,.63,.57,.43,.32,.40,.47]); lathe(sk,[(0,0)]+[(float(R_(z)),float(z)) for z in np.linspace(0,1.27,48)]+[(.44,1.27),(.30,1.12)],(-1.35,.75,0),72,scale=(1,.8,1)); fr=mat((.90,.87,.80),1,noise=(9,(.84,.80,.72),(1,1,1),.1)); box(mat((.80,.76,.64),.86),(-1.30,.215,.52),(.74,.012,.34),(-.06,0,.10),bevel=.003); text(mat((.12,.10,.09),.9),"FLOUR",(-1.302,.205,.515),.19,(pi/2-.06,0,.10),ext=.0004); rock(fr,(-.62,-.05,.02),.34,(1,.8,.36),2,.12,5,2)
    bw=mat((.40,.23,.13),.4,noise=(5,(.30,.16,.09),(1,1,1),.05),coat=.3); lathe(bw,[(0,.02),(.28,.02),(.30,.05),(.52,.30),(.56,.36),(.53,.37),(.48,.31),(.26,.08),(0,.07)],(.35,-.15,0),80); bn=mat((.80,.74,.62),.4,coat=.35)
    for i in range(430): a=r.uniform(0,6.28); q=.45*r.random()**.5; ball(bn,(.35+q*cos(a),-.15+q*sin(a),.30+.10*(1-(q/.45)**2)+r.uniform(-.02,.012)),.036,(1.45,.95,.85),(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,3)))
    [ball(bn,(r.uniform(.28,1.0),r.uniform(-1.0,-.66),.03),.036,(1.45,.95,.85),(0,0,r.uniform(0,3))) for _ in range(16)]
    cg=mat((.20,.36,.12),.55,noise=(3,(.40,.56,.26),(1,1,4),.25)); core=(1.42,.45,.42); ball(cg,core,.40)
    for i in range(11):
        a=i*2.4; bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=128,ring_count=64); o=bpy.context.object
        for v in o.data.vertices: 
            if v.co.x<.15: v.co*=.955
            v.co*=1+.045*nz.noise(v.co*3+V((i,0,0)))+(.09*max(0,v.co.z) if v.co.x>.3 else 0)
        put(o,cg,(core[0]+.03*cos(a),core[1]+.03*sin(a),core[2]),(r.uniform(-.25,.25),r.uniform(-.25,.25),a),(.40+.012*i/3,.42,.41),smooth=True)
    lf=mat((.05,.16,.035),.45,noise=(8,(.09,.24,.05),(1,1,1),.3)); 
    for i in range(26):
        x,y=1.15+r.uniform(-.28,.28),-.72+r.uniform(-.14,.14); bpy.ops.mesh.primitive_grid_add(x_subdivisions=12,y_subdivisions=8,size=1); o=bpy.context.object
        for v in o.data.vertices: q=v.co.x+.5; v.co.y*=max(.02,sin(pi*min(1,q*1.02))**.7)*.62; v.co.z=.10*sin(q*3)+.03*sin(v.co.y*30)
        put(o,lf,(x,y,.05+i*.006),(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(-.6,.6)+(pi if i%2 else 0)),(.42,.42,.5),smooth=True)
    pa=mat((.80,.76,.64),.86); ink=mat((.05,.05,.07),.7); T=[box(pa,(0,0,0),(.86,.5,.006),bevel=0),text(ink,"$ 39.69" if b else "$ 39.93",(0,.03,.004),.24,(0,0,0),ext=.0004),text(ink,"for one year",(0,-.15,.004),.085,(0,0,0),"InstrumentSerif-Italic.ttf",ext=.0004)]; e=group(T,(-.30,-.98,.012),-.10)
    lo=mat((.40,.20,.07),.75,noise=(4,(.62,.38,.17),(1,1,1),.3)); rock(lo,(.62,1.15,.34),.62,(1.25,.62,.55),.6,.05,5,3)
    spot((-3.0,-2.4,3.8),(.1,.1,.4),640,(1,.80,.55),50,.8,.14); area((3.2,-2.4,2.6),(0,0,.4),1.8,38,(.48,.63,1)); area((0,1.8,3.2),(0,.3,.4),1.6,24,(.85,.9,1))
@scene
def larder(): _lard(0); cam((-.15,-3.9,1.75),(.05,.1,.42),38,4.5,(0,-.3,.3))
@scene
def larderb(): _lard(1); cam((-.95,-3.05,1.45),(.08,-.42,.16),38,3.4,(-.2,-.8,.1))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S7[n](); render(n if k>1 else "t_"+n,k,sp)
