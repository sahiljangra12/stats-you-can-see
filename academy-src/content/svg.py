"""Drawings made by code: causal graphs and the map of the curriculum."""
from curriculum import EPISODES,SCHOOLS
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
    else:
        w="Maya bathed the dog because it was muddy".split(); P=[(.7,1.7),(-.9,.9),(-1.2,-.5),(1.9,.15),(-1.4,.2),(.35,-.3),(-.8,-1.1),(.8,-1.5)]; e=[math.exp((1.6*a-.3*b)*.55) for a,b in P]; T=sum(e); x=lambda j:34+j*47.5
        for j,v in enumerate(e):
            if j!=5: o.append(f'<path d="M{x(5):.1f} 176Q{(x(5)+x(j))/2:.1f} {176-abs(j-5)*52:.1f} {x(j):.1f} 176" fill="none" stroke="#5aa2ff" stroke-width="{1+v/T*16:.1f}" stroke-opacity="{.3+v/T:.2f}"/>')
        for j,t in enumerate(w): o.append(f'<circle cx="{x(j):.1f}" cy="180" r="5" fill="{"#ffb84a" if j==5 else "#f2f2f5"}"/><text x="{x(j):.1f}" y="206" text-anchor="middle" font-size="12.5" fill="#c9c9cf" font-family="Datawise,sans-serif">{t}</text>')
    return f'<svg viewBox="0 0 400 250" aria-hidden="true">{"".join(o)}</svg>'
