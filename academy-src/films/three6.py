"""3D pictures of the films bell, hypothesis, cleaning, ideas, once.  python3 three6.py name [scale samples]"""
from three5 import *
_area=area
def area(*a,**k):
    o=_area(*a,**k); o.visible_glossy=False; return o
S6={}
def scene(f): S6[f.__name__]=f; return f
def _house(x,y,z,r,s=1,rz=0,lit=1):
    wa=mat(r.choice([(.34,.30,.25),(.30,.25,.20),(.40,.37,.33),(.28,.21,.17)]),.9); ro=mat(r.choice([(.16,.055,.035),(.12,.045,.03),(.07,.065,.07)]),.85); wi=mat((1,.66,.28),.5,em=5.5); dk=mat((.03,.03,.035),.5); w,d,h=r.uniform(.9,1.3),r.uniform(.8,1.05),r.uniform(.62,.85); O=[box(wa,(0,0,h/2),(w,d,h),bevel=.006)]
    vs=[(-w/2-.07,-d/2-.07,h-.02),(w/2+.07,-d/2-.07,h-.02),(w/2+.07,d/2+.07,h-.02),(-w/2-.07,d/2+.07,h-.02),(-w/2-.07,0,h+.55),(w/2+.07,0,h+.55)]; me=bpy.data.meshes.new("r"); me.from_pydata(vs,[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)]); o=bpy.data.objects.new("r",me); bpy.context.collection.objects.link(o); put(o,ro); g=bpy.data.meshes.new("g"); g.from_pydata([(-w/2,-d/2,h),(-w/2,d/2,h),(-w/2,0,h+.5),(w/2,-d/2,h),(w/2,d/2,h),(w/2,0,h+.5)],[],[(0,2,1),(3,4,5)]); q=bpy.data.objects.new("g",g); bpy.context.collection.objects.link(q); put(q,wa); O+=[o,q,box(wa,(w*.25,.12,h+.52),(.14,.14,.34),bevel=.004)]
    for dx in(-.3,.05,.34): O.append(box(wi if r.random()<.72*lit else dk,(w*dx,-d/2-.004,h*.55),(.17,.02,.22),bevel=0))
    for sx in(-1,1): O.append(box(wi if r.random()<.5*lit else dk,(sx*(w/2+.004),0,h*.55),(.02,.17,.22),bevel=0))
    group(O,(x,y,z),rz,s)
def _hills(x,y): return 1.7*nz.noise(V((x*.07,y*.07,2.3)))+.35*nz.noise(V((x*.25,y*.25,5)))+.05*(max(0,y-14))**1.25*.35
def _hamlet(b):
    world((.035,.05,.085),1); bpy.ops.mesh.primitive_grid_add(x_subdivisions=340,y_subdivisions=340,size=90); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=_hills(x,y+25)+.03*nz.noise(V((x*1.5,y*1.5,1)))
    put(g,mat((.022,.045,.024),.95,noise=(.7,(.05,.075,.03),(1,1,1),.5)),(0,25,0),smooth=True); r=random.Random(12); P=[(-1.9,6.2,.25),(.1,7.4,-.15),(1.9,6.3,.5),(-3.6,8.6,-.4),(3.7,8.5,.1),(.9,9.9,.35),(-1.2,10.4,-.2)] if not b else [(.3,5.4,.28)]
    for x,y,a in P: _house(x,y,_hills(x,y)-.05,r,1 if not b else 1.1,a); point((x-.1,y-1.1,_hills(x,y)+.45),14,(1,.65,.3),.1)
    for i in range(60 if not b else 40):
        x,y=r.uniform(-16,16),r.uniform(11 if not b else 9,34); h=r.uniform(.8,1.7); z=_hills(x,y); c=(.010+.0008*y,.022+.0008*y,.016+.0009*y); [cone(mat(c,.95),(x,y,z+h*(.35+.24*k)),h*(.30-.075*k),h*.52,(0,0,0)) for k in range(3)]
    mo=mat((.95,.93,.85),.5,em=7); ball(mo,(-9,60,17),1.4); stars(420,75,70,9,42); setattr(area((-12,10,16),(0,8,0),8,1500,(.55,.68,1)),'visible_camera',False); fog(.006,120,(.62,.74,1)); z=_hills(0,0); cam((-1.2,-1.6,z+2.1),(.15,8,_hills(0,8)+.75),32,5.6,(0,7,z+.8)) if not b else cam((-1.5,1.0,_hills(-1.5,1)+1.05),(.62,6,_hills(.4,5.4)+.92),36,4,(.3,5,_hills(.3,5)+.6))
@scene
def hamlet(): _hamlet(0)
@scene
def hamletb(): _hamlet(1)
def _stable(b):
    world((.012,.011,.012),1); wo=wood((.085,.045,.024),(.17,.095,.05),.7); wd=wood((.055,.027,.014),(.10,.052,.027),.6); r=random.Random(3); fl=mat((.10,.085,.068),.95,noise=(5,(.15,.13,.105),(1,1,1),.5)); box(fl,(0,-2,-.05),(14,9,.1),bevel=0)
    for i in range(30): box(wo,(-5.2+i*.36,.12+r.uniform(-.008,.008),1.6),(.345,.06,3.3),bevel=.008)
    [box(wd,(0,.05,z),(11,.07,.16),bevel=.01) for z in(.45,2.75)]; [box(wd,(x,.0,1.6),(.2,.2,3.3),bevel=.015) for x in(-2.35,2.55)]
    fr=wood((.09,.045,.02),(.16,.085,.04),.5); bd=mat((.018,.026,.024),.85,noise=(3,(.035,.045,.042),(1,1,1),.05)); ch=mat((.82,.82,.78),.95); box(fr,(-.35,-.06,1.72),(2.5,.06,1.5),bevel=.012); box(bd,(-.35,-.095,1.72),(2.3,.02,1.3),bevel=0); text(ch,"7 + 4 =",(-.42,-.108,1.72),.56,(pi/2,0,0),ext=.0008); [box(ch,(-1.28+i*.085,-.108,1.30),(.014,.004,.21),(0,.10*(r.random()-.5),0),bevel=0) for i in range(4)]; box(ch,(-1.15,-.109,1.30),(.40,.004,.014),(0,-.42,0),bevel=0); [box(ch,(-.86+i*.085,-.108,1.30),(.014,.004,.21),(0,.10*(r.random()-.5),0),bevel=0) for i in range(3)]
    ir=mat((.16,.15,.145),.42,.9,noise=(8,(.09,.075,.065),(1,1,1),.2)); 
    def shoe(loc,rot,s=1): 
        P=[]; 
        for i in range(41): t=-.62*pi+i/40*1.24*pi*1.0; a=pi/2+t; q=1-.18*abs(t/pi)**2; P.append((.17*cos(a)*(1.0 if abs(t)<1.6 else .95),.205*sin(a)*q,0))
        O=[]; me=bpy.data.meshes.new("s"); vs=[];fs=[]
        for i,(x,y,_) in enumerate(P): n=math.hypot(x,y); ux,uy=x/n,y/n; w=.030 if 4<i<36 else .024; vs+=[(x-ux*w,y-uy*w,-.011),(x+ux*w,y+uy*w,-.011),(x+ux*w,y+uy*w,.011),(x-ux*w,y-uy*w,.011)]
        for i in range(40): fs+=[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for k in range(4)]
        fs+=[(0,3,2,1),(160,161,162,163)]; me.from_pydata(vs,[],fs); o=bpy.data.objects.new("s",me); bpy.context.collection.objects.link(o); put(o,ir,smooth=False,bevel=.004); dk=mat((.01,.01,.01),.9); O=[o]+[cyl(dk,(P[i][0],P[i][1],.0115),.0075,.002,n=12) for i in(7,11,15,25,29,33)]; e=group(O,loc,0,s); e.rotation_euler=rot; return e
    shoe((1.52,-.03,1.95),(pi/2,0,0),1.35); cyl(ir,(1.52,-.05,2.24),.012,.09,(pi/2,0,0))
    la=mat((1,.70,.32),.4,em=34); cyl(ir,(2.05,-.36,2.36),.10,.025); cyl(ir,(2.05,-.36,2.04),.105,.03); [cyl(ir,(2.05+.09*cos(q*pi/2+.4),-.36+.09*sin(q*pi/2+.4),2.2),.006,.32) for q in range(4)]; ball(la,(2.05,-.36,2.17),.036,(1,1,1.8)); tube(ir,[(2.05,-.36,2.38),(2.05,-.33,2.62),(2.3,-.12,2.68)],.010); point((2.05,-.42,2.17),75,(1,.70,.36),.05)
    st=mat((.62,.44,.15),.9); [cyl(st,(r.gauss(1.75,.42),r.gauss(-.75,.28),.03+abs(r.gauss(0,.10))),.006,r.uniform(.25,.6),(pi/2+r.uniform(-.35,.35),0,r.uniform(0,pi)),n=6) for _ in range(520)]; bu=mat((.23,.235,.24),.35,.85); lathe(bu,[(0,.02),(.20,.02),(.21,.05),(.265,.46),(.285,.47),(.275,.49),(.25,.47),(.19,.07),(0,.07)],(-2.0,-.75,0)); ca=mat((.90,.30,.05),.55); gr=mat((.07,.22,.04),.8)
    for i in range(7): a=.4+i*.8; e=group([lathe(ca,[(0,-.28),(.012,-.26),(.045,-.02),(.052,.05),(.030,.08),(0,.085)],(0,0,0),n=20)]+[tube(gr,[(0,0,.07),(.02*(k-1),.01,.18),(.05*(k-1),.02,.27)],.006) for k in range(3)],(-2.0+.10*cos(a),-.75+.10*sin(a),.54)); e.rotation_euler=(.5*sin(a),.5*cos(a),a)
    if b: e=shoe((.15,-1.55,.02),(0,0,.5),1.5)
    spot((-2.6,-3.6,3.6),(-.4,0,1.6),420,(1,.80,.55),48,.8,.15); area((3,-4,2.6),(0,0,1.2),2,46,(.48,.63,1)); area((-.3,-2.6,.9),(-.3,0,1.5),1.2,14,(1,.85,.65))
@scene
def stable(): _stable(0); cam((-1.15,-3.75,1.45),(.22,0,1.52),32,4,(-.2,0,1.7))
@scene
def stableb(): _stable(1); cam((-.35,-4.0,1.35),(.55,-1.0,.22),36,3.4,(.15,-1.5,.05))
def _lab(b):
    world((.013,.015,.02),1); box(mat((.34,.36,.37),.28),(0,.2,-.04),(5,2.4,.08),bevel=.01); box(mat((.085,.10,.115),.8),(0,1.35,1.4),(9,.1,4),bevel=0); pa=mat((.86,.84,.78),.85); rd=mat((.62,.05,.035),.5); ink=mat((.03,.03,.035),.7); wd=wood((.10,.05,.024),(.19,.10,.05),.45); mt=mat((.55,.57,.6),.25,.9); r=random.Random(5)
    O=[box(wd,(0,.045,.50),(.86,.05,1.02),bevel=.012)]+[box(pa,(r.uniform(-.004,.004),.012-i*.0022,.475+r.uniform(-.003,.003)),(.74,.0017,.86),bevel=0) for i in range(22)]+[box(rd,(0,-.042,.845),(.74,.012,.135),bevel=.003),text(pa,"SEPTEMBER",(0,-.050,.812),.098,(pi/2,0,0),ext=.0006),text(ink,"2",(0,-.0385,.40),.74,(pi/2,0,0),ext=.0008)]+[cyl(mt,(x,-.045,.925),.022,.05,(pi/2,0,0)) for x in(-.27,.27)]; e=group(O,(-.45,.42,.0),0,1.25); e.rotation_euler=(-.10,0,.16)
    gl=mat((.93,.97,.98),.02,trans=1,ior=1.45); C=[(.10,.32,.62),(.75,.42,.06),(.62,.10,.07),(.12,.42,.24)]; ra=mat((.16,.17,.18),.4)
    X0=.62; [box(ra,(X0+.42,.30,z),(1.02,.26,.025),bevel=.004) for z in(.05,.30)]; [box(ra,(X0+.42+s*.50,.30,.18),(.025,.26,.29),bevel=.004) for s in(-1,1)]
    for i in range(6): x=X0+.04+i*.152; h=r.uniform(.14,.30); lathe(gl,[(0,.02),(.030,.028),(.046,.06),(.048,.52),(.054,.53),(.048,.535),(.042,.52),(.040,.07),(0,.035)],(x,.30,.03),n=40); lathe(mat(C[i%4],.05,trans=.55,ior=1.34),[(0,.037),(.030,.045),(.0385,.07),(.0385,.07+h),(0,.07+h)],(x,.30,.03),n=40); cyl(mat(C[(i+1)%4],.5),(x,.30,.585),.05,.05,n=32,bevel=.006); box(pa,(x,.252,.36),(.060,.003,.10),bevel=0)
    if b: e=group([box(pa,(0,0,0),(.74,.86,.002),bevel=0),text(ink,"SEPT2",(0,-.10,.002),.24,(0,0,0),ext=.0005)],(.25,-.45,.012),-.22); tube(mat((.05,.08,.16),.35),[(.66,-.66,.03),(.95,-.42,.035),(1.10,-.30,.035)],.016)
    spot((-2.4,-2.2,2.9),(-.2,.3,.5),420,(1,.86,.66),46,.8,.12); area((2.8,-2,2.2),(0,.2,.4),1.8,46,(.52,.68,1)); area((.8,1.1,2.4),(.8,.3,.3),1.2,20,(.75,.86,1))
@scene
def lab(): _lab(0); cam((-.15,-2.55,.92),(.18,.35,.54),40,3.4,(-.3,.35,.6))
@scene
def labb(): _lab(1); cam((.02,-2.55,1.55),(.2,-.12,.18),38,4,(.2,-.45,.02))
import json as _js
_CO=_js.load(open("/tmp/coasts.json"))
def _piece(P,m,edge,s=.05,h=.16):
    """a continent, sawn out of wood"""
    P=[(a*s*math.cos(math.radians(b*.55)),b*s) for a,b in P]; P=[p for i,p in enumerate(P) if i==0 or math.dist(p,P[i-1])>.012]; c=bpy.data.curves.new("c","CURVE"); c.dimensions="2D"; c.fill_mode="BOTH"; c.extrude=h/2; c.bevel_depth=.012; c.bevel_resolution=2; q=c.splines.new("POLY"); q.points.add(len(P)-1); [setattr(v,"co",(x,y,0,1)) for v,(x,y) in zip(q.points,P)]; q.use_cyclic_u=True; o=bpy.data.objects.new("c",c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def _coast(b):
    world((.012,.012,.015),1); box(wood((.035,.017,.009),(.065,.033,.017),.34),(0,0,-.05),(16,12,.1),bevel=0); pa=mat((.60,.52,.37),.92,noise=(2.4,(.52,.44,.30),(1,1,1),.08)); box(pa,(-.35,.05,.002),(9.4,5.6,.004),bevel=0); ln=mat((.30,.23,.14),.9); [box(ln,(x*.75-.35,.05,.0045),(.006,5.6,.0012),bevel=0) for x in range(-6,7)]; [box(ln,(-.35,y*.75+.05,.0045),(9.4,.006,.0012),bevel=0) for y in range(-3,4)]
    wa=mat((.42,.17,.055),.45,noise=(3,(.60,.29,.11),(1,9,1),.10),coat=.25); wb=mat((.60,.40,.19),.45,noise=(3,(.74,.53,.28),(9,1,1),.10),coat=.25); A=_piece(_CO["af"],wb,None); S=_piece(_CO["sa"],wa,None); 
    if not b: A.location=(.35,.35,.10); S.location=(-.55,.55,.10); S.rotation_euler=(0,0,-.10)
    else: A.location=(.35,.35,.10); S.rotation_euler=(0,0,.70); S.location=(2.02,1.90,.10)
    br=mat((.80,.56,.24),.22,1); cx,cy=(-.62,-1.95) if not b else (-2.2,-1.2); cyl(br,(cx,cy,.05),.34,.08,n=96,bevel=.012); cyl(mat((.86,.83,.74),.7),(cx,cy,.092),.29,.004,n=96); rd=mat((.62,.05,.035),.4); [cone(m,(cx+s*.12*cos(.9),cy+s*.12*sin(.9),.108),.022,.24,(0,s*pi/2,.9 if s>0 else .9)) for s,m in((1,rd),(-1,mat((.05,.06,.09),.4)))]; ring(br,(cx,cy,.10),.315,.022)
    spot((-3.6,-2.4,5.0),(-1.0,.3,0),1250,(1,.79,.52),74,.8,.14); area((4,-3,3.2),(0,0,0),2.4,80,(.47,.62,1)); area((0,4,3.5),(0,0,0),2,50,(.7,.8,1))
@scene
def pieces(): _coast(0); cam((-1.1,-5.6,4.1),(-1.0,.0,.05),30,4.5,(-.6,-.2,.15))
@scene
def piecesb(): _coast(1); cam((-.9,-4.9,3.5),(.45,-.05,.05),35,4.5,(.4,-.2,.15))
def _mail(b):
    world((.012,.012,.015),1); box(wood((.07,.034,.017),(.13,.068,.034),.36),(0,0,-.05),(8,6,.1),bevel=0); en=mat((.74,.69,.58),.88,noise=(30,(.70,.65,.54),(1,1,1),.04)); en2=mat((.66,.60,.49),.88); ink=mat((.03,.045,.12),.7); rd=mat((.60,.06,.045),.6); bl=mat((.06,.20,.42),.6); fc=mat((.80,.77,.68),.85)
    def letter(loc,rz,st,c):
        O=[box(en,(0,0,.008),(1.36,.90,.014),bevel=.003),box(en2,(0,0,.0004),(1.35,.89,.002),bevel=0),text(ink,"Ada",(-.22,-.02,.0155),.17,(0,0,0),"InstrumentSerif-Italic.ttf",ext=.0003,al="LEFT"),text(ink,st,(-.22,-.20,.0155),.13,(0,0,0),"InstrumentSerif-Italic.ttf",ext=.0003,al="LEFT"),box(fc,(.50,.27,.016),(.23,.28,.002),bevel=0),box(c,(.50,.27,.0175),(.19,.24,.001),bevel=0),text(fc,"20",(.50,.235,.0182),.11,ext=.0002)]+[ring(ink,(.27,.28,.0155),q,.0022) for q in(.13,.105)]+[box(ink,(.44,.33-i*.035,.0186),(.24,.004,.0004),bevel=0) for i in range(4)]; e=group(O,loc,rz); return e
    letter((-.62,-.12,0),.14,"Mill Street 4",rd); letter((.72,.10,.004),-.12,"Garden Lane 2",bl); r=random.Random(2)
    if b: 
        for i in range(9): x=group([box(fc,(0,0,0),(1.05,.68,.006),bevel=0),box(rd if i==8 else bl,(0,.27,.0035),(1.05,.012,.001),bevel=0)],(-.05+r.uniform(-.02,.02),.95+r.uniform(-.02,.02),.01+i*.0075),r.uniform(-.06,.06)); 
        text(ink,"1   Ada",(-.45,.92,.076),.17,(0,0,.0),"InstrumentSerif-Italic.ttf",ext=.0003,al="LEFT")
    br=mat((.80,.56,.24),.22,1); tube(mat((.02,.022,.03),.25,coat=.6),[(-.35,-.92,.035),(.05,-.84,.045),(.42,-.77,.045)],.030); cone(br,(-.44,-.94,.032),.026,.16,(0,-pi/2,.20)); lathe(mat((.05,.06,.09),.1,trans=.5),[(0,0),(.15,0),(.16,.03),(.15,.16),(.07,.20),(.07,.25),(.09,.26),(.06,.26),(.05,.20),(0,.18)],(-1.35,.78,0)); sw=wood((.20,.10,.045),(.32,.18,.09),.4); lathe(sw,[(0,.16),(.04,.17),(.065,.24),(.055,.33),(.07,.42),(.05,.50),(0,.51)],(1.55,.82,0)); box(sw,(1.55,.82,.11),(.30,.15,.10),bevel=.01); box(rd,(1.55,.82,.03),(.29,.14,.05),bevel=.004)
    spot((-2.6,-1.9,3.2),(0,0,0),330,(1,.80,.55),48,.8,.12); area((2.8,-2,2.2),(0,0,0),1.8,30,(.48,.63,1)); area((0,2.4,2.2),(0,0,0),1.4,18,(.75,.85,1))
@scene
def mail(): _mail(0); cam((-.12,-2.35,1.85),(.05,.02,.02),42,3.6,(-.1,-.1,.02))
@scene
def mailb(): _mail(1); cam((.45,-2.0,1.85),(.05,.33,.02),36,3.4,(.1,.4,.03))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S6[n](); render(n if k>1 else "t_"+n,k,sp)
