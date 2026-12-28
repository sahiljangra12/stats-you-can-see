"""3D pictures of the films shapes, downhill, science, doubt, project.  python3 three5.py name [scale samples]"""
from three4 import *
S5={}
def scene(f): S5[f.__name__]=f; return f
def _board(b):
    world((.012,.012,.016),1); box(wood((.07,.032,.015),(.13,.065,.03),.3),(0,0,-.05),(30,30,.1),bevel=0); wd=wood((.16,.075,.03),(.28,.14,.06),.35); br=mat((.85,.60,.25),.22,1); st=mat((.80,.82,.86),.10,1); bk=mat((.07,.12,.18),.55); r=random.Random(5)
    box(bk,(0,.17,2.0),(3.3,.05,4.0),bevel=0); [box(wd,(s*1.72,.0,2.0),(.14,.42,4.2),bevel=.02) for s in(-1,1)]; box(wd,(0,0,4.12),(3.58,.42,.14),bevel=.02); box(wd,(0,0,-.0),(3.9,.7,.16),bevel=.03)
    R_,dx,dz=11,.27,.185; z0=3.55
    for i in range(R_):
        for j in range(i+1): cyl(br,((j-i/2)*dx,.04,z0-i*dz),.026,.24,(pi/2,0,0),n=20,bevel=.004)
    for s in(-1,1): box(wd,(s*.33,.02,3.93),(.52,.24,.05),(0,s*.62,0),bevel=.008)
    n=R_+1; ba=.076; floor=.10; [box(br,((q-n/2)*dx,.03,.72),(.016,.22,1.24),bevel=0) for q in range(n+1)]; C=[0]*n; N=58 if b else 30
    for _ in range(N): C[sum(r.random()<.5 for _ in range(R_))]+=1
    for q,c in enumerate(C):
        for h in range(min(c,28)): ball(st,((q-(n-1)/2)*dx+(.045 if h%2 else -.045),.02+.03*(h%3-1),floor+ba+h*.118*.62*1.35),ba)
    for x,z in((.02,3.74),(-.13,3.30),(.27,2.94),(-.40,2.40),(.14,2.02)): ball(st,(x+.0,.03,z+.02),ba)
    [ball(st,(r.uniform(-.17,.17),.02,3.98+r.random()*.10),ba) for _ in range(5)]
    spot((-3.6,-4.4,5.6),(0,0,2.0),2600,(1,.80,.54),46,.8,.15); area((4.5,-4,3),(0,0,2),3,330,(.45,.62,1)); area((0,4,6),(0,0,3),3,120,(.6,.7,1))
@scene
def board(): _board(0); cam((-1.55,-3.9,2.75),(.42,0,2.55),36,3.2,(0,0,2.9))
@scene
def boardb(): _board(1); cam((1.9,-4.4,1.75),(-.25,0,1.55),36,3.4,(0,0,.9))
def _hill(x,y):
    r=math.hypot(x*.9,y*.8-9); return 3.4*nz.noise(V((x*.085,y*.085,1.3)))+1.5*abs(nz.noise(V((x*.21,y*.21,4))))+.45*nz.noise(V((x*.6,y*.6,7)))+.10*nz.noise(V((x*2.2,y*2.2,9)))
def _mount(clear_):
    world((.16,.20,.27) if clear_ else (.055,.066,.082),1); bpy.ops.mesh.primitive_grid_add(x_subdivisions=460,y_subdivisions=460,size=70); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=_hill(x,y+20)
    put(g,mat((.045,.052,.045),.95,noise=(1.1,(.13,.13,.125),(1,1,1),.9)),(0,20,0),smooth=True); r=random.Random(4); rk=mat((.085,.085,.085),.95,noise=(4,(.15,.145,.14),(1,1,1),.6))
    for i in range(70): x,y=r.uniform(-9,9),r.uniform(-1,17); s=r.uniform(.05,.26); rock(rk,(x,y,_hill(x,y)+s*.2),s,(1.2,1,.7),seed=i,sub=3)
def _man(x,y,s=1):
    z=_hill(x,y); co=mat((.40,.075,.03),.8); dk=mat((.03,.032,.04),.8); sk=mat((.45,.27,.18),.7); lt=mat((1,.72,.34),.4,em=60); O=[lathe(co,[(0,.62),(.20,.62),(.17,.95),(.19,1.25),(.10,1.42),(0,1.44)],(0,0,0)),ballh(dk,(0,0,1.55),.125),ballh(sk,(0,-.02,1.52),.105),box(dk,(0,.17,1.12),(.27,.17,.42),bevel=.05)]+[tube(dk,[(q*.09,0,.7),(q*.11,-.05*q,.36),(q*.10,.03*q,.02)],.065) for q in(-1,1)]+[tube(co,[(.17,0,1.30),(.30,-.10,1.12),(.40,-.34,1.10)],.048),tube(co,[(-.17,0,1.30),(-.26,-.02,1.02),(-.30,-.10,.80)],.048),tube(mat((.20,.11,.05),.6),[(-.30,-.10,1.0),(-.34,-.18,.0)],.014),cyl(dk,(.42,-.38,1.0),.05,.02),ball(lt,(.42,-.38,.93),.042),cyl(dk,(.42,-.38,.86),.055,.02)]
    e=group(O,(x,y,z-.03),.35,s); e.rotation_euler[2]=.35; return z
@scene
def fog_(): _mount(0); z=_man(.55,3.0); point((1.05,2.72,z+.96),260,(1,.70,.36),.06); fog(.085,60,(.80,.88,1)); area((-10,14,16),(0,5,0),14,5200,(.62,.76,1)); cam((-1.1,-2.3,_hill(-1.1,-2.3)+1.45),(.62,4,z+1.35),32,3.6,(.55,3.0,z+1.1))
@scene
def fogb():
    _mount(1); z=_man(-.9,2.2); bk=bpy.data.materials.new("sky"); bk.use_nodes=True; nt=bk.node_tree; b=nt.nodes["Principled BSDF"]; tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); rp=nt.nodes.new("ShaderNodeValToRGB"); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(1,.52,.20,1); e[1].position=1; e[1].color=(.05,.11,.25,1); q=e.new(.30); q.color=(.80,.45,.30,1); q=e.new(.52); q.color=(.25,.26,.38,1); nt.links.new(tc.outputs["UV"],sp.inputs[0]); nt.links.new(sp.outputs[1],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.0; b.inputs["Base Color"].default_value=(0,0,0,1)
    bpy.ops.mesh.primitive_plane_add(size=1); put(bpy.context.object,bk,(0,62,16),(pi/2,0,0),(150,42,1)); l=bpy.data.lights.new("sun","SUN"); l.energy=7; l.color=(1,.66,.38); l.angle=.02; o=bpy.data.objects.new("sun",l); bpy.context.collection.objects.link(o); o.rotation_euler=(1.12,0,2.5); area((4,-6,9),(0,3,0),5,900,(.75,.82,1)); fog(.010,130,(1,.86,.74)); cam((.6,-2.6,_hill(.6,-2.6)+2.0),(-.35,9,z+1.0),30,6,(-.9,2.2,z+1))
def _doors():
    world((.016,.016,.02),1); wa=mat((.30,.275,.235),.9,noise=(2.2,(.22,.20,.17),(1,1,1),.35)); st=mat((.26,.24,.21),.85,noise=(5,(.18,.165,.145),(1,1,1),.4)); fl=mat((.12,.11,.10),.35,noise=(1.4,(.07,.065,.06),(1,1,1),.12)); wd=wood((.055,.026,.013),(.10,.05,.024),.45); ir=mat((.03,.03,.032),.45,.8); br=mat((.8,.55,.2),.25,1); pa=mat((.78,.74,.64),.8); ink=mat((.03,.03,.04),.7)
    box(fl,(0,-3,-.05),(16,12,.1),bevel=0); [box(mat((.05,.047,.043),.8),(x*.9,-3,.0015),(.012,12,.003),bevel=0) for x in range(-8,9)]; [box(mat((.05,.047,.043),.8),(0,y*.9,.0015),(16,.012,.003),bevel=0) for y in range(-8,2)]
    w,h=1.15,2.1; X=(-1.75,1.75)
    for x0,x1 in((-8,X[0]-w/2),(X[0]+w/2,X[1]-w/2),(X[1]+w/2,8)): box(wa,((x0+x1)/2,.25,2.2),(x1-x0,.5,4.4),bevel=0)
    for i,x in enumerate(X):
        n=26; vs=[];fs=[]
        for j in range(n+1): a=pi*j/n; xx,zz=x+w/2*cos(a),h+w/2*sin(a); vs+=[(xx,0,zz),(xx,0,4.4)]
        fs=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)]; me=bpy.data.meshes.new("arch"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("arch",me); bpy.context.collection.objects.link(o); put(o,wa)
        for j in range(13): a=pi*(j+.5)/13; box(st,(x+(w/2+.11)*cos(a),-.02,h+(w/2+.11)*sin(a)),(.22,.16,.165),(0,-a,0),bevel=.012)
        for s in(-1,1):
            for q in range(7): box(st,(x+s*(w/2+.11),-.02,.15+q*.3),(.22,.16,.285),bevel=.012)
        m=36; vs=[(x-w/2,.30,0),(x+w/2,.30,0)]+[(x+w/2*cos(pi*j/m),.30,h+w/2*sin(pi*j/m)) for j in range(m+1)]; me=bpy.data.meshes.new("d"); me.from_pydata(vs,[],[tuple(range(len(vs)))]); o=bpy.data.objects.new("d",me); bpy.context.collection.objects.link(o); put(o,wd); [box(wd,(x-w/2+w*(q+.5)/6,.285,1.1),(w/6-.014,.03,2.2),bevel=.006) for q in range(6)]; [box(ir,(x,.262,z),(w-.06,.018,.075),bevel=.006) for z in(.5,1.75)]; [ball(ir,(x-w/2+.12+q*.18,.25,z),.017) for z in(.5,1.75) for q in range(6)]; ring(ir,(x+(.40 if i else -.40),.24,1.12),.062,.012,(pi/2,0,0))
        box(pa,(x,-.012,3.18),(.50,.02,.40),bevel=.004); text(ink,"I" if i==0 else "II",(x,-.025,3.07),.34,(pi/2,0,0),ext=.001)
    la=mat((1,.70,.32),.4,em=34); box(ir,(0,-.12,2.52),(.03,.26,.03),bevel=.004); cyl(ir,(0,-.26,2.30),.10,.025); cyl(ir,(0,-.26,2.0),.10,.025); [cyl(ir,(.085*cos(q*pi/2+.4),-.26+.085*sin(q*pi/2+.4),2.15),.007,.29) for q in range(4)]; ball(la,(0,-.26,2.12),.035,(1,1,1.9)); point((0,-.30,2.13),70,(1,.70,.36),.05)
@scene
def doors(): _doors(); spot((-3.0,-4.2,3.7),(-1.75,0,1.4),300,(1,.76,.48),40,.9,.2); spot((3.0,-4.2,3.7),(1.75,0,1.4),330,(.62,.76,1),40,.9,.2); area((0,-6,4),(0,0,1.5),4,30,(.6,.7,1)); cam((-.55,-5.6,1.55),(.15,0,1.72),29,5.6,(0,0,1.6))
@scene
def basin():
    world((.014,.015,.02),1); wd=wood((.075,.036,.018),(.14,.07,.035),.42); box(wd,(0,.2,-.04),(3.4,1.7,.08),bevel=.01); box(mat((.20,.185,.16),.9,noise=(2,(.15,.14,.12),(1,1,1),.3)),(0,1.35,1.4),(9,.1,4),bevel=0); po=mat((.80,.79,.75),.12,coat=.8); bl=mat((.05,.12,.30),.2,coat=.6); wt=mat((.42,.56,.58),.03,coat=1); br=mat((.8,.55,.2),.28,1); gl=mat((.86,.95,.92),.03,trans=1,ior=1.45)
    lathe(po,[(0,.02),(.22,.02),(.24,.05),(.42,.16),(.56,.30),(.585,.31),(.57,.325),(.545,.318),(.40,.185),(.22,.075),(0,.07)],(0,0,0),n=128); ring(bl,(0,0,.318),.572,.008); cyl(wt,(0,0,.215),.475,.012,n=96)
    J=[(0,0),(.17,0),(.22,.08),(.235,.24),(.19,.42),(.12,.54),(.125,.64),(.155,.70),(.145,.70),(.115,.645),(.11,.54),(.18,.42),(.22,.24),(.205,.09),(0,.03)]; lathe(po,J,(-1.0,.35,0),n=96); tube(po,[(-1.16,.42,.60),(-1.31,.50,.55),(-1.33,.51,.36),(-1.20,.44,.22)],.024); ring(bl,(-1.0,.35,.70),.15,.006)
    cyl(gl,(.92,.42,.24),.13,.48,n=64,bevel=.03); cyl(mat((.80,.86,.70),.05,trans=.7,ior=1.35),(.92,.42,.17),.112,.30,n=64); cyl(gl,(.92,.42,.54),.05,.12,n=32); cyl(mat((.35,.2,.1),.9),(.92,.42,.63),.052,.07,n=32); box(mat((.78,.74,.64),.8),(.92,.288,.24),(.17,.004,.12),bevel=0); text(mat((.03,.03,.04),.7),"CHLORINATED",(.92,.284,.258),.026,(pi/2,0,0),ext=.0004); text(mat((.03,.03,.04),.7),"LIME",(.92,.284,.212),.036,(pi/2,0,0),ext=.0004)
    li=mat((.74,.71,.64),.95,noise=(70,(.66,.63,.56),(1,1,1),.2)); n=70; vs=[(.62+.52*u/n+.05*sin(v*2.2),-.42+.16*v+.012*sin(u*.7+v),.035+.012*sin(u*.32+v)+(.010*(3-v))) for v in range(4) for u in range(n+1)]; fs=[(q*(n+1)+u,q*(n+1)+u+1,(q+1)*(n+1)+u+1,(q+1)*(n+1)+u) for q in range(3) for u in range(n)]; me=bpy.data.meshes.new("t"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("t",me); bpy.context.collection.objects.link(o); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.03; put(o,li,smooth=True)
    spot((-2.2,-.6,2.5),(0,.1,.2),260,(1,.86,.66),44,.8,.12); area((2.8,-1.6,1.8),(0,0,.2),1.6,24,(.5,.66,1)); area((-1,1.2,2.6),(0,.4,0),1.2,14,(.8,.88,1)); cam((-.35,-2.15,1.18),(.06,.10,.24),44,3.6,(0,-.05,.25))
def _tables(b):
    world((.011,.010,.011),1); box(wood((.062,.028,.013),(.12,.058,.027),.34),(0,0,-.05),(8,6,.1),bevel=0); pa=mat((.66,.585,.43),.9,noise=(4,(.60,.52,.37),(1,1,1),.06)); le=mat((.13,.045,.025),.5,noise=(9,(.09,.03,.017),(1,1,1),.25)); ink=mat((.06,.05,.045),.85); W_,H_=1.05,1.5
    dirt=bpy.data.materials.new("edge"); dirt.use_nodes=True; nt=dirt.node_tree; B_=nt.nodes["Principled BSDF"]; B_.inputs["Roughness"].default_value=.95; tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); rp=nt.nodes.new("ShaderNodeValToRGB"); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.60,.53,.38,1); e[1].position=1; e[1].color=(.055,.032,.018,1); q=e.new(.55); q.color=(.50,.42,.28,1); q=e.new(.80); q.color=(.24,.17,.095,1); nt.links.new(tc.outputs["Generated"],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],B_.inputs["Base Color"])
    if not b:
        # closed book: the edge of the pages shows the wear, darkest where the book begins
        r=random.Random(3); O=[]; N=74; T=.52
        for i in range(N):
            u=i/(N-1); c=min(1,max(0,(u-.30)/.62)**.75+r.uniform(-.05,.05)*(u>.3)); co=tuple(a*(q/a)**c for a,q in zip((.70,.63,.47),(.035,.018,.009))); m=mat(co,.95); O.append(box(m,(.0+r.uniform(-.006,.006)-.012*c,r.uniform(-.004,.004),.05+T*u),(W_*1.0,H_,T/N*.86),bevel=0))
        O+=[box(le,(-.01,0,.022),(W_+.09,H_+.09,.036),bevel=.008),box(le,(-.01,0,T+.078),(W_+.09,H_+.09,.036),bevel=.008),box(le,(-W_/2-.05,0,T/2+.05),(.05,H_+.09,T+.09),bevel=.02)]; go=mat((.72,.50,.20),.35,.9); [O.append(box(go,(-W_/2-.0765,y,T/2+.05),(.004,.02,T+.02),bevel=0)) for y in(-.55,.55)]
        e_=group(O,(0,.0,0),0); e_.rotation_euler=(0,0,-.62); text(go,"LOGARITHMS",(.03,-.10,T+.0975),.17,(0,0,-.62),ext=.0015)
    else:
        for s in(-1,1):
            n=36; h=lambda u:.20*math.sin(min(1,u*1.6)*pi*.5)*(1-.62*u)+.02; vs=[];fs=[]
            for v in(-1,1):
                for i in range(n+1): u=i/n; vs.append((s*W_*u,v*H_/2,h(u)))
            fs=[(i,i+1,n+2+i,n+1+i) for i in range(n)]; me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("p",me); bpy.context.collection.objects.link(o); put(o,pa,smooth=True)
            r=random.Random(9+s)
            for i in range(20): box(mat(tuple(a*(1-.55*(s<0)*(1-i/20)*(1 if i<9 else .3)) for a in(.62,.55,.40)),.95),(s*(W_*.5+.004*i),0,.012+i*.0032),(W_,H_-.004*i,.0024),bevel=0)
            for row in range(27):
                for c in range(6):
                    u=.13+c*.142; y=H_/2-.17-row*.0475; z=h(u)+.0022; sl=math.atan2(h(u+.02)-h(u-.02),.04)*s; t=f"{math.log10((1+row*.01 if s<0 else 1.27+row*.01)+c*.001):.4f}"[1:]; text(ink,t,(s*(u if s>0 else 1-u*1.0)*W_ if 0 else s*W_*u,y,z),.034,(0,-sl,0),ext=.0002)
            box(ink,(s*W_*.5,H_/2-.12,h(.5)+.001),(W_*.78,.004,.001),(0,0,0),bevel=0) if 0 else None
        box(le,(0,0,.004),(2*W_+.10,H_+.10,.012),bevel=.004)
        gl=mat((.93,.98,1),.0,trans=1,ior=1.5); br=mat((.8,.55,.2),.22,1); gx,gy=-.42,.17; ballh(gl,(gx,gy,.335),.24,(1,1,.16)); ring(br,(gx,gy,.335),.243,.016); cyl(wood(),(gx-.36,gy-.36,.30),.024,.50,(pi/2,.0,-pi/4)); 
    lb=mat((1,.74,.40),.4,em=16); gs=mat((.02,.20,.11),.15,trans=.25,coat=.5); spot((-1.9,1.2,2.6),(.05,-.05,.25),190,(1,.76,.46),52,.8,.10); area((2.8,-1.6,1.9),(0,0,.2),1.6,16,(.45,.62,1)); area((.6,-2.8,1.1),(0,0,.3),1.0,26 if not b else 7,(1,.86,.7))
    if not b: iw=mat((.04,.045,.06),.1,trans=.6); lathe(iw,[(0,0),(.15,0),(.16,.03),(.15,.15),(.07,.19),(.07,.24),(.09,.25),(.06,.25),(.05,.19),(0,.17)],(-1.05,.72,0)); tube(mat((.70,.68,.62),.7),[(-1.02,.74,.20),(-.92,.90,.55),(-.76,1.04,.86)],.014)
@scene
def tables(): _tables(0); cam((.72,-2.25,1.02),(-.16,.0,.30),46,3.2,(.18,-.72,.32))
@scene
def tablesb(): _tables(1); cam((-1.05,-1.95,1.45),(-.08,.02,.08),46,3.2,(-.40,.02,.2))
def _loaf(cr,x,y,z,rz,s,k):
    r=random.Random(k); n=40; m=26; vs=[];fs=[]
    for i in range(n+1):
        u=i/n*2-1; w=(1-abs(u)**2.6)**.5
        for j in range(m): a=2*pi*j/m; cz=sin(a); yy=.17*w*cos(a); zz=.125*w*(cz if cz>0 else cz*.55); cut=.020*max(0,cz)**4*math.sin(u*13)*(abs(u)<.80); q=.006*nz.noise(V((u*7+k,a*2,k*3.1))); vs.append((.34*u,yy*(1+q*3),zz+cut+q))
    fs=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)]; me=bpy.data.meshes.new("l"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("l",me); bpy.context.collection.objects.link(o); put(o,cr,(x,y,z+.069*s),(0,0,rz),(s,s,s),smooth=True); return o
def _bakery(b):
    world((.012,.011,.011),1); cr=[mat(c,.62,noise=(3.4,d,(1,1,1),.35)) for c,d in(((.36,.135,.036),(.60,.30,.10)),((.29,.10,.026),(.52,.24,.075)),((.44,.19,.055),(.68,.40,.17)))]; wd=wood((.13,.062,.028),(.24,.125,.058),.5); dk=wood((.05,.024,.012),(.09,.045,.022),.5); br_=mat((.16,.06,.038),.9,noise=(3,(.10,.04,.027),(1,1,1),.4)); mo=mat((.17,.155,.135),.95); r=random.Random(7)
    box(mat((.10,.085,.07),.6,noise=(2,(.07,.06,.05),(1,1,1),.1)),(0,-1,-.05),(12,8,.1),bevel=0); box(mo,(0,.62,2),(12,.1,5),bevel=0)
    for j in range(26):
        for i in range(-14,15): box(br_,(i*.40+(j%2)*.20,.545,.07+j*.135),(.375,.06,.115),bevel=.008)
    if not b:
        for z in(.55,1.12,1.69): box(wd,(-.55,.22,z),(3.3,.56,.05),bevel=.008); 
        [box(wd,(x,.22,1.05),(.07,.58,2.2),bevel=.01) for x in(-2.22,1.12)]; k=0
        for z,full in((.55,7),(1.12,7),(1.69,4)):
            for i in range(full): _loaf(cr[k%3],-1.96+i*.44+r.uniform(-.02,.02),.18+r.uniform(-.02,.02),z+.025,pi/2+r.uniform(-.10,.10),1.12,k); k+=1
        ox=2.25; box(br_,(ox,.30,.95),(1.7,.7,1.9),bevel=0) if 0 else None; ir=mat((.028,.028,.03),.5,.7); em=mat((1,.33,.06),.6,em=9); n=24; cyl(ir,(ox,.50,1.10),.50,.10,(pi/2,0,0),n=64); cyl(em,(ox,.46,1.10),.40,.06,(pi/2,0,0),n=64); [box(br_,(ox+.60*cos(pi*2*q/20),.49,1.10+.60*sin(pi*2*q/20)),(.17,.16,.18),(0,-pi*2*q/20,0),bevel=.01) for q in range(20)]; [_loaf(mat((.05,.022,.012),.9),ox+x,.38,.80,.1,.62,40+i) for i,x in enumerate((-.17,.19))]; point((ox,.1,1.1),85,(1,.42,.12),.2)
        fl=mat((.75,.70,.62),.95); box(wd,(.2,-1.25,.55),(5.2,.95,.08),bevel=.01); [_loaf(cr[(i+1)%3],-.55+i*.62,-1.28+.05*(i%2),.59,.35+.12*i,1.25,20+i) for i in range(3)]; [ball(fl,(r.gauss(.2,.9),r.uniform(-1.65,-.9),.593),r.uniform(.001,.0035)) for _ in range(900)]
        spot((-2.6,-2.6,3.4),(-.6,.2,1.1),520,(1,.76,.46),48,.8,.15); area((-.5,-3.4,2.6),(0,-1.2,.6),1.6,45,(1,.80,.58)); area((3,-3.6,2.8),(0,0,1),2,60,(.45,.62,1))
    else:
        box(wd,(0,.1,.55),(5,1.1,.07),bevel=.01); _loaf(cr[0],.28,-.12,.585,.42,1.5,3); fl=mat((.75,.70,.62),.95); [ball(fl,(r.gauss(0,.8),r.uniform(-.42,.5),.586),r.uniform(.0008,.003)) for _ in range(500)]; pa=mat((.80,.77,.69),.9); ink=mat((.04,.04,.05),.8); e=group([box(pa,(0,0,0),(.52,.36,.004),bevel=0),text(ink,"128 + 8",(0,-.05,.003),.15,(0,0,0),ext=.0004)],(-.52,-.10,.592),.16); cyl(mat((.62,.36,.10),.5),(-.42,-.33,.598),.008,.28,(0,pi/2,.3),n=12); spot((-1.7,-1.0,2.3),(.1,0,.6),130,(1,.78,.50),46,.8,.1); area((2.2,-1.4,1.6),(0,0,.7),1.2,12,(.5,.66,1)); area((0,.45,2.4),(0,-.2,.6),1,14,(1,.7,.4))
@scene
def bread(): _bakery(0); cam((-1.35,-4.15,1.55),(.32,.1,1.08),32,3.4,(-.2,.1,1.1))
@scene
def breadb(): _bakery(1); cam((-.62,-1.75,1.32),(-.06,.0,.64),46,3.2,(-.05,-.1,.62))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S5[n](); render(n if k>1 else "t_"+n,k,sp)
