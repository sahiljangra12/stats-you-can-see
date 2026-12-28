"""3D pictures of the films of the foundation lessons.  python3 three3.py name [scale samples]"""
from three2 import *; import three as T3
S3={}
def scene(f): S3[f.__name__]=f; return f
def _four(turned):
    world((.010,.011,.016),1); box(mat((.05,.02,.018),.95,noise=(120,(.065,.026,.022),(1,1,1),.2)),(0,0,-.05),(12,9,.1),bevel=0); cr=mat((.86,.83,.75),.55); ink=mat((.02,.02,.03),.6); bk=mat((.06,.12,.22),.5); ln=mat((.75,.66,.5),.6)
    for i,t in enumerate("AK47"):
        x=-1.65+i*1.1; O=[box(cr,(0,0,0),(.86,1.24,.012),bevel=.004),text(ink,t,(0,0,.0068),.78,ext=.0006),text(ink,t,(-.33,.5,.0068),.14,ext=.0005),text(ink,t,(.33,-.5,.0068),.14,(0,0,pi),ext=.0005)]
        g=group(O,(x,0 if not(turned and t in"A7") else .12,.007 if not(turned and t in "A7") else .30),(-.05,.03,-.02,.06)[i]); 
        if turned and t in "A7": g.rotation_euler=(.55,0,(-.05,.03,-.02,.06)[i])
    gl=mat((.93,.97,1),.02,trans=1,ior=1.45); lathe(gl,[(0,.02),(.22,.02),(.25,.05),(.28,.55),(.265,.55),(.23,.07),(0,.06)],(2.9,1.5,0)); lathe(mat((.55,.25,.06),.02,trans=1,ior=1.34),[(0,.065),(.225,.075),(.243,.28),(0,.28)],(2.9,1.5,0))
    spot((-2.6,2.8,3.8),(0,.1,0),520,(1,.74,.44),50,.8,.12); area((4,-3,3.5),(0,0,0),3,34,(.45,.62,1))
@scene
def four(): _four(False); cam((.35,-4.1,2.5),(.05,.08,0),38,4,(0,-.1,0))
@scene
def fourb(): _four(True); cam((-.9,-4.1,1.35),(.05,.2,.1),36,4,(-.6,0,.2))
def _dom(near):
    world((.010,.012,.018),1); box(mat((.02,.02,.024),.13,noise=(2,(.03,.03,.034),(1,1,1),.01)),(0,0,-.05),(60,60,.1),bevel=0); m=mat((.80,.75,.64),.35,coat=.4); d=mat((.03,.03,.035),.4); gold=mat((.95,.55,.14),.25,.6); P=[]
    for i in range(150): a=i*.062+2.35; r=1.2+.027*(i if i<100 else 100+(i-100)*.8); P.append((r*cos(a)*1.25,3.3+r*sin(a)*.95,a))
    for i,(x,y,a) in enumerate(P):
        q=P[min(149,i+1)]; p=P[max(0,i-1)]; h=math.atan2(q[1]-p[1],q[0]-p[0]); f=max(0,(i-112)/11) if i>111 else 0; tl=min(1.12,f*1.1) if i<124 else 1.12; k=150-i if not near else i
        O=[box(gold if i==149 else m,(0,0,.21),(.055,.21,.42),bevel=.012),box(d,(-.029,0,.21),(.002,.17,.006),bevel=0)]+[ball(d,(-.028,.05*u,.21+.1*s),.017,(.25,1,1)) for s in(-1,1) for u in(-1,1)]
        e=group(O,(x,y,0),0); e.rotation_mode="ZYX"; e.rotation_euler=(0,-tl if i>111 else 0,h); 
        if tl>.05 and i>111: e.location=(x,y,.02)
    spot((-4,1,6),(0,3.2,0),1500,(1,.76,.46),60,.8,.15); area((5,-2,4),(0,3,0),4,90,(.45,.62,1)); spot((-3,-4,5),(0,.6,0),700,(1,.80,.55),70,.9,.2)
@scene
def dominoes(): _dom(False); cam((.3,-6.4,4.0),(.1,2.1,.0),34,6,(0,-.6,.2))
@scene
def dominob(): _dom(True); cam((-3.0,-2.6,1.0),(.9,1.1,.1),38,2.6,(-.4,-.3,.2))
def _coats(b):
    world((.012,.011,.012),1); wall=mat((.09,.055,.035),.6,noise=(3,(.12,.075,.045),(1,1,8),.05)); box(wall,(0,1.2,2),(16,.1,5),bevel=0); box(mat((.05,.03,.02),.25,noise=(2,(.09,.05,.03),(1,12,1),.04)),(0,-2,-.05),(16,9,.1),bevel=0); br=mat((.75,.52,.22),.25,1); rail=wood(); box(rail,(0,1.08,2.55),(12,.09,.26),bevel=.02); r=random.Random(5); ink=mat((.05,.03,.02),.5); tag=mat((.85,.70,.40),.3,.9)
    C=[(.10,.12,.17),(.23,.055,.045),(.16,.13,.09),(.05,.05,.055),(.09,.14,.11),(.30,.20,.10),(.13,.10,.15)]
    for i in range(11):
        x=-4.5+i*.9; cyl(br,(x,.96,2.55),.022,.2,(pi/2,0,0),24); ball(br,(x,.85,2.56),.04); group([cyl(tag,(0,0,0),.12,.016,(pi/2,0,0),48,bevel=.003),text(ink,str(17+i),(0,-.0095,0),.15,(pi/2,0,0),ext=.0008)],(x,1.06,2.86))
        if i==6: continue
        m=mat(C[i%7],.92,noise=(60,tuple(v*1.35 for v in C[i%7]),(1,1,1),.25)); w=.30+.05*r.random(); L=1.35+.35*r.random(); n=72; vs=[];fs=[]; pr=[(0,.06),(.05,.12),(.14,.72),(.24,.92),(.5,.95),(.8,1.0),(1,1.1)]
        for z,k in pr:
            for j in range(n): a=2*pi*j/n; q=1+(.05+.10*z)*sin(a*9+i)+.04*sin(a*4+i*2); vs.append((w*k*cos(a)*q,.15*k*sin(a)*q,-L*z))
        for u in range(len(pr)-1): fs+=[(u*n+j,u*n+(j+1)%n,(u+1)*n+(j+1)%n,(u+1)*n+j) for j in range(n)]
        me=bpy.data.meshes.new("c"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("c",me); bpy.context.collection.objects.link(o); put(o,m,(x,.84,2.52),(0,0,(r.random()-.5)*.3),smooth=True); q=o.modifiers.new("s","SUBSURF"); q.levels=q.render_levels=2
        for s in(-1,1): e=cyl(m,(x+s*w*1.0,.83,2.52-L*.52),.075,L*.72,(0,s*.10,0),32)
    box(rail,(0,-.9,.95),(12,.5,.08),bevel=.02); box(wood((.06,.027,.012),(.12,.055,.025)),(0,-.9,.45),(12,.42,.95),bevel=.01); group([cyl(tag,(0,0,0),.15,.016,(0,0,0),64,bevel=.003),text(ink,"23",(0,-.005,.0095),.19,ext=.0008)],(.45,-1.0,1.0),.12)
    spot((-2.6,-2.4,4.4),(0,1,1.8),620,(1,.74,.44),62,.8,.2); spot((3.2,-2.2,4.3),(1,.9,1.7),300,(1,.70,.40),50,.8,.2); area((0,-4,3),(0,1,1.6),3,40,(.5,.65,1))
@scene
def coats(): _coats(0); cam((.3,-4.6,1.9),(.1,1,1.75),30,4,(.9,.9,2))
@scene
def coatb(): _coats(1); cam((.15,-2.55,1.95),(.55,-.05,.98),34,2.6,(.45,-1.0,1.0))
def _city(b):
    world((.012,.015,.025),1); wat=mat((.01,.045,.06),.08); bpy.ops.mesh.primitive_grid_add(x_subdivisions=300,y_subdivisions=300,size=24); g=bpy.context.object
    for v in g.data.vertices: x,y,_=v.co; v.co.z=.010*nz.noise(V((x*3,y*3,0)))
    put(g,wat,(0,0,0),smooth=True); gr=mat((.16,.145,.10),.9,noise=(6,(.11,.13,.07),(1,1,1),.2)); st=mat((.34,.31,.27),.8); h1=[mat(c,.8) for c in((.42,.34,.25),(.36,.27,.20),(.46,.41,.33),(.33,.30,.27))]; rf=[mat(c,.75) for c in((.33,.09,.05),(.26,.07,.045),(.38,.13,.07))]; lt=mat((1,.62,.24),.4,em=10); r=random.Random(3)
    box(gr,(0,5.6,.06),(20,8,.3),bevel=.05); box(gr,(0,-5.0,.06),(20,6.4,.3),bevel=.05); lathe(gr,[(0,.21),(.97,.21),(1.0,.17),(1.0,-.1)],(-1.6,-.05,0),scale=(1.55,.85,1)); box(gr,(5.6,-.05,.06),(6.8,1.75,.3),bevel=.08)
    def house(x,y):
        w,d,h=.17+.08*r.random(),.17+.06*r.random(),.16+.16*r.random(); a=r.choice((0,pi/2))+(r.random()-.5)*.15; m=r.choice(h1); f=r.choice(rf); t=.6; O=[box(m,(0,0,h/2),(w,d,h),bevel=0)]+[box(f,(s*w*.25,0,h+w*.19),(w*.64,d*1.08,.015),(0,s*.72,0),bevel=0) for s in(-1,1)]+[box(lt,(u*w*.25,-d/2-.001,h*.55),(.028,.004,.04),bevel=0) for u in(-1,1) if r.random()<.45]; group(O,(x,y,.21),a)
    for x in [i*.42-9 for i in range(44)]:
        for j in range(8):
            if r.random()<.8: house(x+(r.random()-.5)*.1,1.95+j*.42+(r.random()-.5)*.1)
            if r.random()<.75: house(x+(r.random()-.5)*.1,-2.2-j*.42+(r.random()-.5)*.1)
        if x>2.6:
            for j in range(3):
                if r.random()<.8: house(x,-.55+j*.45)
    for i in range(26):
        a=r.random()*6.3; q=math.sqrt(r.random())*.85; x,y=-1.6+1.45*q*cos(a),-.05+.75*q*sin(a)
        if abs(x+1.6)>.42 or abs(y)>.3: house(x,y)
    ch=mat((.40,.20,.13),.8); box(ch,(-1.6,.0,.5),(.62,.26,.6),bevel=0); box(ch,(-1.95,0,.75),(.24,.26,1.1),bevel=0); cone(mat((.10,.17,.15),.5,.3),(-1.95,0,1.62),.19,.68,(0,0,pi/12)); [box(rf[0],(-1.56,s*.075,.86),(.56,.2,.02),(-s*.75,0,0),bevel=0) for s in(-1,1)]
    def bridge(x0,y0,x1,y1):
        n=14; L=math.hypot(x1-x0,y1-y0); a=math.atan2(y1-y0,x1-x0); O=[]
        for i in range(n): u=(i+.5)/n; z=.24+.13*sin(pi*u); sl=.13*pi*cos(pi*u)/L; O+=[box(st,((u-.5)*L,0,z),(L/n*1.1,.20,.05),(0,-math.atan(sl),0),bevel=0)]+[box(st,((u-.5)*L,s*.10,z+.05),(L/n*1.1,.02,.07),(0,-math.atan(sl),0),bevel=0) for s in(-1,1)]
        O+=[box(st,((q-.5)*L,0,.1),(.07,.22,.4),bevel=0) for q in(.33,.67)]; group(O,((x0+x1)/2,(y0+y1)/2,0),a); [ball(mat((1,.72,.35),.4,em=30),(x,y,.42),.02) for x,y in((x0,y0),(x1,y1))]; point(((x0+x1)/2,(y0+y1)/2-.1,.75),5,(1,.65,.32),.05)
    for q in((-2.5,.5,-2.6,1.75),(-1.1,.65,-1.0,1.75),(-2.5,-.6,-2.6,-1.9),(-1.1,-.75,-1.0,-1.9),(3.3,.7,3.2,1.75),(3.3,-.8,3.2,-1.9),(-.2,-.05,2.35,-.05)): bridge(*q)
    setattr(area((-8,6,8),(0,0,0),5,900,(.55,.68,1)),'visible_glossy',False); area((3,-9,7),(0,0,0),6,420,(1,.72,.45))
@scene
def bridges(): _city(0); cam((.6,-7.6,6.2),(.55,.0,-.1),36,8,(0,0,.3))
@scene
def bridgeb(): _city(1); cam((-4.6,-3.1,1.7),(-.6,.4,.35),33,3.5,(-1.7,0,.6))
def _lattice(b):
    world((.008,.010,.016),1); box(mat((.018,.019,.024),.14),(0,0,-.05),(60,60,.1),bevel=0); pa=mat((.76,.73,.65),.75); ln=mat((.20,.33,.45),.6); ink=mat((.05,.05,.06),.6); red=mat((.80,.16,.08),.35,coat=.4); go=mat((.95,.55,.12),.3,.4,coat=.4)
    def sheet(M,z,o,k):
        f=lambda x,y,h=0:(M[0]*x+M[1]*y,M[2]*x+M[3]*y,h)
        def quad(m,Q,h,t):
            me=bpy.data.meshes.new("q"); n=len(Q); me.from_pydata([f(*p,h) for p in Q]+[f(*p,h+t) for p in Q],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); w=bpy.data.objects.new("q",me); bpy.context.collection.objects.link(w); me.materials.append(m); return w
        O=[quad(pa,[(-1.5,-1.5),(2.5,-1.5),(2.5,2.5),(-1.5,2.5)],0,.012)]
        for i in range(17): t=-1.5+i*.25; w=.012 if i%4==2 else .005; O+=[quad(ln,[(t-w,-1.5),(t+w,-1.5),(t+w,2.5),(t-w,2.5)],.0125,.001),quad(ln,[(-1.5,t-w),(2.5,t-w),(2.5,t+w),(-1.5,t+w)],.0125,.001)]
        O.append(quad(ink,[(0,0),(1,0),(1,.75),(.86,1.12),(.7,.86),(.3,.86),(.14,1.12),(0,.75)],.014,.05)); O+=[ball(pa,f(x,.56,.066),.045,(1,1,.4)) for x in(.32,.68)]
        for m,(x,y) in((red,(1,0)),(go,(0,1))): a=V(f(x,y)); d=a.normalized(); an=math.atan2(d.y,d.x); q=a*.84; O+=[tube(m,[(0,0,.11),(q.x,q.y,.11)],.032),cone(m,(d.x*(a.length-.09),d.y*(a.length-.09),.11),.085,.22,(0,pi/2,an))]
        O.append(ball(mat((.9,.88,.8),.3),(0,0,.11),.05)); g=group(O,o,k); return g
    if b: sheet((1,.75,.25,1.0),0,(0,0,0),.12)
    else: sheet((1,0,0,1),0,(-2.6,.2,0),.10); sheet((1,.7,.15,1.0),0,(2.15,-.1,0),.02)
    spot((-4,-1,6),(0,.4,0),1300,(1,.78,.50),62,.8,.15); area((5,-3,4),(0,0,0),4,110,(.45,.62,1))
@scene
def paper(): _lattice(0); cam((.3,-6.4,4.6),(.25,.35,0),34,6,(0,0,0))
@scene
def paperb(): _lattice(1); cam((-2.0,-3.4,1.7),(.75,.55,.0),36,3,(0,0,.1))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S3[n](); render(n if k>1 else "t_"+n,k,sp)
