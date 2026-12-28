"""3D pictures of the films of five first lessons.  python3 three4.py name [scale samples]"""
from three3 import *
S4={}
def scene(f): S4[f.__name__]=f; return f
def _track(b):
    world((.008,.011,.02),1); red=mat((.30,.055,.030),.85,noise=(160,(.36,.075,.045),(1,1,1),.35)); wh=mat((.85,.84,.80),.6); gr=mat((.035,.085,.03),.95,noise=(40,(.05,.12,.04),(1,1,1),.3)); dk=mat((.03,.032,.04),.7)
    box(red,(0,22,-.05),(9.9,70,.1),bevel=0); box(gr,(-24.9,22,-.06),(39.8,70,.1),bevel=0); box(gr,(24.9,22,-.06),(39.8,70,.1),bevel=0); [box(wh,(-4.88+i*1.22,22,.002),(.05,70,.004),bevel=0) for i in range(9)]; box(wh,(0,0,.002),(9.8,.06,.004),bevel=0); [text(wh,str(i+1),(-4.27+i*1.22,.95,.003),.80,ext=.001) for i in range(8)]
    for y in range(5,50,5): box(wh,(-4.95,y,.1),(.05,.02,.2),bevel=0)
    al=mat((.55,.57,.60),.3,.9); bl=mat((.03,.10,.25),.4); pad=mat((.55,.06,.03),.6)
    for i in range(8):
        x=-4.27+i*1.22; box(al,(x,-.62+.0,.03),(.07,.75,.045),bevel=.01) if 0 else None
        O=[box(al,(0,0,.03),(.07,.8,.05),bevel=.008)]+[box(bl,(s*.13,y,.10),(.12,.10,.17),(-.75,0,0),bevel=.012) for s,y in((-1,.12),(1,-.16))]+[box(pad,(s*.13,y+.035,.115),(.118,.03,.16),(-.75,0,0),bevel=.006) for s,y in((-1,.12),(1,-.16))]; group(O,(x,-.62,0))
    lamp=mat((1,.93,.8),.4,em=60)
    for s in(-1,1):
        for y in(8,24,42): box(dk,(s*15,y,4),(.16,.16,8),bevel=0); [ball(lamp,(s*(14.6)+dx*.34,y-.1,7.7+dz*.34),.11) for dx in(-1,0,1) for dz in(0,1)]; spot((s*14.6,y,8),(0,y-3,0),4600,(1,.86,.68),75,.8,.3)
    r=random.Random(2); seat=[mat(c,.8) for c in((.05,.06,.09),(.09,.07,.07),(.06,.05,.05))]
    for j in range(9): box(dk,(0,58+j*.9,.3+j*.5),(60,.9,.5),bevel=0); [ball(r.choice(seat),(x*.62-18+r.random()*.2,58+j*.9,.95+j*.5),.2,(1,1,1.25)) for x in range(58) if r.random()<.8]
    spot((-3,-5,5),(0,1,0),900,(1,.78,.5),60,.8,.2); area((4,-6,3),(0,0,0),4,60,(.45,.62,1))
@scene
def track(): _track(0); cam((-.55,-4.2,1.25),(.35,9,.55),30,4,(0,-.6,.1))
@scene
def trackb(): _track(1); cam((-1.75,-1.75,.62),(-.05,1.2,.16),34,3.2,(-.61,-.5,.1))
AN=[([10,8,13,9,11,14,6,4,12,7,5],[8.04,6.95,7.58,8.81,8.33,9.96,7.24,4.26,10.84,4.82,5.68]),([10,8,13,9,11,14,6,4,12,7,5],[9.14,8.14,8.74,8.77,9.26,8.10,6.13,3.10,9.13,7.26,4.74]),([10,8,13,9,11,14,6,4,12,7,5],[7.46,6.77,12.74,7.11,7.81,8.84,6.08,5.39,8.15,6.42,5.73]),([8]*7+[19]+[8]*3,[6.58,5.76,7.71,8.84,8.47,7.04,5.25,12.50,5.56,7.91,6.89])]
def _gal(cover):
    world((.010,.010,.012),1); box(mat((.105,.10,.105),.85,noise=(5,(.12,.115,.115),(1,1,1),.05)),(0,1.5,2),(24,.1,5),bevel=0); box(mat((.10,.055,.028),.22,noise=(2,(.14,.08,.04),(1,14,1),.03)),(0,-3,-.05),(24,9,.1),bevel=0); fr=mat((.05,.028,.015),.35,coat=.4); pa=mat((.80,.77,.69),.85); go=mat((.75,.52,.22),.3,1); ink=mat((.05,.05,.07),.6); C=[mat(c,.35,coat=.3) for c in((.09,.26,.52),(.85,.42,.06),(.72,.13,.07),(.10,.10,.12))]; cl=mat((.20,.035,.03),.95,noise=(50,(.26,.05,.04),(1,1,1),.2))
    for i,(X,Y) in enumerate(AN):
        x=-3.75+i*2.5; box(fr,(x,1.42,1.85),(1.95,.10,1.5),bevel=.02); box(go,(x,1.375,1.85),(1.76,.03,1.31),bevel=.01); box(pa,(x,1.355,1.85),(1.68,.02,1.23),bevel=0); box(go,(x,1.40,.93),(.42,.02,.09),bevel=.004); text(ink,"one two three four".split()[i],(x,1.388,.93),.07,(pi/2,0,0),ext=.0006)
        if i in cover:
            n=60; vs=[(x-1.03+2.06*u/n,1.20-.035*sin(u*.9+i)-.02*sin(u*2.1),z) for z in(2.66,2.0,1.4,1.02) for u in range(n+1)]; fs=[(q*(n+1)+u,q*(n+1)+u+1,(q+1)*(n+1)+u+1,(q+1)*(n+1)+u) for q in range(3) for u in range(n)]; me=bpy.data.meshes.new("cl"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("cl",me); bpy.context.collection.objects.link(o); put(o,cl,smooth=True)
        else:
            f=lambda a,b:(x-.74+(a-3)/17*1.48,1.335,1.85-.5+(b-2.5)/11*1.0); [ball(C[i],f(a,b),.036) for a,b in zip(X,Y)]; tube(ink,[f(3.4,3+1.7),f(19.6,3+9.8)],.006)
        spot((x,-.9,4.3),(x,1.4,1.75),330,(1,.80,.55),46,.8,.06)
    be=mat((.09,.05,.03),.4); box(be,(0,-1.0,.42),(2.4,.5,.07),bevel=.015); [box(be,(s*1.0,-1.0,.2),(.08,.4,.4),bevel=.01) for s in(-1,1)]; area((0,-6,3),(0,1,1.5),4,110,(.5,.65,1))
@scene
def gallery(): _gal((0,1,2,3)); cam((-1.2,-4.9,1.55),(.2,1.4,1.62),30,4,(0,1.4,1.8))
@scene
def galleryb(): _gal(()); cam((-3.9,-2.55,1.65),(.35,1.4,1.72),30,4,(-1,1.4,1.8))
def _water(size,amp,sub=420):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub,y_subdivisions=sub,size=size); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=amp*(nz.noise(V((x*.35,y*.5,0)))*1.6+nz.noise(V((x*1.1,y*1.5,3)))*.7+nz.noise(V((x*3.3,y*4.0,7)))*.22)
    return g
@scene
def sea():
    world((.018,.026,.045),1.2); put(_water(70,.30),mat((.006,.022,.034),.10),(0,20,0),smooth=True); hull=mat((.16,.035,.028),.5); wh=mat((.55,.55,.52),.5); dk=mat((.05,.05,.06),.6); lt=mat((1,.78,.45),.4,em=26)
    bpy.ops.mesh.primitive_cube_add(size=1); O=[]; h=bpy.context.object; 
    import bmesh
    m=h.data; [setattr(v.co,'x',v.co.x) for v in m.vertices]
    for v in m.vertices:
        if v.co.x>0: v.co.y*=.10; v.co.x+=.12
        if v.co.z<0: v.co.y*=.55; v.co.x*=.86
    put(h,hull,(0,0,.32),(0,0,0),(3.6,1.0,.9)); O=[h,box(wh,(-.75,0,1.0),(1.1,.72,.5),bevel=.03),box(wh,(-.65,0,1.42),(.75,.6,.36),bevel=.03),box(dk,(-.27,0,1.46),(.02,.52,.15),bevel=0),cyl(dk,(-.9,0,1.95),.02,.9),cyl(hull,(-1.05,.0,1.7),.12,.45),box(wh,(.55,0,.80),(1.5,.02,.12),bevel=0) if 0 else cyl(dk,(.9,0,1.15),.025,.9,(0,.5,0)),ball(lt,(-.9,0,2.42),.045),ball(lt,(-.25,-.27,1.68),.05),ball(lt,(-.25,.27,1.68),.05)]+[ball(lt,(-1.15+i*.28,-.37,1.05),.035) for i in range(4)]
    group(O,(1.2,6.2,.02),.5); spot((1.6,6.1,2.0),(3.6,2.6,0),900,(1,.86,.62),26,.5,.05); point((.9,5.6,2.6),90,(1,.72,.4),.1)
    mo=mat((.95,.93,.85),.5,em=9); ball(mo,(-15,46,12.5),1.25); setattr(area((-14,44,13),(0,8,0),4,9000,(.62,.74,1)),'visible_camera',False); stars(500,60,60,2,34); cam((.2,-3.4,1.75),(.5,8,1.5),31,5.6,(1.2,6,.6))
@scene
def wreck():
    world((.004,.014,.022),1); r=random.Random(4); sand=mat((.16,.17,.14),.95,noise=(6,(.10,.115,.10),(1,1,1),.4)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=260,size=40); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.35*nz.noise(V((x*.25,y*.25,0)))+.05*nz.noise(V((x*2,y*2,1)))
    put(g,sand,(0,8,0),smooth=True); ru=mat((.20,.085,.04),.9,.2,noise=(7,(.07,.05,.045),(1,1,1),.5)); dk=mat((.02,.02,.022),.8); O=[]
    n=34; pr=[]; vs=[];fs=[]
    for i in range(n+1):
        u=i/n; w=1.0*min(1,(1-u)*3.2)**.6*(min(1,.55+u*4)); x=-3.4+6.8*u
        for j in range(13): a=-pi*j/12; vs.append((x,w*cos(a),1.15*sin(a)*(1 if u<.9 else 1-.35*(u-.9)*10)+1.2+.12*(u-.5)**2*4))
    fs=[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(n) for j in range(12) if not(8<i<12 and j<4) and not(20<i<23 and 3<j<7)]; me=bpy.data.meshes.new("h"); me.from_pydata(vs,[],fs); h=bpy.data.objects.new("h",me); bpy.context.collection.objects.link(h); q=h.modifiers.new("s","SOLIDIFY"); q.thickness=.05; put(h,ru,smooth=True); O=[h,box(ru,(0,0,1.12),(5.6,1.75,.05),bevel=0),box(ru,(-1.6,0,1.55),(1.5,1.2,.8),(0,0,0),bevel=.03),box(ru,(-1.5,0,2.15),(.9,.95,.45),bevel=.03)]+[box(dk,(-.845,y,1.62),(.02,.26,.3),bevel=0) for y in(-.35,0,.35)]+[box(dk,(-2.2+i*.42,-.605,1.6),(.2,.02,.2),bevel=0) for i in range(4)]+[cyl(ru,(.9,0,2.3),.05,2.4),cyl(ru,(.9,.0,2.9),.03,1.5,(pi/2,0,0)),cyl(ru,(-1.7,0,2.7),.16,.8)]+[cyl(ru,(-2.6+i*.55,s*.88,1.35),.015,.45) for i in range(11) for s in(-1,1) if r.random()<.7]
    e=group(O,(.8,6.4,-.75),.42); e.rotation_euler=(.30,.05,.42)
    ye=mat((.80,.48,.05),.4); bl=mat((.05,.05,.06),.5); le=mat((1,.95,.8),.3,em=70); sub=[lathe(ye,[(0,-.55),(.18,-.52),(.27,-.3),(.29,0),(.27,.35),(.16,.55),(0,.6)],(0,0,0),rot=(0,pi/2,0)),ballh(bl,(.42,0,.02),.2),ring(bl,(-.55,0,0),.2,.025,(0,pi/2,0)),box(bl,(0,0,-.32),(.7,.5,.03),bevel=.01),ball(le,(.5,-.17,-.12),.05),ball(le,(.5,.17,-.12),.05)]; group(sub,(-2.5,2.7,1.75),.95,.8)
    spot((-2.15,3.25,1.72),(.3,6.2,.5),2600,(.85,1,.93),44,.55,.04); area((0,4,9),(0,6,0),9,190,(.25,.62,.75)); [ball(mat((.5,.6,.6),.5,em=.35),(r.uniform(-4,4),r.uniform(.5,6),r.uniform(.3,3.4)),r.uniform(.004,.011)) for _ in range(160)]; fog(.045,40,(.45,.8,.85)); cam((-1.6,-2.2,1.55),(-.35,6,.85),30,8,(.2,6,.8))
def _bot(loc,rz,s=1):
    wh=mat((.78,.76,.70),.3,coat=.6); dk=mat((.02,.02,.025),.15,coat=.5); go=mat((.95,.50,.10),.35,coat=.3); ey=mat((.45,.85,1),.3,em=14); O=[box(wh,(0,0,.30),(.34,.30,.26),bevel=.06),box(wh,(0,-.0,.58),(.40,.32,.24),bevel=.08),box(dk,(0,-.163,.585),(.31,.02,.15),bevel=.04),cyl(dk,(0,0,.45),.06,.08),cyl(go,(0,0,.74),.012,.12),ball(go,(0,0,.82),.035)]+[ball(ey,(x,-.176,.595),.028,(1,.4,1.25)) for x in(-.07,.07)]+[cyl(dk,(x,0,.10),.10,.07,(0,pi/2,0),bevel=.015) for x in(-.17,.17)]+[cyl(go,(x*1.22,0,.10),.05,.02,(0,pi/2,0)) for x in(-.17,.17)]+[tube(wh,[(x,0,.38),(x*1.25,-.02,.28),(x*1.2,-.10,.22)],.03) for x in(-.2,.2)]
    for o in O:
        for q in o.modifiers:
            if q.type=='BEVEL': q.segments=8
        if o.type=='MESH': [setattr(p,'use_smooth',True) for p in o.data.polygons]
        if o.type=='MESH' and any(q.type=='BEVEL' for q in o.modifiers): o.modifiers.new('w','WEIGHTED_NORMAL')
    return group(O,loc,rz,s)
def _maze(b):
    world((.012,.013,.018),1); r=random.Random(8); n=13; op=set(); seen={(0,0)}; P=[(0,0)]
    while P:
        x,y=P[-1]; W=[(x+a,y+c) for a,c in((0,1),(1,0),(0,-1),(-1,0)) if 0<=x+a<n and 0<=y+c<n and (x+a,y+c) not in seen]
        if W: q=r.choice(W); op|={((x,y),q),(q,(x,y))}; seen.add(q); P.append(q)
        else: P.pop()
    fl=mat((.42,.36,.28),.7,noise=(3,(.36,.30,.23),(1,1,1),.15)); wa=mat((.62,.56,.46),.6,noise=(8,(.56,.50,.41),(1,1,1),.1)); tp=mat((.20,.32,.42),.45); go=mat((1,.62,.16),.3,em=2.4); box(fl,(0,0,-.05),(40,40,.1),bevel=0); f=lambda x,y:((x-(n-1)/2)*1.0,(y-(n-1)/2)*1.0); H=.62; post=set()
    def w(x,y,dx,dy): box(wa,(x,y,H/2),(.90 if dx else .09,.90 if dy else .09,H),bevel=.012); box(tp,(x,y,H+.014),(.90 if dx else .105,.90 if dy else .105,.026),bevel=.006); [post.add((round(x+s*dx*.5,2),round(y+s*dy*.5,2))) for s in(-1,1)]
    for x in range(n):
        for y in range(n):
            X,Y=f(x,y)
            if ((x,y),(x+1,y)) not in op: w(X+.5,Y,0,1)
            if ((x,y),(x,y+1)) not in op: w(X,Y+.5,1,0)
            if x==0: w(X-.5,Y,0,1)
            if y==0 and not(b==0 and x==6): w(X,Y-.5,1,0)
    [box(tp,(*q,H/2+.02),(.13,.13,H+.05),bevel=.012) for q in post]
    X,Y=f(6,6); cyl(go,(X,Y,.02),.32,.04,bevel=.01); point((X,Y,.7),22,(1,.6,.2),.1); return f
@scene
def bot(): f=_maze(0); _bot((0.05,-7.55,0),.32,1.15); spot((-5,-10,8),(0,-6,0),2200,(1,.78,.50),50,.8,.2); area((6,-7,6),(0,0,0),5,420,(.45,.62,1)); cam((-1.25,-10.6,1.55),(.35,-6.4,.62),36,3.2,(.05,-7.6,.5))
@scene
def botb(): f=_maze(1); X,Y=f(6,6); _bot((X-.1,Y-.12,.04),-.5,.95); spot((-6,-6,9),(0,0,0),3600,(1,.78,.50),48,.8,.2); area((7,-5,8),(0,0,0),6,600,(.45,.62,1)); cam((-2.7,-5.6,6.3),(.25,.35,.0),38,6,(0,0,.4))
def _clock(b):
    world((.008,.010,.016),1); box(mat((.02,.021,.026),.12),(0,0,-.05),(60,60,.1),bevel=0); br=mat((.80,.56,.24),.22,1); mi=mat((.92,.94,.97),.02,1); wd=wood(); be=mat((1,.62,.16),.3,em=34); gl=mat((.9,.96,1),.02,trans=1,ior=1.1)
    def clk(x,y,a=1):
        cyl(wd,(x,y,.06),.52,.12,n=96,bevel=.03); cyl(br,(x,y,.14),.42,.04,n=96,bevel=.01); cyl(mi,(x,y,.17),.33,.02,n=96); cyl(br,(x,y,2.42),.42,.06,n=96,bevel=.01); cyl(mi,(x,y,2.375),.33,.02,n=96); [cyl(br,(x+.38*cos(q),y+.38*sin(q),1.28),.018,2.26) for q in(.5,2.6,4.7)]; ball(br,(x,y,2.5),.06)
        if a: cyl(be,(x-.05,y,1.27),.008,2.18); cyl(be,(x+.05,y,1.27),.008,2.18); point((x,y,1.3),10,(1,.6,.2),.3)
    if not b: clk(0,0)
    else:
        for i,x in enumerate((-2.3,0,2.3)): clk(x,0,0)
        tube(be,[(-2.3,0,.19),(0,0,2.36),(2.3,0,.19)],.010); [point((x,-.1,1.3),8,(1,.6,.2),.3) for x in(-1.1,1.1)]
    spot((-3.5,-3,5),(0,0,1.2),700,(1,.78,.50),46,.8,.12); area((4,-3,4),(0,0,1),3,70,(.45,.62,1)); area((0,4,5),(0,0,1),3,120,(.5,.66,1))
@scene
def lightclock(): _clock(0); cam((1.5,-5.6,1.7),(-.95,0,1.28),36,3.5,(0,0,1.4))
@scene
def lightclockb(): _clock(1); cam((-.9,-7.0,1.8),(.1,0,1.2),38,5.6,(0,0,1.3))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S4[n](); render(n if k>1 else "t_"+n,k,sp)
