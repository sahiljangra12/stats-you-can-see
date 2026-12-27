"""Drawings made by code: causal graphs and the map of the curriculum."""
from curriculum import EPISODES,SCHOOLS
from covers import COVERS
SHORT=dict(m="Mathematics",s="Statistics",r="Research",c="Computing",d="Data science",a="AI",e="Data engineering",p="Applied research",t="The scientific mind")
def _n(x,y,t,cls=""): 
    w=max(46,len(t)*9.2+26); return f'<g class="nd {cls}"><rect x="{x-w/2:.1f}" y="{y-19}" width="{w:.1f}" height="38" rx="19"/><text x="{x}" y="{y+5}" text-anchor="middle">{t}</text></g>'
def _a(x1,y1,x2,y2,r=26,cls=""):
    import math; d=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d; a=(x1+ux*r,y1+uy*r); b=(x2-ux*(r+5),y2-uy*(r+5)); return f'<path class="ar {cls}" d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" marker-end="url(#ah)"/>'
_D='<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
def dag(k): return _dag(k).replace('id="ah"',f'id="ah-{k}"').replace("url(#ah)",f"url(#ah-{k})")
def _dag(k):
    if k=="births":
        b=_a(178,58,92,122,16)+_a(222,58,308,122,16)+_a(200,50,200,218,26,"dash")+_a(118,140,282,140,2)+_a(88,150,176,212,16)+_a(224,212,312,150,16); n=_n(200,50,"hidden causes","dim")+_n(80,140,"smoking")+_n(320,140,"weight")+_n(200,220,"weeks","z")
        return f'<figure class="dag"><svg viewBox="0 25 400 220" role="img" aria-label="Causal graph. Smoking points at weeks and at weight. Weeks points at weight. Hidden causes may point at smoking, weeks and weight.">{_D}{b}{n}</svg><figcaption>Smoking acts on the weight directly and through the weeks. Hidden causes may act on all three.</figcaption></figure>'
    S=dict(fork=("Fork","Z causes both. X and Y go together even without an effect. <b>Hold Z constant.</b>",[((150,45),(60,135)),((150,45),(240,135))]),
     pipe=("Pipe","X works through Z. Holding Z constant hides this part. <b>Leave Z alone</b> if you want the whole effect.",[((60,135),(150,45)),((150,45),(240,135))]),
     collider=("Collider","Both cause Z. X and Y have nothing to do with each other, until you hold Z constant. <b>Leave Z alone.</b>",[((60,135),(150,45)),((240,135),(150,45))]))
    t,c,A=S[k]; return f'<figure class="dag"><svg viewBox="0 15 300 145" role="img" aria-label="{t}: '+{"fork":"Z points at X and at Y","pipe":"X points at Z, Z points at Y","collider":"X points at Z and Y points at Z"}[k]+f'">{_D}'+"".join(_a(*p,*q) for p,q in A)+_n(150,45,"Z","z")+_n(60,135,"X")+_n(240,135,"Y")+f'</svg><figcaption><b class="h">{t}</b>{c}</figcaption></figure>'
def depth():
    D={}
    E={e["id"]:e for e in EPISODES}
    def f(i): D[i]=D.get(i) or (1+max([f(p) for p in E[i]["pre"]] or [0])); return D[i]
    for i in E: f(i)
    return D
def layout():
    """x: how many steps of preparation an episode needs. y: its school."""
    D=depth(); col={}; P={}; order="msrcdaept"; rows={k:i for i,k in enumerate(order)}; mx=max(D.values())
    for e in EPISODES: col.setdefault((e["school"],D[e["id"]]),[]).append(e["id"])
    H=74; W=1200; L=30; step=(W-L-40)/(mx-1)
    for (s,d),ids in col.items():
        for j,i in enumerate(ids): P[i]=(L+(d-1)*step+(j%2)*step*.34,34+rows[s]*H+(j-(len(ids)-1)/2)*(H*.74/max(3,len(ids))))
    return P,W,34+len(order)*H-20,D
def atlas(up,cls=""):
    P,W,Hh,D=layout(); E={e["id"]:e for e in EPISODES}; o=[]
    for e in EPISODES:
        for p in e["pre"]:
            a,b=P[p],P[e["id"]]; m=(b[0]-a[0])*.5; o.append(f'<path class="ed0" data-a="{p}" data-b="{e["id"]}" d="M{a[0]:.0f} {a[1]:.0f}C{a[0]+m:.0f} {a[1]:.0f} {b[0]-m:.0f} {b[1]:.0f} {b[0]:.0f} {b[1]:.0f}"/>')
    for i,k in enumerate("msrcdaept"): o.append(f'<text class="rw" x="0" y="{34+i*74-22}">{SHORT[k]}</text>')
    for e in EPISODES: x,y=P[e["id"]]; o.append(f'<circle{f' id="{e["id"]}"' if cls=="live" else ""} class="ep0{" on" if e["status"]=="lesson" else ""}" data-id="{e["id"]}" cx="{x:.0f}" cy="{y:.0f}" r="{7 if e["status"]=="lesson" else 4.6}"><title>{e["t"]}</title></circle>')
    return f'<svg class="amap {cls}" viewBox="0 -4 {W} {Hh+4}" role="img" aria-label="Map of the 90 episodes. Each row is a school. Further right means that more preparation is needed. Lines join an episode to what it builds on.">{"".join(o)}</svg>'

def cover(i):
    """Small pictures for the lesson cards. Drawn from the real calculation of the lesson."""
    import math,random; r=random.Random(4); o=[]; X=lambda x:200+x*74; Y=lambda y:125-y*74
    if i=="m6":
        for k in range(48):
            t=k/48*2*math.pi; x,y=math.cos(t),math.sin(t); a,b=(2*x+y)*.5,(x+2*y)*.5; q=abs(x+y)>1.4 or abs(x-y)>1.4; o.append(f'<path d="M{X(x*.42):.1f} {Y(y*.42):.1f}L{X(a):.1f} {Y(b):.1f}" stroke="{"#ffb84a" if q else "#5aa2ff"}" stroke-opacity="{1 if q else .45}" stroke-width="{2.6 if q else 1.2}"/>')
    elif i=="r7":
        for _ in range(420):
            x,y=r.gauss(0,1),r.gauss(0,1); s=x+y>1; o.append(f'<circle cx="{200+x*58:.1f}" cy="{125-y*40:.1f}" r="{2.6 if s else 1.9}" fill="{"#ff7a66" if s else "#6d6e78"}"/>')
    elif i=="s11":
        T=[(1,1),(2,1),(3,1),(4,0),(5,1),(6,1),(6.6,0),(7.5,1),(9,0),(10,0),(10,0),(10,0)]
        for k,(t,d) in enumerate(T): y=26+k*17.5; o.append(f'<path d="M34 {y}H{34+t*33:.0f}" stroke="{"#6d6e78" if d else "#5aa2ff"}" stroke-width="5" stroke-linecap="round"/>'+(f'<circle cx="{34+t*33:.0f}" cy="{y}" r="5.5" fill="#ff7a66"/>' if d else f'<path d="M{29+t*33:.0f} {y-6}l7 6l-7 6" fill="none" stroke="#5aa2ff" stroke-width="2.6"/>'))
    elif i=="c3":
        A=[0,1,1,2]; B=[0,0,0,1,2]; K=["#5aa2ff","#ff7a66","#ffb84a"]
        for p,c in enumerate(A):
            for q,d in enumerate(B):
                if c==d: o.append(f'<path d="M112 {52+p*48}C200 {52+p*48} 200 {38+q*43} 288 {38+q*43}" fill="none" stroke="{K[c]}" stroke-width="3"/>')
        for p,c in enumerate(A): o.append(f'<rect x="34" y="{37+p*48}" width="78" height="30" rx="8" fill="{K[c]}"/>')
        for q,d in enumerate(B): o.append(f'<rect x="288" y="{23+q*43}" width="78" height="30" rx="8" fill="{K[d]}"/>')
    elif i=="d7":
        M=[(110,165),(285,170),(205,68)]; K=["#5aa2ff","#ff7a66","#ffb84a"]
        for k in range(210): a,b=M[k%3]; x,y=r.gauss(a,31),r.gauss(b,23); j=min(range(3),key=lambda q:(x-M[q][0])**2+(y-M[q][1])**2); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{K[j]}" fill-opacity=".8"/>')
        for a,b in M: o.append(f'<circle cx="{a}" cy="{b}" r="12" fill="#101114" stroke="#f2f2f5" stroke-width="2.5"/><path d="M{a-6} {b}h12M{a} {b-6}v12" stroke="#f2f2f5" stroke-width="2.5"/>')
    elif i=="e2":
        L=[(1,0),(7,4),(19,12),(43,28)]; P=[]
        for l,(n,h) in enumerate(L):
            W=[34,120,220,340][l]; u=W/n; x0=200-W/2; y=30+l*58
            for k in range(n): o.append(f'<rect x="{x0+k*u+.8:.1f}" y="{y}" width="{max(2.5,u-1.6):.1f}" height="22" rx="3" fill="{"#ffb84a" if k==h else "#4a4b55"}"/>')
            P.append((x0+h*u+u/2,y))
        for (a,b),(c,d) in zip(P,P[1:]): o.append(f'<path d="M{a:.1f} {b+23}L{c:.1f} {d-1}" stroke="#ffb84a" stroke-width="2.6"/>')
    elif i=="p2":
        for k,(v,c) in enumerate(((16.4,"#5aa2ff"),(57.1,"#ff7a66"),(35.7,"#6d6e78"))): h=v*2.9; o.append(f'<rect x="{66+k*98}" y="{212-h:.1f}" width="72" height="{h:.1f}" rx="8" fill="{c}"/><text x="{102+k*98}" y="{204-h:.1f}" text-anchor="middle" font-size="15" font-weight="600" fill="#f2f2f5" font-family="Datawise,sans-serif">{v}</text>')
        o.append('<path d="M44 212H356" stroke="#6d6e78" stroke-width="1.5"/>'+"".join(f'<text x="{102+k*98}" y="233" text-anchor="middle" font-size="13.5" fill="#c9c9cf" font-family="Datawise,sans-serif">{t}</text>' for k,t in enumerate(("vaccine","salt water","refused"))))
    elif i=="t3":
        def go(x,y,l,d,on):
            if l==5: o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if on else 2.6}" fill="{"#ff7a66" if on else "#6d6e78"}"/>'); return
            for q in (-1,1):
                s2=on and q==(1,-1,-1,1,-1)[l]; X2,Y2=x+66,y+q*d; o.append(f'<path d="M{x:.1f} {y:.1f}C{x+33:.1f} {y:.1f} {x+33:.1f} {Y2:.1f} {X2:.1f} {Y2:.1f}" fill="none" stroke="{"#ff7a66" if s2 else "#4a4b55"}" stroke-width="{3.6 if s2 else 1.4}"/>'); go(X2,Y2,l+1,d/2,s2)
        go(30,125,0,54,True)
    elif i=="s8":
        F=(("#5aa2ff",lambda z:125-62*z),("#ff7a66",lambda z:200-150/(1+math.exp(-4*z))),("#ffb84a",lambda z:205-26*math.exp(1.55*z)))
        for k,(col,f) in enumerate(F):
            x0=22+k*126; o.append(f'<path d="M{x0} 214H{x0+104}" stroke="#6d6e78" stroke-width="1.5"/>')
            for q in range(17):
                z=-1+q/8; y=f(z); y=(50 if r.random()<1/(1+math.exp(-4*z)) else 200) if k==1 else y+r.gauss(0,11 if k==0 else math.sqrt(max(4,205-y))*1.1); o.append(f'<circle cx="{x0+52+z*48:.1f}" cy="{min(208,y):.1f}" r="3" fill="#f2f2f5" fill-opacity=".6"/>')
            o.append(f'<path d="M'+"L".join(f"{x0+52+z*48:.1f} {f(z):.1f}" for z in (-1+q/20 for q in range(41)))+f'" fill="none" stroke="{col}" stroke-width="3.4" stroke-linecap="round"/>')
    elif i in COVERS: o=COVERS[i]()
    elif i=="a5":
        w="Maya bathed the dog because it was muddy".split(); P=[(.7,1.7),(-.9,.9),(-1.2,-.5),(1.9,.15),(-1.4,.2),(.35,-.3),(-.8,-1.1),(.8,-1.5)]; e=[math.exp((1.6*a-.3*b)*.55) for a,b in P]; T=sum(e); x=lambda j:34+j*47.5
        for j,v in enumerate(e):
            if j!=5: o.append(f'<path d="M{x(5):.1f} 176Q{(x(5)+x(j))/2:.1f} {176-abs(j-5)*52:.1f} {x(j):.1f} 176" fill="none" stroke="#5aa2ff" stroke-width="{1+v/T*16:.1f}" stroke-opacity="{.3+v/T:.2f}"/>')
        for j,t in enumerate(w): o.append(f'<circle cx="{x(j):.1f}" cy="180" r="5" fill="{"#ffb84a" if j==5 else "#f2f2f5"}"/><text x="{x(j):.1f}" y="206" text-anchor="middle" font-size="12.5" fill="#c9c9cf" font-family="Datawise,sans-serif">{t}</text>')
    else: raise SystemExit(f"no card picture for {i}: add one to covers.py")
    return f'<svg viewBox="0 0 400 250" aria-hidden="true">{"".join(o)}</svg>'
