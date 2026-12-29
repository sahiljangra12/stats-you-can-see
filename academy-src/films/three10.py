"""3D pictures of the films shrinkage, twins, growth, seventy, search.  python3 three10.py name [scale samples]"""
from three9 import *
from three7 import _table
from three6 import _area
S10={}
def scene(f): S10[f.__name__]=f; return f
# ---- the target
def _butt(b):
    world((.30,.36,.46),1); r=random.Random(4); st=mat((.46,.34,.15),.95,noise=(22,(.60,.47,.24),(1,1,7),.7)); cs=[mat(c,.75,noise=(30,tuple(v*.86 for v in c),(1,1,1),.15)) for c in((.78,.77,.72),(.045,.045,.05),(.05,.22,.50),(.62,.045,.035),(.86,.58,.06))]; wd=wood((.22,.12,.06),(.34,.20,.10),.7); ln=mat((.03,.03,.03),.7)
    G_=[cyl(st,(0,0,0),1.42,.34,(pi/2,0,0),n=128,bevel=.05)]+[ring(st,(0,-.10,0),1.36,.10,(pi/2,0,0)),ring(st,(0,.10,0),1.36,.10,(pi/2,0,0))]
    for i,q in enumerate((1.22,.98,.74,.50,.26)): G_+=[cyl(cs[i],(0,-.172-i*.002,0),q,.01,(pi/2,0,0),n=128)]
    G_+=[ring(ln,(0,-.182-i*.002,0),q,.0035,(pi/2,0,0)) for i,q in enumerate((1.10,.86,.62,.38,.13))]
    sh=mat((.10,.075,.05),.35,coat=.4); fe=[mat((.80,.80,.76),.8),mat((.85,.16,.05),.8)]; nk=mat((.9,.35,.06),.4)
    def arrow(x,z):
        ax,az=r.uniform(-.05,.05),r.uniform(-.03,.05); L=1.45; d=V((ax,-1,az)).normalized(); p=V((x,-.17,z)); e=p+d*L; O=[tube(sh,[tuple(p),tuple(e)],.0135),ball(nk,tuple(e),.020,(1,1.6,1))]; u=V((1,0,0)); w=d.cross(u).normalized(); u=w.cross(d).normalized(); t0=r.uniform(0,2)
        for k in range(3): a=t0+k*2*pi/3; q=u*cos(a)+w*sin(a); O.append(mesh(fe[k==0],[tuple(e-d*.36+q*.013),tuple(e-d*.30+q*.070),tuple(e-d*.08+q*.085),tuple(e-d*.05+q*.013)],[(0,1,2,3)],smooth=False))
        G_.extend(O)
    P=[(-.55+r.gauss(0,.075),.46+r.gauss(0,.075)) for _ in range(7)] if not b else [(.62*cos(a)*s,.62*sin(a)*s) for a,s in((.4,1.2),(1.5,.8),(2.3,1.35),(3.3,.75),(4.2,1.25),(5.1,.6),(5.8,1.4))]
    [arrow(x,z) for x,z in P]; e=group(G_,(0,0,1.75)); e.rotation_euler=(-.10,0,0)
    [tube(wd,[(x0,.10,3.35),(x1,y1,0)],.045) for x0,x1,y1 in((-.10,-1.25,-.10),(.10,1.25,-.10),(0,0,1.9))]; tube(wd,[(-1.02,-.02,.62),(1.02,-.02,.62)],.04)
    gm=[mat(c,.9) for c in((.09,.15,.035),(.13,.20,.05),(.17,.19,.06))]; g=mat((.075,.115,.035),1,noise=(2.5,(.12,.15,.05),(1,1,1),.5)); bpy.ops.mesh.primitive_grid_add(x_subdivisions=120,y_subdivisions=120,size=90); o=bpy.context.object
    for v in o.data.vertices: v.co.z=.10*nz.noise(V((v.co.x*.2,v.co.y*.2,0)))
    put(o,g,(0,36,-.02),smooth=True)
    tf=[]
    for q in range(14):
        vs=[];fs=[]
        for i in range(46): a=r.uniform(0,6.28); h=r.uniform(.05,.17); x,y=r.gauss(0,.11),r.gauss(0,.11); k=len(vs); lx,ly=.045*cos(a),.045*sin(a); vs+=[(x-.004*sin(a),y+.004*cos(a),0),(x+.004*sin(a),y-.004*cos(a),0),(x+lx,y+ly,h)]; fs.append((k,k+1,k+2))
        o=mesh(gm[q%3],vs,fs,(0,-60,-4)); tf.append(o.data)
    for i in range(9000): y=-5.2+26*r.random()**1.7; x=r.uniform(-1,1)*(3+(y+5)*.75); o=bpy.data.objects.new("t",tf[i%14]); bpy.context.collection.objects.link(o); o.location=(x,y,-.01); o.rotation_euler=(0,0,r.uniform(0,6.28)); s=r.uniform(.8,1.5); o.scale=(s,s,s)
    fr=[mat((.030,.055,.030),1),mat((.045,.065,.028),1)]
    for i in range(90): x=r.uniform(-34,34); h=r.uniform(4,8); rock(fr[i%2],(x,34+r.uniform(-4,5),h*.45),h*.42,(1,.8,1.15),sub=3,amp=.5,seed=i)
    sun(4.2,(1.05,.0,-.95) if not b else (1.05,0,.80),(1,.80,.55),.03); area((0,-8,6),(0,0,1.5),6,160,(.75,.85,1)); fog(.0025,90,(1,.90,.75))
@scene
def target(): _butt(0); cam((-1.95,-5.3,1.95),(.28,.0,1.70),38,4.5,(-.4,-.3,2.1))
@scene
def targetb(): _butt(1); cam((1.95,-4.6,2.1),(-.22,.0,1.68),39,4,(0,-.3,1.8))
# ---- keys
def _key(m,teeth,kind,s=1,tag=None):
    """hangs from the origin; the bit points down"""
    O=[]
    if kind==0: O+=[ring(m,(0,0,-.16),.115,.026,(pi/2,0,0))]
    elif kind==1: O+=[ring(m,(x,0,z),.062,.021,(pi/2,0,0)) for x,z in((-.07,-.17),(.07,-.17),(0,-.075))]
    else: O+=[ring(m,(0,0,-.16),.115,.024,(pi/2,0,0)),ring(m,(0,0,-.16),.050,.013,(pi/2,0,0))]+[box(m,(.08*cos(a),0,-.16+.08*sin(a)),(.07,.016,.014),(0,-a,0),bevel=0) for a in(0,1.57,3.14,4.71)]
    O+=[ring(m,(0,0,-.295),.034,.013),ring(m,(0,0,-.33),.028,.010),cyl(m,(0,0,-.60),.026,.60,n=32),ball(m,(0,0,-.90),.028)]
    O+=[box(m,(.026+h*.5,0,-.70-i*.034),(h,.022,.031),bevel=.002) for i,h in enumerate(teeth)]
    return O
def _keys(b):
    world((.012,.012,.014),1); r=random.Random(8); me=[mat(c,ro,1,noise=(9,tuple(v*.55 for v in c),(1,1,1),.12)) for c,ro in(((.60,.42,.18),.34),((.46,.46,.48),.32),((.30,.22,.15),.50),((.70,.52,.26),.28),((.35,.34,.34),.42))]; go=mat((.96,.68,.24),.16,1); wd=wood((.075,.036,.018),(.13,.066,.034),.5); hk=mat((.5,.5,.52),.3,1); T0=(.11,.05,.13,.08)
    rt=lambda:tuple(r.choice((.05,.08,.11,.13)) for _ in range(4)); pa=mat((.80,.74,.60),.9); rd=mat((.62,.05,.03),.7); ink=mat((.05,.04,.05),.7)
    if not b:
        [box(wd,(0,.03,z),(9,.08,.98),bevel=.012) for z in(-.02,.98,1.98,2.98)]; box(wood((.16,.085,.042),(.26,.15,.075),.45),(0,-.02,3.55),(9,.20,.16),bevel=.02)
        for row in range(3):
            for c in range(17):
                x=-3.55+c*.445+(row%2)*.05; z=2.95-row*.98; hot=(row,c)==(1,9); tube(hk,[(x,0,z+.03),(x,-.09,z+.02),(x,-.12,z-.01),(x,-.12,z+.045)],.011)
                t=T0 if hot else rt(); t=t if t!=T0 or hot else (.05,.05,.13,.11); e=group(_key(go if hot else me[r.randrange(5)],t,0 if hot else r.randrange(3)),(x,-.105,z+.055),0); e.rotation_euler=(r.uniform(-.02,.03),r.uniform(-.05,.05),r.uniform(-.35,.35) if not hot else 0)
        spot((-2.6,-3.8,3.9),(.35,0,1.65),900,(1,.78,.50),34,.7,.10); area((3.4,-3.2,2.8),(0,0,1.7),1.8,70,(.48,.63,1)); _area((-3.8,-2.4,1.0),(0,0,1.8),1.2,34,(1,.8,.6))
    else:
        _table(((.05,.026,.013),(.09,.048,.024)),.35); cl=mat((.05,.085,.075),.95,noise=(80,(.065,.10,.09),(1,1,1),.15)); box(cl,(0,.1,.004),(3.4,2.0,.012),bevel=.004)
        for x,y,a,m,sw in((-.55,.42,-1.36,go,0),(-.50,-.12,-1.36,mat((.78,.78,.80),.18,1),0)): e=group(_key(m,T0,0),(x,y,.06)); e.rotation_euler=(pi/2,0,a+pi)if 0 else (-pi/2+.0,0,-a)
        for i in range(9): e=group(_key(me[r.randrange(5)],rt(),r.randrange(3)),(r.choice((-1,1))*r.uniform(1.25,2.3),r.uniform(.95,1.7),.04+i*.015)); e.rotation_euler=(-pi/2,0,r.uniform(0,6.28))
        box(pa,(-.92,.60,.02),(.42,.26,.006),(0,0,.25),bevel=.002); text(ink,"42",(-.92,.60,.025),.17,(0,0,.25),"InstrumentSerif-Italic.ttf",ext=.0004)
        spot((-2.2,-2.0,3.2),(0,.15,0),520,(1,.79,.52),42,.8,.10); area((3,-2.2,2.4),(0,.1,0),1.6,42,(.48,.63,1)); _area((0,3.2,2.0),(0,.2,0),2.2,42,(1,.88,.70))
@scene
def keys(): _keys(0); cam((-.35,-4.0,1.35),(.30,0,1.52),42,3.6,(.5,-.1,1.6))
@scene
def keysb(): _keys(1); cam((-.10,-2.05,1.35),(.06,.18,.02),42,3.4,(-.1,.1,.05))
# ---- rice on the board
def _rice(b):
    world((.012,.012,.014),1); _table(((.05,.025,.012),(.09,.046,.023)),.40); r=random.Random(2); lt=mat((.60,.42,.22),.35,noise=(5,(.52,.35,.17),(1,9,1),.03),coat=.3); dk=mat((.085,.038,.018),.35,noise=(5,(.05,.022,.011),(1,9,1),.03),coat=.3); fr=wood((.05,.022,.011),(.09,.042,.02),.35); gr=[mat(c,.45,coat=.2) for c in((.86,.80,.66),(.80,.73,.58),(.92,.87,.76))]
    s=.42; box(fr,(0,0,.05),(8*s+.36,8*s+.36,.10),bevel=.02); X=lambda i:(i-3.5)*s
    for i in range(8):
        for j in range(8): box(lt if (i+j)%2 else dk,(X(i),X(j),.103),(s-.002,s-.002,.012),bevel=0)
    def grain(x,y,z,flat=0): o=ball(gr[r.randrange(3)],(x,y,z),.0125,(2.3,.85,.8),(r.uniform(-.25,.25) if flat else r.uniform(-1,1),r.uniform(-.25,.25) if flat else r.uniform(-.7,.7),r.uniform(0,6.28)))
    n=0
    for k in range(15 if not b else 19):
        i,j=k%8,k//8; c=2**k; x0,y0=X(i),X(j)
        if c<=64:
            for q in range(c): a,d=r.uniform(0,6.28),min(.17,.018*c**.62)*r.random()**.5; grain(x0+d*cos(a),y0+d*sin(a),.120+(.016*r.random() if c>8 else 0),1)
        else:
            R_=.0215*c**(1/3); H=.52*R_; 
            if c>400: bpy.ops.mesh.primitive_grid_add(x_subdivisions=60,y_subdivisions=60,size=2*R_); o=bpy.context.object; [setattr(v.co,"z",max(-.3,H*(1-(v.co.length/R_)**1.25)*(1+.10*nz.noise(V((v.co.x*9+k,v.co.y*9,k)))))) for v in o.data.vertices]; put(o,gr[1],(x0,y0,.098),smooth=True)
            m=int(min(c,200+R_*R_*15500))
            for q in range(m): d=R_*r.random()**.5; a=r.uniform(0,6.28); z=H*(1-(d/R_)**1.25); grain(x0+d*cos(a),y0+d*sin(a),.112+max(0,z)*(1 if c>400 else r.random()))
        n+=c
    cx,cy,cr=(X(0),X(2),.85) if not b else (X(2),X(2),1.35)
    for q in range(420): a,d=r.uniform(0,6.28),cr+abs(r.gauss(0,.30)); x,y=cx+d*cos(a),cy+d*sin(a); grain(x,y,.118 if abs(x)<1.68 and abs(y)<1.68 else .10 if abs(x)<1.88 and abs(y)<1.88 else .012,1)
    [lathe(mat((.030,.030,.034),.3,coat=.5),[(.0001,.0),(.13,.0),(.14,.03),(.10,.07),(.055,.12),(.045,.24),(.075,.27),(.05,.29),(.085,.35),(.0001,.43)],(X(i),X(j),.11),64) for i,j in((6,5),(7,6))]
    spot((-3.0,-2.6,3.4),(0,-.4,.1),760,(1,.80,.54),46,.8,.09); area((3.2,-2.6,2.6),(0,-.3,.1),1.6,48,(.48,.63,1)); _area((.3,3.8,2.2),(0,.6,.1),2.4,60,(1,.90,.75))
@scene
def rice(): _rice(0); cam((-1.15,-3.35,1.55),(-.02,-.55,.12),38,4.2,(-.3,-1.45,.12))
@scene
def riceb(): _rice(1); cam((1.35,-3.45,.95),(-.18,-.45,.34),38,3.6,(-.3,-1.2,.3))
# ---- the umbrella
def _umb(b):
    r=random.Random(6); red=mat((.50,.018,.020),.45,coat=.15); bk=mat((.02,.02,.022),.3,.6); wd=wood((.20,.10,.045),(.32,.18,.09),.35); st=mat((.62,.63,.66),.2,1)
    vs=[];fs=[];N=96;K=14
    for i in range(N):
        a=2*pi*i/N; sc=1-.055*abs(sin(4*a))**.8*1.0
        for j in range(K+1): u=j/K; R_=1.15*sin(u*1.22)/sin(1.22)*(1-(1-sc)*u**3); z=.62*(cos(u*1.35)-cos(1.35))/(1-cos(1.35))-.055*abs(sin(4*a))*u*(1-u)*2; vs.append((R_*cos(a),R_*sin(a),z))
    for i in range(N):
        for j in range(K): p,q=i*(K+1)+j,((i+1)%N)*(K+1)+j; fs.append((p,q,q+1,p+1))
    c=mesh(red,vs,fs); q=c.modifiers.new("s","SOLIDIFY"); q.thickness=.006; O=[c]
    for i in range(8): a=i*pi/4; P=[vs[(i*N//8)*(K+1)+j] for j in range(K+1)]; O.append(tube(st,[(x*.995,y*.995,z-.012) for x,y,z in P],.006)); O.append(ball(bk,(P[-1][0]*1.01,P[-1][1]*1.01,P[-1][2]),.014)); m=P[8]; O.append(tube(st,[(m[0],m[1],m[2]-.01),(0,0,.10)],.005))
    O+=[cyl(st,(0,0,-.02),.014,1.28,n=24),cyl(bk,(0,0,.69),.012,.16,n=20),cyl(st,(0,0,.10),.028,.06,n=24)]; H=[(0,0,-.60),(0,0,-.86)]+[(.085-.085*cos(t),0,-.86-.085*sin(t)) for t in(.4,.8,1.2,1.6,2.0,2.4,2.8,3.14)]+[(.17,0,-.80)]; O.append(tube(wd,H,.024))
    e=group(O,(.25,.55,.70)); e.rotation_euler=(.52,.95,.35)
    # wet stones
    sm=[mat(c_,.16 if not b else .42,noise=(7,tuple(v*.6 for v in c_),(1,1,1),.25),coat=.9 if not b else .15) for c_ in((.055,.058,.066),(.075,.074,.078),(.045,.046,.052))]; mo=mat((.018,.018,.020),.25 if not b else .8,coat=.8 if not b else 0); box(mo,(0,8,-.075),(40,40,.10),bevel=0)
    for j in range(46):
        for i in range(44):
            y=-2.6+j*.30; x=-6.4+i*.29+(j%2)*.145
            if abs(x)<2.0+(y+3.2)*.80: box(sm[r.randrange(3)],(x+r.uniform(-.01,.01),y+r.uniform(-.01,.01),-.035+r.uniform(-.012,.012)),(.265,.275,.09),(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(-.03,.03)),bevel=.028)
    hs=[mat(c_,.9,noise=(3,tuple(v*.7 for v in c_),(1,1,1),.2)) for c_ in((.10,.085,.075),(.085,.09,.10),(.12,.095,.08))]; lw=mat((1,.66,.32),.5,em=7 if not b else .0); gl=mat((.05,.06,.08),.1)
    for s_,sg in((-1,1),(1,-1)):
        for q in range(6):
            x=s_*3.9; y=1.0+q*2.75; h=4.5+r.uniform(-.4,1.2); box(hs[(q+(s_>0))%3],(x+s_*1.2,y,h/2),(2.4,2.7,h),bevel=.02)
            for z in(1.0,2.5,3.7):
                for w in(-.7,.7): box(lw if (not b and r.random()<.42) else gl,(x-s_*.012,y+w,z),(.03,.62,.85),bevel=0); box(hs[2],(x-s_*.03,y+w,z-.47),(.09,.78,.07),bevel=.01)
    ip=mat((.02,.022,.024),.4,.7); lm=mat((1,.76,.42),.4,em=30 if not b else .4)
    for x,y in((-2.35,2.6),(2.45,6.0),(-2.35,9.8)):
        cyl(ip,(x,y,1.5),.045,3.0); cyl(ip,(x,y,.18),.10,.36,bevel=.02); [tube(ip,[(x+.13*cos(a),y+.13*sin(a),3.0),(x+.18*cos(a),y+.18*sin(a),3.42)],.010) for a in(.78,2.35,3.92,5.5)]; ball(lm,(x,y,3.20),.085,(1,1,1.4)); cone(ip,(x,y,3.52),.24,.20,(0,0,0)); not b and point((x+(.35 if x<0 else -.35),y-.3,3.1),420,(1,.70,.36),.08)
    if not b:
        world((.010,.014,.024),1); dr=mat((.75,.80,.90),.1,em=.55)
        for i in range(1300): y=r.uniform(-2.2,9); x=r.uniform(-1,1)*(2.0+(y+3)*.55); z=r.uniform(0,4.6); l=r.uniform(.10,.24); tube(dr,[(x,y,z),(x+.02,y,z+l)],.0016+.0004*y)
        for i in range(240): x,y=r.uniform(-2.2,2.4),r.uniform(-1.9,3.5); ring(sm[1],(x,y,.013),r.uniform(.02,.07),.0022)
        spot((-1.9,-1.4,3.3),(.2,.5,.6),240,(1,.78,.50),52,.8,.12); area((2.6,-2.8,2.6),(.2,.5,.6),2,46,(.45,.62,1)); setattr(area((0,13,6),(0,2,.5),5,420,(.40,.55,.95)),'visible_camera',False); fog(.018,44,(.75,.83,1))
    else:
        world((.20,.40,.80),1.0); sun(5.6,(1.02,.0,.16),(1,.86,.66),.02); fog(.0035,60,(1,.93,.82))
@scene
def rainy(): _umb(0); cam((-1.05,-3.25,1.02),(.30,1.4,.92),33,3.6,(.2,.5,.7))
@scene
def rainyb(): _umb(1); cam((1.05,-3.0,1.15),(.10,1.4,.85),33,4,(.2,.5,.7))
# ---- the sliding puzzle
def _tiles(b):
    world((.012,.012,.013),1); _table(((.045,.022,.011),(.085,.043,.021)),.40); r=random.Random(3); tw=[wood(a,c,.42) for a,c in(((.44,.27,.13),(.60,.40,.21)),((.40,.24,.115),(.55,.36,.18)),((.48,.30,.15),(.63,.43,.235)))]; fr=wood((.075,.030,.014),(.14,.062,.028),.30); fl=mat((.022,.014,.010),.7); nk=mat((.045,.022,.012),.55); br=mat((.80,.56,.25),.25,1)
    s=.86; W_=3*s; O=[box(fl,(0,0,.03),(W_+.05,W_+.05,.05),bevel=0)]+[box(fr,p,q,bevel=.025) for p,q in(((0,W_/2+.13,.11),(W_+.50,.22,.22)),((0,-W_/2-.13,.11),(W_+.50,.22,.22)),((W_/2+.13,0,.11),(.22,W_+.06,.22)),((-W_/2-.13,0,.11),(.22,W_+.06,.22)))]+[cyl(br,(sx*(W_/2+.13),sy*(W_/2+.13),.224),.035,.012,n=32,bevel=.004) for sx in(-1,1) for sy in(-1,1)]
    S_="867254301" if not b else "123456780"
    for i,c in enumerate(S_):
        if c=="0": continue
        x,y=(i%3-1)*s,(1-i//3)*s; 
        if b and c=="8": x+=.24
        t=[box(tw[int(c)%3],(0,0,0),(s-.018,s-.018,.16),bevel=.022),text(nk,c,(0,.01,.0805),.62,(0,0,0),"InstrumentSerif-Regular.ttf",ext=.0025)]; e=group(t,(x,y,.142+r.uniform(-.003,.003)),r.uniform(-.006,.006)); O.append(e)
    group(O,(0,0,0),.16 if not b else -.12)
    pa=mat((.76,.70,.57),.9); ink=mat((.05,.045,.09),.7)
    if not b: box(pa,(2.55,-.75,.008),(1.05,1.45,.006),(0,0,-.22),bevel=0); [text(ink,q,(2.55+.02*i,-.32-.27*i,.013),.17,(0,0,-.22),"InstrumentSerif-Italic.ttf",ext=.0004) for i,q in enumerate(("8 left","6 down","8 up ?","again"))]; tube(mat((.55,.36,.06),.5),[(1.95,-1.55,.05),(2.95,-1.75,.05)],.042); cone(mat((.60,.45,.28),.7),(1.88,-1.535,.05),.042,.14,(0,-pi/2,-.2))
    spot((-3.0,-2.0,3.7),(0,0,.1),620,(1,.80,.55),48,.8,.09); area((3.3,-2.2,2.6),(0,0,.1),1.7,42,(.48,.63,1)); _area((.2,3.8,2.4),(0,0,.1),2.4,58,(1,.90,.75))
@scene
def tiles(): _tiles(0); cam((-.75,-3.75,2.55),(.32,-.02,.05),40,4.2,(-.1,-.3,.2))
@scene
def tilesb(): _tiles(1); cam((1.25,-3.0,1.75),(.05,-.02,.08),42,3.6,(.2,-.4,.2))
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S10[n](); render(n if k>1 else "t_"+n,k,sp)
