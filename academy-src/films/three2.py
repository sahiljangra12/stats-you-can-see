"""3D pictures of the second nine films.  python3 three2.py name [scale samples]"""
from three import *; import three as T3
from mathutils import noise as nz
S2={}
def scene(f): S2[f.__name__]=f; return f
def img(p,rough=.5,em=0,al=None,rp=None):
    m=bpy.data.materials.new("i"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/home/claude/films/tx/"+p,check_existing=True); t.interpolation="Closest" if p[0]=="l" else "Linear"; nt.links.new(t.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough
    if rp: q=nt.nodes.new("ShaderNodeTexImage"); q.image=bpy.data.images.load("/home/claude/films/tx/"+rp); q.image.colorspace_settings.name="Non-Color"; nt.links.new(q.outputs[0],b.inputs["Roughness"])
    if em: nt.links.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=em
    return m
def pic(m,w,h,loc,rot=(0,0,0)): bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; return put(o,m,loc,rot,(w,h,1))
def rock(m,loc,r,sc,f=1.2,amp=.35,sub=5,seed=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1); o=bpy.context.object
    for v in o.data.vertices: v.co=v.co*(1+amp*nz.fractal(v.co*f+V((seed*3.1,seed*1.7,0)),1,2,4))
    return put(o,m,loc,(0,0,seed),tuple(r*q for q in sc),smooth=True)
def stars(n,y,x,z0,z1):
    for i in range(n): q=R.random(); ball(mat((.75+.25*q,.82,1-.25*q),.4,em=3+14*R.random()**4),(-x+2*x*R.random(),y+4*R.random(),z0+(z1-z0)*R.random()),.012+.03*R.random()**3)
@scene
def panes():
    world((.006,.007,.010),1); box(mat((.03,.028,.03),.16,noise=(2,(.05,.045,.045),(1,1,1),.02)),(0,4,-.05),(40,40,.1),bevel=0); fr=wood((.05,.022,.01),(.10,.045,.02))
    for i,k in enumerate((1,2,5,10,20,96)): x=-2.35+i*.93; y=2.6-.62*i*.9; a=-.42; o=pic(img(f"l{k}.png",.5,1.15),1.5,1.0,(0,0,0),(pi/2,0,0)); group([o]+[box(fr,(0,.02,s*.53),(1.62,.05,.06),bevel=.008) for s in(-1,1)]+[box(fr,(s*.78,.02,0),(.06,.05,1.12),bevel=.008) for s in(-1,1)],(x,y,.57),a)
    area((-4,-2,4),(0,1,.5),2,60,(.5,.65,1)); spot((2.5,-2.5,4),(0,1,.4),180,(1,.76,.48),60,.8,.15); cam((.25,-3.5,1.35),(.15,1,.55),33,3.2,(1.3,.1,.6))
@scene
def solitaire():
    world((.010,.010,.014),1); box(mat((.035,.075,.055),.95,noise=(120,(.045,.09,.066),(1,1,1),.2)),(0,0,-.05),(9,6,.1),bevel=0); cr=mat((.84,.81,.73),.6); bk=mat((.42,.05,.04),.5); ln=mat((.75,.62,.5),.6); ink=mat((.02,.02,.03),.6); rd=mat((.55,.03,.03),.6); r=random.Random(4); D=[(a,b) for a in ["A","2","3","4","5","6","7","8","9","10","J","Q","K"] for b in "♠♥♦♣"]; r.shuffle(D)
    def card(x,y,z,up,rot):
        O=[box(cr,(0,0,0),(.5,.72,.006),bevel=.002)]
        if up: n,s=D.pop(); m=rd if s in "♥♦" else ink; O+=[text(m,n,(-.17,.265,.0042),.13,ext=.0004),text(m,s,(-.17,.15,.0042),.11,(0,0,0),"DejaVuSans.ttf",.0004),text(m,s,(.0,-.05,.0042),.27,(0,0,0),"DejaVuSans.ttf",.0004),text(m,n,(.17,-.265,.0042),.13,(0,0,pi),ext=.0004)]
        else: O+=[box(bk,(0,0,.0034),(.45,.67,.001),bevel=0),box(ln,(0,0,.0036),(.38,.6,.001),bevel=0),box(bk,(0,0,.0038),(.36,.58,.001),bevel=0)]
        group(O,(x,y,z),rot)
    for c in range(7):
        n=c+1; [card(-1.86+c*.62+(r.random()-.5)*.015,.52-j*.105,.006+.0075*j,j==n-1,(r.random()-.5)*.04) for j in range(n)]
    for c in range(4): group([box(mat((.025,.055,.04),.9),(0,0,0),(.5,.72,.002),bevel=0)],(0+c*.62,1.5,.002))
    card(.0,1.5,.006,True,.02); [card(-1.86+.002*k,1.5+.002*k,.006+.0068*k,False,.01*(k%3)) for k in range(20)]; card(-1.24,1.5,.006,True,-.05); card(-1.21,1.49,.013,True,.06)
    gl=mat((.9,.97,1),.02,trans=1,ior=1.33); lathe(gl,[(0,.02),(.2,.02),(.22,.05),(.24,.62),(.225,.62),(.2,.06),(0,.05)],(2.75,1.0,0)); lathe(mat((.7,.8,.85),.02,trans=1,ior=1.33),[(0,.055),(.198,.062),(.212,.36),(0,.36)],(2.75,1.0,0))
    spot((-2.4,2.6,3.6),(0,.4,0),430,(1,.72,.40),52,.8,.12); area((4,-3,3.5),(0,0,0),3,30,(.45,.62,1)); cam((.65,-3.4,2.35),(.02,.28,.0),35,3,(0,-.05,0))
@scene
def islands():
    world((.012,.022,.045),1); w=mat((.006,.016,.028),.10); bpy.ops.mesh.primitive_grid_add(x_subdivisions=400,y_subdivisions=400,size=70); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.035*nz.noise(V((x*1.7,y*2.6,0)))+.018*nz.noise(V((x*5,y*6,3)))
    put(g,w,(0,18,0),smooth=True); gr=mat((.035,.055,.03),.95,noise=(5,(.06,.055,.04),(1,1,1),.6)); hw=mat((.35,.30,.25),.8); rf=mat((.20,.05,.03),.8); lt=mat((1,.62,.22),.4,em=16); tr=mat((.02,.05,.025),.95)
    P=[(-6.4,9.5),(-4.1,6.2),(-1.4,8.8),(.4,4.6),(3.0,7.2),(5.9,10.5),(3.9,3.2)]; N=[2,4,7,12,16,9,3]
    for i,((x,y),n) in enumerate(zip(P,N)):
        s=.75+.055*n; rock(gr,(x,y,-.12),s,(1.25,.95,.34),1.3,.28,5,i+1); q=random.Random(i)
        for k in range(n):
            a=2*pi*k/n+q.random()*.5; rr=s*.62*math.sqrt(q.random()*.8+.1); u,v=x+1.1*rr*cos(a),y+.75*rr*sin(a); z=.13+.10*s*(1-(rr/s)**2); O=[box(hw,(0,0,.08),(.2,.15,.17),bevel=0),box(rf,(-.055,0,.195),(.15,.19,.015),(0,-.75,0),bevel=0),box(rf,(.055,0,.195),(.15,.19,.015),(0,.75,0),bevel=0),box(lt,(-.045,-.077,.095),(.035,.004,.045),bevel=0),box(lt,(.045,-.077,.095),(.035,.004,.045),bevel=0)]; group(O,(u,v,z),(q.random()-.5)*.6,1.15)
        for k in range(8): a=q.random()*6.3; rr=s*(.5+.35*q.random()); cone(tr,(x+rr*1.1*cos(a),y+rr*.75*sin(a),.18),.07,.3,(0,0,0))
        point((x,y-.4*s,.55),4+2.2*n,(1,.6,.28),.1)
    b=wood((.08,.035,.015),(.14,.06,.025)); group([lathe(b,[(0,0),(.09,.02),(.15,.09),(.16,.14)],scale=(2.3,1,1)),cyl(b,(.02,0,.42),.012,.72),box(mat((.75,.70,.6),.9),(.12,0,.5),(.26,.006,.42),bevel=0)],(-1.35,3.0,-.02),.5); ball(mat((1,.72,.35),.4,em=40),(-1.5,2.86,.3),.022); point((-1.5,2.8,.33),5,(1,.65,.3),.03)
    ball(mat((.9,.93,1),.5,em=3.5),(-9.5,42,12.4),1.05); stars(170,44,30,3,19); setattr(area((-12,24,9),(0,6,0),5,1500,(.55,.68,1)),'visible_glossy',False); area((0,-4,7),(0,6,0),5,160,(.4,.55,1)); cam((-.3,-3.6,2.35),(0,7,.65),30,5,(0,4.6,.2))
@scene
def office():
    world((.02,.023,.027),1); fl=mat((.12,.125,.12),.2,noise=(1.4,(.15,.155,.15),(1,1,1),0)); wl=mat((.32,.35,.33),.7); wd=wood((.16,.08,.04),(.26,.14,.07)); dk=mat((.03,.033,.038),.4,.4); gl=mat((.85,.95,1),.03,trans=1,ior=1.02); box(fl,(0,6,-.05),(22,24,.1),bevel=0); box(wl,(0,11,2),(22,.1,4),bevel=0); box(mat((.4,.42,.42),.8),(0,6,3.5),(22,24,.1),bevel=0)
    for k in range(5):
        x=-5.2+k*2.6; box(wd,(x,6.2,.55),(2.3,.7,1.1),bevel=.02); box(mat((.5,.48,.44),.35),(x,6.1,1.12),(2.42,.95,.05),bevel=.015); [box(wl,(x+s*1.24,6.6,1.2),(.07,1.7,2.4),bevel=.01) for s in(-1,1)]; box(dk,(x,6.0,2.62),(1.1,.1,.42),bevel=.02); text(mat((1,.45,.12),.4,em=9 if k!=2 else 13),("41","42","47","44","45")[k],(x,5.94,2.6),.36,(pi/2,0,0),ext=.001); box(dk,(x+.55,6.35,1.42),(.62,.05,.42),bevel=.02); box(mat((.35,.55,.8),.4,em=.8),(x-.0+.55,6.40,1.42),(.55,.02,.35),bevel=0); 
        if k==2: box(mat((.84,.82,.76),.8),(x-.35,5.86,1.152),(.3,.42,.006),(0,0,.1),bevel=0); tube(mat((.02,.03,.12),.3),[(x-.3,5.75,1.17),(x-.12,5.9,1.19)],.009)
        box(mat((.95,1,.96),.4,em=7),(x,4.6,3.42),(1.7,.24,.03),bevel=0); box(mat((.95,1,.96),.4,em=5),(x,8.4,3.42),(1.7,.24,.03),bevel=0)
    ch=mat((.35,.12,.05),.5); 
    for r in range(2):
        for k in range(9):
            if (r,k) in((0,4),): continue
            x=-3.8+k*.95; y=1.4-r*1.7; group([box(ch,(0,0,.45),(.5,.48,.06),bevel=.03),box(ch,(0,-.25,.78),(.5,.05,.55),(.12,0,0),bevel=.03),tube(dk,[(-.2,.2,0),(-.2,.2,.44)],.014),tube(dk,[(.2,.2,0),(.2,.2,.44)],.014),tube(dk,[(-.2,-.22,0),(-.2,-.22,.44)],.014),tube(dk,[(.2,-.22,0),(.2,-.22,.44)],.014)],(x,y,0))
    spot((0,4.2,3.3),(-.2,6,1.1),520,(1,.84,.62),56); area((0,-2,3.3),(0,3,.4),3,120,(.8,.9,1)); cam((.25,-1.9,1.62),(0,6,1.35),30,4,(0,6,1.4))
@scene
def form():
    world((.012,.012,.014),1); box(wood((.10,.05,.024),(.19,.10,.05)),(0,0,-.05),(9,6,.1),bevel=0); box(mat((.05,.03,.02),.5),(0,.05,.012),(2.5,2.6,.03),(0,0,.07),bevel=.03); pa=mat((.84,.82,.77),.85); ink=mat((.03,.035,.05),.7); gy=mat((.42,.42,.42),.8); c,s=cos(.07),sin(.07); T=lambda x,y,z=.0345:(x*c-y*s,x*s+y*c,z); box(pa,T(0,-.05,.03),(2.2,2.35,.005),(0,0,.07),bevel=0)
    tx=lambda t,x,y,z,m=ink,f="InstrumentSerif-Regular.ttf": setattr(text(m,t,T(x,y),z,(0,0,.07),f,.0003,"LEFT"),"visible_shadow",False)
    tx("Application for a driving licence",-.95,.86,.135); [box(gy,T(-.95+.5+.0,.6-.13*k),(1.0,.006,.001),(0,0,.07),bevel=0) for k in range(3)]; [box(gy,T(.55,.6-.13*k),(.8,.006,.001),(0,0,.07),bevel=0) for k in range(3)]
    tx("Do you wish to register as an organ donor?",-.95,.02,.125)
    for y,t in((-.25,"Yes, add my name"),(-.5,"I do not wish to register at this time")): [box(ink,T(-.86+a*.055,y),(.008,.118,.001),(0,0,.07),bevel=0) for a in(-1,1)]; [box(ink,T(-.86,y+a*.055),(.118,.008,.001),(0,0,.07),bevel=0) for a in(-1,1)]; tx(t,-.72,y,.115)
    h=mat((.7,.7,.7),.22,1); box(h,T(0,1.2,.06),(.7,.2,.05),(0,0,.07),bevel=.02); tube(h,[T(-.2,1.27,.09),T(0,1.36,.12),T(.2,1.27,.09)],.02)
    b=mat((.012,.02,.09),.16,coat=1); g=mat((.8,.8,.82),.2,1); O=[lathe(b,[(0,2.0),(.05,1.99),(.062,1.8),(.066,1.0),(.06,.35),(.045,.2)]),lathe(g,[(.066,.98),(.074,.99),(.074,1.04),(.067,1.05)]),lathe(g,[(.045,.21),(.03,.1),(.012,.03),(.006,0)])]; e=group(O,T(.50,-.30,.045)); e.rotation_euler=(-.55,.80,.3)
    spot((-2.4,2.2,3.2),(0,0,0),260,(1,.78,.5),46,.8,.2); area((4,-2.5,3),(0,0,0),3,20,(.5,.65,1)); cam((.35,-2.55,1.95),(.02,-.05,.03),43,2.8,(-.2,-.2,0))
@scene
def exchange():
    world((.006,.009,.010),1); box(mat((.03,.032,.035),.3),(0,6,-.05),(20,24,.1),bevel=0); dk=mat((.10,.095,.085),.55); bl=mat((.012,.014,.012),.15,coat=1); de=wood((.08,.04,.02),(.13,.065,.03)); g=mat((.25,1,.45),.4,em=3.6); am=mat((1,.52,.12),.4,em=5); rr=random.Random(3)
    def term(x,y,z,t,main=False):
        O=[box(dk,(0,.25,.32),(.86,.7,.66),bevel=.05),box(dk,(0,.18,-.06),(.5,.5,.1),bevel=.02),box(bl,(0,-.105,.33),(.70,.02,.50),bevel=.008)]
        if main: O+=[text(am,t,(0,-.12,.34),.215,(pi/2,0,0),ext=.0005),text(g,"INDEX",(-.2,-.12,.50),.07,(pi/2,0,0),ext=.0004),text(g,"NOV 1983",(.17,-.12,.17),.06,(pi/2,0,0),ext=.0004)]
        else:
            for l in range(6): O.append(text(g,"  ".join(f"{rr.uniform(.2,60):6.3f}" for _ in range(3)),(0,-.12,.52-.07*l),.052,(pi/2,0,0),ext=.0003))
        O.append(box(dk,(0,-.5,-.1),(.8,.28,.05),(.08,0,0),bevel=.015)); O+=[box(mat((.2,.19,.17),.6),(-.32+.08*i,-.58+.07*j,-.068+.006*j),(.06,.05,.02),(.08,0,0),bevel=.006) for i in range(9) for j in range(3)]; group(O,(x,y,z),0)
    for r in range(4):
        y=.2+r*2.0; box(de,(0,y+.05,.78),(12,1.35,.06),bevel=.01)
        for k in range(-3,4): term(k*1.35+(r%2)*.3,y+.1,.95,"524.811",main=(r==0 and k==0)); point((k*1.35+(r%2)*.3,y-.35,1.35),1.6,(.35,1,.5) if (r or k) else (1,.6,.25),.12).visible_glossy=False
    bd=mat((.01,.012,.012),.4); box(bd,(0,10.5,3.1),(11,.1,2.1),bevel=0); [text(am if rr.random()<.3 else g,f"{''.join(rr.choice('ABCDEFGHKLMNPRST') for _ in range(3))} {rr.uniform(.1,40):.3f}",(-4.5+1.8*i,10.42,3.9-.33*j),.21,(pi/2,0,0),ext=.0004) for i in range(6) for j in range(6)]
    area((-5,-2,4),(0,1,1),2.5,60,(.5,.68,1)); spot((1.8,-2.6,3.4),(0,.1,1.1),90,(1,.75,.5),40); cam((.42,-2.25,1.62),(.06,.6,1.28),33,2.4,(0,0,1.28))
@scene
def ruler():
    world((.010,.010,.012),1); box(mat((.035,.045,.055),.6,noise=(6,(.05,.06,.07),(1,1,1),.05)),(0,0,-.05),(20,12,.1),bevel=0); w=wood((.42,.24,.09),(.58,.36,.15),.4); br=mat((.72,.52,.22),.22,1); ink=mat((.03,.02,.015),.6); O=[box(w,(0,0,.03),(9,.8,.06),bevel=.012),box(br,(0,-.41,.032),(9,.025,.064),bevel=.004)]
    for i in range(-44,45): L=.3 if i%10==0 else .21 if i%5==0 else .13; O.append(box(ink,(i*.1,-.395+L/2,.0605),(.008 if i%5 else .011,L,.001),bevel=0)); O+= [text(ink,str(i//10+4),(i*.1+.0,.02,.0605),.2,ext=.0004)] if i%10==0 else []
    group(O,(0,0,0),.22); d=ball(mat((1,.40,.06),.25,coat=1),(.353,-.115,.09),.032); point((.353,-.2,.35),1.5,(1,.6,.3),.03)
    spot((-2.6,2.2,3),(0,0,0),260,(1,.76,.45),46,.8,.16); area((3.5,-3,2.4),(0,0,0),2.5,26,(.5,.68,1)); cam((-.25,-1.75,.82),(.30,.02,.10),44,2.0,(.35,-.12,.06))
def tree(m,x,y,h,seed,leaf=None):
    r=random.Random(seed); O=[]
    def br(p,d,l,w,k):
        q=p+d*l; mid=p+d*l*.5+V((r.uniform(-1,1),r.uniform(-1,1),0))*l*.05; O.append(tube(m,[tuple(p),tuple(mid),tuple(q)],w))
        if k==0:
            return
        for i in range(2 if k>1 and r.random()<.7 else 3):
            a=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(.1,.8))).normalized(); br(q,(d*1.05+a*.75).normalized(),l*r.uniform(.64,.82),w*(.78 if k>4 else .68),k-1)
    br(V((x,y,-.1)),V((r.uniform(-.06,.06),r.uniform(-.06,.06),1)).normalized(),h*.30,h*.021,6)
@scene
def woods():
    world((.05,.045,.06),1); gm=mat((.012,.013,.010),.95,noise=(2,(.03,.025,.015),(1,1,1),.5)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=160,size=60); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.25*nz.noise(V((x*.25,y*.25,0)))+.05*nz.noise(V((x*1.6,y*1.6,2)))
    put(g,gm,(0,18,-.15),smooth=True)
    bk=bpy.data.materials.new("sky"); bk.use_nodes=True; nt=bk.node_tree; b=nt.nodes["Principled BSDF"]; tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); rp=nt.nodes.new("ShaderNodeValToRGB"); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(1,.42,.12,1); e[1].position=1; e[1].color=(.05,.10,.22,1); m1=e.new(.18); m1.color=(.95,.50,.25,1); m2=e.new(.45); m2.color=(.32,.26,.34,1); nt.links.new(tc.outputs["UV"],sp.inputs[0]); nt.links.new(sp.outputs[1],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.85; b.inputs["Base Color"].default_value=(0,0,0,1); pic(bk,90,26,(0,44,11.5),(pi/2,0,0)); ball(mat((1,.62,.28),.4,em=18),(3.1,42,3.1),.95)
    P=[(-2.9,3.4,4.6),(2.6,4.2,5.0),(-.5,8,5.4),(-5.8,8.5,6),(5.6,9,6.2),(1.9,13,6),(-3.2,14,6.2),(8.6,15,7),(-9,15,7),(-.9,20,7),(5,21,7.5),(-6,22,7.5)]
    for i,(x,y,h) in enumerate(P): f=min(1,y/24); tree(mat((.014+.13*f,.012+.075*f,.012+.07*f),.9),x,y,h,i+3)
    area((3,30,4),(0,4,1),8,2600,(1,.55,.28),5); area((-5,-4,5),(0,4,1),4,60,(.5,.65,1)); cam((.1,-4.4,1.25),(.1,8,2.3),29,4,(-2.9,3.4,1.5))
@scene
def sorting():
    world((.008,.009,.012),1); w=wood((.11,.05,.022),(.20,.10,.045)); box(w,(0,.5,1.8),(12,.05,4.2),bevel=0); E=[mat((.74+.07*R.random(),.68+.08*R.random(),.54+.12*R.random()),.85) for _ in range(5)]; rd=mat((.72,.16,.10),.7); ink=mat((.05,.05,.07),.7); st=[mat((.45,.05,.04),.6),mat((.05,.12,.28),.6),mat((.06,.25,.14),.6)]
    for i in range(-9,11): box(w,(i*.62-.31,.2,1.8),(.03,.6,4.2),bevel=.004)
    for j in range(0,9): box(w,(0,.2,.05+j*.46),(12,.6,.03),bevel=.004)
    for i in range(-9,10):
        for j in range(8):
            n=R.choice((0,2,3,4,5,6,7)); red=R.random()<.4
            for k in range(n): x=i*.62-.2+.055*k; box(rd if red else R.choice(E),(x,.17+R.random()*.05,.05+j*.46+.17),(.012,.42,.29),(0,.10+R.random()*.08,0),bevel=.002)
    box(w,(0,-1.0,.72),(12,1.5,.06),bevel=.015)
    for k in range(9): x=-1.8+k*.42+R.random()*.1; m=rd if k in(1,4,6,8) else R.choice(E); g=group([box(m,(0,0,0),(.56,.34,.01),bevel=.002),box(R.choice(st),(.21,.10,.0055),(.08,.09,.001),bevel=0)]+[box(ink,(-.03,-.01-.045*q,.0055),(.2-.03*q,.008,.001),bevel=0) for q in range(3)],(x,-1.15+R.random()*.35,.757+.012*k),R.random()*.8-.4)
    spot((-2.5,-2.8,3.7),(0,0,1.2),360,(1,.76,.46),58,.8,.15); area((4,-3,3),(0,0,1.4),2.5,40,(.5,.66,1)); cam((.35,-3.9,1.62),(0,0,1.32),33,3,(.2,-.6,1.0))
@scene
def books():
    world((.010,.009,.010),1); box(wood((.08,.035,.015),(.15,.07,.03)),(0,0,-.05),(10,7,.1),bevel=0); C=[(.17,.03,.025),(.04,.075,.12),(.04,.09,.055),(.18,.11,.04),(.07,.05,.045),(.11,.045,.07)]; g=mat((.78,.55,.2),.3,1); pg=mat((.62,.54,.40),.9,noise=(40,(.72,.64,.5),(.2,.2,14),.1)); r=random.Random(8); n=0
    for x,y,k in((-1.05,.25,7),(.02,.05,6),(1.12,.3,5)):
        z=0
        for i in range(k):
            m=mat(C[(n*5+i)%6],.5,noise=(18,tuple(v*1.5 for v in C[(n*5+i)%6]),(1,1,1),.12)); h=.12+r.random()*.10; w=.88+r.random()*.16; d=.62+r.random()*.1; O=[box(m,(0,0,h/2),(w,.02,h),bevel=.008)]; O=[box(pg,(0,.02,h/2),(w-.05,d-.03,h-.035),bevel=0),box(m,(0,0,.009),(w,d,.018),bevel=.005),box(m,(0,0,h-.009),(w,d,.018),bevel=.005),box(m,(0,-d/2,h/2),(w,.025,h),bevel=.01)]+[box(g,(q*w,-d/2-.0135,h/2),(.012,.002,h*.94),bevel=0) for q in(-.38,-.33,.33,.38)]+[box(g,(0,-d/2-.0135,h/2+.01),(w*.32,.002,.012),bevel=0),box(g,(0,-d/2-.0135,h/2-.02),(w*.2,.002,.008),bevel=0)]; group(O,(x+r.uniform(-.03,.03),y,z),r.uniform(-.13,.13)); z+=h
        n+=1
    lp=mat((.03,.13,.08),.2,coat=1); br=mat((.62,.44,.18),.25,1); lathe(br,[(0,0),(.26,0),(.26,.03),(.05,.07),(.03,.12),(.03,1.35)],(2.35,.9,0)); lathe(lp,[(.1,1.62),(.18,1.58),(.44,1.28),(.43,1.27),(.16,1.56)],(2.35,.9,0)); ball(mat((1,.75,.42),.4,em=30),(2.35,.9,1.36),.06); point((2.35,.9,1.25),95,(1,.70,.38),.07)
    gl=mat((.02,.02,.02),.3); [ring(gl,(-.35+q*.27,-.95,.115),.11,.008,(pi/2-.35,0,0)) for q in(0,1)]; tube(gl,[(-.24,-.955,.14),(-.215,-.965,.155),(-.19,-.955,.14)],.007); [tube(gl,[(-.46+q*.49,-.945,.13),(-.46+q*.49,-.45,.07)],.006) for q in(0,1)]
    spot((-2.6,-3.0,3.0),(0,0,.4),420,(1,.76,.48),46,.8,.15); area((-3,2.5,2.5),(0,0,.5),2,45,(.42,.6,1)); cam((.15,-3.9,1.15),(.18,.1,.55),38,2.8,(0,-.3,.4))
@scene
def village():
    world((.010,.016,.034),1); gm=mat((.02,.035,.022),.95,noise=(3,(.035,.045,.025),(1,1,1),.4)); hl=lambda x,y:.35*nz.noise(V((x*.16,y*.16,0)))+2.6*math.exp(-((x-7.2)**2+(y-13)**2)/13)+1.7*math.exp(-((x+9)**2+(y-17)**2)/20)
    rv=lambda y:3.0+.9*sin(y*.33)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=260,size=56); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; Y=y+20; v.co.z=hl(x,Y)-.75*math.exp(-((x-rv(Y))/.95)**4)
    put(g,gm,(0,20,0),smooth=True); bpy.ops.mesh.primitive_plane_add(size=56); put(bpy.context.object,mat((.01,.03,.05),.07),(0,20,-.32))
    hw=[mat(c,.85) for c in((.42,.36,.29),(.34,.30,.27),(.45,.40,.34),(.30,.22,.17))]; rf=[mat(c,.85) for c in((.18,.05,.035),(.10,.07,.06),(.07,.08,.10))]; lt=mat((1,.62,.24),.4,em=11); sg=mat((1,.72,.36),.4,em=6); sb=mat((.03,.025,.02),.6)
    def house(x,y,a,s,t=None,c=0):
        z=hl(x,y)-.05; m,q=hw[c%4],rf[c%3]; O=[box(m,(0,0,.45),(1.0,.8,.95),bevel=.01),box(q,(-.29,0,1.13),(.80,.98,.05),(0,-.78,0),bevel=.01),box(q,(.29,0,1.13),(.80,.98,.05),(0,.78,0),bevel=.01),box(m,(.28,.1,1.4),(.16,.16,.4),bevel=.01),box(sb,(0,-.405,.25),(.2,.02,.46),bevel=0)]+[box(lt,(u,-.405,w),(.17,.012,.2),bevel=0) for u,w in((-.3,.5),(.3,.5))]+[box(m,(0,0,1.02),(.62,.78,.3),bevel=0)]
        if t: O+=[box(sb,(0,-.47,.84),(.98,.04,.25),bevel=.01),text(sg,t,(0,-.495,.835),.21,(pi/2,0,0),ext=.001)]
        group(O,(x,y,z),a,s); e=point((x+.0,y-.95*s,z+.55*s),6*s,(1,.62,.3),.1)
    house(-2.45,2.4,.22,1,"bread",0); house(-.75,3.1,.05,1,"wine",1); house(-3.7,4.6,.3,1,"meat",2); house(-1.7,5.3,.1,1,"corn",3); house(4.95,4.4,-.35,1.05,"bank",1); house(.75,6.0,-.05,1,"boat",2); house(6.6,6.4,-.35,.9,"hill",0)
    q=random.Random(2)
    for i in range(24): x=q.uniform(-10,1.2) if i%3 else q.uniform(5,11); y=q.uniform(7.5,20); house(x,y,q.uniform(-.4,.4),q.uniform(.8,1),None,i)
    tr=mat((.012,.03,.018),.95); [cone(tr,(x,y,hl(x,y)+.5),.3,1.3,(0,0,0)) for x,y in [(q.uniform(-11,11),q.uniform(6,24)) for _ in range(60)] if abs(x-rv(y))>1.3]
    stars(150,46,32,7,22); area((-14,22,9),(0,6,0),6,1100,(.45,.6,1)); area((0,-5,7),(0,5,0),5,150,(.45,.6,1)); cam((.5,-4.4,2.2),(.6,5,1.15),30,5,(-1,3,.8))
@scene
def record():
    world((.012,.014,.016),1); box(mat((.10,.12,.125),.35,noise=(2,(.12,.14,.145),(1,1,1),.02)),(0,0,-.05),(10,7,.1),bevel=0); fo=mat((.46,.34,.17),.85); pa=mat((.84,.84,.80),.85); ink=mat((.04,.045,.06),.7); bl=mat((.004,.004,.005),.5); gy=mat((.45,.46,.47),.8); a=.1; c,s=cos(a),sin(a); T=lambda x,y,z=.0345:(x*c-y*s,x*s+y*c,z); box(fo,T(0,0,.01),(2.35,2.9,.02),(0,0,a),bevel=.008); box(fo,T(0,1.5,.012),(.8,.2,.02),(0,0,a),bevel=.01); box(pa,T(.03,-.02,.03),(2.1,2.65,.005),(0,0,a),bevel=0)
    tx=lambda t,x,y,z,m=ink: setattr(text(m,t,T(x,y),z,(0,0,a),"InstrumentSerif-Regular.ttf",.0003,"LEFT"),"visible_shadow",False)
    tx("Medical record",-.9,.98,.17)
    for y,k,v in((.62,"Name",None),(.36,"Date of birth","14 . 03 . 19XX"),(.10,"Sex","male"),(-.16,"Postal code","0XXXX")): tx(k,-.9,y,.115,gy); tx(v,-.1,y,.125) if v else box(bl,T(.42,y,.0352),(1.05,.17,.003),(0,0,a),bevel=0)
    tx("Diagnosis",-.9,-.52,.115,gy); [box(gy,T(.0-.04*k,-.72-.12*k),(1.8-.1*k,.012,.001),(0,0,a),bevel=0) for k in range(4)]
    h=mat((.72,.73,.75),.2,1); rb=mat((.012,.015,.02),.35); P=[(1.75+.55*cos(t*.9)+.12*sin(t*2.3),.15+1.05*sin(t*.75),.05+.02*sin(t*3)) for t in [k*.12 for k in range(52)]]; tube(rb,P,.045); cyl(h,(P[-1][0],P[-1][1],.05),.2,.07,bevel=.015); cyl(rb,(P[-1][0],P[-1][1],.088),.165,.01)
    spot((-2.4,2.4,3.4),(0,.1,0),280,(1,.84,.64),48,.8,.18); area((4,-2.5,3),(0,0,0),3,36,(.5,.7,1)); cam((.45,-2.9,2.25),(.22,.05,.02),42,2.8,(.1,.3,0))
@scene
def crowd():
    world((.008,.009,.012),1); box(mat((.05,.055,.065),.5,noise=(1.2,(.065,.07,.08),(1,1,1),.02)),(0,8,-.05),(50,50,.1),bevel=0); P=[(0,0),(.27,0),(.28,.05),(.2,.1),(.17,.17),(.13,.42),(.10,.62),(.165,.66),(.165,.69),(.09,.72),(.08,.74)]; gm=[mat((v,v*1.03,v*1.1),.4,coat=.3) for v in(.18,.25,.33)]; red=mat((.85,.30,.05),.25,coat=.8,em=.12)
    lathe(red,P,(0,0,0),scale=(1,1,1.15)); ball(red,(0,0,.97),.15); base=[lathe(m,P,(0,-90,0),scale=(1,1,1.15)) for m in gm]; q=random.Random(5); pts=[(0,0)]
    for _ in range(9000):
        x,y=q.uniform(-9,9),q.uniform(-1.9,19); d=math.hypot(x,y)
        if d<1.25 or min((x-a)**2+(y-b)**2 for a,b in pts)<.40 or (y<0 and abs(x)<.9): continue
        pts.append((x,y)); b=q.choice(base); o=bpy.data.objects.new("p",b.data); bpy.context.collection.objects.link(o); o.location=(x,y,0); o.scale=(1,1,1.15*q.uniform(.9,1.08)); ball(gm[base.index(b)],(x,y,.97*o.scale.z/1.15),.15)
    print("crowd",len(pts)); spot((-.6,-.9,5.2),(0,0,.3),620,(1,.80,.54),24,.7,.12); area((-7,6,6),(0,5,0),5,260,(.45,.6,1)); area((6,-3,4),(0,3,0),4,170,(.6,.7,1)); cam((.75,-4.7,2.0),(.05,1.2,.55),36,2.8,(0,0,.6))
@scene
def globe():
    world((.0015,.002,.004),1); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=192,ring_count=96); e=put(bpy.context.object,img("earth.png",.5,0,None,"rough.png"),(0,0,0),(.0,-.41,0),smooth=True); e.rotation_euler=(.35,.0,-1.35)
    at=bpy.data.materials.new("at"); at.use_nodes=True; nt=at.node_tree; out=nt.nodes["Material Output"]; nt.nodes.remove(nt.nodes["Principled BSDF"]); lw=nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.22; rp=nt.nodes.new("ShaderNodeValToRGB"); el=rp.color_ramp.elements; el[0].position=0; el[0].color=(0,0,0,1); el[1].position=1; el[1].color=(0,0,0,1); a=el.new(.45); a.color=(.02,.07,.16,1); b=el.new(.82); b.color=(.16,.42,.9,1); em=nt.nodes.new("ShaderNodeEmission"); em.inputs[1].default_value=.55; tr=nt.nodes.new("ShaderNodeBsdfTransparent"); ad=nt.nodes.new("ShaderNodeAddShader"); nt.links.new(lw.outputs[1],rp.inputs[0]); nt.links.new(rp.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],ad.inputs[0]); nt.links.new(tr.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],out.inputs[0]); s=ball(at,(0,0,0),1.018); s.visible_shadow=False
    stars(420,14,16,-9,9); l=bpy.data.lights.new("s","SUN"); l.energy=4.2; l.angle=.01; l.color=(1,.95,.88); o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.rotation_euler=(1.15,.0,1.05); cam((-.62,-4.1,.25),(-.62,0,.02),45)
@scene
def lineup():
    world((.010,.011,.014),1); wl=mat((.30,.31,.32),.8); box(wl,(0,1.2,2),(16,.1,5),bevel=0); box(mat((.05,.05,.055),.35),(0,-1,-.05),(16,8,.1),bevel=0); dk=mat((.05,.05,.06),.7); [box(dk,(0,1.143,.55+k*.42),(16,.006,.018),bevel=0) for k in range(8)]; [text(dk,str(k+1),(x,1.142,.65+k*.42),.17,(pi/2,0,0),ext=.0005) for k in range(7) for x in(-3.55,3.55)]
    pl=mat((.12,.12,.13),.5); X=(-2.4,-.8,.8,2.4)
    for i,x in enumerate(X): box(pl,(x,.25,.35),(.95,.8,.7),bevel=.02); box(mat((.82,.80,.74),.8),(x,-.158,.42),(.5,.01,.26),bevel=.004); text(mat((.03,.03,.04),.6),str(i+1),(x,-.166,.415),.24,(pi/2,0,0),ext=.0005); spot((x,-2.4,3.9),(x,.3,1),150,(1,.84,.62),22,.6,.06)
    ball(mat((1,.56,.14),.5,em=7),(X[0],.25,1.12),.36); point((X[0],-.35,1.15),45,(1,.6,.22),.25)
    rk=mat((.055,.045,.042),.95,noise=(9,(.11,.075,.06),(1,1,1),.9)); lathe(rk,[(.44,0),(.36,.16),(.24,.36),(.15,.55),(.10,.66),(.06,.6)],(X[1],.25,.7)); ball(mat((1,.22,.03),.4,em=22),(X[1],.25,1.31),.055); [tube(mat((1,.25,.04),.4,em=9),[(X[1]+.085*cos(a),.25+.085*sin(a),1.37),(X[1]+.17*cos(a+.1),.25+.17*sin(a+.1),1.2),(X[1]+.25*cos(a-.06),.25+.25*sin(a-.06),1.05)],.011) for a in(-1.9,-1.1,-2.6)]
    sm=mat((.16,.15,.15),1); q=random.Random(1); [ball(sm,(X[1]+q.uniform(-.13,.13)*(1+k*.1),.25+q.uniform(-.1,.1),1.46+k*.055),.07+.011*k) for k in range(12)]
    gl=mat((.85,.95,1),.02,trans=1,ior=1.08); lathe(gl,[(0,.02),(.3,.02),(.32,.06),(.30,.3),(.1,.62),(.1,.85)],(X[2],.25,.7)); lathe(mat((.35,.30,.22),.6),[(0,.0),(.11,.0),(.12,.12),(0,.12)],(X[2],.25,1.5)); text(mat((.03,.03,.04),.6),"CO₂",(X[2],-.1,.93),.17,(pi/2,0,0),"DejaVuSans.ttf",.0005); lathe(mat((.75,.85,.75),.9),[(0,.03),(.285,.03),(.29,.2),(0,.2)],(X[2],.25,.7))
    bk=mat((.26,.09,.055),.85,noise=(14,(.17,.06,.04),(1,1,5),.4)); box(bk,(X[3]-.16,.25,.92),(.5,.4,.44),bevel=.01); lathe(bk,[(.115,0),(.085,.85),(.10,.87),(.10,.92),(.06,.92)],(X[3]+.16,.25,.7)); box(mat((1,.7,.3),.4,em=6),(X[3]-.16,.045,.95),(.28,.01,.08),bevel=0); [ball(sm,(X[3]+.16+.05*k+q.uniform(-.05,.05),.25,1.7+k*.055),.07+.012*k) for k in range(9)]
    area((0,-5,4),(0,0,1),4,55,(.55,.68,1)); cam((0,-6.3,1.55),(0,.3,1.18),35,4,(0,.1,1))
@scene
def telescope():
    world((.006,.010,.024),1); fl=wood((.05,.024,.012),(.09,.045,.02)); box(fl,(0,2,-.05),(14,10,.1),bevel=0); wl=mat((.06,.055,.06),.85)
    box(wl,(-4.9,4.6,2.5),(6,.2,6),bevel=0); box(wl,(4.9,4.6,2.5),(6,.2,6),bevel=0); box(wl,(0,4.6,.35),(4,.2,.7),bevel=0); fr=wood((.09,.04,.02),(.15,.07,.03)); [box(fr,(s*1.95,4.5,2.6),(.12,.2,4.2)) for s in(-1,1)]; box(fr,(0,4.5,.72),(4,.34,.08))
    stars(900,30,26,-3,22); [ball(mat((.65,.78,1),.4,em=45),p,.05) for p in((2.9,29,8.2),(-3.4,29,6.2))]; ball(mat((.55,.82,1),.4,em=70),(.55,29,9.2),.075)
    br=mat((.80,.56,.22),.2,1); bk=mat((.02,.02,.022),.35); w=wood((.10,.045,.018),(.18,.085,.035)); O=[lathe(br,[(.0,0),(.05,0),(.055,.18),(.075,.2),(.075,.5),(.1,.52),(.1,.62),(.118,.64),(.118,2.55),(.15,2.57),(.15,2.95),(.135,2.95)]),lathe(bk,[(0,2.9),(.134,2.9)]),lathe(bk,[(.12,1.25),(.128,1.25),(.128,1.55),(.12,1.55)]),lathe(br,[(.0,.5),(.022,.5),(.022,1.3),(.03,1.32),(.03,1.45)],(.17,0,.2))]; e=group(O,(-.55,.45,1.05)); e.rotation_euler=(-1.0,.0,-.12)
    top=(-.42,1.35,1.55); ball(br,top,.1); [tube(w,[top,p],.035) for p in((-1.3,.6,0),(.55,.75,0),(-.3,2.5,0))]; ring(br,(-.42,1.35,.75),.3,.012)
    de=wood((.07,.03,.013),(.13,.06,.026)); box(de,(2.0,1.7,.78),(1.7,1.0,.06),bevel=.012); [box(de,(2.0+a*.75,1.7+b*.4,.38),(.07,.07,.76)) for a in(-1,1) for b in(-1,1)]; pa=mat((.74,.68,.54),.9); [box(pa,(1.75+.32*k,1.55+.1*(k%2),.815+.003*k),(.42,.56,.003),(0,0,.3*k-.3),bevel=0) for k in range(3)]; lathe(br,[(0,0),(.09,0),(.09,.02),(.03,.04),(.025,.16),(.05,.18)],(2.55,1.9,.81)); cyl(mat((.85,.82,.72),.6),(2.55,1.9,1.09),.026,.2); ball(mat((1,.7,.3),.4,em=60),(2.55,1.9,1.225),.022,(1,1,2)); point((2.55,1.85,1.28),30,(1,.62,.28),.04)
    area((-1,7,5),(0,1,1),4,260,(.42,.58,1)); area((4,-3,3),(0,1,1),2.5,30,(1,.75,.5)); cam((1.35,-3.1,1.45),(.15,1.8,1.75),30,3.5,(-.4,1.2,1.7))
@scene
def orrery():
    world((.008,.009,.013),1); box(wood((.06,.026,.012),(.11,.05,.022)),(0,0,-.05),(14,10,.1),bevel=0); br=mat((.80,.56,.22),.2,1); dk=mat((.25,.17,.07),.35,1); lathe(br,[(0,0),(.55,0),(.56,.03),(.5,.06),(.12,.1),(.06,.16),(.05,.7),(.09,.72),(.09,.80),(0,.80)]); ball(mat((1,.60,.18),.4,em=9),(0,0,1.02),.19); setattr(point((0,0,1.02),75,(1,.66,.30),.19),"visible_transmission",False)
    P=[(.55,.9,None,0),(.95,2.5,(.42,.36,.32),.05),(1.42,-.75,(.80,.62,.36),.085),(1.95,.35,(.10,.26,.5),.09),(2.5,3.6,(.60,.20,.09),.065),(3.3,1.9,(.62,.46,.32),.2)]
    for i,(r,a,c,s) in enumerate(P):
        z=.76-.028*i; tube(br if i else dk,[(r*cos(t),r*sin(t),z) for t in [2*pi*k/160 for k in range(161)]],.006 if i else .0045); tube(br,[(0,0,z-.01),(r*cos(a),r*sin(a),z-.01)],.012); cyl(br,(r*cos(a),r*sin(a),(z+1.02)/2),.008,1.02-z)
        if c: ball(mat(c,.35,coat=.4),(r*cos(a),r*sin(a),1.02),s)
        else: cyl(br,(r*cos(a),r*sin(a),1.02),.02,.02)
    area((-4,3,4),(0,0,.8),3,120,(.42,.6,1)); area((4,-3,3),(0,0,.8),2,34,(1,.8,.6)); cam((.55,-4.1,2.15),(.12,0,.85),36,3,(.35,.3,1))
@scene
def eclipse():
    world((.010,.013,.028),1); w=mat((.004,.008,.014),.12); bpy.ops.mesh.primitive_grid_add(x_subdivisions=360,y_subdivisions=360,size=90); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.05*nz.noise(V((x*1.1,y*1.9,0)))+.02*nz.noise(V((x*4,y*5,3)))
    put(g,w,(0,44,-.8),smooth=True); m=img("corona.png",1,2.6); m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0,0,0,1); [m.node_tree.links.remove(l) for l in list(m.node_tree.links) if l.to_socket.name=="Base Color"]; 
    nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=[n for n in nt.nodes if n.type=="TEX_IMAGE"][0]; tr=nt.nodes.new("ShaderNodeBsdfTransparent"); ad=nt.nodes.new("ShaderNodeAddShader"); em=nt.nodes.new("ShaderNodeEmission"); em.inputs[1].default_value=3.2; nt.links.new(t.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],ad.inputs[0]); nt.links.new(tr.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],nt.nodes["Material Output"].inputs[0]); pic(m,26,26,(3.2,60,17.5),(pi/2,0,0)); bpy.ops.mesh.primitive_circle_add(vertices=128,radius=2.075,fill_type="NGON"); put(bpy.context.object,mat((0,0,0),1),(3.2,59.9,17.5),(pi/2,0,0))
    stars(150,64,34,4,34); [ball(mat((.8,.88,1),.4,em=30),p,.09) for p in((9.4,59,20.5),(-2.8,59,14.2),(-6.2,59,22.6),(12.2,59,12.8))]
    gm=mat((.010,.010,.010),.95,noise=(4,(.02,.018,.015),(1,1,1),.5)); rock(gm,(-3.2,5.2,-1.35),4.2,(1.5,.8,.33),1,.22,6,2); rock(gm,(6.5,9,-1.6),3.5,(1.7,.8,.3),1,.25,5,5); sk=mat((.012,.012,.014),.5); br=mat((.5,.36,.16),.3,1)
    e=group([lathe(br,[(0,0),(.05,0),(.05,.2),(.09,.22),(.09,1.7),(.12,1.72),(.12,2.0)])],(-2.5,4.4,1.35)); e.rotation_euler=(-1.0,0,-.3); [tube(sk,[(-2.38,4.95,1.62),p],.03) for p in((-3.0,4.5,.0),(-1.75,4.6,.0),(-2.4,5.6,.0))]; box(sk,(-3.35,4.8,.38),(.5,.35,.3)); ball(mat((1,.6,.25),.4,em=30),(-3.35,4.6,.62),.03); point((-3.35,4.5,.7),16,(1,.6,.28),.05)
    setattr(area((3,50,16),(0,5,0),3,9000,(.85,.9,1)),'visible_glossy',False); cam((0,-2.6,1.35),(.25,30,5.6),27,5,(-2.4,4.6,1.3))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S2[n](); render(n if k>1 else "t_"+n,k,sp)
