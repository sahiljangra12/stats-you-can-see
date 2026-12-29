"""3D pictures of the films likelihood, counterfactual, testing, winner, backprop.  python3 three9.py name [scale samples]"""
from three8 import *
from three7 import _table
from three6 import _area
from three4 import _water
S9={}
def scene(f): S9[f.__name__]=f; return f
def mesh(m,vs,fs,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),smooth=True):
    me=bpy.data.meshes.new("q"); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new("q",me); bpy.context.collection.objects.link(o); return put(o,m,loc,rot,scale,smooth=smooth)
def sun(e,rot,c=(1,.95,.88),a=.01): l=bpy.data.lights.new("s","SUN"); l.energy=e; l.angle=a; l.color=c; o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.rotation_euler=rot
# ---- the lake
def _boat(wd,wi,loc,rz):
    n=40; vs=[]; fs=[]; K=9
    for i in range(n+1):
        u=i/n*2-1; w=.62*(1-abs(u)**2.6)**.75*(1 if u>0 else 1)+.02; ke=-.16+.34*abs(u)**3; top=.34+.24*abs(u)**2.4
        for j in range(K): v=j/(K-1)*2-1; vs.append((u*1.9*(1+.05*(1-abs(v))*0+.06*abs(v)),w*math.copysign(abs(v)**.62,v),ke+(top-ke)*abs(v)**2.1))
    for i in range(n):
        for j in range(K-1): a=i*K+j; fs.append((a,a+K,a+K+1,a+1))
    h=mesh(wd,vs,fs); q=h.modifiers.new("s","SOLIDIFY"); q.thickness=.035; O=[h]
    for s in(0,K-1): O.append(tube(wi,[vs[i*K+s] for i in range(n+1)],.030))
    O+=[box(wi,(x,0,.20),(.24,w,.035),bevel=.008) for x,w in((-1.0,.86),(.05,1.06),(1.05,.84))]
    O+=[tube(wi,[(.45,-.50,.34),(-.3,-1.25,.20),(-1.0,-1.95,-.02)],.022),tube(wi,[(.45,.50,.34),(.9,-.1,.40),(1.45,-.38,.42)],.022)]
    return O,loc,rz
@scene
def lake():
    world((.16,.20,.27),1); put(_water(90,.075),mat((.008,.022,.030),.05),(0,26,0),smooth=True); wd=wood((.16,.07,.03),(.30,.15,.07),.45); wi=wood((.30,.16,.07),(.44,.26,.13),.5); lt=mat((1,.72,.36),.4,em=34); dk=mat((.05,.045,.04),.5,.6)
    O,l,z=_boat(wd,wi,(.55,3.1,.02),.42); ne=mat((.52,.46,.34),.9); r=random.Random(3)
    for i in range(16): a=[( -.95+.05*math.sin(i*.7+q*.5)+i*.050*0+(i-8)*.055,-.30+q*.05,.33+.10*sin(q*.7+i*.35)-.012*abs(i-8)) for q in range(13)]; O.append(tube(ne,a,.0055))
    for q in range(13): O.append(tube(ne,[(-.95+(i-8)*.055+.05*math.sin(i*.7+q*.5),-.30+q*.05,.33+.10*sin(q*.7+i*.35)-.012*abs(i-8)) for i in range(16)],.0055))
    O+=[cyl(dk,(1.72,0,.95),.018,.75),ball(lt,(1.72,0,1.30),.055),cyl(dk,(1.72,0,1.40),.075,.02),cyl(dk,(1.72,0,1.22),.075,.02)]+[cyl(dk,(1.72+.06*cos(a),.06*sin(a),1.31),.005,.17,n=8) for a in(0,1.57,3.14,4.71)]; group(O,l,z); point((2.1,3.75,1.42),130,(1,.66,.32),.06)
    fr=mat((.012,.020,.018),1); rr=random.Random(5)
    for k,(y,h,cx) in enumerate(((40,5.2,-10),(52,8.5,12),(66,13,-4))):
        P=[(-60+i*.6,y,max(.05,h*(.55+.45*nz.fractal(V((i*.045+k*9,k*3.3,0)),1,2,5)))) for i in range(201)]; vs=[q for p in P for q in((p[0],y,-1),p)]; mesh(mat(((.020,.030,.036),(.045,.060,.078),(.080,.105,.140))[k],1),vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(200)],smooth=False)
    for i in range(170): x=rr.uniform(-34,34); h=rr.uniform(1.1,2.8); cone(fr,(x,36+rr.uniform(-1.5,1.5),h*.5-.05),h*.22,h,(0,0,0))
    
    for i in range(60): u=i/59; w=1/(1+math.exp((u-.30)*11)); c=tuple(a*w+b_*(1-w) for a,b_ in zip((1,.60,.34),(.20,.27,.42))); mesh(mat(c,1,em=1.0-.25*u),[(-120,80,-2+i*.9),(120,80,-2+i*.9),(120,80,-1.1+i*.9),(-120,80,-1.1+i*.9)],[(0,1,2,3)],smooth=False)
    fog(.012,170,(.90,.88,.90)); setattr(area((-9,-2,7),(0,3,0),5,320,(.60,.74,1)),'visible_glossy',False); cam((-1.35,-3.35,1.55),(.42,6,.95),32,5,(.6,3.0,.4))
def _fish(m,fi,loc,rz,s,tag=None,b=0.):
    P=[(0,-.50),(.030,-.485),(.075,-.42),(.115,-.30),(.135,-.12),(.128,.05),(.100,.22),(.062,.36),(.036,.46),(.030,.52)]; body=lathe(m,[(max(.0001,q),z) for q,z in P],(0,0,0),40,(0,pi/2,0),(1.18,.62,1)); O=[body]
    for v in body.data.vertices: v.co.y+=b*(v.co.z+.1)**2
    t=b*.46/.62*.0; ty=b*.42*.62; O.append(mesh(fi,[(.50,ty,.03),(.50,ty,-.03),(.72,ty+b*.25,-.19),(.64,ty+b*.18,0),(.72,ty+b*.25,.19)],[(0,1,2,3),(0,3,4)])); O.append(mesh(fi,[(-.16,0,.150),(.16,0,.125),(.20,0,.20),(-.06,0,.255)],[(0,1,2,3)])); O.append(mesh(fi,[(.08,0,-.13),(.24,0,-.095),(.27,0,-.17),(.16,0,-.20)],[(0,1,2,3)])); O.append(mesh(fi,[(-.22,-.080,-.05),(-.17,-.082,-.085),(-.02,-.15,-.17),(-.04,-.14,-.10)],[(0,1,2,3)]))
    O+=[ball(mat((.75,.62,.25),.3),(-.405,-.049,.028),.020,(1,.5,1)),ball(mat((.01,.01,.01),.1),(-.405,-.058,.028),.012,(1,.5,1))]
    if tag: O+=[cyl(tag,(-.02,-.012,.185),.040,.016,(pi/2,0,0),n=32),cyl(tag,(.0,-.040,.150),.034,.010,(pi/2-.35,0,0),n=32)]
    e=group(O,loc,rz,s); return e
@scene
def shoal():
    world((.004,.020,.030),1); r=random.Random(12); me=[mat(c,.30,.35,noise=(4,tuple(v*.35 for v in c),(1.6,1,.6),.05)) for c in((.42,.46,.42),(.34,.40,.40),(.46,.44,.34))]; fi=mat((.22,.23,.19),.6); tag=mat((.95,.16,.05),.4,em=1.1)
    F_=[(-.55,1.0,.10,1.15,1),(.72,1.9,.62,1.05,0),(-1.85,2.3,.72,1.0,0),(1.75,2.5,-.28,1.0,0),(.15,2.9,-.42,1.0,0),(-1.35,3.6,-.18,1.0,0),(2.6,3.9,.75,1.0,0),(-2.9,4.2,.15,1.0,0),(.75,4.4,1.15,1.0,1)]+[(r.uniform(-6.5,6.5),r.uniform(5,11),r.uniform(-1.2,2.4),1.0,int(i in(4,)) ) for i in range(34)]
    for i,(x,y,z,s,t) in enumerate(F_): _fish(me[i%3],fi,(x,y,z),r.uniform(-.22,.22),s,tag if t else None,r.uniform(-.5,.5))
    bt=mat((.10,.115,.085),1,noise=(1.4,(.055,.07,.055),(1,1,1),.6)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=160,size=30); g=bpy.context.object
    for v in g.data.vertices: v.co.z=.45*nz.fractal(V((v.co.x*.35,v.co.y*.35,1)),1,2,5)
    put(g,bt,(0,9,-2.0),smooth=True); [rock(bt,(r.uniform(-5,5),r.uniform(2.5,9),-1.75),r.uniform(.12,.45),(1,.9,.6),seed=i,sub=4) for i in range(22)]
    gr=mat((.05,.16,.07),.7)
    for i in range(46): x,y=r.choice((-3.0,2.7,3.6,-4.4))+r.gauss(0,.35),r.uniform(3.2,6.5); h=r.uniform(.8,2.2); ph=r.uniform(0,6); tube(gr,[(x+.10*sin(ph+q*.7)*q/9,y,-1.9+h*q/9) for q in range(10)],.016)
    for x,y,w,p in((-2.2,3.5,9,5200),(.6,2.8,7,6500),(2.6,5.5,9,4600),(-.6,6.5,11,5200)): spot((x-1.7,y+1.5,9.5),(x,y,-1.5),p,(.50,.92,.95),w,.55,.18)
    area((0,2,8),(0,3,0),7,300,(.45,.88,.95)); area((-1.5,-2.6,1.6),(-.3,1.2,.1),1.5,30,(.85,1,.95)); fog(.055,34,(.42,.80,.86)); cam((.10,-1.45,.12),(.05,3,.28),32,3.2,(-.5,.95,.15))
# ---- the railway points
def _sweep(m,P,prof):
    vs=[]; k=len(prof)
    for i,p in enumerate(P):
        a=P[max(0,i-1)]; b=P[min(len(P)-1,i+1)]; d=V((b[0]-a[0],b[1]-a[1],0)).normalized(); n=V((d.y,-d.x,0)); vs+=[tuple(V(p)+n*q[0]+V((0,0,q[1]))) for q in prof]
    return mesh(m,vs,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)],smooth=False)
RAIL=[(-.065,0),(.065,0),(.065,.018),(.012,.034),(.012,.105),(.034,.118),(.034,.150),(-.034,.150),(-.034,.118),(-.012,.105),(-.012,.034),(-.065,.018)]
def _points(b):
    world((.010,.014,.024),1); r=random.Random(4); st=mat((.40,.41,.43),.22,1); ru=mat((.10,.055,.035),.8,.3); wd=mat((.060,.042,.030),.85,noise=(6,(.028,.020,.015),(1,8,1),.4)); G=.72; Y=[-6+i*.25 for i in range(260)]; turn=lambda y:0 if y<0 else .0125*y*y if y<14 else .0125*196+.35*(y-14)
    for sx in(-G,G): _sweep(st,[(sx,y,.09) for y in Y],RAIL)
    for sx in(-G,G): _sweep(st,[(sx+turn(y),y,.09) for y in Y if y>(.4 if sx<0 else .4) and not(sx<0 and False)],RAIL)
    for i in range(108): y=-5.8+i*.55; t=turn(y); w=2.5+min(t,2.2); box(wd,(min(t,2.2)/2+r.uniform(-.02,.02),y,.055),(w,.24,.13),(0,0,r.uniform(-.012,.012)),bevel=.012 if y<14 else 0); t>2.2 and box(wd,(t,y,.055),(2.5,.24,.13),(0,0,-.34),bevel=0)
    gv=[mat(c,.95) for c in((.115,.110,.105),(.075,.074,.075),(.16,.150,.138))]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); 
    base=[]; bpy.data.objects.remove(bpy.context.object)
    for q in range(9):
        o=rock(gv[q%3],(0,-50-q,-5),1,(1,1,1),sub=2,amp=.5,seed=q); base.append(o.data)
    for i in range(15000):
        y=-5.6+22*r.random()**1.5; x=r.uniform(-2.0,2.1+turn(y)); o=bpy.data.objects.new("s",base[i%9]); bpy.context.collection.objects.link(o); o.location=(x,y,.035+r.uniform(-.03,.05)); s=r.uniform(.035,.075); o.scale=(s,s*r.uniform(.7,1.2),s*.8); o.rotation_euler=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))
    box(mat((.045,.044,.043),1,noise=(3,(.02,.022,.018),(1,1,1),.4)),(0,30,-.06),(120,90,.12),bevel=0); gs=mat((.022,.040,.018),1)
    for i in range(1500): sd=r.choice((-1,1)); y=r.uniform(-4,24); x=(-2.3-r.random()**2*5) if sd<0 else 2.4+turn(y)+r.random()**2*6; h=r.uniform(.10,.34); tube(gs,[(x,y,0),(x+r.uniform(-.05,.05),y,h*.6),(x+r.uniform(-.14,.14),y,h)],.006)
    bk=mat((.018,.019,.021),.45,.4); wh=mat((.70,.68,.62),.6)
    def signal(x,y,h,c): cyl(bk,(x,y,h/2),.055,h); box(bk,(x,y,h+.10),(.34,.20,.72),bevel=.04); [cyl(bk,(x,y-.13,h+.10+q),.105,.12,(pi/2,0,0),n=40) for q in(.17,-.17)]; ball(mat(c,.3,em=26),(x,y-.13,h+.10+(.17 if c[0]>c[1] else -.17)),.075,(1,.5,1)); point((x,y-.42,h+.1),52,c,.08)
    signal(-1.75,6.2,2.9,(.18,1,.40)); signal(turn(7)+1.95,7.4,2.9,(1,.10,.05))
    box(bk,(-1.45,.55,.13),(.62,.50,.10),bevel=.02); tube(bk,[(-1.45,.55,.15),(-1.62,.55,1.02)],.030); ball(wh,(-1.45,.55,.24),.15,(1,1,.5)); tube(st,[(-1.62,.55,1.0),(-1.65,.55,1.18)],.026); tube(st,[(-1.2,.55,.13),(-.72,.55,.13)],.018)
    hb=mat((.10,.050,.030),.9); lw=mat((1,.70,.36),.5,em=9); X,Yh=-6.6,15.5; box(hb,(X,Yh,1.4),(3.0,2.4,2.8),bevel=.02); box(bk,(X,Yh,3.8),(3.3,2.7,2.0),bevel=.02); [box(lw,(X-1.05+q*.70,Yh-1.37,3.8),(.56,.03,1.15),bevel=0) for q in range(4)]; box(lw,(X+1.67,Yh,3.8),(.03,1.8,1.15),bevel=0); mesh(bk,[(X-1.9,Yh-1.6,4.8),(X+1.9,Yh-1.6,4.8),(X+1.9,Yh+1.6,4.8),(X-1.9,Yh+1.6,4.8),(X-1.9,Yh,5.8),(X+1.9,Yh,5.8)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],smooth=False); point((X+1.4,Yh-3,3.6),700,(1,.70,.38),.4)
    fr=mat((.008,.012,.012),1); [cone(fr,(r.uniform(-40,44),44+r.uniform(-4,8),2.4),1.5,r.uniform(5,9),(0,0,0)) for i in range(80)]
    setattr(area((3,34,15),(0,4,0),9,5200,(.50,.66,1)),'visible_camera',False); area((-5,-5,5),(0,3,0),3,150,(.55,.70,1)); fog(.016,110,(.72,.82,1))
@scene
def points(): _points(0); spot((1.4,-5.2,2.6),(.2,1.8,0),260,(1,.80,.55),46,.9,.2); cam((-.42,-4.6,1.28),(.78,5,.92),31,5,(0,.8,.2))
@scene
def pointsb(): _points(1); spot((2.2,-2.2,2.2),(.1,1.8,0),240,(1,.78,.50),50,.9,.2); cam((.55,-1.6,.62),(1.15,7,.95),34,3.6,(.4,1.6,.2))
# ---- the orbiter
def _mars(loc,R_,rot,bump=.35):
    m=bpy.data.materials.new("mars"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=1; b.inputs["Specular IOR Level"].default_value=.05; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/home/claude/films/tx/mars.png"); nt.links.new(t.outputs[0],b.inputs["Base Color"]); h=nt.nodes.new("ShaderNodeTexImage"); h.image=bpy.data.images.load("/home/claude/films/tx/marsh.png"); h.image.colorspace_settings.name="Non-Color"; bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; bp.inputs["Distance"].default_value=R_*.035; nt.links.new(h.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=256,ring_count=128); o=put(bpy.context.object,m,loc,rot,(R_,)*3,smooth=True); q=o.modifiers.new("s","SUBSURF"); q.render_levels=1; q.levels=0
    at=bpy.data.materials.new("at"); at.use_nodes=True; nt=at.node_tree; out=nt.nodes["Material Output"]; nt.nodes.remove(nt.nodes["Principled BSDF"]); lw=nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.16; rp=nt.nodes.new("ShaderNodeValToRGB"); el=rp.color_ramp.elements; el[0].position=0; el[0].color=(0,0,0,1); el[1].position=1; el[1].color=(0,0,0,1); a=el.new(.55); a.color=(.05,.025,.015,1); c=el.new(.86); c.color=(.95,.50,.28,1); em=nt.nodes.new("ShaderNodeEmission"); em.inputs[1].default_value=.42; df=nt.nodes.new("ShaderNodeBsdfDiffuse"); tr=nt.nodes.new("ShaderNodeBsdfTransparent"); ad=nt.nodes.new("ShaderNodeAddShader"); nt.links.new(lw.outputs[1],rp.inputs[0]); nt.links.new(rp.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],ad.inputs[0]); nt.links.new(tr.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],out.inputs[0]); s=ballh(at,loc,R_*1.012); s.visible_shadow=False
def _craft(loc,rot,s):
    go=mat((.86,.55,.18),.28,1,noise=(26,(.95,.66,.26),(1,1,1),.55)); si=mat((.62,.63,.65),.3,1); wh=mat((.80,.79,.76),.5); bk=mat((.02,.022,.026),.4); pv=mat((.012,.022,.075),.16,.25,coat=.8); gr=mat((.45,.46,.50),.4,1)
    O=[box(go,(0,0,0),(.86,.72,1.0),bevel=.03),box(si,(0,0,.54),(.92,.78,.05),bevel=.01),box(si,(0,0,-.54),(.92,.78,.05),bevel=.01),box(wh,(.20,-.41,.16),(.30,.10,.34),bevel=.02),cyl(bk,(.20,-.50,.18),.09,.10,(pi/2,0,0)),box(bk,(-.22,-.38,-.18),(.24,.05,.30),bevel=.01),lathe(si,[(.05,.10),(.10,0),(.19,-.20),(.18,-.20),(.09,0),(.04,.08)],(0,0,-.66),48)]+[lathe(si,[(.02,.04),(.05,-.06),(.045,-.06),(.015,.03)],(x,y,-.60),24) for x in(-.36,.36) for y in(-.28,.28)]
    O+=[tube(si,[(-.10,0,.56),(-.16,-.06,.80),(-.18,-.10,.98)],.026)]
    D_=group([lathe(wh,[(.0001,0),(.16,.02),(.34,.09),(.50,.20),(.505,.205),(.34,.105),(.16,.035),(.0001,.015)],(0,0,0),96)]+[tube(si,[(.36*cos(a),.36*sin(a),.115),(0,0,.46)],.008) for a in(.5,2.6,4.7)]+[cyl(si,(0,0,.46),.045,.07,n=32)],(-.18,-.10,1.0),0,1.15); D_.rotation_euler=(.95,-.25,.3); O.append(D_)
    O+=[tube(si,[(.43,0,.05),(.82,0,.05)],.030)]
    for q in range(3):
        x=.86+q*.98; O+=[box(gr,(x+.46,0,.05),(.95,.030,1.42),bevel=.006)]+[box(pv,(x+.055+.163*i+.0,-.019,-.565+.176*j),(.150,.006,.163),bevel=0) for i in range(6) for j in range(8) if 1]
    e=group(O,loc,0,s); e.rotation_euler=rot; return e
@scene
def orbiter():
    world((.0012,.0014,.0022),1); _mars((2.6,13.5,-5.0),7.4,(.25,.15,2.1)); _craft((-.62,2.7,.52),(.30,.22,.42),.62); stars(480,34,30,-12,18); sun(5.0,(1.02,.12,-.95),(1,.95,.87)); area((2.6,3.6,-1.6),(-.4,2.7,.4),2.4,26,(1,.48,.26)); area((-2.2,-2.5,2.6),(.2,2.7,.5),2.6,150,(.80,.88,1)); area((3.2,-1.0,3.0),(.4,2.7,.4),1.4,60,(.55,.70,1)); cam((0,-3.0,.2),(.18,3,.28),38)
@scene
def orbiterb():
    world((.0010,.0012,.002),1); _mars((0,16,-20.3),20,(.9,.4,.6),.45); stars(420,46,40,-2,26); sun(4.6,(1.18,0,-1.15),(1,.93,.84),.012)
    sp=mat((1,.80,.52),.4,em=60); q=V((1.75,9.0,.86)); d=V((1,.12,-.17)).normalized()
    for i in range(700): u=i/699; ball(mat((1,.45+.45*u,.16+.55*u),.4,em=.25+16*u**3),tuple(q-d*(1-u)*3.4),.005+.022*u**1.6)
    ball(sp,tuple(q),.034); point(tuple(q+V((0,-.3,.1))),30,(1,.6,.3),.05); cam((0,-3.4,.55),(.05,8,.95),40)
# ---- the prize
def _prize(b):
    world((.010,.010,.012),1); go=mat((.95,.62,.18),.16,1); gd=mat((.55,.33,.10),.5,.9); bk=mat((.016,.014,.014),.25,coat=.7); ve=mat((.115,.008,.012),.95,noise=(3,(.07,.004,.008),(1,1,1),.1)); ca=mat((.46,.33,.19),.95,noise=(18,(.40,.28,.16),(1,1,6),.08)); ink=mat((.05,.04,.04),.8); tp=mat((.62,.54,.34),.6); wd=wood((.24,.13,.06),(.36,.21,.11),.7)
    n=360; fs=[]; vs=[(-9+i*.05,(6 if b else 2.6)+.16*sin(i*.62)+.07*sin(i*.21+1),z) for i in range(n+1) for z in(-1,6)]; mesh(ve,vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]); box(mat((.035,.018,.012),.28,noise=(3,(.06,.03,.018),(1,10,1),.03),coat=.4),(0,0,-.05),(20,12,.1),bevel=0)
    H=1.0; box(bk,(0,0,.5),(1.25,1.0,1.0),bevel=.03); box(bk,(0,0,1.02),(1.38,1.12,.05),bevel=.012)
    pr=[(0,.0),(.34,.0),(.35,.03),(.33,.07),(.20,.11),(.10,.17),(.065,.26),(.085,.33),(.11,.36),(.085,.39),(.06,.45),(.09,.53),(.22,.60),(.36,.72),(.45,.90),(.48,1.10),(.49,1.22),(.515,1.26),(.505,1.275)]; N=72; vs=[]; fs=[]; k=len(pr)
    a0,a1=pi,2*pi
    for i in range(N+1): a=a0+(a1-a0)*i/N; vs+=[(q*cos(a),q*sin(a),z) for q,z in pr]
    for i in range(N):
        for j in range(k-1): fs.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    o=mesh(go,vs,fs,(0,.12,1.045)); o.data.materials.append(gd); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.018; q.offset=-1; q.material_offset=1
    for s in(-1,1): tube(go,[(s*(.46+.24*sin(pi*u/14)+.0),.10,1.045+.72+.50*u/14-.05*sin(2*pi*u/14)) for u in range(15)],.026)
    box(go,(0,-.505,.62),(.62,.012,.26),bevel=.005); text(ink,"1st",(0,-.514,.625),.23,(pi/2,0,0),"InstrumentSerif-Italic.ttf",ext=.001)
    if b:
        tube(wd,[(.20,.18,1.05),(.20,.16,2.25)],.026); box(wd,(0,.17,1.92),(.86,.030,.055),bevel=.004); box(wd,(.20,.30,1.45),(.050,.03,.95),(.42,0,0),bevel=.004); box(ca,(0,.135,1.62),(.60,.012,.80),bevel=0); [box(tp,(x,.127+.02,z),(.34,.006,.07),(0,a,0),bevel=0) for x,z,a in((-.30,1.95,.5),(.31,1.82,-.6),(.22,1.36,.7),(-.24,1.36,-.6))]
        text(ink,"try no. 1,000",(-.065,.144,1.70),.080,(pi/2,0,pi),"InstrumentSerif-Italic.ttf",ext=.0006); [box(wd,(x,.75,.42),(.06,.06,.84),bevel=.006) for x in(-.4,.4)]
        sp=[(-2.2,-2.6,3.4)]; 
    if not b:
        spot((-2.4,-3.2,4.3),(0,0,1.6),2600,(1,.84,.58),26,.6,.10); spot((2.6,-2.6,3.9),(0,0,1.7),900,(1,.72,.45),24,.6,.10); area((3.6,-3.4,1.8),(0,0,1.6),1.8,150,(.50,.65,1)); _area((-3.4,-1.6,2.4),(0,0,1.7),1.6,150,(1,.8,.6)); [_area((x,-5.2,2.9),(0,0,1.6),w,e,(1,.92,.8),3.2) for x,w,e in((-2.4,.9,150),(2.0,.45,90))]; spot((0,-2,6),(0,2.6,2.2),900,(1,.70,.50),60,.9,.4); fog(.0025,18,(1,.9,.8))
@scene
def prize(): _prize(0); cam((-.42,-4.5,1.12),(.34,0,1.56),40,4.5,(0,-.35,1.6))
@scene
def prizeb():
    _prize(1); spot((-1.6,-3.6,4.0),(0,0,1.6),2600,(1,.84,.58),40,.6,.10); spot((-2.6,3.0,3.3),(0,.1,1.6),1100,(.72,.82,1),40,.8,.2); area((2.6,2.6,1.6),(0,.1,1.5),1.4,190,(1,.80,.58)); st=mat((.012,.011,.012),.9); 
    for q in range(6):
        for x in range(-9,10): rr=random.Random(q*50+x); y=-3.4-q*.62; z=-.55+q*.10; ball(st,(x*.55+(q%2)*.27+rr.uniform(-.06,.06),y,z+1.02),.125,(1,1,1.2)); ball(st,(x*.55+(q%2)*.27,y,z+.58),.24,(1,.7,1.0))
    _area((0,-9.5,3),(0,0,1),7,260,(1,.62,.36)); fog(.006,22,(1,.88,.74)); cam((1.05,3.35,1.95),(-.10,-.3,1.56),36,4,(0,.14,1.7))
# ---- the gears
def _gear(m,z,mo,th,loc,ph=0,hub=None,sp=0,rim=.80):
    """z teeth, module mo: pitch radius z*mo/2"""
    R_=z*mo/2; P=[]
    for i in range(z):
        a=2*pi*i/z+ph; w=2*pi/z
        for d,q in((-.30,-1.15),(-.235,-.2),(-.17,.55),(-.09,.92),(.09,.92),(.17,.55),(.235,-.2),(.30,-1.15)): P.append(((R_+q*mo)*cos(a+d*w),(R_+q*mo)*sin(a+d*w)))
    n=len(P); hr=[(cos(2*pi*i/n+ph-.30*2*pi/z),sin(2*pi*i/n+ph-.30*2*pi/z)) for i in range(n)]; ri=(R_-1.15*mo)*rim if sp else .0
    if not sp: vs=[(x,y,h) for h in(-th/2,th/2) for x,y in P]+[(0,0,-th/2),(0,0,th/2)]; fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[((i+1)%n,i,2*n) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+1) for i in range(n)]
    else:
        vs=[(x,y,h) for h in(-th/2,th/2) for x,y in P]+[(ri*x,ri*y,h) for h in(-th/2,th/2) for x,y in hr]; fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[((i+1)%n,i,2*n+i,2*n+(i+1)%n) for i in range(n)]+[(n+i,n+(i+1)%n,3*n+(i+1)%n,3*n+i) for i in range(n)]+[(2*n+(i+1)%n,2*n+i,3*n+i,3*n+(i+1)%n) for i in range(n)]
    O=[mesh(m,vs,fs,smooth=False)]; q=O[0].modifiers.new("b","BEVEL"); q.width=mo*.05; q.segments=2; q.limit_method="ANGLE"
    if sp: O+=[box(m,(ri*.53*cos(a),ri*.53*sin(a),0),(ri*1.06,mo*1.5,th*.86),(0,0,a),bevel=mo*.06) for a in(ph+2*pi*i/sp for i in range(sp))]+[cyl(m,(0,0,0),max(R_*.17,mo*1.7),th*1.05,n=64,bevel=mo*.08)]
    return group(O,loc),R_
def _movement(b):
    world((.012,.012,.014),1); br=[mat(c,ro,1) for c,ro in(((.83,.57,.24),.24),((.88,.63,.30),.30),((.74,.49,.20),.28))]; st=mat((.60,.61,.64),.18,1); bl=mat((.035,.07,.26),.2,1); pl=mat((.20,.20,.215),.38,1,noise=(60,(.25,.25,.265),(1,14,1),.04)); ru=mat((.70,.01,.05),.05,trans=.6,ior=1.76); dk=mat((.05,.05,.055),.5,.9)
    box(pl,(0,0,-.16),(9,7,.12),bevel=0); mo=.07
    def axle(x,y,z0,z1,r=.05): cyl(st,(x,y,(z0+z1)/2),r,z1-z0,n=40); cyl(st,(x,y,z1+.01),r*.55,.05,n=32)
    x,y=-2.15,-.35; T=[(48,14,.62),(42,12,-.52),(36,12,.62),(30,10,-.35)]; z=.05
    for i,(big,pin,ang) in enumerate(T):
        g,Rb=_gear(br[i%3],big,mo,.085,(x,y,z),.03*i,sp=5 if i%2==0 else 6); axle(x,y,-.10,z+.42)
        nx=T[i+1] if i<3 else None
        g2,Rp=_gear(st,pin,mo,.20,(x,y,z+.17),.1)
        ring(ru,(x,y,z+.30),.075,.030); 
        if nx: d=Rp+nx[0]*mo/2; x+=d*cos(ang); y+=d*sin(ang); z+=.17
    for (sx,sy) in((-3.0,1.75),(-.75,-1.85),(1.35,1.85),(2.9,-1.35),(3.1,1.5),(-3.6,-1.7)): cyl(bl,(sx,sy,-.05),.15,.12,n=64,bevel=.02); box(dk,(sx,sy,.012),(.25,.035,.012),(0,0,sx),bevel=0)
    P=[(-3.7+.52*q/200*cos(q*.19)*1.6,1.0+0*q+.52*q/200*1.6*sin(q*.19),-.02) for q in range(200)]; tube(bl,P,.012)
    pr=mat((.16,.165,.175),.3,1,noise=(60,(.21,.215,.225),(1,14,1),.04)); box(pr,(1.75,-1.75,.18),(2.3,.62,.10),(0,0,.24),bevel=.03); [cyl(bl,(1.75+q*cos(.24),-1.75+q*sin(.24),.25),.11,.06,n=48,bevel=.012) for q in(-.95,.95)]
    spot((-3.0,-3.0,4.2),(-.4,0,0),520,(1,.80,.55),46,.8,.10); _area((3.4,2.4,3.0),(0,0,0),1.8,70,(.60,.75,1)); _area((-1.0,3.6,2.6),(0,0,0),2.4,70,(1,.86,.66)); _area((0,-3.8,2.4),(0,0,0),1.6,18,(.80,.88,1))
@scene
def gears(): _movement(0); cam((-2.7,-3.35,2.15),(-.42,.02,.05),40,3.6,(-1.2,-.3,.2))
@scene
def gearsb(): _movement(1); cam((3.1,-1.9,1.55),(.65,.22,.25),42,3.2,(1.25,.1,.4))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S9[n](); render(n if k>1 else "t_"+n,k,sp)
