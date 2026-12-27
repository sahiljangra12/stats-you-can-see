"""3D pictures of the Academy films, made with Blender.  python3 three.py name [scale samples]"""
import bpy,sys,math,random,mathutils as mu
from math import pi,sin,cos
V=mu.Vector; R=random.Random(7)
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; return s
def world(c,s=1.): n=bpy.context.scene.world.node_tree.nodes["Background"]; n.inputs[0].default_value=(*c,1); n.inputs[1].default_value=s
def mat(c,rough=.5,metal=0,em=0,trans=0,ior=1.45,noise=None,coat=0):
    m=bpy.data.materials.new("m"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; b.inputs["Transmission Weight"].default_value=trans; b.inputs["IOR"].default_value=ior; b.inputs["Coat Weight"].default_value=coat
    if em: b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=em
    if noise:   # (scale, second colour, stretch, bump)
        sc,c2,st,bu=noise; tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=st; nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=sc; nz.inputs["Detail"].default_value=8; mx=nt.nodes.new("ShaderNodeValToRGB"); mx.color_ramp.elements[0].color=(*c,1); mx.color_ramp.elements[1].color=(*c2,1); mx.color_ramp.elements[0].position=.35; mx.color_ramp.elements[1].position=.68
        nt.links.new(tc.outputs["Object"],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs["Vector"]); nt.links.new(nz.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[0],b.inputs["Base Color"])
        if bu: bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bu; nt.links.new(nz.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    return m
wood=lambda a=(.10,.042,.018),b=(.22,.10,.045),r=.38: mat(a,r,noise=(3.2,b,(1,14,1),.12),coat=.15)
def put(o,m,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),smooth=False,bevel=0):
    o.location=loc; o.rotation_euler=rot; o.scale=scale; o.data.materials.append(m)
    if smooth: [setattr(p,"use_smooth",True) for p in o.data.polygons]
    if bevel: q=o.modifiers.new("b","BEVEL"); q.width=bevel; q.segments=3; q.limit_method="ANGLE"
    return o
_C={}
def _inst(key,make,m,loc,rot,scale=(1,1,1),smooth=False,bevel=0):
    """shares one mesh between equal parts, which keeps large scenes fast"""
    k=(key,m.name,smooth)
    if k not in _C:
        make(); o=bpy.context.object; me=o.data; me.materials.append(m); bpy.data.objects.remove(o)
        if smooth: [setattr(p,"use_smooth",True) for p in me.polygons]
        _C[k]=me
    o=bpy.data.objects.new("i",_C[k]); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=scale
    if bevel: q=o.modifiers.new("b","BEVEL"); q.width=bevel; q.segments=3; q.limit_method="ANGLE"
    return o
def box(m,loc,size,rot=(0,0,0),bevel=.01):
    if not bevel: return _inst("cube",lambda:bpy.ops.mesh.primitive_cube_add(size=1),m,loc,rot,size)
    x,y,z=[v/2 for v in size]; k=("b",tuple(round(v,5) for v in size),m.name)
    if k not in _C: me=bpy.data.meshes.new("b"); me.from_pydata([(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); _C[k]=me
    o=bpy.data.objects.new("b",_C[k]); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; q=o.modifiers.new("b","BEVEL"); q.width=bevel; q.segments=3; return o
def cyl(m,loc,r,h,rot=(0,0,0),n=48,bevel=0): return _inst(("c",r,h,n),lambda:bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=n),m,loc,rot,smooth=n>12 and not bevel,bevel=bevel)
def cone(m,loc,r,h,rot): return _inst(("k",r,h),lambda:bpy.ops.mesh.primitive_cone_add(radius1=r,depth=h,vertices=12),m,loc,rot)
def ball(m,loc,r,scale=(1,1,1),rot=(0,0,0)): return _inst("ball",lambda:bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24),m,loc,rot,tuple(r*v for v in scale),True)
def ballh(m,loc,r,scale=(1,1,1),rot=(0,0,0)): return _inst('ballh',lambda:bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=256,ring_count=160),m,loc,rot,tuple(r*v for v in scale),True)
def ring(m,loc,R_,r,rot=(0,0,0)): return _inst(("r",R_,r),lambda:bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,major_segments=64,minor_segments=12),m,loc,rot,smooth=True)
def lathe(m,prof,loc=(0,0,0),n=64,rot=(0,0,0),scale=(1,1,1)):
    vs=[];fs=[]
    for i in range(n):
        a=2*pi*i/n; vs+=[(r*cos(a),r*sin(a),z) for r,z in prof]
    k=len(prof)
    for i in range(n):
        for j in range(k-1): fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    me=bpy.data.meshes.new("l"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("l",me); bpy.context.collection.objects.link(o); return put(o,m,loc,rot,scale,smooth=True)
def tube(m,P,r,loc=(0,0,0),rot=(0,0,0)):
    c=bpy.data.curves.new("c","CURVE"); c.dimensions="3D"; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new("POLY"); s.points.add(len(P)-1); [setattr(s.points[i],"co",(*p,1)) for i,p in enumerate(P)]; o=bpy.data.objects.new("t",c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
def text(m,s,loc,size,rot=(0,0,0),font="InstrumentSerif-Regular.ttf",ext=.002,al="CENTER"):
    c=bpy.data.curves.new("x","FONT"); c.body=s; c.size=size; c.extrude=ext; c.align_x=al; c.align_y="CENTER"; c.font=bpy.data.fonts.load("/home/claude/films/"+font,check_existing=True); o=bpy.data.objects.new("x",c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
def group(objs,loc,rotz=0,s=1):
    e=bpy.data.objects.new("g",None); bpy.context.collection.objects.link(e)
    for o in objs: o.parent=e
    e.location=loc; e.rotation_euler=(0,0,rotz); e.scale=(s,s,s); return e
def look(o,to): d=V(to)-o.location; o.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
def area(loc,to,size,p,c=(1,1,1),sy=None):
    l=bpy.data.lights.new("a","AREA"); l.energy=p; l.color=c; l.size=size
    if sy: l.shape="RECTANGLE"; l.size_y=sy
    o=bpy.data.objects.new("a",l); bpy.context.collection.objects.link(o); o.location=loc; look(o,to); return o
def spot(loc,to,p,c=(1,.8,.55),ang=40,blend=.6,r=.08): l=bpy.data.lights.new("s","SPOT"); l.energy=p; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.location=loc; look(o,to); return o
def point(loc,p,c=(1,.75,.45),r=.05): l=bpy.data.lights.new("p","POINT"); l.energy=p; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new("p",l); bpy.context.collection.objects.link(o); o.location=loc; o.visible_camera=False; return o
def cam(loc,to,lens=50,f=None,focus=None):
    c=bpy.data.cameras.new("c"); c.lens=lens; o=bpy.data.objects.new("c",c); bpy.context.collection.objects.link(o); o.location=loc; look(o,to); bpy.context.scene.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(V(focus or to)-V(loc)).length
def fog(d,size=40,c=(.8,.85,1)):
    m=bpy.data.materials.new("v"); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"]); v=nt.nodes.new("ShaderNodeVolumeScatter"); v.inputs["Density"].default_value=d; v.inputs["Color"].default_value=(*c,1); nt.links.new(v.outputs[0],nt.nodes["Material Output"].inputs["Volume"]); box(m,(0,0,size*.25),(size,size,size*.5+1),bevel=0)
def render(name,k=1.1,sp=96,exp=0):
    s=bpy.context.scene; s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.samples=sp; s.cycles.use_denoising=True; s.cycles.denoiser="OPENIMAGEDENOISE"; s.cycles.max_bounces=7; s.cycles.adaptive_threshold=.03; s.cycles.caustics_reflective=False; s.cycles.sample_clamp_indirect=6; s.render.resolution_x=int(1920*k); s.render.resolution_y=int(1080*k); s.render.threads_mode="FIXED"; s.render.threads=2; s.view_settings.view_transform="AgX"; s.view_settings.look="AgX - Medium High Contrast"; s.view_settings.exposure=exp; s.render.image_settings.file_format="PNG"; s.render.filepath=f"/home/claude/films/plates/{name}.png"; bpy.ops.render.render(write_still=True)
S={}
def scene(f): S[f.__name__]=f; return f
@scene
def needles():
    world((.01,.014,.025),1); g=mat((.02,.022,.028),.55); box(g,(0,0,-.02),(60,60,.02),bevel=0); a=mat((.32,.42,.58),.35,.3); b=mat((1,.52,.1),.4,em=2.6)
    A=((.75,.45),(.45,.75))
    for i in range(-24,25):
        for j in range(-7,34):
            x,y=i*.42,j*.42; r=math.hypot(x,y)
            q=abs(x-y)<.2 or abs(x+y)<.2
            d=(1,1) if q and abs(x-y)<.2 else (1,-1) if q else (cos(.9*x+.35*y),sin(.9*x-.5*y+1)); n=math.hypot(*d); d=(d[0]/n*.17,d[1]/n*.17)
            m=b if q else a; ang=math.atan2(d[1],d[0]); 
            o=cyl(m,(x,y,.12),.011,.27,(0,pi/2-.25,ang),n=8); cone(m,(x+d[0]*.97,y+d[1]*.97,.162),.034,.085,(0,pi/2-.25,ang))
    area((-7,9,6),(0,3,0),5,650,(.6,.75,1)); area((8,-2,4),(0,3,0),3,160,(1,.8,.6)); cam((.9,-4.6,2.15),(0,2.3,0),34,2.8,(0,0,.1)); 
def bike(m,loc,rz,tyre,chr,s=1):
    O=[]; W=.34; q=(pi/2,0,0)
    for x in(-.55,.55):
        O+=[ring(tyre,(x,0,W),W-.02,.022,q),ring(chr,(x,0,W),W-.05,.008,q),cyl(chr,(x,0,W),.03,.09,q)]
        for k in range(14): a=2*pi*k/14; O.append(tube(chr,[(x,0,W),(x+(W-.05)*cos(a),0,W+(W-.05)*sin(a))],.0018))
        O.append(tube(m,[(x+(W+.035)*cos(a),0,W+(W+.035)*sin(a)) for a in [pi*(.1+.8*i/16) for i in range(17)]],.017))
    bb=(-.08,0,.3); st=(-.22,0,.82); hd=(.36,0,.86); O+=[tube(m,[hd,(.2,0,.5),bb],.032),tube(m,[bb,st],.024),tube(m,[st,(-.55,0,W)],.014),tube(m,[bb,(-.55,0,W)],.016),tube(m,[(.31,0,1.0),hd,(.55,0,W)],.021),tube(chr,[(.31,-.27,1.08),(.27,-.14,1.1),(.31,0,1.02),(.27,.14,1.1),(.31,.27,1.08)],.013),cyl(tyre,(.31,-.27,1.08),.02,.1,(pi/2,0,0)),cyl(tyre,(.31,.27,1.08),.02,.1,(pi/2,0,0)),ball(tyre,(-.24,0,.9),.1,(1.35,.75,.42)),cyl(chr,bb,.075,.02,q),box(m,(.62,0,.78),(.3,.32,.2),bevel=.03),box(tyre,(-.02,.12,.18),(.1,.1,.02)),box(tyre,(-.14,-.12,.42),(.1,.1,.02))]
    return group(O,loc,rz,s)
@scene
def bikes():
    world((.10,.13,.22),.55); box(mat((.045,.047,.052),.32,noise=(9,(.09,.09,.1),(1,1,1),.15)),(0,0,-.05),(80,80,.1),bevel=0); box(mat((.10,.10,.105),.8),(0,2.2,.02),(80,2.6,.12)); m=mat((.9,.36,.04),.28,.1,coat=.6); t=mat((.01,.01,.012),.6); c=mat((.55,.56,.6),.25,1); st=mat((.12,.13,.15),.4,.6)
    for i in range(13): bike(m,(-3.4+i*.78,1.6,0.08),1.22,t,c); box(st,(-3.4+i*.78+.23,2.42,.42),(.16,.2,.75),bevel=.03); box(mat((.3,.8,1),.4,em=5),(-3.4+i*.78+.23,2.31,.7),(.07,.01,.02),bevel=0)
    for i in range(9): x=-14+i*4.2+R.random(); h=5+R.random()*7; box(mat((.02,.024,.034),.7),(x,17+R.random()*5,h/2),(3.4,3,h),bevel=0); [box(mat((1,.62,.25),.5,em=1.6),(x-1.2+.6*a,15.2+0*b,1+1.1*b),(.26,.05,.42),bevel=0) for a in range(5) for b in range(int(h)-1) if R.random()<.3]
    for x in(-6,2.5,11): cyl(st,(x,4.6,2.3),.05,4.6); box(st,(x,4.2,4.6),(.12,.9,.06)); box(mat((1,.8,.5),.4,em=22),(x,3.95,4.56),(.1,.3,.02),bevel=0); spot((x,3.95,4.5),(x,3.6,0),420,(1,.72,.42),95)
    area((-18,14,3.2),(0,0,1),9,2100,(1,.5,.26),3); area((3,-7,5),(1,2,.4),5,130,(.55,.7,1)); fog(.012,70,(.8,.8,.95)); cam((-3.7,-2.7,1.12),(.6,2.1,.62),36,3.2,(-1.6,1.3,.6))
def bulbs_(lit):
    world((.006,.007,.011),1); gl=mat((1,1,1),.02,trans=1,ior=1.12); br=mat((.5,.36,.16),.3,1); bk=mat((.01,.01,.01),.6); box(mat((.03,.026,.024),.7,noise=(2.5,(.055,.045,.04),(1,1,1),.2)),(0,3.2,1),(30,.1,14),bevel=0)
    P=[(0,-.12),(.055,-.125),(.12,-.105),(.168,-.055),(.182,.01),(.168,.075),(.125,.145),(.078,.215),(.062,.27)]
    H=[1.0,.62,.88,.5,.95,.7,1.05,.6,.86,.72]
    for i in range(10):
        x=-3.15+i*.7; y=.35*sin(i*2.1); z=H[i]; on=i in lit; lathe(gl,P,(x,y,z)); lathe(br,[(.066,.25),(.07,.27),(.064,.29),(.07,.31),(.064,.33),(.07,.35),(.05,.385),(.03,.4)],(x,y,z)); cyl(bk,(x,y,z+.45),.045,.12); tube(bk,[(x,y,z+.5),(x,y,6)],.008); f=mat((1,.55,.17),.4,em=16) if on else mat((.09,.08,.075),.5)
        tube(f,[(x+.055*cos(a*.5),y+.03*sin(a*.5),z+.02+.04*sin(a*1.75)) for a in [2*pi*k/40*2 for k in range(41)]],.0042 if on else .003); tube(br,[(x-.02,y,z+.25),(x-.05,y,z+.04)],.003); tube(br,[(x+.02,y,z+.25),(x+.05,y,z+.04)],.003)
        if on: point((x,y,z),26,(1,.58,.24),.05).visible_transmission=False; setattr(point((x,y+.55,z-.05),30,(1,.55,.22),.12),'visible_transmission',False)
    area((0,-4,4),(0,0,.8),3,40,(.5,.65,1)); area((-5,1,2),(0,0,.8),2,70,(.5,.65,1)); area((5,1,2.4),(0,0,.8),2,50,(.5,.65,1)); cam((.0,-6.7,.66),(0,0,.93),35,2.0,(0,-.1,.8))
@scene
def bulbs(): bulbs_(range(10))
@scene
def bulbs4(): bulbs_((2,5,6,9))
@scene
def ward():
    world((.02,.025,.03),1); fl=mat((.10,.13,.125),.16,noise=(1.2,(.14,.17,.16),(1,1,1),0)); w=mat((.42,.47,.43),.6); w2=mat((.10,.17,.155),.5); d=mat((.5,.46,.38),.5); h=mat((.7,.7,.7),.25,1); box(fl,(0,14,-.05),(4,40,.1),bevel=0); box(w,(0,14,3.05),(4,40,.1),bevel=0); box(mat((.05,.05,.05),.7),(0,31,1.5),(4,.1,3),bevel=0)
    for s in(-1,1):
        box(w,(s*2,14,2.1),(.1,40,1.9),bevel=0); box(w2,(s*1.99,14,.58),(.1,40,1.18),bevel=0); box(h,(s*1.9,14,1.2),(.03,40,.05),bevel=0)
        for k in range(7): y=1.8+k*3.6+(s>0)*1.6; box(d,(s*1.93,y,1.1),(.06,1.12,2.2),bevel=.01); box(mat((.85,.9,.85),.4,em=.9),(s*1.895,y+.1,1.55),(.01,.34,.5),bevel=0); box(h,(s*1.88,y-.42,1.05),(.05,.04,.16)); 
    for k in range(9): y=1+k*3.2; on=k not in(2,); box(mat((.93,1,.94),.4,em=8 if on else .3),(0,y,2.97),(.34,1.5,.03),bevel=0)
    wh=mat((.78,.8,.8),.55); O=[box(wh,(0,0,.62),(.82,1.9,.2),bevel=.07),box(wh,(0,.72,.78),(.6,.38,.12),bevel=.055),box(mat((.18,.33,.42),.8),(0,-.25,.735),(.86,1.25,.05),bevel=.02),box(h,(0,.97,.85),(.86,.03,.55)),box(h,(0,-.97,.7),(.86,.03,.35))]+[cyl(mat((.02,.02,.02),.5),(a,b,.07),.07,.04,(0,pi/2,0)) for a in(-.36,.36) for b in(-.85,.85)]+[tube(h,[(a,b,.1),(a,b,.55)],.018) for a in(-.36,.36) for b in(-.85,.85)]; group(O,(-1.15,6.2,0),0)
    cam((.55,-1.1,1.42),(-.12,9,1.02),30,4,(-1,6,.8))
@scene
def heli():
    world((.012,.02,.045),1); con=mat((.09,.092,.1),.5,noise=(4,(.13,.13,.14),(1,1,1),.25)); y=mat((.95,.62,.08),.5); wh=mat((.75,.75,.75),.4); red=mat((.55,.03,.02),.28,.1,coat=.7); wt=mat((.8,.8,.78),.3,coat=.6); gl=mat((.02,.03,.04),.05,.2,coat=1); dk=mat((.02,.02,.022),.4,.6); box(con,(0,0,-.25),(14,14,.5)); ring(wh,(0,0,.0),4.4,.05); box(wh,(-.9,-.6,.005),(.28,2.4,.012),bevel=0); box(wh,(.9,-.6,.005),(.28,2.4,.012),bevel=0); box(wh,(0,-.6,.005),(1.6,.28,.012),bevel=0)
    for k in range(24): a=2*pi*k/24; ball(mat((.25,1,.45),.4,em=14),(5.6*cos(a),5.6*sin(a),.07),.06)
    O=[ballh(red,(0,0,1.45),1,(1.75,.86,.9)),ballh(gl,(.72,0,1.53),.9,(1.18,.84,.80)),ballh(wt,(-.15,0,1.18),1,(1.62,.865,.62)),lathe(red,[(.42,0),(.3,1),(.17,2.4),(.12,3.4)],(-1.1,0,1.72),rot=(0,-pi/2,0)),box(red,(-4.45,0,2.25),(.5,.06,1.25),(0,-.35,0),bevel=.03),box(red,(-3.9,0,1.75),(.4,1.5,.05),bevel=.02),cyl(dk,(-4.6,.13,2.2),.55,.02,(pi/2,0,0)),box(red,(-.2,0,2.35),(1.5,.7,.42),bevel=.17),cyl(dk,(-.1,0,2.7),.08,.5),cyl(dk,(-.1,0,2.92),.2,.1),box(gl,(-.55,-.84,1.65),(.6,.05,.5),bevel=.1),box(wt,(-.05,-.86,1.35),(.03,.04,1.0)),box(wt,(-1.1,-.6,1.45),(.5,.62,.13),(0,0,-.2),bevel=.02)]
    for k in range(4): a=.5+k*pi/2; O.append(box(dk,(-.1+2.7*cos(a),2.7*sin(a),2.93-.03),(5.2,.24,.03),(0,.02,a),bevel=.01))
    for s in(-1,1): O+=[tube(dk,[(1.7,s*.95,.28),(1.45,s*.95,.1),(-1.5,s*.95,.1)],.05),tube(dk,[(.8,s*.95,.1),(.7,s*.5,.75)],.04),tube(dk,[(-.8,s*.95,.1),(-.7,s*.5,.75)],.04)]
    group(O,(.35,.2,0),.12); ball(mat((1,.05,.03),.4,em=60),(.35,.0,2.62),.05)
    for i in range(26): x=-32+i*2.7; hh=2+R.random()*10; box(mat((.012,.015,.025),.8),(x,34+R.random()*16,hh/2-8),(2.3,2.3,hh+4),bevel=0); 
    for i in range(260): q=R.random(); ball(mat((1,.62+.3*q,.3+.6*q),.4,em=6),(-34+R.random()*70,26+R.random()*30,-7+R.random()**2*9),.03+.03*R.random())
    spot((-6,-7,7),(0,0,1),2600,(1,.86,.68),50); spot((7,3,6),(0,0,1.2),1700,(.45,.65,1),60); area((0,-9,3),(0,0,1),4,120,(1,.9,.8)); cam((6.7,-7.6,1.75),(-.5,.5,1.55),37,4,(1,-.6,1.4))
@scene
def incubator():
    world((.012,.016,.022),1); wh=mat((.62,.66,.68),.4,coat=.2); gl=mat((.9,.97,1),.02,trans=1,ior=1.03); h=mat((.6,.62,.65),.25,1); bl=mat((.75,.55,.52),.9); w=mat((.72,.72,.7),.9); box(mat((.05,.07,.075),.22),(0,0,-.05),(30,30,.1),bevel=0); box(mat((.05,.075,.085),.7),(0,4.4,2),(30,.1,8),bevel=0)
    def unit(x,y,lit):
        box(wh,(x,y,.5),(1.7,.95,.75),bevel=.09); box(h,(x,y,.9),(1.8,1.02,.06),bevel=.02)
        for a in(-1,1):
            box(gl,(x+a*.82,y,1.27),(.02,.86,.66),bevel=.004); box(gl,(x,y+a*.43,1.27),(1.64,.02,.66),bevel=.004); box(h,(x+a*.83,y+.43,1.27),(.03,.03,.7)); box(h,(x+a*.83,y-.43,1.27),(.03,.03,.7)); ring(wh,(x+a*.36,y-.45,1.2),.15,.022,(pi/2,0,0))
        box(gl,(x,y,1.61),(1.68,.9,.02),bevel=.004); box(w,(x,y,.98),(1.4,.66,.1),bevel=.045)
        if lit:
            kn=mat((.80,.42,.36),.95,noise=(60,(.70,.33,.28),(1,1,1),.35)); cr=mat((.84,.78,.64),.95,noise=(80,(.76,.70,.56),(1,1,1),.3)); bb=mat((.36,.52,.62),.95,noise=(80,(.30,.45,.55),(1,1,1),.3))
            for q,(m_,dz) in enumerate(((cr,0),(bb,.055),(cr,.11))): box(m_,(x-.27+.01*q,y,1.058+dz),(.62-.02*q,.46-.02*q,.052),(0,0,.05*(q-1)),bevel=.024)
            lathe(kn,[(.0,.17),(.045,.165),(.085,.14),(.115,.09),(.125,.03)],(x+.33,y-.04,1.045)); ring(cr,(x+.33,y-.04,1.055),.122,.026); ball(cr,(x+.33,y-.04,1.235),.036)
        box(mat((.02,.025,.03),.4),(x+.55,y+.75,2.0),(.62,.08,.44),bevel=.02); tube(mat((.25,1,.55),.4,em=7),[(x+.3+.0125*i,y+.7,2.02+(.11 if i%13==6 else -.05 if i%13==7 else 0)) for i in range(40)],.0045); cyl(h,(x+.55,y+.8,1.2),.025,1.4)
    unit(0,0,True); unit(-2.9,1.5,False); unit(2.9,1.6,False); area((0,.2,3.1),(0,0,1),1.5,95,(1,.86,.68),.8); area((-5,-3,4),(0,0,1),3,70,(.45,.65,1)); area((5,1,3),(0,0,1),2,45,(.45,.65,1)); cam((1.5,-3.4,1.72),(.05,0,1.1),46,2.4,(.3,-.2,1.12))
@scene
def pen():
    world((.012,.011,.012),1); box(wood(),(0,0,-.05),(9,6,.1),bevel=.02); pa=mat((.80,.76,.67),.85,noise=(30,(.84,.80,.72),(1,1,1),.03)); ink=mat((.02,.03,.08),.4); box(pa,(0,0,.006),(2.5,1.75,.006),(0,0,.12),bevel=0); box(pa,(-1.6,.9,.004),(2.4,1.7,.004),(0,0,-.3),bevel=0)
    c,s=cos(.12),sin(.12); T=lambda x,y,z=.012:(x*c-y*s,x*s+y*c,z)
    P=dict(X=(-.72,-.32),Y=(.72,-.32),Z=(0,.42))
    for n,(x,y) in P.items(): tube(ink,[T(x+.17*cos(a),y+.17*sin(a)) for a in [2*pi*k/40+.2 for k in range(42)]],.006); setattr(text(mat((.015,.02,.05),1),n,T(x,y,.0112),.21,(0,0,.12),"InstrumentSerif-Italic.ttf",.0006),"visible_shadow",False)
    def arr(a,b):
        d=(V(P[b])-V(P[a])).normalized(); p=V(P[a])+d*.21; q=V(P[b])-d*.22; tube(ink,[T(*p),T(*q)],.006); n=V((-d.y,d.x)); [tube(ink,[T(*q),T(*(q-d*.09+n*.05*k))],.006) for k in(-1,1)]
    arr("Z","X"); arr("Z","Y")
    b=mat((.012,.013,.02),.16,coat=1); g=mat((.8,.55,.2),.22,1); O=[lathe(b,[(0,2.0),(.05,1.99),(.068,1.8),(.075,1.0),(.066,.42),(.05,.3)]),lathe(g,[(.069,.98),(.079,.99),(.079,1.04),(.071,1.05)]),lathe(g,[(.05,.31),(.046,.24),(.028,.12),(.004,0)])]; e=group(O,T(.52,-.31,.013)); e.rotation_euler=(-.62,.75,.2)
    spot((-2.3,2.6,3.2),(.1,0,0),260,(1,.74,.44),42,.8,.18); area((4,-3,3),(0,0,0),3,16,(.5,.65,1)); cam((.5,-2.55,1.7),(.12,-.02,.05),46,2.2,(.35,-.2,0))
@scene
def counter():
    world((.01,.011,.016),1); box(wood((.12,.055,.024),(.25,.12,.055)),(0,0,-.05),(8,2.6,.1),bevel=.03); pa=mat((.83,.81,.75),.85); ink=mat((.05,.05,.06),.6); 
    for i,(x,y,r,n) in enumerate(((-.95,-.15,.14,"Maya"),(-.12,.02,-.06,"Omar"),(.68,-.12,.1,"Lin"))):
        box(pa,(x,y,.004+.002*i),(.62,1.15,.004),(0,0,r),bevel=0); c,s=cos(r),sin(r); T=lambda a,b:(x+a*c-b*s,y+a*s+b*c,.0095+.002*i); text(ink,n,T(0,.36),.17,(0,0,r),"InstrumentSerif-Italic.ttf",.0006); [box(ink,T(0,.2-.1*k),(.42 if k%2 else .34,.008,.001),(0,0,r),bevel=0) for k in range(4)]; text(ink,"€100",T(0,-.36),.2,(0,0,r),ext=.0006)
    bk=mat((.012,.012,.014),.25,.4); sc=mat((.05,.10,.17),.3,em=.9); O=[box(bk,(0,0,0),(.62,1.22,.05),bevel=.05),box(sc,(0,0,.027),(.56,1.14,.003),bevel=.02),text(mat((1,.62,.18),.4,em=5),"€400",(0,.08,.033),.24,ext=.0005),text(mat((.7,.8,.9),.4,em=2),"sales today",(0,.3,.033),.07,ext=.0005)]; e=group(O,(1.62,.0,.06)); e.rotation_euler=(.0,0,-.2)
    br=mat((.55,.38,.16),.3,1)
    for k in range(3): [cyl(mat((.72,.55,.25),.3,1) if k!=1 else mat((.65,.66,.68),.28,1),(-1.75+.24*k+.01*R.random(),.38+.1*(k%2),.018+.03*j),.1,.028,bevel=.004) for j in range(4+3*k)]
    for k in range(9): x=-3.2+k*.8; box(mat((.03,.02,.014),.6),(x,4,1.6+0),(.05,.4,4)); 
    for r in range(3): box(mat((.04,.024,.014),.6),(0,4,.5+r*.95),(8,.5,.05)); [lathe(mat((R.random()*.25+.05,.12+R.random()*.1,.06+R.random()*.12),.25,trans=.0),[(0,0),(.11,0),(.12,.05),(.12,.4),(.06,.5),(.06,.58),(0,.58)],(-3.6+k*.36+.05*R.random(),3.9,.53+r*.95),n=24) for k in range(21)]
    spot((-.6,1.4,3),(.2,-.05,0),260,(1,.74,.45),62,.8,.15); spot((0,2,4.5),(0,4,1.4),150,(1,.6,.3),70); area((3.5,-3,2.5),(.5,0,0),2.5,14,(.5,.68,1)); cam((.62,-3.3,2.05),(.34,.05,.08),39,3,(.5,-.1,0))
@scene
def library():
    world((.008,.01,.016),1); w=wood((.07,.032,.015),(.13,.06,.028)); box(mat((.05,.03,.018),.25,noise=(3,(.09,.05,.03),(1,12,1),.05)),(0,8,-.05),(6,40,.1),bevel=0)
    C=[(.16,.035,.028),(.05,.075,.12),(.045,.09,.06),(.17,.11,.045),(.07,.05,.045),(.10,.045,.07)]
    M=[mat(c,.55) for c in C]; g=mat((1,.62,.2),.4,em=9); g2=mat((1,.62,.2),.4,em=1.1); lab=mat((.55,.48,.36),.7)
    for s in(-1,1):
        box(w,(s*2.05,8,2),(.06,20,4),bevel=0)
        for lv in range(8):
            z=.1+lv*.5; box(w,(s*1.83,8,z),(.42,20,.04))
            y=-1.6
            while y<17.5:
                t=.035+R.random()*.05; h=.3+R.random()*.12; dd=.26+R.random()*.05; o=box(R.choice(M),(s*(1.63+dd/2),y+t/2,z+.02+h/2),(dd,t*.94,h),(R.random()*.03 if R.random()<.1 else 0,0,0),bevel=.006)
                q=R.random(); 
                if q<.5: box(g if q<.022 else g2 if q<.11 else lab,(s*1.628,y+t/2,z+.02+h*.72),(.004,t*.7,.055),bevel=0)
                y+=t
    for k in range(6): box(w,(-1.6,-1.7+k*3.8,2),(.08,.09,4)); box(w,(1.6,-1.7+k*3.8,2),(.08,.09,4))
    for k in range(4): y=2.4+k*4; tube(mat((.02,.02,.02),.5),[(0,y,6),(0,y,3.3)],.01); lathe(mat((.03,.12,.07),.3,coat=1),[(.03,.16),(.1,.13),(.24,0)],(0,y,3.15)); ball(mat((1,.72,.38),.4,em=40),(0,y,3.17),.06); point((0,y,3.05),70,(1,.68,.36),.08)
    area((0,18.5,2),(0,8,1.6),2.4,130,(.4,.6,1),3); fog(.012,60); cam((.42,-2.6,1.5),(-.25,6,1.75),30,2.8,(-1.5,1.4,1.7))
@scene
def tub():
    world((.02,.026,.035),1); t=mat((.42,.47,.47),.3,noise=(2,(.46,.51,.5),(1,1,1),0)); box(mat((.10,.085,.075),.35),(0,0,-.05),(14,14,.1),bevel=0); box(t,(0,2.4,2),(14,.1,6),bevel=0); gr=mat((.12,.13,.13),.8)
    [box(gr,(0,2.345,k*.3),(14,.005,.01),bevel=0) for k in range(18)]; [box(gr,(-6+k*.3,2.345,2.6),(.01,.005,5.3),bevel=0) for k in range(41)]
    en=mat((.86,.86,.83),.12,coat=1); P=[(0,.12),(.34,.13),(.55,.22),(.66,.42),(.71,.7),(.75,.78),(.79,.77),(.765,.7),(.70,.40),(.6,.17),(.36,.06),(0,.05)]; lathe(en,P,(0,.9,.12),n=96,scale=(1.55,.95,1)); ft=mat((.62,.42,.18),.25,1); [ball(ft,(a*.72,.9+b*.42,.09),.1,(1,1,1.1)) for a in(-1,1) for b in(-1,1)]
    fo=mat((.93,.93,.95),.35); [ball(fo,(1.02*math.sqrt(R.random())*cos(a),.9+.62*math.sqrt(R.random())*sin(a),.77+.05*R.random()),.05+.09*R.random()) for a in [R.random()*2*pi for _ in range(230)]]
    mu_=mat((.05,.026,.014),.45,noise=(12,(.09,.05,.03),(1,1,1),.4))
    for k in range(9):
        a=k/8; x,y,h=-2.35+2.25*a,-1.75+1.75*a**1.25+.16*(k%2),.72-.25*a; f=lambda u,v:(x+u*cos(h)-v*sin(h),y+u*sin(h)+v*cos(h),.003); ball(mu_,f(0,0),.062,(.9,1.12,.09),(0,0,h)); [ball(mu_,f(.083-.012*abs(q)*abs(q),q*.043),.024,(1.25,.85,.16),(0,0,h)) for q in(-1.5,-.5,.5,1.5)]
    for _ in range(34): ball(mu_,(-1.1+R.random()*2.0,-.35+R.random()*.55,.002),.008+.02*R.random(),(1,1,.15))
    br=mat((.6,.45,.2),.25,1); tube(br,[(1.05,1.75,.9),(1.05,1.75,1.35),(1.0,1.6,1.42),(.95,1.45,1.3)],.03); wn=mat((.75,.88,1),.4,em=5.5); 
    for a in(0,1): box(wn,(-2.9+a*.72,2.33,2.15),(.64,.02,1.5),bevel=0)
    area((-3.6,1.6,2.6),(0,.9,.9),1.6,190,(.78,.88,1),1.6); area((3,-2,3),(0,.9,.8),2.5,75,(1,.75,.5)); cam((-1.35,-4.15,1.55),(-.35,.35,.55),38,3.2,(-.5,-.3,.3))
@scene
def figures():
    world((.01,.01,.013),1); box(wood(),(0,0,-.05),(10,6,.1),bevel=0); C=[(.10,.27,.48),(.75,.33,.05),(.42,.05,.04),(.09,.28,.17),(.55,.50,.42)]; N=["The dreamer","The saver","The hunter","The skipper","The guest"]; P=[(0,0),(.27,0),(.28,.05),(.2,.1),(.17,.17),(.13,.42),(.10,.62),(.165,.66),(.165,.69),(.09,.72),(.08,.74)]
    for i,c in enumerate(C):
        x=-1.5+i*.75; y=.12*(i%2); m=mat(c,.22,coat=.8); lathe(m,P,(x,y,0),scale=(1,1,1.15)); ball(m,(x,y,.97),.15); box(mat((.8,.77,.69),.8),(x,y-.52,.11),(.6,.012,.2),(-.28,0,0),bevel=.002); text(mat((.05,.05,.06),.6),N[i],(x,y-.529,.112),.095,(pi/2-.28,0,0),ext=.0005)
    spot((-1.8,-2.4,3.6),(0,0,.3),330,(1,.78,.5),48,.7,.12); area((3,3,2),(0,0,.4),2,60,(.45,.65,1)); cam((.45,-5.0,1.25),(.03,0,.45),39,2.8,(0,-.2,.5))
@scene
def penguins():
    world((.33,.47,.68),.8); ic=mat((.72,.82,.92),.42,noise=(1.4,(.86,.92,.98),(1,1,1),.35)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=220,size=60); g=bpy.context.object
    from mathutils import noise as nz
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.28*nz.noise(V((x*.22,y*.22,0)))+.07*nz.noise(V((x*.9,y*.9,3)))-(.0)
    put(g,ic,smooth=True); H=lambda x,y:.28*nz.noise(V((x*.22,y*.22,0)))+.07*nz.noise(V((x*.9,y*.9,3)))
    for _ in range(26): x=-26+R.random()*52; y=16+R.random()*13; s=1+R.random()*4; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; [setattr(v,"co",v.co*(1+.45*nz.noise(v.co*1.4+V((x,y,0))))) for v in o.data.vertices]; put(o,ic,(x,y,-.3),(0,0,R.random()*6),(s*1.5,s,s*.8))
    bk=mat((.012,.014,.018),.42); wh=mat((.88,.88,.86),.6); og=mat((.9,.26,.04),.4)
    def peng(x,y,r,s,k):
        z=H(x,y); O=[ball(bk,(0,0,.36),.2,(.92,.86,1.75)),ball(wh,(.052,0,.335),.185,(.88,.80,1.62)),ball(bk,(.02,0,.735),.108,(1.05,.95,1.0)),ball(og if k=="g" else bk,(.135,0,.735),.034,(2.0,.55,.6),(0,.12,0)),ball(bk,(-.02,.175,.4),.05,(.8,.4,3.8),(.16,-.08,0)),ball(bk,(-.02,-.175,.4),.05,(.8,.4,3.8),(-.16,-.08,0)),ball(og if k!="a" else mat((.75,.45,.4),.5),(.07,.075,.02),.055,(1.7,.85,.35)),ball(og if k!="a" else mat((.75,.45,.4),.5),(.07,-.075,.02),.055,(1.7,.85,.35)),ball(bk,(-.15,0,.09),.07,(1.4,.7,.6))]
        if k=="g": O+=[ball(wh,(.0,a*.075,.79),.04,(1.1,.5,.7)) for a in(-1,1)]
        if k=="c": O+=[ball(wh,(.075,0,.70),.078,(1,.95,.72)),]
        if k=="a": O+=[ball(wh,(.075,a*.088,.755),.018) for a in(-1,1)]
        O+=[ball(bk,(.09,a*.082 if k!="a" else a*.096,.757),.0095) for a in(-1,1)]
        group(O,(x,y,z),r,s)
    peng(-.5,-1.15,-.62,1.05,"g"); peng(.62,-.6,-2.5,.92,"c"); peng(-1.6,-.2,-.35,.92,"a"); peng(1.8,.35,-2.75,1,"g")
    for i in range(70): x=-9+R.random()*18; y=1.2+R.random()*12; peng(x,y,R.random()*6.28,.88+.16*R.random(),R.choice("gca"))
    l=bpy.data.lights.new("s","SUN"); l.energy=2.7; l.angle=.03; l.color=(1,.80,.58); o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.rotation_euler=(1.12,0,-1.15); cam((.05,-4.6,.82),(.08,0,.52),42,2.8,(-.2,-1,.6))
def drawers_(night):
    world((.006,.007,.011),1); w=[wood((.10,.043,.018),(.19,.085,.036),.35) for _ in range(3)]; fr=wood((.05,.022,.01),(.08,.035,.016)); br=mat((.62,.42,.17),.28,1); pa=mat((.75,.7,.58),.8); hx,hz=5,1
    for i in range(-11,12):
        for j in range(0,11):
            x,z=i*.5,.2+j*.32; op=(i,j)==hx_hz; y=-.55 if op else 0
            box(w[(i*7+j*3)%3],(x,y,z),(.47,.05,.29),bevel=.012); box(br,(x,y-.03,z+.05),(.2,.012,.085),bevel=.004); box(pa,(x,y-.037,z+.05),(.17,.003,.058),bevel=0); tube(br,[(x-.05,y-.03,z-.055),(x-.05,y-.06,z-.065),(x+.05,y-.06,z-.065),(x+.05,y-.03,z-.055)],.007)
            if op: box(w[0],(x-.22,-.27,z),(.02,.54,.24)); box(w[0],(x+.22,-.27,z),(.02,.54,.24)); box(w[0],(x,-.27,z-.12),(.46,.54,.02)); [box(pa,(x,-.48+.018*k,z+.02),(.4,.006,.22),(.12,0,0),bevel=0) for k in range(24)]; point((x,-.3,z+.3),7 if night else 5,(1,.66,.3),.03)
    box(fr,(0,.12,1.8),(13,.1,5),bevel=0); [box(fr,(i*.5+.25,.0,1.8),(.03,.06,5),bevel=0) for i in range(-12,13)]; [box(fr,(0,.0,.04+j*.32),(13,.06,.03),bevel=0) for j in range(12)]; box(mat((.03,.02,.014),.25),(0,-3,-.02),(16,8,.04),bevel=0)
hx_hz=(1,4)
@scene
def drawers(): drawers_(False); spot((-3.5,-3.5,4.2),(.5,0,1.4),420,(1,.75,.46),42,.8,.15); area((5,-4,2),(0,0,1.5),2,40,(.45,.62,1)); cam((-2.3,-2.35,1.3),(.75,0,1.52),32,2.4,(.5,-.5,1.5))
@scene
def drawers2(): drawers_(True); area((-5,-4,3),(0,0,1.5),2,26,(.45,.62,1)); spot((.5,-1.2,2.7),(.5,-.4,1.4),30,(1,.7,.4),60); cam((1.35,-2.1,1.95),(.47,-.2,1.5),44,2.0,(.5,-.5,1.5))
@scene
def book():
    world((.01,.01,.013),1); box(wood(),(0,0,-.06),(10,7,.1),bevel=0); pa=mat((.80,.75,.64),.85); ink=mat((.03,.03,.035),.7); cv=mat((.16,.025,.02),.5)
    def page(s,z0,h):
        n=26; vs=[];fs=[]
        for i in range(n+1):
            u=i/n; x=s*u*1.28; z=z0+h*(1-u)**.0*(.0)+h*math.sin(min(1,u*3.2)*pi/2)*(1-.32*u)
            vs+=[(x,-.92,z),(x,.92,z)]
        for i in range(n): fs.append((2*i,2*i+1,2*i+3,2*i+2))
        me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("p",me); bpy.context.collection.objects.link(o); put(o,pa,smooth=True); return lambda x:z0+h*math.sin(min(1,abs(x)/1.28*3.2)*pi/2)*(1-.32*abs(x)/1.28)
    for s in(-1,1):
        for k in range(28): f=page(s,.02+k*.004,.10+k*.0065)
        box(cv,(s*.66,0,.0),(1.36,1.92,.02),bevel=.004)
        W=["pebble","peculiar","pelican","pencil","pendulum","penguin","peninsula","penny","people","pepper"] if s>0 else ["paint","palace","panda","paper","parade","parrot","pasta","path","peace","pearl"]
        for c in range(2):
            for r in range(5):
                x=(.44+c*.44) if s>0 else (-.80-c*.44); y=.74-r*.34; wd=W[c*5+r]; hot=wd=="penguin"; tl=-math.atan((f(x+.2)-f(x))/.2)
                text(mat((.85,.16,.01),.5,em=.5) if hot else ink,wd,(x,y,f(x)+.0045),.125 if hot else .1,(0,tl,0),"InstrumentSerif-Regular.ttf",.0005,"LEFT")
                for q in range(4): w_=.35 if q<3 else .22; tube(ink,[(x+w_*u/12,y-.085-.045*q,f(x+w_*u/12)+.0015) for u in range(13)],.0028)
    for o in bpy.data.objects:
        if o.type in("FONT","CURVE") or (o.data and getattr(o.data,"materials",None) and o.data.materials[0]==ink): o.visible_shadow=False
    spot((-2.4,1.8,3.2),(.1,0,.1),230,(1,.76,.46),46,.8,.15); area((3,-3,2.5),(0,0,0),2.5,18,(.5,.65,1)); cam((.75,-2.2,1.62),(.42,.06,.12),40,2.4,(.8,.3,.15))
@scene
def pool():
    world((.36,.45,.56),.75); ti=mat((.32,.55,.62),.3,noise=(3,(.38,.62,.68),(1,1,1),.0)); dk=mat((.60,.57,.52),.7,noise=(5,(.68,.65,.6),(1,1,1),.15)); gr=mat((.62,.72,.74),.6); bl=mat((.03,.09,.17),.4)
    box(ti,(0,8,-1.9),(8,18,.1),bevel=0); box(ti,(-4,8,-.95),(.1,18,1.95),bevel=0); box(ti,(4,8,-.95),(.1,18,1.95),bevel=0); box(ti,(0,17,-.95),(8,.1,1.95),bevel=0); box(dk,(-9,8,-.1),(10,30,.22),bevel=.02); box(dk,(9,8,-.1),(10,30,.22),bevel=.02); box(dk,(0,22,-.1),(28,10,.22),bevel=.02); box(dk,(0,-3.2,-.1),(28,4.4,.22),bevel=.02); box(ti,(0,-1,-.95),(8,.1,1.95),bevel=0)
    for x in(-2,0,2): box(bl,(x,8,-1.845),(.22,16.4,.01),bevel=0)
    for k in range(37): box(gr,(0,-1+k*.5,-1.846),(8,.012,.006),bevel=0)
    for k in range(17): box(gr,(-4+k*.5,8,-1.8455),(.012,18,.006),bevel=0)
    for a in(-3.94,3.94): [box(gr,(a,8,-1.8+.3*k),(.006,18,.012),bevel=0) for k in range(6)]
    for k in range(6): box(gr,(0,16.94,-1.8+.3*k),(8,.006,.012),bevel=0)
    h=mat((.75,.76,.78),.2,1); [tube(h,[(3.1+a,-.62,-1.0),(3.1+a,-.62,.55),(3.1+a,-.75,.72),(3.1+a,-1.05,.72),(3.1+a,-1.2,.55),(3.1+a,-1.2,0)],.024) for a in(0,.5)]
    p=mat((.55,.56,.57),.35,.8); rp=mat((.55,.045,.03),.8)
    for x in(-2.7,1.9): cyl(p,(x,-1.6,.5),.04,1.05); ball(p,(x,-1.6,1.04),.06)
    tube(rp,[(-2.7+4.6*u,-1.6,.93-.62*4*u*(1-u)*.55) for u in [i/40 for i in range(41)]],.022); box(mat((.83,.80,.72),.7),(-.4,-1.64,.42),(1.15,.03,.46),bevel=.01); text(mat((.42,.03,.02),.6),"CLOSED",(-.4,-1.66,.42),.31,(pi/2,0,0),ext=.001); [tube(mat((.2,.15,.1),.8),[(-.4+a,-1.63,.62),(-.4+a*.9,-1.6,.65)],.006) for a in(-.5,.5)]
    [ball(mat((.35,.22,.08),.8),(-3.8+R.random()*7.6,R.random()*12,-1.835),.05,(1.4,1,.12),(0,0,R.random()*6)) for _ in range(70)]; wl=mat((.62,.60,.54),.7); rf=mat((.30,.10,.07),.7); 
    for i in range(13): x=-13.2+i*2.2; box(wl,(x,26,1.35),(2.18,2,2.9)); box(mat((.05,.2,.27) if i%2 else (.45,.38,.2),.5),(x,24.97,.98),(1.0,.06,2.0)); box(mat((.03,.05,.06),.3),(x,24.93,1.55),(.42,.02,.3),bevel=0)
    box(rf,(0,25.7,2.95),(30,3,.16),(.12,0,0)); [box(mat((.45,.40,.33),.8),(a*6.2,9+b*4.5,.22),(.7,1.9,.07),(0,0,.1*b*a)) for a in(-1,1) for b in range(4)]
    l=bpy.data.lights.new("s","SUN"); l.energy=2.1; l.angle=.05; l.color=(1,.83,.62); o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.rotation_euler=(.95,.15,.75); cam((-1.15,-4.7,1.42),(.15,3,.02),32,4,(-.4,-1.6,.5))
@scene
def coin():
    world((.01,.01,.013),1); box(wood(),(0,0,-.05),(12,8,.1),bevel=0); g=mat((.76,.77,.78),.24,1); d=mat((.32,.32,.33),.4,1); O=[cyl(g,(0,0,0),.5,.07,(pi/2,0,0),n=160,bevel=.008)]+[box(d,(.503*cos(a),0,.503*sin(a)),(.006,.068,.010),(0,-a,0),bevel=0) for a in [2*pi*k/150 for k in range(150)]]+[ring(g,(0,s*.035,0),.462,.013,(pi/2,0,0)) for s in(-1,1)]+[text(g,"?",(0,-.04,-.02),.72,(pi/2,0,0),ext=.012),text(g,"?",(0,.04,-.02),.72,(pi/2,0,pi),ext=.012)]+[text(g,c,(.375*sin(a),-.038,.375*cos(a)),.082,(pi/2,a,0),"InstrumentSerif-Regular.ttf",.006) for c,a in zip("VACCINE · OR · SALT WATER · ",[2*pi*k/27 for k in range(27)])]
    e=group(O,(0,0,.5)); e.rotation_euler=(0,.05,.5)
    vm=mat((.75,.86,.92),.03,trans=1,ior=1.2); cap=[mat((.42,.03,.025),.35,coat=.5)]*2; lb=mat((.78,.75,.67),.8)
    for x,y in((-1.35,.75),(1.45,.9),(-2.1,1.5),(2.3,1.7),(.35,1.9),(-.8,2.2)): lathe(vm,[(0,.02),(.19,.02),(.2,.05),(.2,.52),(.17,.6),(.09,.66),(.09,.74)],(x,y,0)); cyl(lb,(x,y,.3),.203,.3); cyl(cap[0],(x,y,.78),.115,.12,bevel=.01)
    spot((-2.6,-2,3.6),(0,.2,.3),300,(1,.8,.54),46,.7,.12); area((3,2.5,2),(0,0,.5),2,90,(.45,.65,1)); area((-1.6,-3.4,2.3),(0,0,.5),1.8,70,(1,.9,.75)); area((3.3,-2.6,1.9),(0,0,.5),2.6,48,(1,.86,.66)); cam((.35,-3.3,.95),(.05,0,.47),50,2.2,(0,-.1,.5))
@scene
def cards():
    world((.008,.009,.012),1); lathe(wood((.09,.036,.016),(.18,.08,.036)),[(0,-.06),(1.7,-.06),(1.74,-.03),(1.72,0),(0,0)],n=128); cr=mat((.83,.80,.72),.75); ink=mat((.03,.03,.04),.6)
    for i,n in enumerate("246"): r=(-.1,.03,.13)[i]; x=-.52+.52*i; box(cr,(x,-.25+.02*i,.006),(.44,.64,.008),(0,0,r),bevel=.003); text(ink,n,(x,-.25+.02*i,.0115),.42,(0,0,r),ext=.0006)
    [box(cr,(.35+.012*k,.72-.01*k,.006+.008*k),(.44,.64,.008),(0,0,.5+.02*k),bevel=.003) for k in range(3)]
    ch=wood((.06,.026,.012),(.10,.045,.02))
    for x,y,a in((0,2.45,0),(-2.5,.4,1.45)): group([box(ch,(0,0,-.35),(.95,.85,.07),bevel=.03),box(ch,(0,.42,.62),(.95,.06,.28),bevel=.03),box(ch,(0,.42,.2),(.95,.05,.14),bevel=.02)]+[box(ch,(s*.43,.42,.1),(.07,.07,1.35),bevel=.015) for s in(-1,1)],(x,y,0),-a)
    lp=mat((.02,.10,.06),.25,coat=1); lathe(lp,[(.04,.3),(.16,.27),(.42,.02),(.41,.0),(.15,.25)],(0,.1,1.72)); lathe(mat((.9,.8,.6),.5,em=.6),[(.14,.24),(.405,.0)],(0,.1,1.715)); tube(mat((.02,.02,.02),.5),[(0,.1,2),(0,.1,5)],.012); setattr(ball(mat((1,.76,.42),.4,em=35),(0,.1,1.8),.07),'visible_glossy',False); setattr(spot((0,.1,1.72),(0,.1,0),520,(1,.74,.42),120,.5,.07),'visible_glossy',False); box(mat((.03,.028,.03),.8),(0,6,0),(20,.1,12),bevel=0); area((-4,-2,3),(0,1.4,.3),2,120,(.45,.62,1)); cam((.5,-3.5,1.75),(.02,.35,.42),36,2.8,(0,-.25,0))
@scene
def maze():
    world((.012,.02,.04),1); N=31; G=[[1]*N for _ in range(N)]; r=random.Random(5); st=[(1,1)]; G[1][1]=0
    while st:
        x,y=st[-1]; nb=[(x+a,y+b,x+a//2,y+b//2) for a,b in((2,0),(-2,0),(0,2),(0,-2)) if 0<x+a<N-1 and 0<y+b<N-1 and G[y+b][x+a]]
        if nb: a,b,c,d=r.choice(nb); G[d][c]=G[b][a]=0; st.append((a,b))
        else: st.pop()
    hg=mat((.018,.045,.022),.85,noise=(14,(.04,.085,.035),(1,1,1),1.)); box(mat((.16,.14,.115),.9,noise=(20,(.2,.175,.14),(1,1,1),.4)),(0,0,-.05),(40,40,.1),bevel=0); 
    for y in range(N):
        for x in range(N):
            if G[y][x]: _inst('cube',lambda:bpy.ops.mesh.primitive_cube_add(size=1),hg,(x-N/2+.5,y-N/2+.5,.3),(0,0,0),(1.0,1.0,.6))
    # path from start to end
    from collections import deque
    s,e=(15,1) if not G[1][15] else (15,3),(17,29); s=min(((x,y) for y in range(1,6) for x in range(N) if not G[y][x]),key=lambda p:abs(p[0]-15)+p[1]); e=min(((x,y) for y in range(20,N) for x in range(N) if not G[y][x]),key=lambda p:abs(p[0]-17)+(29-p[1])); Q=deque([s]); pr={s:None}
    while Q:
        c=Q.popleft()
        if c==e: break
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            q=(c[0]+a,c[1]+b)
            if not G[q[1]][q[0]] and q not in pr: pr[q]=c; Q.append(q)
    P=[]; c=e
    while c: P.append(c); c=pr[c]
    P=[(x-N/2+.5,y-N/2+.5,.06) for x,y in P[::-1]]; tube(mat((1,.52,.12),.4,em=5),P,.045); [point((*p[:2],.5),14,(1,.6,.25),.1) for p in P[::5]]; ball(mat((1,.7,.35),.4,em=60),(*P[-1][:2],.5),.14); point((*P[-1][:2],1.0),160,(1,.65,.3),.12); area((-14,10,18),(0,0,0),9,5200,(.42,.6,1)); cam((1.5,-18,24),(2.6,.2,0),35)
@scene
def letters():
    world((.01,.011,.014),1); box(wood((.07,.035,.018),(.12,.06,.03)),(0,0,-.05),(14,10,.1),bevel=0); E=[mat((.74+.07*R.random(),.68+.08*R.random(),.54+.12*R.random()),.85) for _ in range(5)]; fl=mat((.5,.45,.35),.9); st=[mat((.45,.05,.04),.6),mat((.05,.12,.28),.6),mat((.06,.25,.14),.6)]; ink=mat((.05,.05,.07),.7)
    for side in(-1,1):
        for k in range(150 if side<0 else 150):
            a=R.random()*2*pi; q=R.random()**.6; x=side*1.5+q*1.25*cos(a); y=.35+q*1.0*sin(a); z=(1-q)**1.1*.72+.012+.0006*k; t=(1-q)*.0+.42*q; rot=((R.random()-.5)*.22+t*.5*sin(a)*-1*-1,(R.random()-.5)*.22+t*.5*cos(a),R.random()*6.28)
            o=box(R.choice(E),(0,0,0),(.92,.54,.014),bevel=.003); O=[o,box(R.choice(st),(.35,.17,.0085),(.12,.14,.002),bevel=0)]+[box(ink,(-.05+.02*j,-.02-.07*j,.0082),(.34-.06*j,.012,.001),bevel=0) for j in range(3)]; g=group(O,(x,y,z)); g.rotation_euler=rot
    spot((-3,-2.2,4.2),(-1.2,.2,.2),420,(1,.76,.46),44,.8,.15); area((4.5,1,3),(1,0,.3),2,75,(.45,.65,1)); area((0,-5,3),(0,0,.3),3,18); cam((.2,-4.6,2.15),(0,.25,.3),40,3,(-1,-.4,.4))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S[n](); render(n if k>1 else "t_"+n,k,sp)
