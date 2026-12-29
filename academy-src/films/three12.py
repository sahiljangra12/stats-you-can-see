"""3D pictures of the films studies, window, forecasts, world, next-word.  python3 three12.py name [scale samples]"""
from three11 import *
S12={}
def scene(f): S12[f.__name__]=f; return f
# ---- the drawer
def _paper(ink,pa,loc,rz,w=.62,h=.86,r=None,tilt=(0,0),fig=True):
    O=[box(pa,(0,0,0),(w,h,.0035),bevel=0)]; y=h/2-.09; O.append(box(ink,(-.04,y,.0025),(w*.62,.026,.0012),bevel=0)); y-=.07
    while y>-h/2+.07:
        if fig and -.05<y<.12: y-=.05; continue
        O.append(box(ink,(-(w*.80-(L:=w*(.80 if r.random()<.8 else .5)))/2,y,.0025),(L,.0085,.001),bevel=0)); y-=.030
    e=group(O,loc,rz,1); e.rotation_euler=(*tilt,rz); return e
def _draw(b):
    world((.030,.036,.05),1); r=random.Random(7); wd=wood((.13,.060,.026),(.25,.125,.055),.32); dk=mat((.030,.016,.010),.6); br=mat((.80,.56,.24),.22,1); pa=[mat(c,.85) for c in((.80,.77,.69),(.72,.69,.61),(.84,.81,.74),(.66,.62,.53))]; ink=mat((.05,.05,.06),.8)
    box(wd,(0,.75,1.02),(4.6,1.9,.09),bevel=.02); box(wd,(0,1.0,.45),(4.3,1.3,1.06),bevel=.01)
    for x in(-1.45,1.45): box(wd,(x,.33,.60),(1.32,.05,.66),bevel=.018); box(wd,(x,.30,.60),(1.10,.03,.46),bevel=.012); [tube(br,[(x-.16,.27,.60),(x-.15,.20,.575),(x,.19,.565),(x+.15,.20,.575),(x+.16,.27,.60)],.013),ball(br,(x-.16,.275,.60),.026),ball(br,(x+.16,.275,.60),.026)]
    # the open drawer in the middle
    box(dk,(0,.345,.60),(1.42,.03,.68),bevel=0); D=-.95; box(wd,(0,D,.58),(1.46,.05,.68),bevel=.018); box(wd,(0,D-.03,.58),(1.24,.03,.48),bevel=.012); [box(wd,(s*.68,-.28,.54),(.035,1.32,.50),bevel=.004) for s in(-1,1)]; box(wd,(0,-.28,.30),(1.36,1.32,.03),bevel=0); tube(br,[(-.18,D-.06,.58),(-.17,D-.13,.555),(0,D-.14,.545),(.17,D-.13,.555),(.18,D-.06,.58)],.014); [ball(br,(s*.18,D-.05,.58),.028) for s in(-1,1)]
    for i in range(46): _paper(ink,pa[i%4],(r.uniform(-.26,.26),-.30+r.uniform(-.16,.16),.36+i*.0115),r.uniform(-.5,.5)+(pi/2 if r.random()<.4 else 0),r=r,tilt=(r.uniform(-.05,.05),r.uniform(-.05,.05)))
    for i in range(7): _paper(ink,pa[i%4],(-.45+i*.15,-.35+r.uniform(-.2,.2),.90+r.uniform(-.02,.03)),r.uniform(-.7,.7),r=r,tilt=(r.uniform(-.28,.28),r.uniform(-.28,.28)))
    # on the table: the printed one
    X=.62; bl=mat((.045,.14,.27),.35,coat=.4); go=mat((.85,.62,.26),.3,1)
    if not b: [box(pa[2],(X,.42,1.075+.006*k),(.66,.88,.005),(0,0,-.16),bevel=0) for k in range(5)]; _paper(ink,pa[2],(X,.42,1.107),-.16,r=r); tube(go,[(X-.10,.55,1.114),(X-.03,.66,1.114),(X+.05,.52,1.114),(X+.15,.80,1.114)],.009)
    lb=mat((.035,.055,.045),.3,.6); lz=mat((1,.78,.48),.4,em=16); lx,ly=-1.02,.95; lathe(br,[(.001,0),(.21,0),(.20,.035),(.05,.06),(.028,.10),(.026,.62),(.001,.63)],(lx,ly,1.065),64); tube(br,[(lx,ly,1.66),(lx+.10,ly-.10,1.92),(lx+.36,ly-.22,1.97)],.020); lathe(lb,[(.05,.14),(.10,.13),(.17,.05),(.28,-.10),(.27,-.10),(.16,.04),(.05,.12)],(lx+.42,ly-.24,1.93),64); ball(lz,(lx+.42,ly-.24,1.88),.055)
    spot((lx+.44,ly-.26,1.84),(.25,.05,.8),260,(1,.74,.42),118,.9,.05); wl=mat((.055,.075,.075),.9,noise=(3,(.045,.060,.062),(1,1,1),.1)); box(wl,(0,2.0,2.4),(14,.1,6),bevel=0); box(wood((.05,.026,.014),(.09,.045,.024),.5),(0,-1,-.10),(14,9,.06),bevel=0)
    spot((-2.6,-4.2,3.4),(0,-.4,.8),420,(1,.80,.55),30,.9,.25); area((3.6,-3.0,2.6),(0,0,.8),1.8,75,(.50,.66,1)); fog(.012,30,(1,.90,.78))
    if not b: cam((-1.05,-3.7,2.35),(.12,.02,.93),38,4,(.0,-.5,.95))
    else: cam((.85,-2.75,2.05),(.02,-.20,.80),40,4,(0,-.45,.92))
@scene
def drawer(): _draw(0)
@scene
def drawerb(): _draw(1)
# ---- the cat and the line of light
def _cat(m,loc,rz,s=1):
    P=[(0,0,.30,.27,.34),(0,.03,.62,.205,.30),(0,.06,.86,.15,.19)]; O=[ball(m,(x,y,z),1,(a,a*1.02,c)) for x,y,z,a,c in P]
    O+=[ball(m,(0,.10,1.09),1,(.165,.175,.148)),ball(m,(0,.24,1.05),1,(.075,.07,.055))]; 
    for q in(-1,1):
        O.append(mesh(m,[(q*.045,.06,1.17),(q*.155,.05,1.12),(q*.125,.10,1.36),(q*.10,.15,1.17)],[(0,1,2),(1,3,2),(3,0,2)],smooth=False)); O.append(ball(m,(q*.21,.02,.17),1,(.13,.23,.17))); O.append(cyl(m,(q*.08,.27,.26),.05,.52)); O.append(ball(m,(q*.08,.31,.04),1,(.06,.09,.045)))
    Tl=[(.02+.36*sin(q*.28),-.02-.36*cos(q*.28),.045) for q in range(10)]; O.append(tube(m,Tl,.045)); O.append(ball(m,Tl[-1],.045)); wh=mat((.6,.6,.6),.4); O+=[tube(wh,[(q*.05,.29,1.05),(q*.22,.30,1.06+k*.02),(q*.36,.27,1.05+k*.045)],.0018) for q in(-1,1) for k in(-1,0,1)]
    return group(O,loc,rz,s)
@scene
def slide():
    world((.010,.013,.020),1); fl=wood((.05,.028,.016),(.095,.052,.028),.22); [box(fl,(-7+i*.36,1,-.03),(.352,12,.05),bevel=.004) for i in range(40)]; box(mat((.050,.058,.075),.9),(0,4.6,2.4),(16,.1,6),bevel=0)
    fr=mat((.02,.02,.022),.4); sc=mat((.62,.66,.70),.8,em=.55); dkl=mat((.012,.014,.018),.9); box(fr,(.35,4.40,1.75),(3.72,.06,2.62),bevel=.02); box(sc,(.35,4.355,1.75),(3.56,.04,2.46),bevel=0); a=.62; box(dkl,(.55,4.325,1.75),(.055,.02,2.62),(0,a,0),bevel=0); lt=mat((1,.98,.90),.5,em=3.2); box(lt,(.635,4.322,1.69),(.03,.018,2.60),(0,a,0),bevel=0)
    for x in(-1.1,1.8): cyl(fr,(x,4.45,.24),.03,.5)
    fu=mat((.030,.028,.030),.75,noise=(26,(.075,.062,.055),(1,1,3),.35)); _cat(fu,(-.62,.70,0),-.12,1.05)
    # the projector at the right
    bd=mat((.10,.12,.12),.35,.6,coat=.2); ch=mat((.7,.7,.72),.2,1); wd=wood((.12,.06,.03),(.2,.1,.05),.35); X,Y=1.72,-.15; box(wd,(X,Y,.62),(.9,.9,.05),bevel=.01); [cyl(wd,(X+q*.36,Y+w*.36,.30),.028,.62) for q in(-1,1) for w in(-1,1)]; box(bd,(X,Y,.86),(.40,.56,.40),bevel=.05); cyl(ch,(X,Y+.36,.90),.085,.26,(pi/2,0,0),bevel=.01); cyl(bd,(X,Y+.30,.90),.11,.12,(pi/2,0,0),bevel=.01); ball(mat((1,.95,.82),.3,em=26),(X,Y+.49,.90),.060,(1,.3,1)); box(ch,(X,Y+.12,1.10),(.03,.10,.16),bevel=.002); [box(mat((.01,.01,.01),.6),(X-.203,Y-.12+k*.05,.86),(.004,.018,.18),bevel=0) for k in range(5)]
    spot((X,Y+.56,.90),(.35,4.4,1.75),1500,(.92,.96,1),44,.12,.012); area((-4,-2.5,3.2),(0,1,.6),2,42,(.45,.62,1)); spot((3.2,-3,2.4),(1.5,0,.8),70,(1,.72,.42),40,.9,.15); setattr(area((0,3.6,2.6),(-.6,.6,1),2,34,(.80,.90,1)),'visible_camera',False); fog(.030,30,(.86,.92,1)); cam((-.95,-3.55,1.18),(.30,2.6,1.38),33,4,(-.6,.7,1.0))
def _digit(n): 
    import csv; q=list(csv.reader(open("/home/claude/stats-you-can-see/data/academy/digits.csv")))[1+n]; return int(q[0]),[[int(q[1+8*i+j])/16 for j in range(8)] for i in range(8)]
@scene
def pixels():
    n,P=_digit(9); world((.012,.015,.022),1); s=.36; box(mat((.020,.022,.026),.18),(0,0,-.06),(40,40,.1),bevel=0)
    M=[mat(tuple(a+(c-a)*(k/8)**1.2 for a,c in zip((.030,.042,.062),(.95,.62,.20))),.28,.05,em=(.0 if k<2 else .10*k/8),coat=.5) for k in range(9)]
    for i in range(8):
        for j in range(8): v=P[i][j]; h=.10+.62*v; box(M[int(round(v*8))],((j-3.5)*s,(3.5-i)*s,h/2),(s*.92,s*.92,h),bevel=.018)
    gl=mat((.80,.93,1),.02,trans=1,ior=1.10); fr=mat((.30,.62,.85),.25,.2,em=1.6); cx,cy,z=(4.0-3.5)*s,(3.5-2.0)*s,1.00; w=3*s
    [box(fr,p,q,bevel=.006) for p,q in(((cx,cy-w/2,z),(w+.05,.035,.035)),((cx,cy+w/2,z),(w+.05,.035,.035)),((cx-w/2,cy,z),(.035,w,.035)),((cx+w/2,cy,z),(.035,w,.035)))]; [box(fr,p,q,bevel=0) for p,q in(((cx-s/2,cy,z),(.010,w,.010)),((cx+s/2,cy,z),(.010,w,.010)),((cx,cy-s/2,z),(w,.010,.010)),((cx,cy+s/2,z),(w,.010,.010)))]; box(gl,(cx,cy,z),(w,w,.012),bevel=0)
    spot((-4.2,-3.6,5.2),(0,0,.2),1500,(1,.80,.55),32,.8,.2); area((4.6,-1.5,3.2),(0,0,.3),2.4,210,(.42,.62,1)); spot((cx,cy,3.8),(cx,cy,0),150,(.50,.78,1),26,.3,.05); area((0,6,3),(0,0,.4),5,170,(.60,.74,1)); fog(.016,30,(.80,.88,1)); cam((-1.55,-3.75,2.85),(.10,.05,.24),39,4,(cx,cy-.4,.8))
# ---- eight record players, and the stack of the winner
def _turn(wd,bk,ch,lab,loc,rz,s=1,arm=.0,st=1):
    O=[box(wd,(0,0,.07),(1.0,.80,.14),bevel=.025),box(mat((.03,.03,.033),.35),(0,0,.143),(.95,.75,.012),bevel=.004)]; cx=-.11
    O+=[cyl(ch,(cx,0,.165),.335,.03,n=96,bevel=.004)]+[cyl(bk,(cx,0,.183+k*.010),.325,.0075,n=128) for k in range(st)]; z=.183+(st-1)*.010
    O+=[ring(mat((.045,.045,.05),.25),(cx,0,z+.004),q,.0012) for q in(.17,.20,.23,.26,.29)]+[cyl(lab,(cx,0,z+.005),.112,.003,n=64),cyl(ch,(cx,0,z+.012),.008,.03)]
    px,py=.37,.24; O+=[cyl(ch,(px,py,.19),.05,.09,bevel=.006),cyl(bk,(px,py,.245),.030,.03)]; a=arm; tx,ty=cx+.255*cos(-.25+a),.255*sin(-.25+a); O+=[tube(ch,[(px+.03,py+.12,.262),(px,py,.262),(px-.02,py-.22,.262),(tx+.05,ty+.02,z+.05)],.0095),box(bk,(tx+.02,ty,z+.028),(.045,.075,.022),(0,0,.5),bevel=.003),cyl(ch,(px+.04,py+.15,.262),.030,.07,(pi/2,0,0),bevel=.004)]+[cyl(ch,(.38,-.27,.16),.034,.025,bevel=.004)]
    return group(O,loc,rz,s)
@scene
def players():
    world((.014,.016,.024),1); wd=wood((.16,.075,.032),(.30,.155,.07),.28); bk=mat((.010,.010,.012),.20,coat=.5); ch=mat((.74,.75,.78),.18,1); C=[(.90,.52,.12),(.13,.42,.75),(.75,.13,.08),(.20,.55,.30),(.85,.75,.55),(.45,.20,.60),(.10,.55,.58),(.90,.35,.45)]; L=[mat(c,.6,em=.12) for c in C]; box(mat((.022,.023,.028),.22),(0,2,-.05),(60,60,.1),bevel=0)
    for i in range(8):
        x=-1.95+1.30*(i%4)+(.0 if i<4 else .0); y=.0+1.35*(i//4); _turn(wd,bk,ch,L[i],(x,y,0),0,1.08,arm=-.1+.13*((i*5)%8)/2)
        spot((x-.12,y-.1,3.4),(x-.12,y,.1),330 if i!=1 else 420,(1,.80,.55),19,.7,.05)
    for x in range(8): pass
    area((-4,-3,3.4),(0,.7,.1),2.6,170,(.42,.60,1)); area((3,5,2.6),(0,.7,.1),3,330,(1,.72,.46)); fog(.022,30,(.92,.93,1)); cam((-2.35,-3.05,2.25),(-.12,.52,.05),36,4,(-.72,-.05,.2))
@scene
def stacks():
    world((.014,.016,.024),1); r=random.Random(5); bk=mat((.010,.010,.012),.22,coat=.4); ch=mat((.74,.75,.78),.18,1); box(wood((.10,.048,.024),(.18,.09,.045),.24),(0,2,-.05),(30,20,.1),bevel=0); C=[(.13,.42,.75),(.20,.55,.30),(.85,.75,.55),(.45,.20,.60),(.10,.55,.58),(.90,.35,.45),(.55,.57,.60)]; sl=[mat(c,.7) for c in C]; H=[3,5,2,64,4,7,3,2,5]; X=[-2.35,-1.62,-1.0,.10,1.12,1.80,2.45,-.55,.75]; Y=[.2,.9,.1,.35,.15,.95,.3,1.5,1.6]
    for k,(h,x,y) in enumerate(zip(H,X,Y)):
        m=mat((.92,.36,.14),.6,em=.15) if k==3 else sl[k%7]
        for q in range(h): dx,dy=r.uniform(-.015,.015),r.uniform(-.015,.015); cyl(bk,(x+dx,y+dy,.012+q*.026),.32,.020,n=96,bevel=.003); cyl(m,(x+dx,y+dy,.012+q*.026),.324,.006,n=96)
        cyl(m,(x,y,.012+(h-1)*.026+.0115),.115,.002,n=64); cyl(ch,(x,y,.012+(h-1)*.026+.013),.010,.004)
    spot((-2.8,-3.6,3.6),(.1,.35,.8),620,(1,.78,.50),24,.8,.12); area((3.8,-2,2.6),(0,.4,.4),2,85,(.45,.62,1)); area((0,5,2.6),(0,.5,.6),4,150,(1,.82,.64)); fog(.018,30,(1,.92,.84)); cam((-1.35,-4.0,1.05),(.08,.35,.86),37,4.5,(.1,.2,1.1))
# ---- nearly everybody stands in the light
def _light(b):
    world((.012,.017,.030),.8); r=random.Random(3); box(mat((.030,.033,.040),.34,noise=(3,(.022,.025,.031),(1,1,1),.1)),(0,3,-.05),(60,60,.1),bevel=0); w=[mat(c,.42,coat=.35) for c in((.72,.50,.28),(.64,.42,.22),(.80,.60,.36))]; bl=mat((.13,.33,.60),.42,coat=.35)
    PR=[(.001,0),(.105,0),(.112,.03),(.085,.07),(.055,.16),(.046,.26),(.060,.315),(.040,.335),(.062,.375),(.078,.43),(.066,.485),(.030,.515),(.001,.52)]; P=[]; G=[(1.98,-.95),(2.28,-.72),(2.18,-1.22),(2.52,-1.02),(2.50,-.46),(2.80,-.76),(2.78,-1.22)]
    for x,y in G: lathe(bl,PR,(x,y,0),32,(0,0,0),(1,1,r.uniform(.92,1.05))); P.append((x,y))
    k=0
    while len(P)<130 and k<9000:
        k+=1; a=r.uniform(0,6.283); d=2.25*r.random()**.5; x,y=-.35+d*cos(a),.75+d*sin(a)*.95
        if all((x-p)**2+(y-q)**2>.27**2 for p,q in P) and not(x>1.45 and y<.1): P.append((x,y)); lathe(w[len(P)%3],PR,(x,y,0),32,(0,0,0),(1,1,r.uniform(.9,1.08)))
    if not b: spot((-.35,.75,6.2),(-.35,.75,0),2600,(1,.80,.52),43,.10,.10); area((5,-4,2.2),(2.3,-.8,.2),1.6,44,(.42,.60,1)); cam((-.10,-4.85,2.35),(.78,.30,.10),34,5,(1.6,-.8,.3))
    else: spot((-.35,.75,6.2),(-.35,.75,0),900,(1,.80,.52),43,.10,.10); spot((2.0,-2.6,4.2),(2.42,-.86,0),620,(1,.84,.58),22,.25,.06); area((5,-3,2.2),(2.3,-.8,.2),1.6,30,(.42,.60,1)); cam((3.75,-3.75,1.05),(1.45,-.25,.28),38,4.5,(2.4,-1.0,.3))
    fog(.030,30,(1,.95,.88))
@scene
def light(): _light(0)
@scene
def lightb(): _light(1)
# ---- the covered line
def _cover(b):
    world((.030,.034,.045),1); T="alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do: once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it, “and what is the use of a book,” thought alice, “without pictures or conversations?” so she was considering in her own mind (as well as she could, for the hot day made her feel very sleepy and stupid), whether the pleasure of making a daisy-chain would be worth the trouble of getting up and picking the daisies, when suddenly a white rabbit with pink eyes ran close by her.".replace("alice","Alice"); T="A"+T[1:]
    pa=mat((.80,.74,.62),.9,noise=(5,(.74,.67,.54),(1,1,1),.05)); ink=mat((.030,.026,.024),.8); ed=mat((.62,.54,.42),.9,noise=(60,(.42,.35,.26),(.05,.05,3),.1)); cv=mat((.22,.045,.035),.5); tb=wood((.075,.036,.018),(.14,.07,.034),.28); box(tb,(0,1,-.06),(16,12,.1),bevel=0); W_=1.72; Hh=2.42; N=26
    z=lambda u:.25-.11*u+.10*sin(pi*min(1,u*1.0))**1.0*(1-u)**.6-.02*(1-u)**8*4
    for sg in(-1,1):
        vs=[(sg*W_*i/N,y,z(i/N)) for i in range(N+1) for y in(-Hh/2,Hh/2)]; o=mesh(pa,vs,[(2*i,2*i+2,2*i+3,2*i+1) if sg>0 else (2*i,2*i+1,2*i+3,2*i+2) for i in range(N)],smooth=True)
        lo=[(sg*W_*i/N,y,0.012) for i in range(N+1) for y in(-Hh/2,Hh/2)]; k=2*(N+1); mesh(ed,vs+lo,[(2*i,2*i+2,k+2*i+2,k+2*i) for i in range(N)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(N)]+[(2*N,2*N+1,k+2*N+1,k+2*N)],smooth=False)
    box(cv,(0,0,.004),(2*W_+.16,Hh+.14,.014),bevel=.004)
    import math as M_; sz=.150; 
    def lines(s,w):
        L=[];l=""
        for q in s.split():
            if len(l)+len(q)+1>w: L.append(l); l=""
            l+=(" " if l else "")+q
        return L+[l]
    def put_line(t,sg,y,x0):
        x=x0
        for ch in t:
            if ch!=" ":
                u=min(1,x/W_ if sg>0 else (W_+x-W_)/W_ if 0 else abs(x)/W_); h=.001; sl=(z(min(1,u+h))-z(max(0,u-h)))/(2*h*W_)*(1 if sg>0 else -1); o=text(ink,ch,(x,y,z(u)+.0035),sz,(0,-M_.atan(sl),0),ext=.0006,al="LEFT"); o.visible_shadow=False
            x+=ADV[ch]*sz
    from PIL import ImageFont; f_=ImageFont.truetype("/home/claude/films/InstrumentSerif-Regular.ttf",1000); ADV={c:f_.getlength(c)/1000*FS for c in set(T)|{" "}}
    L=lines(T,35); y0=.92; [put_line(t,1,y0-i*.185,.20) for i,t in enumerate(L[:11])]; [put_line(t,-1,y0-i*.185,-W_+.16) for i,t in enumerate(L[4:15])]
    cd=mat((.055,.17,.30),.55,coat=.2) ; row=3; yy=y0-row*.185; xx=.20+sum(ADV[c] for c in L[row][:16])*sz+.012
    if not b: o=box(cd,(xx+.62,yy-.86,z(.62)+.035),(1.24,1.90,.012),(0,.045,0),bevel=.004)
    else: o=box(cd,(xx+1.10,yy-1.25,z(.9)+.06),(1.24,1.90,.012),(.02,.07,-.35),bevel=.004)
    br=mat((.80,.56,.24),.22,1); pc=mat((.88,.62,.10),.4,coat=.3); group([cyl(pc,(0,0,0),.034,1.25,(0,pi/2,0),n=6),cone(mat((.75,.55,.35),.7),(.70,0,0),.034,.15,(0,pi/2,0)),cyl(br,(-.655,0,0),.036,.07,(0,pi/2,0)),cyl(mat((.75,.25,.22),.7),(-.72,0,0),.034,.07,(0,pi/2,0))],(-.55,-1.55,.03),.16,1)
    spot((-2.4,1.8,3.0),(.25,.2,.15),520,(1,.78,.50),52,.9,.12); area((3.0,-2.4,2.4),(0,0,.1),1.8,90,(.55,.72,1)); area((-3,-3,3),(0,0,0),2,24,(1,.9,.8)); fog(.012,30,(1,.92,.82))
    if not b: cam((-.10,-1.75,1.75),(.60,.18,.16),44,4,(.55,.38,.24))
    else: cam((1.55,-1.95,1.35),(.62,.10,.18),42,3.6,(.75,.20,.24))
FS=.80
@scene
def covered(): _cover(0)
@scene
def coveredb(): _cover(1)
if __name__=="__main__":
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1.1; sp=int(sys.argv[3]) if len(sys.argv)>3 else 90
    clear(); S12[n](); render(n if k>1 else "t_"+n,k,sp)
