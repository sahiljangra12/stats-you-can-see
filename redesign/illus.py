"""Original statistical illustrations. Every curve, sample and fitted line is calculated, not drawn by eye. Colours come from CSS variables."""
import numpy as np
from scipy import stats as s
W,H=320,180; C="var(--c)"; T="currentColor"
def svg(b,l=""): return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="width:100%;height:auto" aria-hidden="true">{b}</svg>'
f=lambda v:f"{v:.1f}".rstrip("0").rstrip(".")
def path(x,y,c=T,w=2,fill="none",o=1,d=""): return f'<path d="M'+"L".join(f"{f(a)} {f(b)}" for a,b in zip(x,y))+f'" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{o}"'+(f' stroke-dasharray="{d}"' if d else "")+"/>"
def dots(P,r=3,c=T,o=1): return f'<g fill="{c}" opacity="{o}">'+"".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}"/>' for x,y in P)+"</g>"
def bars(xs,hs,w,c=T,b=150,o=1,k=100): return f'<g fill="{c}" opacity="{o}">'+"".join(f'<rect x="{f(x)}" y="{f(b-h*k)}" width="{f(w)}" height="{f(max(h*k,.6))}" rx="1.5"/>' for x,h in zip(xs,hs))+"</g>"
base=lambda y=150,a=24,b=296:f'<path d="M{a} {y}H{b}" stroke="{T}" stroke-width="1" opacity=".35"/>'
X=np.linspace(24,296,90); Z=(X-160)/40; Y=lambda p,k=110,b=150:b-p/p.max()*k
def bell(m=0,sd=1,k=110,c=T,w=2,o=1): p=s.norm.pdf(Z,m,sd); return path(X,150-p/s.norm.pdf(0)*k,c,w,o=o)
def area(lo,hi,m=0,k=110,c=C,o=.55): z=np.linspace(lo,hi,40); x=160+40*z; return path(np.r_[x[0],x,x[-1]],np.r_[150,150-s.norm.pdf(z,m)/s.norm.pdf(0)*k,150],"none",0,c,o)
R=lambda n:np.random.default_rng(n)
def e1(r): g=[(28+x*15.5,24+y*15) for y in range(9) for x in range(18)]; k=set(r.choice(len(g),16,replace=False)); return dots([p for i,p in enumerate(g) if i not in k],2.4,o=.3)+dots([g[i] for i in k],5,C)
def e2(r): p=s.lognorm.pdf((X-24)/62,.72); d=s.lognorm(.72); m,q=24+62*d.median(),24+62*d.mean(); return path(np.r_[X,296],np.r_[150-p/p.max()*105,150],"none",0,T,.1)+path(X,150-p/p.max()*105)+f'<path d="M{f(m)} 40V150" stroke="{T}" stroke-width="2" stroke-dasharray="4 4"/><path d="M{f(q)} 40V150" stroke="{C}" stroke-width="4" stroke-linecap="round"/>'+base()
def e3(r): v=r.normal(0,1,9); y=90-v*30; x=np.linspace(40,280,9); return "".join(f'<path d="M{f(a)} 90V{f(b)}" stroke="{C}" stroke-width="9" opacity=".4"/>' for a,b in zip(x,y))+base(90)+dots(zip(x,y),5)
def e4(r): return f'<rect x="96" y="62" width="40" height="56" rx="3" fill="{C}" opacity=".35"/><path d="M96 62h40v56h-40zM114 62v56M70 90h26M136 90h28M164 74v32M70 74v32" fill="none" stroke="{T}" stroke-width="2"/>'+dots([(268,90)],7,C)+f'<circle cx="268" cy="90" r="16" fill="none" stroke="{C}" stroke-width="1.6" stroke-dasharray="3 4"/>'+base(150)
def e5(r): o=f'<g fill="none" stroke="{T}" stroke-width="2"><path d="M40 90L130 50M40 90L130 130" /><path d="M130 50L230 26M130 50L230 72M130 130L230 108M130 130L230 154" opacity=".45"/></g><path d="M40 90L130 50L230 26" fill="none" stroke="{C}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'; return o+dots([(40,90),(130,50),(130,130),(230,72),(230,108),(230,154)],6)+dots([(230,26)],8,C)
def e6(r): return f'<circle cx="126" cy="90" r="58" fill="{T}" opacity=".12"/><circle cx="196" cy="90" r="42" fill="{C}" opacity=".5"/><g fill="none" stroke="{T}" stroke-width="2"><circle cx="126" cy="90" r="58"/><circle cx="196" cy="90" r="42"/></g>'
def e7(r): x=np.linspace(24,296,120); y=90-np.cumsum(r.choice([-1,1],120,p=[.53,.47]))*3.3; return base(90)+path(x,y,T,1.8)+path(x,90+np.linspace(0,.06*120*3.3,120),C,3.5,d="1 7")
def e8(r): k=np.arange(11); return bars(34+k*24,s.poisson.pmf(k,2.6),16,T,k=440,o=.85)+bars([34+2*24],[s.poisson.pmf(2,2.6)],16,C,k=440)+base()
def e9(r): return area(-1,1)+bell()+base()+f'<path d="M160 40V150" stroke="{T}" stroke-width="1.5" stroke-dasharray="4 4" opacity=".6"/>'
def e10(r): n=np.arange(1,220); v=np.cumsum(r.random(219)<.5)/n; return base(90)+path(24+np.log(n)/np.log(219)*272,90-(v-.5)*150,C,2.6)
def e11(r): m=r.exponential(1,(2600,16)).mean(1); h,b=np.histogram(m,24,(.2,1.9)); g=np.linspace(.2,1.9,80); return bars(26+np.arange(24)*11.2,h/h.max(),9,T,k=105,o=.28)+path(26+(g-.2)/1.7*269,150-s.norm.pdf(g,1,.25)/s.norm.pdf(0,0,.25)*105*.97,C,3.4)+base()
def e12(r):
    o=""; 
    for i in range(12): m=r.normal(0,1); hit=abs(m)<1.96; y=26+i*11.5; c=T if hit else C; o+=f'<path d="M{f(160+(m-1.96)*30)} {f(y)}h{f(1.96*60)}" stroke="{c}" stroke-width="{2 if hit else 4}" opacity="{.6 if hit else 1}"/>'+dots([(160+m*30,y)],3,c)
    return o+f'<path d="M160 16V164" stroke="{T}" stroke-width="1.5" stroke-dasharray="4 4"/>'
def e13(r): return "".join(path(X,150-s.t.pdf(Z,v)/s.norm.pdf(0)*110,C if v==2 else T,3.4 if v==2 else 1.6,o=1 if v==2 else .55) for v in(200,6,2))+base()
def e14(r):
    x=np.linspace(56,264,7); o=dots([(a,34) for a in x],7)
    for j in range(3):
        k=np.sort(r.integers(0,7,7)); y=82+j*34; o+=dots([(x[i],y) for i,q in enumerate(k)],6,C,.35+.2*j)+"".join(f'<path d="M{f(x[q])} 42L{f(x[i])} {y-8}" stroke="{T}" stroke-width=".8" opacity=".28"/>' for i,q in enumerate(k))
    return o
def e15(r): return area(1.7,3.4,o=.9)+area(-3.4,-1.7,o=.9)+bell()+base()
def e16(r): a,b=r.normal(116,17,22),r.normal(204,17,22); return dots(zip(a,90+r.uniform(-34,34,22)),4,T,.75)+dots(zip(b,90+r.uniform(-34,34,22)),4,C)+f'<path d="M{f(a.mean())} 36V144" stroke="{T}" stroke-width="3"/><path d="M{f(b.mean())} 36V144" stroke="{C}" stroke-width="3"/>'
def e17(r): return area(.6,3.4,1.5,o=.55)+bell(-.9)+bell(1.5,c=C,w=3)+f'<path d="M{160+40*.6} 30V150" stroke="{T}" stroke-width="2" stroke-dasharray="4 4"/>'+base()
def e18(r): t=np.linspace(-2.4,2.4,90); L=np.exp(-1.1*t**2); x=160+t*55; return path(x,150-L*110,T)+f'<path d="M100 40H220" stroke="{C}" stroke-width="2" stroke-dasharray="5 4"/>'+dots([(160,40)],7,C)+dots([(88,150-np.exp(-1.1*(72/55)**2)*110),(205,150-np.exp(-1.1*(45/55)**2)*110)],5)+base()
def e19(r): p=np.linspace(0,1,90); x=24+272*p; g=lambda a,b:s.beta.pdf(p,a,b)/s.beta.pdf(p,16,8).max()*108; return path(x,150-g(2,2),T,1.8,o=.4)+path(x,150-g(6,4),T,2,o=.7)+path(x,150-g(16,8),C,3.6)+base()
def sc(r,n=34,b=.55,e=15): x=r.uniform(36,284,n); return x,150-(x-24)*b*.72-18+r.normal(0,e,n)
def e20(r): x,y=sc(r,30,.6,11); return dots(zip(x[:15],y[:15]),4)+dots(zip(x[15:],y[15:]),4,C)+f'<path d="M160 22C90 26 60 60 52 96M160 22C230 26 262 40 272 62" fill="none" stroke="{T}" stroke-width="1.6" stroke-dasharray="4 4" opacity=".6"/>'+dots([(160,22)],6)
def line(x,y,c=C,w=3.6): L=s.linregress(x,y); return path([28,292],[L.intercept+28*L.slope,L.intercept+292*L.slope],c,w)
def e21(r): x,y=sc(r); return dots(zip(x,y),4,o=.75)+line(x,y)
def e22(r): x,y=sc(r,18,.45,7); return dots(zip(x,y-26),4,C)+dots(zip(x+4,y+26),4)+line(x,y-26,C,3)+line(x+4,y+26,T,2.4)
def e23(r): x=np.linspace(40,280,15); v=r.normal(0,16,15); return base(90)+"".join(f'<path d="M{f(a)} 90V{f(90+b)}" stroke="{C}" stroke-width="2.4"/>' for a,b in zip(x,v))+dots(zip(x,90+v),4.4)
def e24(r): x=np.linspace(36,284,9); y=92-34*np.sin((x-36)/248*4.4)+r.normal(0,13,9); g=np.linspace(36,284,160); u=lambda v:(v-160)/124; k=np.polyfit(u(x),y,8); return path(g,np.clip(np.polyval(k,u(g)),12,168),C,2.6)+path(g,np.polyval(np.polyfit(u(x),y,3),u(g)),T,2,d="5 4",o=.7)+dots(zip(x,y),5)
def e25(r):
    o=""; t=np.linspace(0,1,60)
    for i,(a,c) in enumerate(((66,1.3),(44,.75),(-52,.95),(-30,.42),(20,.3),(-14,.2))): o+=path(30+260*t,90-np.sign(a)*np.maximum(abs(a)*(1-t/c),0),C if i in(0,2) else T,3.2 if i in(0,2) else 1.7,o=1 if i in(0,2) else .55)
    return base(90)+o
def e26(r): z=np.linspace(-5,5,90); return path(160+z*27,150-110/(1+np.exp(-1.25*z)),C,3.6)+dots([(160+q*27,150) for q in(-4.4,-3.5,-2.9,-2,-1.1,.6)],4.4)+dots([(160+q*27,40) for q in(-.7,.4,1.4,2.2,3.2,4.3)],4.4)+base()
def e27(r): z=np.linspace(-6,6,90); return path(80+160*(1-s.norm.cdf(z)),160-140*(1-s.norm.cdf(z-1.6)),C,3.6)+f'<path d="M80 160L240 20" stroke="{T}" stroke-width="1.5" stroke-dasharray="4 4" opacity=".6"/><path d="M80 20V160H240" fill="none" stroke="{T}" stroke-width="1.5" opacity=".5"/>'
def e28(r): x=np.sort(r.uniform(0,1,30)); l=np.exp(.2+2.1*x); return dots(zip(28+264*x,150-r.poisson(l)*8.2),4,o=.8)+path(28+264*x,150-l*8.2,C,3.6)+base()
def e29(r):
    L=[[(52,y) for y in(45,75,105,135)],[(160,y) for y in(30,60,90,120,150)],[(268,y) for y in(68,112)]]; o=""; w=r.random(40); k=0
    for A,B in zip(L,L[1:]):
        for a in A:
            for b in B: o+=f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{C if w[k]>.72 else T}" stroke-width="{f(.6+2.4*w[k])}" opacity="{.95 if w[k]>.72 else .22}"/>'; k+=1
    return o+dots(L[0]+L[1],7)+dots(L[2],9,C)
E={k:v for k,v in globals().items() if k[0]=="e" and k[1:].isdigit()}
def episode(n): return svg(E[f"e{n}"](R(n+3)))
# ---- playground tools and reference entries reuse the same grammar
def coins(r): v=r.random(40)<.5; return dots([(36+(i%10)*27.5,36+i//10*36) for i in range(40) if v[i]],9,C)+"".join(f'<circle cx="{f(36+(i%10)*27.5)}" cy="{36+i//10*36}" r="8.2" fill="none" stroke="{T}" stroke-width="1.8"/>' for i in range(40) if not v[i])
def wheel(r): return "".join(f'<path d="M160 90L{f(160+66*np.cos(a))} {f(90+66*np.sin(a))}A66 66 0 0 1 {f(160+66*np.cos(a+.6283))} {f(90+66*np.sin(a+.6283))}Z" fill="{C if i in(1,4,8) else T}" opacity="{.85 if i in(1,4,8) else .14}" stroke="var(--sf)" stroke-width="2"/>' for i,a in enumerate(np.arange(10)*.6283))
def uni(r): return f'<rect x="70" y="70" width="180" height="80" fill="{C}" opacity=".4"/><path d="M24 150H70V70H250V150H296" fill="none" stroke="{T}" stroke-width="2"/>'
def expo(r): x=np.linspace(0,5,80); return path(np.r_[24,24+x*54,296],np.r_[150,150-np.exp(-x)*115,150],"none",0,C,.4)+path(24+x*54,150-np.exp(-x)*115)+base()
def binom(r): k=np.arange(13); return bars(24+k*21.5,s.binom.pmf(k,12,.4),15,C,k=470)+base()
def chisq(r): x=np.linspace(.01,14,90); y=s.chi2.pdf(x,4); return path(np.r_[24+x[x>9.49]*19.4],150-y[x>9.49]*560,C,5)+path(24+x*19.4,150-y*560)+base()
def table(r): return "".join(f'<rect x="{60+c*52}" y="{34+q*40}" width="46" height="34" rx="5" fill="{C if (c+q)%2==0 else T}" opacity="{[.75,.18,.5,.3][(c*2+q)%4]}"/>' for c in range(4) for q in range(3))
def groups(r): return "".join(dots(zip(np.full(12,70+g*60)+r.uniform(-12,12,12),110-g*14+r.normal(0,12,12)),4,C if g==3 else T,.8)+f'<path d="M{52+g*60} {110-g*14}h36" stroke="{T}" stroke-width="2.5"/>' for g in range(4))
def paired(r): a=120+r.normal(0,16,9); b=a-34+r.normal(0,9,9); return "".join(f'<path d="M100 {f(p)}L220 {f(q)}" stroke="{C}" stroke-width="2"/>' for p,q in zip(a,b))+dots([(100,p) for p in a],5)+dots([(220,q) for q in b],5,C)
def tree(r): return f'<g fill="none" stroke="{T}" stroke-width="2"><path d="M160 34L94 88M160 34L226 88M94 88L60 144M94 88L128 144M226 88L192 144M226 88L260 144"/></g>'+dots([(160,34),(94,88),(226,88)],8)+dots([(60,144),(192,144)],8,C)+dots([(128,144),(260,144)],8,T,.4)
def clust(r): return "".join(dots(zip(r.normal(x,15,16),r.normal(y,13,16)),4,c,o) for x,y,c,o in((88,60,C,1),(222,66,T,.85),(158,132,T,.4)))
def dag(r): return f'<g fill="none" stroke="{T}" stroke-width="2"><path d="M150 52L88 118M170 52L232 118"/><path d="M96 132H222" stroke="{C}" stroke-dasharray="5 5" stroke-width="3"/></g>'+dots([(160,42),(80,130),(240,130)],14,T,.9)+dots([(160,42)],8,C)
def miss(r): return "".join(f'<rect x="{52+c*27}" y="{30+q*24}" width="22" height="18" rx="3" fill="{C if k<.13 else T}" opacity="{.95 if k<.13 else .16}"/>' for q in range(5) for c in range(8) for k in[r.random()])
def random_(r): g=[(36+(i%12)*22.5,42+i//12*32) for i in range(48)]; k=r.permutation(48)[:24]; return dots([g[i] for i in k],7,C)+dots([g[i] for i in range(48) if i not in k],7,T,.4)
def quant(r): return area(-3.4,.6745,o=.45)+bell()+base()+f'<path d="M{160+.6745*40} 40V150" stroke="{C}" stroke-width="3"/>'
def draw(name,seed=5):
    if name.startswith("e") and name[1:].isdigit(): return episode(int(name[1:]))
    return svg(globals()[name](R(seed)))
