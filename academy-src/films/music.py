import json,math,numpy as np,scipy.signal as sg,sys,soundfile as sf
from samp import load,SR
J=json.load(open("samp.json")); _C={}
SUS=dict(cello=1,bass=1,solo=1,viola=1,trem=1,violins=1,bassoon=1,clar=1,flute=1,oboe=1,horn=1,organ=1,roll=1)
PAN=dict(piano=-.1,harp=.35,cello=.3,violins=-.35,viola=.12,bass=.2,flute=-.2,oboe=.15,clar=.2,horn=-.3,marimba=-.3,glock=.35,xylo=.3,vpizz=-.3,cpizz=.25,trem=-.3,bnst=.2,bassoon=.2,organ=0,solo=-.12,clst=-.2,bpizz=.1,timp=0,roll=0)
def note(k,p,d,vel,rng):
    L=J[k]; m=min(abs(x[1]-p) for x in L); C=[x for x in L if abs(x[1]-p)<m+.35]; vs=sorted({x[2] for x in C}); v=vs[min(len(vs)-1,int(vel*len(vs)))]; x=[x for x in C if x[2]==v]; x=x[rng.integers(len(x))]
    key=(x[0],round(p-x[1],2))
    if key not in _C:
        y=load(x[0]); r=2**((p-x[1])/12)
        if abs(r-1)>1e-4: q=np.arange(0,len(y)-1,r); i=q.astype(int); f=(q-i)[:,None].astype(np.float32); y=y[i]*(1-f)+y[i+1]*f
        rms=np.sqrt((y[:SR]**2).mean()); y=y*(.12/max(rms,1e-3))**.5; _C[key]=y.astype(np.float32)
    y=_C[key]; s=k in SUS; n=min(len(y),int((d+(.5 if s else 1.6))*SR)); y=y[:n].copy()
    if s: a=min(n//3,int(.16*SR)); y[:a]*=np.linspace(0,1,a)[:,None]**1.4
    rel=min(n//2,int((.55 if s else 1.0)*SR)); y[-rel:]*=np.cos(np.linspace(0,np.pi/2,rel))[:,None]**2; return y*(.35+.65*vel)
_q=np.random.default_rng(1); _n=int(2.6*SR); IR=_q.normal(size=(_n,2))*np.exp(-np.arange(_n)/SR*2.7)[:,None]; IR[:int(.018*SR)]*=.1; b,a=sg.butter(1,[180,5200],"band",fs=SR); IR=sg.lfilter(b,a,IR,axis=0); IR/=np.sqrt((IR**2).sum(0)).mean()
class Mus:
    def __init__(s,T): s.T=T; s.x=np.zeros((int((T+4)*SR),2),np.float32); s.r=np.random.default_rng(3)
    def n(s,k,t,p,d=1,v=.5,g=1.):
        if t<0 or t>s.T-.05: return
        y=note(k,p,d,min(.99,max(0,v+s.r.normal(0,.04))),s.r)*g; q=PAN[k]; y=y*np.array([min(1,1-q),min(1,1+q)],np.float32); i=int((t+abs(s.r.normal(0,.006)))*SR); y=y[:len(s.x)-i]; s.x[i:i+len(y)]+=y
    def done(s,wet=.30):
        w=np.stack([sg.fftconvolve(s.x[:,c],IR[:,c])[:len(s.x)] for c in(0,1)],1); y=s.x+w*wet; return y[:int(s.T*SR)]
# chords as midi pitch classes; each film: bpm, beats in the bar, chords (root bass, tones), and its own pattern
def sc(root,mode): return [root+x for x in mode]
MAJ=[0,2,4,5,7,9,11]; MIN=[0,2,3,5,7,8,10]; DOR=[0,2,3,5,7,9,10]; LYD=[0,2,4,6,7,9,11]
def deg(S,i): return S[i%7]+12*(i//7)
def build(slug,x):
    """x is a kit.Film. A score belongs to one film: own instruments, metre, tempo, key and figures."""
    T=x.D+x.E; m=Mus(T); r=np.random.default_rng(7); C={c.n:c for c in x.SC}; st=[c.t0 for c in x.SC]+[x.D]; close=x.SC[-1]
    def bars(bpm,beats):
        b=60/bpm; B=b*beats; nb=int(np.ceil(T/B)); B=T/nb if 0 else B; return b,B,nb
    sec=lambda t: max(i for i,s in enumerate(st) if s<=t+.3)     # 0 cold, 1 title, ... last = end card
    last=len(st)-1
    def lvl(t):    # louder where nobody speaks
        i=sec(t); return 1.0 if i in(1,last) else .85 if i==0 else .75 if i==last-1 else .55
    if slug=="eigenvectors":           # D lydian, 6/8: harp waves that close in on one note, flute, clarinet
        b,B,nb=bars(66,3); S=sc(50,LYD); P=[0,4,1,3,0,4,2,3]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); w=[0,2,4,7,4,2]
            if k<nb-2:
                for j in range(6): m.n("harp",t+j*b/2,deg(S,d+w[j])+(0 if j else -0),1.6,.45*L+.1*(j==0),.75)
                if i>=1 and k%2==0: m.n("clar",t,deg(S,d+2)+12,2*B*.9,.25*L,.34)
                if i in(1,last-1,last) or (i%2==0 and k%4==2): f=[9,8,7,7] if k%8<4 else [11,9,8,7]; [m.n("flute",t+q*b*.75,deg(S,f[q]+(d%2))+12,b*.8,.4*L,.42) for q in range(4)]
                m.n("bass",t,deg(S,d)-12,B*.95,.3*L,.45*(i>0))
            elif k==nb-2: [m.n("harp",t+j*.11,deg(S,q),4,.6,.8) for j,q in enumerate((-7,-3,0,2,4,7,9,14))]; m.n("flute",t+.8,deg(S,14),3.4,.4,.4)
    if slug=="survival":               # A minor, slow 4/4: piano single notes, one cello line; lights going out
        b,B,nb=bars(58,4); S=sc(57,MIN); P=[0,5,2,6,0,3,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("piano",t+q*.05,deg(S,d2)-12,5,.5,.9) for q,d2 in enumerate((0,4,7,9,11))]; continue
            m.n("piano",t,deg(S,d)-24+(12 if deg(S,d)-24<33 else 0),B,.45*L,.9); [m.n("piano",t+q*b,deg(S,d+w)+0,b*2,.38*L+.05*(q==1),.8) for q,w in((1,4),(1.5,7),(2.5,9),(3,8 if k%2 else 7))]
            if i>=1: cl=[4,2,1,0,-1,0,2,1]; m.n("cello",t,deg(S,cl[k%8])-12+0,B*1.02,.4*L,.62)
            if i in(1,last-1,last) or i%3==2: m.n("violins",t,deg(S,d+4)+0,B*1.02,.25*L,.32)
    if slug=="causal-graphs":          # E minor: low string pulse like rotor blades, horn calls, drums
        b,B,nb=bars(76,4); S=sc(52,MIN); P=[0,0,5,5,3,3,6,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: m.n("timp",t,40,4,.7,.8); m.n("horn",t,52,4,.5,.5); m.n("horn",t,59,4,.4,.4); m.n("bass",t,40,4,.5,.6); continue
            for j in range(8): m.n("cpizz",t+j*b/2,deg(S,d+(0,4,2,4,7,4,2,4)[j])-12+(12 if deg(S,d)-12<38 else 0),.5,(.5 if j%3==0 else .28)*L+.1,.75)
            m.n("bass",t,deg(S,d)-12-(12 if deg(S,d)-12>44 else 0),B,.35*L,.55)
            if k%2==0 and i>=1: m.n("viola",t,deg(S,d+2),2*B,.28*L,.36); m.n("viola",t,deg(S,d+4),2*B,.28*L,.3)
            if i in(1,last-1,last) or k%8==4: m.n("horn",t+b,deg(S,d+4),b*1.4,.35*L,.42); m.n("horn",t+2.5*b,deg(S,d+7),b*1.6,.4*L,.42)
            if k%4==0 and i in(0,1,last): m.n("timp",t,40 if d in(0,3,5) else 45,2,.5,.6)
    if slug=="sql":                    # G major, lively: marimba counts, plucked strings answer, bassoon walks
        b,B,nb=bars(108,4); S=sc(55,MAJ); P=[0,5,3,4,0,2,3,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,deg(S,w),1,.55,.9) for q,w in enumerate((0,2,4,7,9,11,14))]; m.n("bnst",t+3.5*b,43,1,.5,.7); m.n("vpizz",t+3.5*b,67,1,.5,.7)
                continue
            pt=[0,None,4,2,None,4,7,None] if k%2==0 else [2,None,4,7,None,4,2,4]
            for j,w in enumerate(pt):
                if w is not None: m.n("marimba",t+j*b/2,deg(S,d+w)+(0 if d<5 else -12),.6,.42*L+.1*(j==0),.95)
            [m.n("vpizz",t+q*b,deg(S,d+w)+0,.4,.4*L,.6) for q,w in((1,2),(3,4))]
            if i>=1: [m.n("bnst",t+q*b,deg(S,d+w)-12-(12 if deg(S,d+w)-12>58 else 0),.5,.4*L,.55) for q,w in((0,0),(2,4),(3.5,2 if k%2 else 0))]
            if i in(1,last-1,last) or (i%2 and k%8>5): [m.n("clst",t+q*b/2,deg(S,d+w)+12,.3,.4*L,.36) for q,w in((0,4),(1,5),(2,7),(4,4),(5,2))]
    if slug=="attention":              # B dorian: glockenspiel points, trembling violins, cello pedal
        b,B,nb=bars(72,4); S=sc(59,DOR); P=[0,3,0,3,6,3,2,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("glock",t+q*.16,deg(S,w)+24,3,.4,.42) for q,w in enumerate((0,4,7,9))]; m.n("violins",t,71,4,.3,.4); m.n("cello",t,47,4,.4,.6); continue
            g=[(0,0),(.75,4),(1.5,7),(2.5,8 if k%2 else 9),(3.25,4)]; [m.n("glock",t+q*b,deg(S,d%5+w)+24-(12 if deg(S,d%5+w)>76 else 0),2,.32*L,.30) for q,w in g]
            m.n("trem",t,deg(S,d+2)+0,B,.25*L,.30); m.n("trem",t,deg(S,d+4)+0,B,.25*L,.24)
            if i>=1: m.n("cello",t,deg(S,d)-12-(12 if deg(S,d)-12>55 else 0),B*1.02,.35*L,.6)
            if i in(1,last-1,last) or i%3==0: q=[(0,7),(2,6),(3,5)] if k%2==0 else [(0,4),(2,2)]; [m.n("clar",t+a_*b,deg(S,w)+0,b*(1.9 if a_==0 else 1),.35*L,.42) for a_,w in q]
    if slug=="clustering":             # B flat, waltz: harp and violas, oboe tune, five notes that keep coming back
        b,B,nb=bars(96,3); S=sc(58,MAJ); P=[0,0,5,5,3,3,1,4]
        tune=[4,7,6,5,4,2,3,1]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.09,deg(S,w)-12,4,.55,.8) for q,w in enumerate((0,4,7,9,11,14,16))]; m.n("oboe",t+.4,deg(S,7),3,.35,.4)
                continue
            m.n("harp",t,deg(S,d)-24+(12 if deg(S,d)-24<34 else 0),2,.5*L,.85); m.n("harp",t+b,deg(S,d+2),1.2,.35*L,.6); m.n("harp",t+b,deg(S,d+4),1.2,.3*L,.5); m.n("harp",t+2*b,deg(S,d+4 if k%2 else d+7),1.2,.35*L,.6)
            if k%2==0 and i>=1: m.n("viola",t,deg(S,d+2)-0,2*B,.3*L,.40); m.n("viola",t,deg(S,d)-0,2*B,.25*L,.34)
            if i in(1,last-1,last) or i in(3,6): m.n("oboe",t,deg(S,tune[k%8])+12,2*b,.35*L,.38); m.n("oboe",t+2*b,deg(S,tune[(k+1)%8]+1)+12,b,.3*L,.32)
    if slug=="database":               # C minor, five beats: quiet organ, plucked bass, steps going down a tree
        b,B,nb=bars(100,5); S=sc(60,MIN); P=[0,0,3,3,5,5,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("organ",t,p,5,.4,.42) for p in(36,48,55,60,64,67)]; m.n("bpizz",t,36,2,.6,.8); [m.n("glock",t+q*b/2,p,3,.35,.3) for q,p in enumerate((96,91,88,84))]
                continue
            [m.n("bpizz",t+q*b,deg(S,d+w)-24-(12 if deg(S,d+w)-24>47 else 0),.8,.5*L+.1,.85) for q,w in((0,0),(1.5,0),(3,4),(4,2))]
            if k%2==0: [m.n("organ",t,deg(S,d+w)-0,2*B*1.0,.3,.20*(1+.6*(i in(0,1,last)))) for w in(0,2,4)]
            if i>=1 or k>1: st4=(11,7,4,0) if k%2 else (9,7,4,2); [m.n("xylo" if 0 else "glock",t+q*b*1.25,deg(S,d%4+w)+12,1.5,.28*L,.24) for q,w in enumerate(st4)]
            if i in(1,last-1,last) or i%3==0: m.n("bassoon",t,deg(S,d+4)-12,3*b,.35*L,.42); m.n("bassoon",t+3*b,deg(S,d+3)-12,2*b,.35*L,.42)
    if slug=="health":                 # F major after D minor, slow: strings alone, one violin
        b,B,nb=bars(54,4); S=sc(50,MIN); P=[0,5,2,6,3,5,2,4] ; Q=[2,6,3,5,2,6,0,4]; tn=[7,9,8,6,7,9,11,8]
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); d=(P if i<last-1 else Q)[k%8]
            if k>=nb-1: [m.n(a_,t,p,B,.4,g) for a_,p,g in(("bass",41,.5),("cello",53,.5),("viola",60,.4),("violins",69,.36),("solo",77,.36))]; continue
            m.n("bass",t,deg(S,d)-12+(12 if deg(S,d)-12<40 and 0 else 0),B*1.03,.35*L,.5); m.n("cello",t,deg(S,d+4)-0-(12 if deg(S,d+4)>62 else 0),B*1.03,.35*L,.45); m.n("viola",t,deg(S,d+2)+(12 if deg(S,d+2)<55 else 0),B*1.03,.3*L,.38)
            if i in(0,1,last-1,last) or i%2==0: m.n("violins",t,deg(S,d+7)+0,B*1.03,.3*L,.32)
            if i in(1,last-1,last) or (i in(3,5)): m.n("solo",t+b*.5,deg(S,tn[k%8])+12,b*2,.4*L,.36); m.n("solo",t+b*2.5,deg(S,tn[k%8]-1)+12,b*1.4,.35*L,.32)
    if slug=="fool-ourselves":         # G minor, sly: bassoon on tiptoe, plucked strings, clarinet, xylophone
        b,B,nb=bars(116,4); S=sc(55,MIN); P=[0,0,3,3,4,4,0,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("bnst",t+q*b,p,.4,.5,.75) for q,p in((0,55),(1,50),(2,46),(3,43))]; [m.n("cpizz",t+3*b,p,1,.6,.7) for p in(43,50)]; m.n("xylo",t+3.5*b,79,1,.5,.45)
                continue
            w=(0,2,4,2) if k%2==0 else (4,3,2,1); [m.n("bnst",t+q*b,deg(S,d+w[q])-12,.35,.42*L+.06*(q==0),.7) for q in range(4)]
            [m.n("cpizz",t+q*b,deg(S,d+a_)-0,.35,.38*L,.55) for q,a_ in((.5,2),(.5,4),(1.5,2),(2.5,4),(3.5,2))]
            if i>=1 and k%4>1: [m.n("clst",t+q*b/2,deg(S,d%5+a_)+12,.25,.36*L,.34) for q,a_ in((0,4),(1,5),(2,4),(3,2),(5,1),(6,0))]
            if i in(1,last-1,last) and k%2: [m.n("xylo",t+q*b/2,deg(S,d%4+a_)+12,.4,.35*L,.26) for q,a_ in((4,4),(5,5),(6,7))]
    # ---- the second nine
    lo=lambda p,m_:p-12*max(0,math.ceil((p-m_)/12))      # not higher than m_
    hi=lambda p,m_:p+12*max(0,math.ceil((m_-p)/12))      # not lower than m_
    if slug=="svd":                    # E major: one voice after the other joins, and at the end only the first is left
        b,B,nb=bars(80,4); S=sc(52,MAJ); P=[0,4,5,3,0,2,3,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("vpizz",t+q*.12,deg(S,w)+12,2,.5,.8) for q,w in enumerate((0,2,4,7))]; m.n("bass",t,40,4,.4,.6); continue
            [m.n("vpizz",t+q*b/2,hi(deg(S,d+w),62),.5,.42*L+.1*(q==0),.75) for q,w in enumerate((0,2,4,7,4,2,4,2))]
            if i>=2: [m.n("cpizz",t+q*b,lo(deg(S,d+w),55),.7,.4*L,.7) for q,w in((0,0),(1.5,4),(2.5,2))]
            if i>=3 or i==1: m.n("viola",t,hi(deg(S,d+2),52),B*1.02,.3*L,.42)
            if i>=4 or i==1: m.n("cello",t,lo(deg(S,d),52),B*1.02,.32*L,.5)
            if i>=5: m.n("violins",t,hi(deg(S,d+4),66),B*1.02,.28*L,.34)
            if i in(1,last-1,last) or (i==6 and k%2): f=(9,8,7,4) if k%2 else (4,5,7,8); [m.n("flute",t+q*b,hi(deg(S,f[q]),70),b*.95,.38*L,.4) for q in range(4)]
    if slug=="monte-carlo":            # C dorian, three in a bar: a night piano, plucked bass, clarinet
        b,B,nb=bars(112,3); S=sc(48,DOR); P=[0,3,0,6,2,3,4,4]
        for k in range(nb):
            t=k*B; d=P[(k//2)%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.07,p,5,.45,.85) for q,p in enumerate((36,48,55,58,62,67))]; m.n("clar",t+.5,74,3,.35,.36)
                continue
            m.n("bpizz",t,lo(deg(S,d),46),1,.5*L+.05,.9); 
            if k%2: m.n("bpizz",t+2*b,lo(deg(S,d+4),50),.6,.4*L,.8)
            [m.n("piano",t+q*b,deg(S,d+w)+12,b*1.2,.34*L,.62) for q in(1,1.66 if k%2 else 2) for w in(2,6,8)]
            if i>=1 and (i in(1,last-1,last) or k%8<5): f=(11,9,8,7,9,6,7,4)[k%8]; m.n("clar",t+(0 if k%3 else b*.66),hi(deg(S,f)+0,62),b*1.6,.36*L,.40)
            if i in(1,4,last): m.n("piano",t+2.5*b,deg(S,7+(k*3)%5)+12,.6,.3*L,.5)
    if slug=="before-after":           # G major: two voices tell the same line, oboe here, bassoon there, over a harp
        b,B,nb=bars(70,4); S=sc(55,MAJ); P=[0,5,3,4,0,1,3,4]; A1=[4,5,4,2,7,6,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("harp",t+q*.1,deg(S,w)-12,4,.5,.8) for q,w in enumerate((0,4,7,9,11,14))]; continue
            [m.n("harp",t+q*b/2,deg(S,d+w)-12+(12 if q%4 else 0)*0,1.4,.42*L+.08*(q==0),.72) for q,w in enumerate((0,4,7,9,7,4,2,4))]
            if i>=1:
                w=A1[k%8]; m.n("oboe",t,hi(deg(S,w)+12,67),b*2.8,.34*L,.36) if k%2==0 else m.n("bassoon",t,lo(deg(S,w),62),b*2.8,.38*L,.46)
            if i in(1,last-1,last) or i%2: m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.26*L,.34); m.n("cello",t,lo(deg(S,d),52),B*1.02,.3*L,.45)
    if slug=="machine-numbers":        # A minor: a clockwork that slips down half a step at a time
        b,B,nb=bars(126,4); S=sc(57,MIN)
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); ph=k%8; dn=-(ph//2) if i<last-1 else 0; root=57+dn
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,p,.8,.5,.9) for q,p in enumerate((69,64,60,57,52,45))]; m.n("timp",t+3*b,45,2,.5,.6)
                continue
            [m.n("marimba",t+q*b/2,root+w,.4,.36*L+.12*(q%4==0),.85) for q,w in enumerate((0,7,12,7,3,7,12,15))]
            if i>=1 and k%2==0: [m.n("glock",t+q*b,root+24+w,1,.28*L,.22) for q,w in((0,0),(1.5,7),(3,3))]
            if i>=1: m.n("cpizz",t,lo(root,50),.8,.45*L,.8); m.n("cpizz",t+2.5*b,lo(root+7,55),.6,.38*L,.7)
            if i in(1,last-1,last) or i in(4,7): m.n("trem",t,hi(root+3,60),B,.24*L,.26); m.n("horn",t,lo(root+7,60),B*.95,.32*L,.32) if k%2==0 else None
            if k%8==0: m.n("timp",t,45,1.5,.4*L,.5)
    if slug=="forests":                # D major, 6/8: a choir of woodwinds, everyone a little late
        b,B,nb=bars(58,2); S=sc(50,MAJ); P=[0,0,3,3,1,4,0,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); e=b/3
            if k>=nb-2:
                if k==nb-2: [m.n(a_,t+.12*q,p,4.5,.4,g) for q,(a_,p,g) in enumerate((("bassoon",50,.5),("horn",57,.36),("clar",66,.36),("oboe",69,.3),("flute",74,.34)))]
                continue
            m.n("bassoon",t,lo(deg(S,d),57),B*.95,.38*L,.5); [m.n("clar",t+q*e+(.03*(q%2)),hi(deg(S,d+w),62),e*1.1,.32*L,.36) for q,w in enumerate((0,2,4,2,4,7))]
            if i>=1 and k%2==0: m.n("horn",t,lo(deg(S,d+4),62),2*B*.95,.3*L,.34)
            if i in(1,last-1,last) or k%8>3: f=[(9,8,7),(7,8,9),(11,9,8),(8,7,6)][k%4]; [m.n("flute",t+q*b*.66,hi(deg(S,w)+12,72),b*.62,.36*L,.40) for q,w in enumerate(f)]
            if i in(1,4,5,last): m.n("oboe",t+b,hi(deg(S,d+4)+0,66),b*.95,.32*L,.30)
    if slug=="embeddings":             # F lydian, slow: harp and cello, notes that meet in pairs
        b,B,nb=bars(56,4); S=sc(53,LYD); P=[0,4,1,5,0,2,3,1]; Cz=[2,4,3,1,0,2,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("harp",t+q*.13,deg(S,w),4,.45,.75) for q,w in enumerate((0,4,7,8,11,14))]; m.n("cello",t,53,4,.35,.5); continue
            [(m.n("harp",t+q*b,deg(S,d+w),2,.42*L,.68),m.n("harp",t+q*b+.09,deg(S,d+w+2),2,.36*L,.55)) for q,w in((0,0),(1,4),(1.75,7),(3,5))]; m.n("harp",t,lo(deg(S,d),48),3,.45*L,.75)
            if i>=1: m.n("cello",t+b*.5,lo(deg(S,Cz[k%8])+0,64),B*.85,.42*L,.6)
            if i in(1,last-1,last) or i in(4,): m.n("glock",t+2.5*b,hi(deg(S,d+7),79),2,.25*L,.2); m.n("violins",t,hi(deg(S,d+4),65),B*1.02,.24*L,.30)
    if slug=="privacy":                # F sharp minor: whispering strings, a low piano, one bell
        b,B,nb=bars(62,4); S=sc(54,MIN); P=[0,0,5,5,3,3,4,6]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: m.n("piano",t,42,5,.45,.9); m.n("piano",t+.1,61,5,.35,.6); m.n("solo",t,78,4,.3,.3); continue
            m.n("trem",t,hi(deg(S,d+2),60),B*1.02,.26*L,.34); m.n("trem",t,hi(deg(S,d+4),64),B*1.02,.24*L,.28); m.n("piano",t,lo(deg(S,d),44),3,.42*L,.9)
            if k%2: m.n("piano",t+2.5*b,deg(S,d+(4,7,2,9)[k//2%4]),2,.34*L,.62)
            if i>=1: m.n("bass",t,lo(deg(S,d),44),B*1.02,.3*L,.45)
            if i in(1,last-1,last) or i in(3,5): m.n("solo",t+b*(k%2),hi(deg(S,(7,8,9,8,6,7,4,6)[k%8]),72),b*2.6,.36*L,.34)
            if k%4==0: m.n("glock",t+3*b,85,3,.3*L,.22)
    if slug=="climate":                # C minor: an organ point under strings that climb one step with every scene
        b,B,nb=bars(52,4); S=sc(48,MIN); P=[0,5,3,4]
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); d=P[k%4]; up=min(5,max(0,i-2))
            if k>=nb-1: [m.n("organ",t,p,5,.35,.24) for p in(36,48,55,60,63)]; m.n("violins",t,75,4,.3,.36); m.n("timp",t,36,4,.4,.5); continue
            m.n("organ",t,36,B*1.03,.3,.24); m.n("organ",t,hi(deg(S,d),48),B*1.03,.28*L+.08,.16); m.n("cello",t,lo(deg(S,d),50),B*1.03,.36*L,.5); m.n("viola",t,hi(deg(S,d+2),55),B*1.03,.32*L,.4); m.n("violins",t,hi(deg(S,d+4+up),62),B*1.03,.30*L,.36)
            if i in(1,last-1,last) or i>=5: m.n("horn",t+b,lo(deg(S,d+4),63),b*2.6,.34*L,.36)
            if k%4==0 and i>=1: m.n("roll" if i in(1,last) else "timp",t,36,2,.32*L,.4)
            if i>=2: [m.n("cpizz",t+q*b,lo(deg(S,d+w),55),.6,.32*L,.55) for q,w in((0,0),(1,2),(2,4),(3,2))]
    if slug=="theories":               # A minor, three in a bar; it turns to major when Einstein's number comes out
        b,B,nb=bars(88,3); mi,ma=sc(57,MIN),sc(57,MAJ); P=[0,5,3,4,0,2,3,4]; tw=[c.t0+c.q[1]+1.2 for c in x.SC if c.n=="einstein"][0]; f=[4,7,6,5,4,2,3,1]
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); S=ma if t>=tw else mi; d=P[(k//2)%8]
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.1,p,4,.5,.75) for q,p in enumerate((45,52,57,61,64,69,73))]; m.n("solo",t+.3,81,3.5,.35,.36)
                continue
            m.n("cello",t,lo(deg(S,d),52),B*1.02,.34*L,.46); [m.n("harp",t+q*b,deg(S,d+w)+(0 if w else 0),1,.36*L,.58) for q,w in((0,0),(1,4),(2,2 if k%2 else 7))]
            if i>=1: m.n("solo",t,hi(deg(S,f[(k//1)%8]),69),B*.92,.38*L,.36) if (i in(1,3,6,7,last-1,last) or k%4<2) else None
            if k%2==0: m.n("glock",t+2*b,hi(deg(S,d+4),84),2,.22*L,.18)
            if t>=tw or i in(1,last): m.n("violins",t,hi(deg(S,d+2),64),B*1.02,.28*L,.32); m.n("viola",t,hi(deg(S,d+4),55),B*1.02,.26*L,.32)
    if slug=="logic":                  # G minor, five in a bar: a detective on tiptoe. Plucked strings, marimba, bassoon, clarinet
        b,B,nb=bars(112,5); S=sc(55,MIN); P=[0,0,3,0,5,4,0,4]; a=[(0,0),(1.5,2),(2,4),(3,3),(4,1)]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz",t+q*b*.5,p,.6,.5,.7) for q,p in enumerate((67,70,74,79))]; m.n("bass",t+2*b,43,3,.45,.6); m.n("marimba",t+2*b,55,2,.5,.6)
                continue
            [m.n("cpizz",t+q*b,lo(deg(S,d+w),55),.5,.42*L+.08*(q==0),.72) for q,w in a if q!=1.5]
            if i>=1: [m.n("marimba",t+q*b,hi(deg(S,d+w+(k%2)*2),62),.6,.38*L,.5) for q,w in a]
            if i in(1,last-1,last) or (i%2==0 and k%4>1): [m.n("clar",t+q*b,hi(deg(S,w),67),b*e*.95,.32*L,.34) for q,w,e in (((0,4,2),(2,3,1),(3,2,2)) if k%2==0 else ((0,1,3),(3,0,2)))]
            if i>=3 and k%2==0: m.n("bassoon",t,lo(deg(S,d),50),B*.8,.30*L,.36)
            if k%4==3: m.n("vpizz",t+4*b,hi(deg(S,4),74),.5,.35*L,.45)
    if slug=="proof":                  # E dorian, 4/4: one more note in every round, like the stones; piano, xylophone, violins, timpani
        b,B,nb=bars(96,4); S=sc(52,DOR); P=[0,3,0,6,0,3,4,4]; g=[0,4,2,7,5,4,9,7]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); n=2+min(6,(k%8)+ (2 if i>=5 else 0))
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.09,p,4,.5,.85) for q,p in enumerate((40,47,52,56,59,64,71))]; m.n("timp",t,40,3,.5,.6)
                continue
            [m.n("piano",t+j*b/2,hi(deg(S,d+g[j]),57),.9,.36*L+.08*(j==0),.7) for j in range(n)]; m.n("piano",t,lo(deg(S,d),45),B,.40*L,.8)
            if i in(1,5,last-1,last): [m.n("xylo",t+j*b/2,hi(deg(S,d+g[j]),76),.3,.26*L,.28) for j in range(8)]
            if i>=2: m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.28*L,.34); m.n("bass",t,lo(deg(S,d),43),B,.32*L,.45)
            if i in(1,4,last-1,last): m.n("violins",t,hi(deg(S,(4,5,4,3,2,3,4,4)[k%8]),68),B*1.02,.30*L,.34)
            if k%8==7: m.n("timp",t+3*b,40,1,.35*L,.5)
    if slug=="functions":              # B flat major, a slow waltz in the cloakroom; for Cantor it sinks a step into the dark
        b,B,nb=bars(80,3); ma,mi=sc(58,MAJ),sc(55,MIN); P=[0,5,3,4,0,2,3,4]; f=[4,2,5,4,3,1,2,0]; tc=[c.t0 for c in x.SC if c.n=="cantor"][0]; te=x.D
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); dk=tc<=t<te; S=mi if dk else ma; d=P[k%8]
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.12,p,4,.45,.75) for q,p in enumerate((46,53,58,62,65,70,74,82))]; m.n("oboe",t+.4,74,3,.3,.34)
                continue
            m.n("bass",t,lo(deg(S,d),46),b*2.5,.34*L,.5); [m.n("vpizz",t+q*b,hi(deg(S,d+w),60),.6,.32*L,.46) for q in(1,2) for w in(2,4)]
            if i>=1 and not dk: [m.n("oboe",t+q*b,hi(deg(S,f[k%8]+w),67),b*e*.95,.32*L,.36) for q,w,e in(((0,0,2),(2,1,1)) if k%2==0 else ((0,0,3),))] if i in(1,3,last-1,last) or k%4>1 else None
            if i>=2: m.n("harp",t,hi(deg(S,d),58),2,.32*L,.45)
            if dk: m.n("cello",t,lo(deg(S,(4,3,2,1,2,3,1,0)[k%8]),57),B*1.03,.40*L,.55); m.n("organ",t,lo(deg(S,d),45),B*1.03,.25,.16); m.n("glock",t+2*b,hi(deg(S,d+k%5),80),2,.20*L,.18)
    if slug=="counting":               # D dorian, a brisk walk over the bridges: harp steps, low plucks, flute and horn
        b,B,nb=bars(104,4); S=sc(50,DOR); P=[0,0,6,0,3,3,6,4]; w=[0,4,7,4,9,7,4,2]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.09,p,4,.5,.8) for q,p in enumerate((38,45,50,54,57,62,66,74))]; m.n("horn",t,50,3,.35,.4); m.n("flute",t+.6,81,2.6,.3,.32)
                continue
            [m.n("cpizz",t+q*b,lo(deg(S,d+v),52),.5,.44*L,.72) for q,v in((0,0),(1,4),(2,2),(3,4))]
            [m.n("harp",t+j*b/2,hi(deg(S,d+w[j]),62),1,.34*L,.5) for j in range(8) if i>=1 or j%2==0]
            if i in(1,4,last-1,last) or (i==5 and k%4<2): M=((0,4,1),(1,5,.5),(1.5,4,.5),(2,2,1),(3,3,1)) if k%4==0 else ((0,4,2),(2,1,2)) if k%4==1 else ((0,2,1),(1,3,1),(2,4,1),(3,6,1)) if k%4==2 else ((0,7,3),); [m.n("flute",t+q*b,hi(deg(S,v),74),b*e*.95,.36*L,.36) for q,v,e in M]
            if i>=2 and k%2==0: m.n("horn",t,lo(deg(S,d+4),62),B*1.9,.28*L,.34)
            if i>=3: m.n("viola",t,hi(deg(S,d+2),57),B*1.02,.25*L,.30)
    if slug=="matrices":               # A flat lydian, seven in a bar: marimba grid that tilts; solo violin, low strings
        b,B,nb=bars(126,7); S=sc(56,LYD); P=[0,0,1,1,5,5,4,4]; g=[0,4,7,2,4,9,7]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b*.5,p,1,.5,.6) for q,p in enumerate((56,63,68,72,75,80))]; m.n("solo",t+3*b,87,3.5,.3,.3); m.n("bass",t+3*b,44,4,.4,.5); m.n("cello",t+3*b,51,4,.35,.45)
                continue
            q0=2 if i==5 else 0; [m.n("marimba",t+j*b,hi(deg(S,d+g[(j+q0*(k%3))%7]),60),.6,.36*L+.10*(j in(0,3)),.58) for j in range(7)]
            m.n("bass",t,lo(deg(S,d),46),B*.98,.34*L,.5)
            if i>=1: m.n("cello",t,lo(deg(S,d+4),58),B*1.02,.28*L,.36); m.n("viola",t+3*b,hi(deg(S,d+2),60),b*4,.26*L,.32)
            if i in(1,2,last-1,last) or k%4>1: m.n("solo",t,hi(deg(S,(4,3,6,5,2,4,3,1)[k%8]),70),B*.95,.34*L,.34)
            if i==4 and k%2==0: m.n("trem",t,hi(deg(S,0),62),B*1.9,.25*L,.26)
            if i==6: [m.n("clst",t+j*b,lo(deg(S,d),50),.3,.30*L,.35) for j in(0,2,3,5)]
    if slug=="calculus":               # E minor, a pulse that starts and runs: low plucks, marimba, strings that climb
        b,B,nb=bars(132,4); S=sc(52,MIN); P=[0,0,5,5,3,3,6,4]; w=[0,4,7,4,8,7,4,2]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("violins",t,p,4.2,.4,.3) for p in(64,71,76)]; m.n("cello",t,40+12,4,.45,.5); m.n("timp",t,40,2,.35,.4); [m.n("marimba",t+q*.12,p,1,.4,.5) for q,p in enumerate((52,59,64,67,71,76))]
                continue
            [m.n("bpizz",t+q*b,lo(deg(S,d),50),.5,.42*L,.75) for q in(0,1,2,3) if i>0 or q%2==0]
            if i>=1: [m.n("marimba",t+j*b/2,hi(deg(S,d+w[j]),60),.6,.30*L+.10*(j%4==0),.48) for j in range(8) if i!=4 or j%2==0]
            if i>=3: m.n("viola",t,hi(deg(S,d+2),58),B*1.03,.26*L,.34)
            if i in(1,5,last-1,last): m.n("violins",t,hi(deg(S,(4,5,7,9,7,9,10,11)[k%8]),70),B*1.03,.34*L,.32)
            if i>=2 and k%2==0: m.n("cello",t,lo(deg(S,d+4),56),B*2.02,.30*L,.42)
            if i==5 and k%4==0: m.n("timp",t,lo(deg(S,d),47),1.4,.35*L,.40)
    if slug=="looking":                # G mixolydian, slow walk through a museum: clarinet, warm piano, plucked cello
        b,B,nb=bars(76,3); S=sc(55,[0,2,4,5,7,9,10]); P=[0,4,6,3,0,1,3,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.08,p,5,.42,.8) for q,p in enumerate((43,50,59,62,69,74))]; m.n("clar",t+.6,79,3,.3,.32)
                continue
            m.n("piano",t,lo(deg(S,d),48),B,.38*L,.8); [m.n("piano",t+q*b,hi(deg(S,d+v),58),b*1.4,.28*L,.55) for q,v in((1,2),(1,4),(2,4),(2,8 if k%2 else 7))]
            if i>=1: m.n("cpizz",t+(2.5 if k%2 else 1.5)*b,lo(deg(S,d+4),55),.6,.34*L,.55)
            if i in(1,2,4,last): [m.n("clar",t+q*b,hi(deg(S,v),67),b*e*.98,.36*L,.40) for q,v,e in(((0,4,1.5),(1.5,5,.5),(2,7,1)) if k%4==0 else ((0,6,3),) if k%4==1 else ((0,3,1),(1,4,1),(2,2,1)) if k%4==2 else ((0,1,3),))]
            if i==5: m.n("bassoon",t,lo(deg(S,d),52),B*1.02,.30*L,.42); m.n("trem",t,hi(deg(S,d+2),60),B*1.02,.20*L,.24)
            if i>=3: m.n("viola",t,hi(deg(S,d+4),58),B*1.03,.22*L,.28)
    if slug=="bayes":                  # B flat minor, the deep: organ drones, horn calls across water, harp drops, bowed bass
        b,B,nb=bars(66,4); S=sc(46,MIN); P=[0,0,5,3,0,2,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: m.n("bass",t,34,5,.4,.5); m.n("organ",t,46,5,.3,.3); [m.n("harp",t+q*.16,p,4,.42,.7) for q,p in enumerate((46,53,58,61,65,72))]; m.n("horn",t+.5,65,3.4,.3,.34); continue
            m.n("bass",t,lo(deg(S,d),41),B*1.04,.36*L,.5); m.n("organ",t,lo(deg(S,d+4),58),B*1.04,.22*L,.18)
            [m.n("harp",t+q*b,hi(deg(S,d+v),v0),2,.34*L,.6) for q,v,v0 in((.5,0,58),(1.25,4,65),(2.75,2,70),(3.5,8,70))[:(2 if i<2 else 4)]]
            if i in(0,1,3,last) and k%2==0: m.n("horn",t+b,deg(S,4)+12,b*1.8,.36*L,.40); m.n("horn",t+3*b,deg(S,7)+(12 if deg(S,7)<58 else 0),b*2.6,.32*L,.36)
            if i>=3: m.n("cello",t,lo(deg(S,(4,5,7,6,4,3,2,1)[k%8]+7),60),B*1.03,.32*L,.44)
            if i in(4,5): [m.n("cpizz",t+j*b/2,lo(deg(S,d+(0,2,4,2,7,4,2,4)[j]),55),.4,.26*L,.42) for j in range(8)]
    if slug=="steps":                  # F major, a toy that counts: xylophone, bassoon, plucked strings, small flute
        b,B,nb=bars(116,4); S=sc(53,MAJ); P=[0,3,4,0,5,1,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz",t+q*b/2,p,.5,.45,.6) for q,p in enumerate((65,69,72,77))]; m.n("xylo",t+2*b,89,1,.4,.45); m.n("bassoon",t+2*b,41,2,.4,.5)
                continue
            [m.n("bassoon",t+q*b,lo(deg(S,d+v),50),b*.55,.38*L,.52) for q,v in((0,0),(2,4))]; [m.n("vpizz",t+q*b,hi(deg(S,d+v),62),.4,.32*L,.46) for q in(1,3) for v in(2,4)]
            if i>=1 and i!=6: [m.n("xylo",t+j*b/2,hi(deg(S,d+(0,2,4,7,4,2,4,2)[j]),74),.4,.24*L+.08*(j%4==0),.34) for j in range(8) if (j+k)%4!=3]
            if i in(2,4,5,last): [m.n("flute",t+q*b,hi(deg(S,v),76),b*e*.85,.34*L,.32) for q,v,e in(((0,4,.5),(.5,4,.5),(1,5,1),(2,4,1),(3,2,1)) if k%2==0 else ((0,1,1.5),(1.5,2,.5),(2,0,2)))]
            if i==6: m.n("clst",t,lo(deg(S,d),50),B*.4,.36*L,.40); m.n("trem",t,hi(deg(S,d+2),60),B*1.02,.24*L,.28)
            if i>=3 and k%4==3: m.n("glock",t+3*b,hi(deg(S,7),84),1.5,.20*L,.20)
    if slug=="ground":                 # C sharp dorian, a slow clock: glockenspiel ticks, solo violin, cello, wide piano
        b,B,nb=bars(60,5); S=sc(49,DOR); P=[0,3,6,4,0,5,3,6]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("piano",t+q*.1,p,5,.42,.8) for q,p in enumerate((37,49,56,61,63,68))]; m.n("solo",t+.4,80,3.6,.3,.32); m.n("glock",t+1.2,92,2,.25,.2); continue
            m.n("piano",t,lo(deg(S,d),44),B,.40*L,.85); m.n("piano",t+2*b,hi(deg(S,d+4),56),B*.6,.28*L,.55); m.n("piano",t+3*b,hi(deg(S,d+9),63),B*.5,.26*L,.5)
            if i>=1: [m.n("glock",t+q*b,hi(deg(S,d+(7 if q%2 else 4)),84),.8,.15*L,.15) for q in range(5) if i in(4,5) or q in(1,3)]
            if i!=2: m.n("cello",t,lo(deg(S,d+2),58),B*1.02,.30*L,.42)
            if i in(0,3,4,last-1,last): m.n("solo",t+b*(k%2),hi(deg(S,(4,6,5,3,7,6,4,2)[k%8]),68),B*.9,.36*L,.40)
            if i in(2,5): [m.n("cpizz",t+q*b,lo(deg(S,d+v),52),.5,.36*L,.55) for q,v in((0,0),(1,4),(2.5,2),(4,4))]
            if i>=4: m.n("viola",t,hi(deg(S,d+4),56),B*1.02,.22*L,.28)
    if slug=="shapes":                 # A major, 7 beats: falling glockenspiel and pizzicato like balls on pins, warm horns below
        b,B,nb=bars(132,7); S=sc(57,MAJ); P=[0,3,5,4,0,2,3,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("glock",t+q*b*.5,p,2,.35,.24) for q,p in enumerate((93,88,85,81))]; m.n("horn",t+2*b,57,4,.35,.4); m.n("horn",t+2*b,64,4,.3,.36); m.n("bass",t+2*b,33,4,.4,.5)
                continue
            [m.n("vpizz" if q%2 else "cpizz",t+q*b,(hi(deg(S,d+(0,4,2,5,1,4,2)[q]),60) if q%2 else lo(deg(S,d+(0,0,4,0,2,0,4)[q]),55)),.4,.34*L+.08*(q in(0,3,5)),.52) for q in range(7)]
            if i>=1: w=(9,7,8,5,6,4,2) if k%2==0 else (11,9,7,8,6,5,4); [m.n("glock",t+(q+.5)*b,hi(deg(S,d+w[q]),76),.8,.15*L,.13) for q in range(7) if i in(1,2,last) or (q+k)%3]
            if i in(1,3,5,last-1,last): m.n("horn",t,lo(deg(S,d+4),62),B*1.02,.28*L,.34)
            if i>=3: m.n("viola",t,hi(deg(S,d+2),58),B*1.02,.24*L,.30)
            if i in(4,6,last) : [m.n("flute",t+q*b,hi(deg(S,v),74),b*e*.92,.30*L,.28) for q,v,e in((0,(4,5,7,6)[k%4],3),(3,(2,3,4,3)[k%4],4))]
    if slug=="downhill":               # D minor, 9/8, slow and wide: low clarinet steps down, tremolo as fog, oboe, piano drops
        b,B,nb=bars(96,9); b_=b; S=sc(50,MIN); P=[0,5,3,6,0,2,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("piano",t+q*.14,p,5,.42,.75) for q,p in enumerate((38,45,53,57,62,69))]; m.n("oboe",t+.8,74,3.4,.28,.3); m.n("trem",t,62,4,.2,.2); continue
            m.n("bass",t,lo(deg(S,d),43),B*1.02,.34*L,.5); m.n("trem",t,hi(deg(S,d+4),57),B*1.03,.18*L,.22)
            [m.n("clar",t+q*b,hi(deg(S,d+7-q//3*2-(q%3)),55),b*.95,.30*L,.36) for q in range(9) if i>=1 and (q%3!=2 or k%2)]
            [m.n("piano",t+q*b,hi(deg(S,d+v),67),b*3,.26*L,.55) for q,v in((0,9),(4,7),(7,8))]
            if i in(0,3,6,last-1,last): m.n("oboe",t+3*b,hi(deg(S,(4,7,5,3,4,2,3,1)[k%8]),70),b*5.6,.32*L,.36)
            if i>=4: m.n("cello",t,lo(deg(S,d+2),57),B*1.02,.30*L,.42)
            if i==4: [m.n("timp",t+q*b,38 if q else 45,1,.34*L,.36) for q in(0,3,6)]
    if slug=="science":                # G minor, a slow waltz by lamplight: organ, solo cello, plucked harp, two violins
        b,B,nb=bars(72,3); S=sc(55,MIN); P=[0,0,3,3,5,2,6,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: m.n("organ",t,43,6,.26,.3); m.n("organ",t,58,6,.2,.22); m.n("solo",t+.3,67,5,.34,.36); [m.n("harp",t+q*.2,p,4,.42,.6) for q,p in enumerate((43,50,58,62,67,74))]
                continue
            m.n("cpizz",t,lo(deg(S,d),48),.8,.42*L,.6); [m.n("harp",t+q*b,hi(deg(S,d+v),60),1.2,.28*L,.46) for q in(1,2) for v in(2,4)]
            if i!=1 and k%2==0: m.n("organ",t,lo(deg(S,d+2),60),2*B,.16*L,.16)
            if i in(0,1,2,4,last-1,last): [m.n("cello",t+q*b,lo(deg(S,v)+0,67),b*e*.98,.40*L,.48) for q,v,e in(((0,4,2),(2,3,1)),((0,2,3),),((0,3,2),(2,5,1)),((0,4,3),))[k%4]]
            if i>=3: m.n("solo",t,hi(deg(S,(7,6,5,4,4,3,2,1)[k%8]),67),B*1.0,.26*L,.30)
            if i in(5,6): m.n("violins",t,hi(deg(S,d+4),62),B*1.03,.24*L,.28)
    if slug=="doubt":                  # E dorian, a curious walk: bassoon and clarinet in turns, brushed xylophone, muted plucks
        b,B,nb=bars(92,4); S=sc(52,DOR); P=[0,3,0,6,2,3,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("bpizz",t+q*b,p,.6,.5,.7) for q,p in enumerate((40,47,52))]; m.n("bassoon",t+3*b,40,3,.36,.45); m.n("clar",t+3*b,67,3,.3,.34)
                continue
            [m.n("bpizz",t+q*b,lo(deg(S,d+v),50),.5,.42*L,.66) for q,v in((0,0),(1.5,4),(2.5,2))]
            if k%2==0 or i in(1,last): [m.n("bassoon",t+q*b,lo(deg(S,v),59),b*e*.8,.36*L,.44) for q,v,e in((0,4,1),(1,5,.5),(1.5,4,.5),(2,2,1),(3,0,1))]
            else: [m.n("clar",t+q*b,hi(deg(S,v),62),b*e*.8,.34*L,.38) for q,v,e in((.5,7,.5),(1,6,1),(2,4,.5),(2.5,5,.5),(3,4,1))]
            if i>=3: [m.n("xylo",t+(q+.5)*b,hi(deg(S,d+(4,2,7,4)[q]),72),.3,.18*L,.24) for q in range(4)]
            if i in(4,5): m.n("trem",t,hi(deg(S,d+2),60),B*1.02,.20*L,.22); m.n("clst",t+b*2,lo(deg(S,d),48),b*.6,.30*L,.36)
            if i in(6,last-1): m.n("viola",t,hi(deg(S,d+4),58),B*1.02,.26*L,.32); m.n("cello",t,lo(deg(S,d+2),56),B*1.02,.26*L,.36)
    if slug=="project":                # C major with a Lydian fourth, early morning: soft piano, marimba like hands at work, flute
        b,B,nb=bars(84,4); S=sc(48,LYD); P=[0,1,5,4,0,3,1,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.12,p,6,.42,.8) for q,p in enumerate((36,43,55,59,64,66,71))]; m.n("flute",t+1.2,79,3.4,.28,.3)
                continue
            m.n("piano",t,lo(deg(S,d),44),B,.36*L,.75); [m.n("piano",t+q*b,hi(deg(S,d+v),60),b*1.6,.26*L,.5) for q,v in((1,4),(1.5,6),(2.5,8),(3,9))]
            if i>=2 and i!=5: [m.n("marimba",t+j*b/4,hi(deg(S,d+(0,4,7,4)[j%4]+(2 if j%8>3 else 0)),60),.3,(.26 if j%4==0 else .15)*L,.38) for j in range(16) if j%4!=3 or k%2]
            if i in(0,1,4,last-1,last): [m.n("flute",t+q*b,hi(deg(S,v),72),b*e*.92,.32*L,.34) for q,v,e in(((0,4,2),(2,5,1),(3,7,1)),((0,8,3),),((0,6,2),(2,4,2)),((0,3,1),(1,2,3)))[k%4]]
            if i in(3,6): m.n("cello",t,lo(deg(S,(4,3,2,4)[k%4]),58),B*1.02,.32*L,.42)
            if i==5: m.n("bass",t,lo(deg(S,d),40),B*1.02,.38*L,.5); m.n("trem",t,hi(deg(S,d+4),58),B*1.02,.18*L,.22)
    if slug=="bell":                   # E flat major, a village evening in four: a glockenspiel far away, warm horn, violas, harp in open fifths
        b,B,nb=bars(63,4); S=sc(51,MAJ); P=[0,4,5,3,0,2,3,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.16,p,5,.44,.7) for q,p in enumerate((39,46,51,58,63,67,75))]; m.n("horn",t+.6,55,4,.28,.34); m.n("glock",t+2.4,87,2,.24,.3)
                continue
            [m.n("harp",t+q*b,lo(deg(S,d),50) if q==0 else hi(deg(S,d+v),58),b*2,(.40 if q==0 else .26)*L,.62) for q,v in((0,0),(1,4),(2,7),(3,4))]
            m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.24*L,.30)
            if i in(0,1,3,last-1,last): [m.n("horn",t+q*b,lo(deg(S,v)+12,68),b*e*.95,.34*L,.42) for q,v,e in(((0,4,3),(3,5,1)),((0,4,2),(2,2,2)),((0,5,3),(3,4,1)),((0,3,4),))[k%4]]
            if i>=2 and k%2: [m.n("glock",t+(q+.5)*b,hi(deg(S,d+v),82),.8,.20*L,.26) for q,v in((0,4),(1,2),(2.5,7))]
            if i in(2,4,6): [m.n("vpizz",t+q*b/2,hi(deg(S,d+(0,2,4,2,7,4,2,4)[q]),62),.4,.24*L,.36) for q in range(8) if (q+k)%3]
            if i in(5,6): m.n("cello",t,lo(deg(S,(0,4,3,2)[k%4]),58),B*1.02,.30*L,.42)
    if slug=="hypothesis":             # D major with a flat seventh, trotting two in a bar: hoofs on low drum and xylophone, bassoon, clarinet, oboe
        b,B,nb=bars(104,4); S=sc(50,[0,2,4,5,7,9,10]); P=[0,0,3,0,6,3,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("xylo",t+q*b,62,.3,.4-.04*q,.5) for q in range(4)]; m.n("bassoon",t+4*b,38,3,.36,.45); m.n("oboe",t+4*b,66,3,.26,.3)
                continue
            [m.n("xylo",t+q*b,(62,57,62,57,62)[j],.25,(.26,.18,.26,.18,.14)[j]*L,.30) for j,q in enumerate((0,.66,2,2.66,3.5))]
            [m.n("cpizz",t+q*b,lo(deg(S,d+v),50),.6,.40*L,.62) for q,v in((0,0),(2,4))]
            if i in(0,1,4,last): [m.n("bassoon",t+q*b,lo(deg(S,v),60),b*e*.85,.36*L,.44) for q,v,e in(((0,0,1),(1,2,1),(2,4,1.5),(3.5,5,.5)),((0,4,2),(2,2,2)),((0,3,1),(1,5,1),(2,4,1.5),(3.5,2,.5)),((0,1,2),(2,0,2)))[k%4]]
            if i in(2,3,5): [m.n("clar",t+q*b,hi(deg(S,v),62),b*e*.85,.30*L,.34) for q,v,e in(((0,7,1.5),(1.5,6,.5),(2,4,2)),((1,5,1),(2,4,1),(3,2,1)))[k%2]]
            if i in(5,6,last-1): m.n("oboe",t,hi(deg(S,(4,5,6,4)[k%4]),68),B*.98,.26*L,.30); m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.22*L,.28)
            if i>=5 and k%2==0: m.n("timp",t,38 if d in(0,3) else 45,1.2,.30*L,.34)
    if slug=="cleaning":               # B minor, six quick steps: a clean room. piano staccato, marimba, high violins without weight, low plucks
        b,B,nb=bars(126,6); S=sc(47,MIN); P=[0,5,3,4,0,2,5,6]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("piano",t+q*.1,p,5,.42,.72) for q,p in enumerate((35,47,54,61,62,66))]; m.n("glock",t+1.6,90,2,.2,.24); continue
            [m.n("piano",t+q*b,hi(deg(S,d+v),59),b*.5,(.34 if q==0 else .22)*L,.42) for q,v in((0,0),(1,4),(2,7),(3,2),(4,4),(5,9 if k%2 else 7)) if not(q==5 and k%4==3)]
            m.n("bpizz",t,lo(deg(S,d),48),.8,.44*L,.7); k%2 and m.n("bpizz",t+4*b,lo(deg(S,d+4),48),.6,.32*L,.55)
            if i in(0,1,3,5,last-1,last): k%2==0 and m.n("violins",t,hi(deg(S,(4,6,5,4)[k//2%4]),74),2*B*.98,.22*L,.26)
            if i>=2: [m.n("marimba",t+(q+.5)*b,hi(deg(S,d+v),55),.3,.20*L,.32) for q,v in((0,4),(2,2),(3,7),(4,4))]
            if i in(4,5,last-1): k%2==0 and m.n("cello",t,lo(deg(S,(2,1,0,4)[k//2%4]),57),2*B*.98,.32*L,.44)
            if i==4 and k%4==0: m.n("bassoon",t+3*b,lo(deg(S,d+2),55),3*b,.28*L,.34)
    if slug=="ideas":                  # C dorian, a wide sea in twelve eighths: rolling low strings, horn and flute answer each other over timpani swells
        b,B,nb=bars(54,4); S=sc(48,DOR); P=[0,3,6,0,2,3,4,0]; e3=b/3
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: m.n("bass",t,36,6,.36,.5); m.n("cello",t,55,6,.30,.42); m.n("viola",t,64,6,.26,.36); m.n("flute",t+1.2,79,3.8,.26,.3); m.n("roll",t,36,3,.2,.22)
                continue
            m.n("bass",t,lo(deg(S,d),43),B*1.02,.34*L,.48); [m.n("harp",t+j*e3,hi(deg(S,d+(0,4,7,9,7,4)[j%6]),48),e3*3,(.32 if j%3==0 else .20)*L,.46) for j in range(12)]
            if i in(0,1,3,5,last): [m.n("horn",t+q*b,lo(deg(S,v),67)+0,b*e*.95,.34*L,.42) for q,v,e in(((0,4,1),(1,7,3)),((0,6,2),(2,4,2)),((0,5,1),(1,4,3)),((0,2,2),(2,4,2)))[k%4]]
            if i in(2,4,6,last-1): [m.n("flute",t+q*b,hi(deg(S,v),72),b*e*.95,.30*L,.34) for q,v,e in(((.67,4,.33),(1,7,2),(3,6,1)),((0,5,3),(3,4,1)))[k%2]]
            if i>=4: m.n("violins",t,hi(deg(S,d+4),60),B*1.03,.22*L,.26); m.n("cello",t,lo(deg(S,d+2),56),B*1.03,.26*L,.36)
            if i in(1,4,5) and k%2==0: m.n("roll",t+2*b,36 if d in(0,3) else 43,2*b,.20*L,.22)
    if slug=="once":                   # A flat major, an office waltz that trips over itself until it finds its step: clarinet, vibrant plucks, piano, solo violin
        b,B,nb=bars(138,3); S=sc(56,MAJ); P=[0,0,3,3,4,4,0,5]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); trip=i in(2,3,4)
            if k>=nb-3:
                if k==nb-3: m.n("cpizz",t,44,.8,.5,.7); [m.n("vpizz",t+q*b,p,.6,.4,.5) for q,p in((1,63),(2,68))]; [m.n("piano",t+B+q*.09,p,4,.4,.66) for q,p in enumerate((44,51,60,63,68,72))]; m.n("clar",t+B,75,3,.24,.3)
                continue
            m.n("cpizz",t,lo(deg(S,d),50),.7,.44*L,.66); [m.n("vpizz",t+(q+(.5 if trip and k%4==3 else 0))*b,hi(deg(S,d+v),60),.4,.26*L,.40) for q in(1,2) for v in(2,4)]
            if i in(0,1,3,5,last-1,last): [m.n("clar",t+q*b,hi(deg(S,v),63),b*e*.9,.32*L,.38) for q,v,e in(((0,4,2),(2,5,1)),((0,7,3),),((0,6,1),(1,5,1),(2,3,1)),((0,4,3),),((0,1,2),(2,3,1)),((0,6,2),(2,5,1)),((0,4,3),),())[k%8]]
            if i in(2,4,6): [m.n("piano",t+q*b,hi(deg(S,d+v),70),b,.24*L,.42) for q,v in((0,4),(1,2),(2,0)) if (k+q)%4]
            if i>=5 and k%2==0: m.n("solo",t,hi(deg(S,(7,6,5,4)[k//2%4]),68),2*B*.98,.26*L,.30)
            if i>=5: m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.18*L,.24)
    if slug=="sample":                 # B flat major, a brass-coloured march on tiptoe: low plucks in two, horn and bassoon in thirds, timpani, xylophone counting ballots
        b,B,nb=bars(112,4); S=sc(46,MAJ); P=[0,4,0,3,5,1,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("bpizz",t+q*b,p,.6,.46,.66) for q,p in enumerate((41,43,45))]; m.n("horn",t+3*b,58,4,.32,.40); m.n("bassoon",t+3*b,46,4,.32,.42); m.n("harp",t+3*b,70,3,.3,.5)
                continue
            [m.n("bpizz",t+q*b,lo(deg(S,d+v),48),.6,.42*L,.64) for q,v in((0,0),(2,4))]; [m.n("vpizz",t+q*b,hi(deg(S,d+v),60),.35,.22*L,.34) for q in(1,3) for v in(2,4)]
            if i in(0,1,3,last-1,last): [(m.n("horn",t+q*b,lo(deg(S,v),68)+0,b*e*.9,.32*L,.40),m.n("bassoon",t+q*b,lo(deg(S,v-2),58),b*e*.9,.26*L,.34)) for q,v,e in(((0,4,1.5),(1.5,5,.5),(2,7,2)),((0,6,1),(1,5,1),(2,4,2)),((0,5,1.5),(1.5,4,.5),(2,2,2)),((0,3,2),(2,4,2)))[k%4]]
            if i in(3,6): [m.n("xylo",t+j*b/4,hi(deg(S,d+(0,2,4,2)[j%4]),70),.18,(.18 if j%4 else .28)*L,.26) for j in range(16) if (j*7+k)%5]
            if i in(4,5,7): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.24*L,.30); m.n("clar",t+b*(k%2),hi(deg(S,(7,6,4,5)[k%4]),65),2.4*b,.28*L,.32)
            if k%4==0 and i>=1: m.n("timp",t,46 if d in(0,3) else 41,1.4,.30*L,.32)
    if slug=="watching":               # F minor, a hospital corridor at night, slow four: solo cello, piano in low open chords, muted tremolo, an oboe that asks
        b,B,nb=bars(56,4); S=sc(53,MIN); P=[0,5,3,4,0,2,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("piano",t+q*.14,p,6,.42,.8) for q,p in enumerate((41,48,56,60,65))]; m.n("cello",t+.3,53,4,.3,.4); continue
            m.n("piano",t,lo(deg(S,d),44),B*1.1,.40*L,.8); m.n("piano",t+.03,hi(deg(S,d+4),50),B,.26*L,.66); m.n("piano",t+2*b,hi(deg(S,d+2),58),2*b,.22*L,.52)
            if i!=1: m.n("trem",t,hi(deg(S,d+2),58),B*1.03,.17*L,.20)
            if i in(0,1,3,5,last-1,last): [m.n("cello",t+q*b,lo(deg(S,v),66),b*e*1.0,.42*L,.50) for q,v,e in(((0,4,2.5),(2.5,3,.5),(3,2,1)),((0,2,3),(3,1,1)),((0,5,2),(2,4,2)),((0,3,1),(1,4,3)))[k%4]]
            if i in(2,4,6): [m.n("oboe",t+q*b,hi(deg(S,v),66),b*e*.95,.28*L,.32) for q,v,e in(((1,4,1),(2,7,2)),((1,6,1),(2,5,.5),(2.5,4,1.5)))[k%2]]
            if i==5: [m.n("harp",t+(q+.5)*b,hi(deg(S,d+q*2),60),1.2,.22*L,.42) for q in range(4)]
    if slug=="leaks":                  # C sharp minor, a cold machine in five: marimba and piano ostinato, glassy violins, clarinet stumbles, low bowed bass
        b,B,nb=bars(132,5); S=sc(49,MIN); P=[0,0,5,5,3,3,6,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,hi(deg(S,q),61),.4,.34-.03*q,.44) for q in range(7)]; m.n("bass",t+4*b,37,4,.34,.46); m.n("violins",t+4*b,80,4,.2,.22)
                continue
            [m.n("marimba",t+j*b/2,hi(deg(S,d+(0,4,2,7,4,0,4,2,6,4)[j]),56),.3,(.32 if j in(0,6) else .18)*L,.40) for j in range(10) if not(j==9 and k%2)]
            m.n("bpizz",t,lo(deg(S,d),48),.8,.42*L,.66); m.n("bpizz",t+3*b,lo(deg(S,d+4),50),.6,.30*L,.5)
            if i in(0,1,2,4,last) and k%2==0: m.n("violins",t,hi(deg(S,(4,2,7,6)[k//2%4]),76),2*B*.98,.20*L,.22)
            if i in(3,6): [m.n("clar",t+q*b,hi(deg(S,v),62),b*e*.8,.30*L,.34) for q,v,e in(((0,7,1),(1.5,6,.5),(2,4,1),(3.5,5,1.5)),((1,4,1),(2.5,2,.5),(3,0,2)))[k%2]]
            if i in(1,5,last-1): m.n("bass",t,lo(deg(S,d),40),B*1.02,.32*L,.44); m.n("glock",t+2*b,hi(deg(S,d+4),84),.8,.14*L,.18)
            if i==6: [m.n("piano",t+j*b,hi(deg(S,d+v),68),.5,.22*L,.38) for j,v in enumerate((0,2,4,7,4))]
    if slug=="charts":                 # G flat major, still water in six: harp ripples in wide arcs, flute and solo violin in canon, soft horn pedal
        b,B,nb=bars(76,3); S=sc(54,MAJ); P=[0,2,5,3,0,1,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.13,p,5,.42,.66) for q,p in enumerate((42,49,54,61,66,70,78,82))]; m.n("solo",t+1.0,73,4,.26,.32)
                continue
            [m.n("harp",t+j*b/2,(lo(deg(S,d),50) if j==0 else hi(deg(S,d+(0,4,7,9,11,7)[j]),50)),b*2.2,(.36 if j==0 else .22)*L,.52) for j in range(6)]
            if k%2==0: m.n("horn",t,lo(deg(S,d)+12,61),2*B*.98,.20*L,.26)
            A=(4,5,7,4,2,3,1,2)[k%8]
            if i in(0,1,3,5,last-1,last): m.n("flute",t,hi(deg(S,A),72),2*b*.95,.30*L,.34); m.n("flute",t+2*b,hi(deg(S,A-1),72),b*.9,.24*L,.28)
            if i in(1,4,6,last-1,last): m.n("solo",t+1.5*b,hi(deg(S,A-2),66),2.6*b,.26*L,.32)
            if i in(2,4): [m.n("cpizz",t+q*b,lo(deg(S,d+v),54),.6,.32*L,.52) for q,v in((0,0),(1,4),(2,2))]
            if i in(5,6): m.n("viola",t,hi(deg(S,d+2),56),B*1.03,.22*L,.28)
    if slug=="optimum":                # D major, a market in the morning, dancing in eight as three, three, two: plucks, bassoon, oboe, tambour of low cello, bright piano
        b,B,nb=bars(148,4); S=sc(50,MAJ); P=[0,3,4,0,5,3,1,4]; G_=(0,1.5,3)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("cpizz",t+q*b,p,.6,.46,.66) for q,p in zip(G_,(38,45,50))]; [m.n("piano",t+B+q*.08,p,4,.42,.7) for q,p in enumerate((38,45,54,57,62,66,74))]; m.n("oboe",t+B,78,3,.24,.28)
                continue
            [m.n("cpizz",t+q*b,lo(deg(S,d+v),52),.6,.42*L,.62) for q,v in zip(G_,(0,4,2))]; [m.n("vpizz",t+(q+.5)*b,hi(deg(S,d+v),62),.3,.20*L,.32) for q,v in((0,4),(2,2),(3,4)) if (k+q)%3]
            if i in(0,1,2,last-1,last): [m.n("oboe",t+q*b,hi(deg(S,v),66),b*e*.85,.30*L,.34) for q,v,e in(((0,4,1.5),(1.5,5,1.5),(3,7,1)),((0,6,1.5),(1.5,4,2.5)),((0,3,1.5),(1.5,4,1.5),(3,5,1)),((0,2,3),))[k%4]]
            if i in(3,5): [m.n("bassoon",t+q*b,lo(deg(S,v),59),b*e*.8,.34*L,.42) for q,v,e in(((0,0,1.5),(1.5,2,1.5),(3,4,1)),((0,5,1.5),(1.5,4,2)))[k%2]]
            if i in(4,6): [m.n("piano",t+q*b,hi(deg(S,d+v),64),b*1.2,.26*L,.44) for q,v in((0,0),(1,4),(1.5,7),(3,9))]
            if i>=5: k%2==0 and m.n("cello",t,lo(deg(S,(4,2,5,4)[k//2%4]),58),2*B*.98,.28*L,.38)
            if i==4 and k%2==0: m.n("clst",t,lo(deg(S,d),48),.8,.26*L,.34)
    if slug=="chance":                 # B flat major, a polite waltz at tea time: pizzicato, clarinet with small slips, glockenspiel like porcelain
        b,B,nb=bars(126,3); S=sc(58,MAJ); P=[0,5,1,4,0,3,1,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("vpizz",t+q*b,p,.6,.34,.6) for q,p in((0,58),(1,65),(2,70))]; m.n("cpizz",t+B,46,1,.46,.7); m.n("clar",t+B,65,4,.28,.34); m.n("glock",t+B+.5,89,2,.24,.3)
                continue
            m.n("cpizz",t,lo(deg(S,d)-12,50),.6,.44*L,.66); [m.n("vpizz",t+q*b,hi(deg(S,d+v)-12,58),.35,.24*L,.36) for q in(1,2) for v in(2,4)]
            if i in(0,1,2,4,last-1,last): [m.n("clar",t+q*b,hi(deg(S,v),64),b*e*.88,.32*L,.36) for q,v,e in(((0,4,2),(2,5,1)),((0,7,1),(1,6,1),(2,5,1)),((0,3,1.5),(1.5,4,.5),(2,3,1)),((0,2,3),))[k%4]]
            if i in(3,5,6): [m.n("oboe",t+q*b,hi(deg(S,v),66),b*e*.85,.26*L,.30) for q,v,e in(((0,2,1),(1,4,2)),((0,3,2.5),))[k%2]]
            if k%2 and i!=5: m.n("glock",t+(1.5 if k%4==1 else 2.5)*b,hi(deg(S,d+4),86),.7,.17*L,.24)
            if i in(5,6) and k%2==0: m.n("viola",t,hi(deg(S,d+2)-12,53),2*B*.98,.22*L,.28)
    if slug=="envelope":               # C minor to E flat, a ward at night in four: soft piano chords off the beat, solo cello, far horn, a ticking low pizzicato
        b,B,nb=bars(69,4); S=sc(48,MIN); P=[0,5,2,6,3,0,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.10,p,6,.40,.7) for q,p in enumerate((39,46,51,55,58,63,70))]; m.n("cello",t+.4,58,4.5,.30,.38)
                continue
            [m.n("bpizz",t+q*b,lo(deg(S,d if q%2==0 else d+4)-12,46),.6,(.40 if q==0 else .22)*L,.52) for q in range(4)]
            [m.n("piano",t+(q+.5)*b,hi(deg(S,d+v),56),b*1.4,.22*L,.38) for q in((0,2) if k%2 else (1,3)) for v in(0,2,4)]
            if i in(0,1,3,6,last-1,last): [m.n("cello",t+q*b,hi(deg(S,v),52),b*e,.40*L,.46) for q,v,e in(((0,4,3),(3,5,1)),((0,7,2),(2,6,2)),((0,2,1.5),(1.5,3,.5),(2,4,2)),((0,1,4),))[k%4]]
            if i in(2,4,5) and k%2==0: m.n("horn",t,hi(deg(S,d+4),51),2*B*.96,.24*L,.30)
            if i>=5: m.n("violins",t,hi(deg(S,(7,5,4,6)[k%4]),72),B*1.02,.18*L,.22)
    if slug=="workbench":              # A mixolydian, a clean machine in four with a skipping bass: marimba, bass pizzicato, bassoon and flute in short answers
        b,B,nb=bars(112,4); S=sc(57,[0,2,4,5,7,9,10]); P=[0,0,6,3,0,4,6,3]; F_=(0,4,7,4,2,4,9,7)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); bad=i==0
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,hi(deg(S,q*2),57),.5,.36,.5) for q in range(5)]; m.n("bpizz",t+3*b,33,2,.5,.7); m.n("flute",t+3*b,73,3,.26,.3); m.n("piano",t+3*b,57,4,.34,.5)
                continue
            [m.n("marimba",t+j*b/2,hi(deg(S,d+F_[j]),57),.35,(.30 if j in(0,3,6) else .17)*L,.42) for j in range(8) if not((bad and (j+k)%5==2) or (j==5 and k%2))]
            [m.n("bpizz",t+q*b,lo(deg(S,d+v)-12,47),.6,.42*L,.6) for q,v in(((0,0),(1.5,4),(2.5,0)) if k%2 else ((0,0),(1.5,0),(3,4)))]
            if i in(1,3,5,last-1): [m.n("bassoon",t+q*b,lo(deg(S,v)-12,58),b*e*.7,.34*L,.42) for q,v,e in(((0,4,1),(1,5,1),(2,4,1.5)),((.5,2,.5),(1,4,1),(2.5,7,1)))[k%2]]
            if i in(1,2,4,6,last): [m.n("flute",t+q*b,hi(deg(S,v),72),b*e*.8,.26*L,.32) for q,v,e in(((2,4,.5),(2.5,5,.5),(3,7,1)),((0,6,1.5),(2,4,1)))[k%2]]
            if i in(5,6) and k%2==0: m.n("viola",t,hi(deg(S,d+2),57),2*B*.98,.20*L,.26)
            if i==4 and k%2: m.n("xylo",t+3*b,hi(deg(S,d+4),80),.3,.16*L,.26)
    if slug=="examples":               # E dorian, a farmyard morning in six eight: oboe call, harp, low strings; from the turn on the ground grows darker
        b,B,nb=bars(156,6); S=sc(52,DOR); P=[0,3,0,6,0,3,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); dark=i in(2,last-2)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*.15,p,5,.42,.62) for q,p in enumerate((40,47,52,59,64,66,71))]; m.n("oboe",t+1.0,71,3.6,.26,.3)
                continue
            if not dark: [m.n("harp",t+j*b,(lo(deg(S,d),52) if j==0 else hi(deg(S,d+(0,4,7,9,7,4)[j]),52)),b*2,(.38 if j in(0,3) else .22)*L,.54) for j in range(6)]
            else: m.n("bass",t,lo(deg(S,d)-12,42),B*1.02,.40*L,.5); m.n("trem",t,hi(deg(S,d+2),59),B*1.02,.18*L,.22); k%2==0 and m.n("timp",t,40,1.5,.30*L,.36)
            if i in(0,1,4,last-1,last): [m.n("oboe",t+q*b,hi(deg(S,v),68),b*e*.9,.34*L,.38) for q,v,e in(((0,4,2),(2,5,1),(3,7,3)),((0,6,3),(3,4,3)),((0,3,1),(1,4,2),(3,2,3)),((0,4,5),))[k%4]]
            if i in(3,5,6): [m.n("clar",t+q*b,hi(deg(S,v),60),b*e*.9,.28*L,.34) for q,v,e in(((0,2,3),(3,4,2)),((0,5,2),(2,4,4)))[k%2]]
            if i>=5 and not dark: m.n("cello",t,lo(deg(S,(4,3,4,6)[k%4]),60),B*1.02,.28*L,.38)
    if slug=="surprise":               # F major, the rhythm is the word DATA in dots and dashes: xylophone and violins pizzicato, warm cellos, piano, horn
        b,B,nb=bars(104,4); S=sc(53,MAJ); P=[0,2,5,3,0,4,3,4]; u=b/4; sg_=[(0,3),(4,1),(6,1)],[(0,1),(2,3)],[(0,3)],[(0,1),(2,3)]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); w=sg_[k%4]
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.09,p,5,.42,.68) for q,p in enumerate((41,48,53,57,60,65,69))]; m.n("xylo",t+2.2,77,.3,.24,.36); m.n("horn",t+.5,60,4,.24,.3)
                continue
            for rep,g in((0,.30),(8,.18)):
                for x_,l_ in w: m.n("xylo",t+(rep+x_)*u,hi(deg(S,d+4),70),.25,g*L,.38); l_==3 and m.n("vpizz",t+(rep+x_)*u,hi(deg(S,d+2),60),.5,g*.9*L,.42)
            m.n("cello",t,lo(deg(S,d),53),B*1.02,.32*L,.42); m.n("piano",t,lo(deg(S,d)-12,48),B,.32*L,.6); [m.n("piano",t+q*b,hi(deg(S,d+v),60),b*1.5,.20*L,.36) for q,v in((1.5,4),(2.5,7),(3.5,2))]
            if i in(0,1,3,last-1,last): [m.n("horn",t+q*b,hi(deg(S,v),53),b*e*.94,.30*L,.36) for q,v,e in(((0,4,3),(3,5,1)),((0,2,4),),((0,5,2),(2,4,2)),((0,3,4),))[k%4]]
            if i in(2,4,5,6) and k%2==0: m.n("flute",t+2*b,hi(deg(S,d+7),74),2*b,.20*L,.28); m.n("viola",t,hi(deg(S,d+2),55),2*B*.98,.20*L,.26)
    if slug=="likelihood":             # B flat mixolydian, a rowing boat before sunrise in slow six: harp strokes like oars, horn, low clarinet, glockenspiel drops
        b,B,nb=bars(92,6); S=sc(46,[0,2,4,5,7,9,10]); P=[0,6,3,0,4,3,6,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-1: [m.n("harp",t+q*.16,p,5,.42,.62) for q,p in enumerate((34,41,46,53,58,62,65,70))]; m.n("horn",t+.7,53,4,.26,.32); continue
            [m.n("harp",t+q*b,p,b*3,v*L,.55) for q,p,v in((0,lo(deg(S,d),48),.44),(1,hi(deg(S,d+4),50),.26),(2,hi(deg(S,d+7),55),.30),(3,lo(deg(S,d+4),50),.36),(4,hi(deg(S,d+9),58),.24))]
            m.n("cello",t,lo(deg(S,d),50),B*1.02,.26*L,.36)
            if i in(0,1,3,last-1,last): [m.n("horn",t+q*b,hi(deg(S,v),53),b*e*.95,.32*L,.38) for q,v,e in(((0,4,4),(4,5,2)),((0,7,3),(3,6,3)),((0,4,2),(2,3,4)),((0,2,6),))[k%4]]
            if i in(2,4,6): [m.n("clar",t+q*b,hi(deg(S,v),55),b*e*.92,.28*L,.34) for q,v,e in(((0,4,3),(3,2,3)),((1,5,2),(3,3,3)))[k%2]]
            if i in(1,4,5,last): m.n("glock",t+(3.5 if k%2 else 5)*b,hi(deg(S,d+(4 if k%2 else 7)),82),1.2,.15*L,.22)
    if slug=="counterfactual":         # G minor against G major, a night train in four: muted low plucks as wheels, violins far away, each phrase answered in the other mode
        b,B,nb=bars(118,4); Sm,Sj=sc(43,MIN),sc(43,MAJ); P=[0,0,3,3,5,5,4,4]
        for k in range(nb):
            t=k*B; i=sec(t); L=lvl(t); S=Sj if (k//4)%2 else Sm; d=P[k%8]
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.08,p,6,.40,.66) for q,p in enumerate((31,43,50,55,62,67))]; m.n("solo",t+.6,59,2.2,.26,.3); m.n("solo",t+2.8,58,3,.24,.28)
                continue
            [m.n("bpizz" if q in(0,4) else "cpizz",t+q*b/2,lo(deg(S,d+(0 if q%4<2 else 4)),50),.3,(.42 if q in(0,4) else .22)*L,.5) for q in(0,1,3,4,5,7)]
            if k%2==0: m.n("piano",t,hi(deg(S,d),48),2*B,.26*L,.44); m.n("piano",t+b*1.5,hi(deg(S,d+2),58),B,.22*L,.4); m.n("piano",t+b*3,hi(deg(S,d+4),58),B,.20*L,.4)
            if i in(0,1,3,6,last-1,last): [m.n("solo",t+q*b,hi(deg(S,v),60),b*e*.95,.32*L,.36) for q,v,e in(((0,4,3),(3,5,1)),((0,4,2),(2,2,2)),((0,7,3),(3,6,1)),((0,4,4),))[k%4]]
            if i in(2,4,5): k%2==0 and m.n("oboe",t,hi(deg(S,d+4),62),2*B*.9,.24*L,.28); m.n("viola",t,hi(deg(S,d+2),53),B*1.02,.20*L,.26)
            if i>=5 and k%4==0: m.n("timp",t,43,1.6,.28*L,.34)
    if slug=="testing":                # B minor, space in very slow three: organ pedal, glassy violins, a marimba that sends signals, tremolo when the craft is lost
        b,B,nb=bars(56,3); S=sc(47,MIN); P=[0,5,3,4,0,2,5,4]; G_=((0,1,3),(0,2,3,5),(0,1,2,5),(0,3,4))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); u=b/2
            if k>=nb-1: m.n("organ",t,35,6,.36,.5); [m.n("violins",t+.3,p,5,.2,.26) for p in(59,66,74)]; m.n("marimba",t+1.2,78,.4,.24,.3); m.n("marimba",t+1.7,83,.4,.2,.26); continue
            m.n("organ",t,lo(deg(S,d),46),B*1.03,.34*L,.46); [m.n("violins",t,hi(deg(S,d+v),66),B*1.03,.17*L,.24) for v in(2,4)]
            [m.n("marimba",t+q*u,hi(deg(S,(0,4,7,4,9,7)[q]),64),.4,(.30 if q==0 else .20)*L,.38) for q in G_[k%4]]; i in(2,4,5,6) and [m.n("cpizz",t+q*u+u/2,lo(deg(S,d+4),55),.3,.22*L,.4) for q in(1,3,5)]
            if i in(0,3): m.n("trem",t,hi(deg(S,d),54),B*1.03,.20*L,.24); k%2==0 and m.n("timp",t,35 if 0 else 47,2,.26*L,.3)
            if i in(1,4,6,last-1,last): [m.n("horn",t+q*b,hi(deg(S,v),52),b*e*.96,.32*L,.36) for q,v,e in(((0,4,2),(2,5,1)),((0,7,3),),((0,6,1.5),(1.5,4,1.5)),((0,2,3),))[k%4]]
    if slug=="winner":                 # E flat major, a pompous little parade in two that limps at the end: bassoon, pizzicato, timpani, xylophone, horn fanfares
        b,B,nb=bars(108,2); S=sc(51,MAJ); P=[0,0,4,4,3,3,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); limp=i in(6,last-1); h=.09*b if limp else 0
            if k>=nb-3:
                if k==nb-3: m.n("cpizz",t,51,.6,.4,.6); m.n("bassoon",t+b,46,.5,.3,.4); m.n("bassoon",t+1.5*b,46,.5,.3,.4); m.n("cpizz",t+B+b,39,1.2,.46,.7); m.n("timp",t+B+b,39,1.6,.3,.4)
                continue
            m.n("bpizz",t,lo(deg(S,d),48),.4,.44*L,.6); m.n("bpizz",t+b+h,lo(deg(S,d+4),48),.4,.32*L,.5); [m.n("vpizz",t+(q+.5)*b+h,hi(deg(S,d+v),60),.3,.22*L,.34) for q in(0,1) for v in(2,4)]
            if i in(0,1,4,last): [m.n("horn",t+q*b,hi(deg(S,v),51),b*e*.8,.36*L,.42) for q,v,e in(((0,0,.75),(.75,0,.25),(1,2,1)),((0,4,2),),((0,4,.75),(.75,4,.25),(1,2,1)),((0,0,2),))[k%4]]; k%4==0 and m.n("timp",t,51,1,.32*L,.4)
            if i in(2,3,5,6,last-1): [m.n("bassoon",t+q*b,lo(deg(S,v),60),b*e*.7,.36*L,.44) for q,v,e in(((0,4,.5),(.5,5,.5),(1,4,1)),((0,2,1),(1,3,1)),((0,4,.5),(.5,3,.5),(1,2,1)),((0,1,1),(1,-1,1)))[k%4]]
            if i in(3,4,5) and k%2: [m.n("xylo",t+q*b,hi(deg(S,d+v),75),.25,.20*L,.3) for q,v in((0,4),(.25,5),(.5,4),(1,7))]
            if i in(5,6) and k%4==0: m.n("clar",t,hi(deg(S,d+4),62),4*B*.95,.20*L,.26)
    if slug=="backprop":               # C sharp minor, clockwork in sixteenths: marimba and xylophone tick in canon, the melody of the flute comes back reversed in the cello
        b,B,nb=bars(96,4); S=sc(49,MIN); P=[0,0,5,5,3,3,6,4]; M_=((0,4,1),(1,5,1),(2,7,1.5),(3.5,6,.5)); 
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,hi(deg(S,v),61),.4,.34-.03*q,.46) for q,v in enumerate((7,4,2,0,4,2,0))]; m.n("piano",t+4*b,37,5,.44,.7); m.n("cello",t+4*b,56,4,.26,.32)
                continue
            [m.n("marimba",t+q*b/4,hi(deg(S,d+(0,4,2,7,4,2,9,4)[q%8]),56),.25,(.32 if q%4==0 else .15)*L,.42) for q in range(16) if q%16 not in(3,7,14)]
            i>=2 and [m.n("xylo",t+(q+.5)*b,hi(deg(S,d+(7,4,9,4)[q]),76),.2,.14*L,.24) for q in range(4)]; m.n("bpizz",t,lo(deg(S,d),47),.7,.42*L,.6); m.n("bpizz",t+2.5*b,lo(deg(S,d+4),47),.5,.28*L,.5)
            if i in(0,1,3,5,last): k%2==0 and [m.n("flute",t+q*b,hi(deg(S,v),68),b*e*.92,.30*L,.36) for q,v,e in M_]
            if i in(1,3,4,6,last-1,last): k%2==1 and [m.n("cello",t+(4-q-e)*b,hi(deg(S,v),49),b*e*.96,.40*L,.46) for q,v,e in M_]
            if i in(5,6): m.n("trem" if i==5 else "viola",t,hi(deg(S,d+2),56),B*1.02,.18*L,.24)
    if slug=="shrinkage":              # D dorian, archers in a wide seven: plucked bowstring in basses and cellos, low violas; the clarinet aims a half tone beside the note and then finds it
        b,B,nb=bars(126,7); S=sc(50,DOR); P=[0,0,3,3,6,6,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: m.n("bpizz",t,38,1,.5,.7); m.n("cpizz",t+.05,50,1,.4,.6); m.n("clar",t+2*b,61,b*1.1,.3,.36); m.n("clar",t+3.1*b,62,5,.34,.4); m.n("viola",t,57,B*1.4,.24,.3); m.n("harp",t+7*b,38,4,.4,.6)
                continue
            m.n("bpizz",t,lo(deg(S,d),48),.7,.46*L,.64); m.n("bpizz",t+4*b,lo(deg(S,d+4),48),.6,.34*L,.54); [m.n("cpizz",t+q*b,hi(deg(S,d+v),50),.4,.26*L,.44) for q,v in((1,4),(2,7),(3,4),(5,2),(6,4))]
            m.n("viola",t,hi(deg(S,d+2),53),B*1.02,.22*L,.3); i in(2,4,5,6) and m.n("viola",t+4*b,hi(deg(S,d+4),53),3*b,.18*L,.24)
            if i in(0,2,3,5,last-1): q,v,e=((0,7,4),(1,4,4),(0,8,3),(2,2,4))[k%4]; z=hi(deg(S,v),66); m.n("clar",t+q*b,z-1,b*.55,.30*L,.36); m.n("clar",t+(q+.55)*b,z,b*e,.36*L,.42)
            if i in(4,5,6): [m.n("violins",t,hi(deg(S,d+v),64),B*1.02,.17*L,.24) for v in(0,4)]; k%2==0 and m.n("timp",t,38 if d==0 else 45,2,.3*L,.36)
    if slug=="twins":                  # A major, a canon in three: the oboe follows the clarinet one bar later with the same melody; keys jingle in glockenspiel and plucked violins
        b,B,nb=bars(96,3); S=sc(57,MAJ); P=[0,5,3,4]; M_=(((0,0,1.5),(1.5,1,.5),(2,2,1)),((0,4,2),(2,2,1)),((0,5,1),(1,3,1),(2,5,1)),((0,4,3),))
        for k in range(nb):
            t=k*B; d=P[k%4]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz",t+q*.12,p,1,.34,.5) for q,p in enumerate((57,61,64,69,73))]; m.n("clar",t+.2,69,4,.3,.36); m.n("oboe",t+b,69,3.4,.26,.32); m.n("glock",t+2*b,93,2,.14,.2)
                continue
            m.n("cello",t,lo(deg(S,d),54),B*1.02,.32*L,.42); [m.n("vpizz",t+q*b/2,hi(deg(S,d+v),61),.3,(.28 if q==0 else .2)*L,.4) for q,v in enumerate((0,4,2,7,4,2)) if q!=(k%3)+1]
            if i not in(1,): [m.n("clar",t+q*b,hi(deg(S,v),64),b*e*.93,.34*L,.40) for q,v,e in M_[k%4]]
            if i in(3,4,6,last) and k: [m.n("oboe",t+q*b,hi(deg(S,v),76),b*e*.93,.28*L,.32) for q,v,e in M_[(k-1)%4]]
            if i in(0,1,4,last): [m.n("glock",t+(q+.25*(k%3))*b,hi(deg(S,d+v),88),.6,.13*L,.18) for q,v in((0,0),(1,4),(2,2))]
            if i in(4,5,6): m.n("viola",t,hi(deg(S,d+2),57),B*1.02,.2*L,.26); i==5 and m.n("bass",t,lo(deg(S,d),40),B*1.02,.3*L,.4)
    if slug=="growth":                 # E minor, everything doubles: one note in the bar, then two, four, eight, sixteen, from piano over harp and marimba to the whole orchestra
        b,B,nb=bars(88,4); S=sc(52,MIN); P=[0,0,5,5,2,2,6,6]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); z=(0,1,2,2,3,4,3,1,0)[min(i,8)]
            if k>=nb-3:
                if k==nb-3: [m.n("piano",t+q*B/2,p,5,.4-.05*q,.6) for q,p in enumerate((40,52,64,76))]; m.n("cello",t,52,B*1.6,.24,.3)
                continue
            m.n("piano",t,lo(deg(S,d),44),B,.46*L,.7); N_=2**z
            for q in range(N_): w=(0,4,2,7,4,9,7,2,11,9,4,7,2,4,0,7)[q%16]; m.n("harp" if z<3 else "marimba",t+q*B/N_,hi(deg(S,d+w),59),B/N_+.5,(.40 if q%4==0 else .22)*L,.55 if z<3 else .42)
            z>=2 and [m.n("glock",t+q*2*b,hi(deg(S,d+(7,4)[q]),83),1,.13*L,.18) for q in(0,1)]
            if z>=3: [m.n("violins",t,hi(deg(S,d+v),64),B*1.02,.2*L,.26) for v in(2,4)]; m.n("bass",t,lo(deg(S,d),40),B,.34*L,.42)
            if z>=4: m.n("horn",t,hi(deg(S,d),52),B*.95,.34*L,.38); m.n("timp",t,40 if d in(0,5) else 47,1,.34*L,.4); m.n("timp",t+2*b,47,1,.24*L,.3)
            if i in(3,6): [m.n("cello",t+q*b,hi(deg(S,v),52),b*e*.96,.36*L,.44) for q,v,e in(((0,4,3),(3,5,1)),((0,7,4),),((0,6,2),(2,4,2)),((0,2,4),))[k%4]]
    if slug=="seventy":                # F sharp minor, rain on a window: seven of ten possible drops fall in piano and glockenspiel, a warm viola and flute below the umbrella
        b,B,nb=bars(66,4); S=sc(54,MIN); P=[0,3,5,2]; rr=np.random.default_rng(70)
        for k in range(nb):
            t=k*B; d=P[k%4]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.5,p,3,.34-.03*q,.5) for q,p in enumerate((78,73,69,66,61,54))]; m.n("viola",t+2*b,61,4.5,.26,.32); m.n("glock",t+5*b,90,2,.12,.18)
                continue
            m.n("piano",t,lo(deg(S,d),46),B,.36*L,.6); m.n("cello",t,lo(deg(S,d+4),56),B*1.02,.24*L,.34)
            for q in range(16): rr.random()<.7 and m.n("piano",t+(q+rr.uniform(-.12,.12))*b/4,hi(deg(S,d+(7,4,9,2,11,4,7,9)[int(rr.integers(8))]),66),.6,rr.uniform(.10,.24)*L,.46)
            for q in range(4): rr.random()<.7 and i in(0,2,3,6,last) and m.n("glock",t+(q+rr.uniform(0,.5))*b,hi(deg(S,d+(4,7,9,2)[q]),85),.8,.11*L,.16)
            if i in(1,2,4,5,last-1): [m.n("viola",t+q*b,hi(deg(S,v),55),b*e*.97,.38*L,.46) for q,v,e in(((0,4,3),(3,3,1)),((0,2,2),(2,5,2)),((0,4,1.5),(1.5,5,.5),(2,7,2)),((0,6,4),))[k%4]]
            if i in(4,5,6): [m.n("flute",t+q*b,hi(deg(S,v),69),b*e*.95,.24*L,.3) for q,v,e in(((2,9,2),),((1,7,3),),((0,9,1),(1,11,3)),((2,8,2),))[k%4]]; m.n("violins",t,hi(deg(S,d+2),61),B*1.02,.16*L,.22)
    if slug=="search":                 # G minor with a swing, a burglar on tiptoe: bassoon and plucked bass, tiles click in xylophone and marimba, muted answers of the clarinet
        b,B,nb=bars(120,4); S=sc(55,DOR); P=[0,0,3,0,4,3,0,4]; sw=.64
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("bpizz",t+q*b,p,.5,.44,.64) for q,p in enumerate((43,41,38))]; m.n("bassoon",t+3*b,43,.4,.36,.44); m.n("vpizz",t+5*b,67,.4,.3,.44); m.n("vpizz",t+5*b+.02,70,.4,.26,.4); m.n("bpizz",t+7*b,31+12,1.4,.5,.7)
                continue
            [m.n("bpizz",t+q*b,lo(deg(S,d+v),50),.45,(.44 if q in(0,2) else .32)*L,.62) for q,v in enumerate((0,2,4,(5 if k%2 else 6)))]
            [m.n("vpizz",t+(q+sw)*b,hi(deg(S,d+v),62),.2,.2*L,.32) for q in(0,1,2,3) if (q+k)%3 for v in(2,6)]
            i!=1 and [m.n("xylo" if q%2 else "marimba",t+(int(q)+(sw if q%1 else 0))*b,hi(deg(S,d+v),72),.2,.17*L,.28) for q,v in(((0,7),(1.5,4),(2,9)),((.5,4),(2,2),(3.5,7)),((1,0),(1.5,2)),((0,4),(2.5,6),(3,7)))[k%4]]
            if i in(0,2,3,5,7,last): [m.n("bassoon",t+(int(q)+(sw if q%1 else 0))*b,lo(deg(S,v),62),b*e*.7,.40*L,.46) for q,v,e in(((0,0,1),(1,2,.5),(1.5,4,1.5)),((0,5,.5),(.5,4,1),(2,2,1)),((0,3,1),(1,2,.5),(1.5,0,1)),((2,-1,.5),(3,0,.8)))[k%4]]
            if i in(3,4,5,6,last-1) and k%4 in(1,3): [m.n("clar",t+(int(q)+(sw if q%1 else 0))*b,hi(deg(S,v),67),b*e*.8,.28*L,.34) for q,v,e in((0,7,.6),(.5,6,1),(2,4,.6),(2.5,2,1.4))]
            if i in(4,5): m.n("trem",t,hi(deg(S,d),55),B*1.02,.16*L,.22); k%4==0 and m.n("timp",t,43,1,.26*L,.32)
    if slug=="sharks":                 # B minor, a barcarole in slow six: the wave of the clarinet is followed a quarter of a round later by the bassoon, harp and basses rock below
        b,B,nb=bars(138,6); S=sc(47,MIN); P=[0,0,5,5,3,3,4,4]; WV=(0,2,4,5,4,2,0,-1)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("harp",t+q*b*.8,p,4,.42-.03*q,.62) for q,p in enumerate((47,54,59,62,66,71,74))]; m.n("bass",t,35,B*1.6,.3,.4); m.n("clar",t+4*b,71,3.5,.24,.3)
                continue
            m.n("bass",t,lo(deg(S,d),42),B*1.02,.36*L,.44); [m.n("harp",t+q*b,hi(deg(S,d+(0,4,7,9,7,4)[q]),50),1.4,(.42 if q in(0,3) else .26)*L,.56) for q in range(6) if (k+q)%7]
            if i not in(1,): m.n("clar",t,hi(deg(S,WV[k%8]+4),62),B*.96,.34*L,.40); m.n("clar",t+4*b,hi(deg(S,WV[k%8]+5),62),b*1.6,.22*L,.28) if k%2 else None
            if i in(3,4,5,6,7,last-1): m.n("bassoon",t,lo(deg(S,WV[(k-2)%8]+2),62),B*.96,.34*L,.40)
            if i in(6,7,8): m.n("trem",t,hi(deg(S,d+2),58),B*1.02,.18*L,.24); k%2==0 and m.n("timp",t,42 if d in(0,3) else 47,2,.28*L,.34)
            if i in(8,last): [m.n("violins",t,hi(deg(S,d+q),66),B*1.02,.16*L,.22) for q in(0,2)]
    if slug=="nile":                   # E dorian, a slow river in five: an oboe sings a phrase, and each time the flute remembers its end; drone of the violas, marimba like oars
        b,B,nb=bars(84,5); S=sc(52,DOR); P=[0,0,6,0,3,3,6,0]; M_=(((0,4,1.5),(1.5,5,.5),(2,4,1),(3,2,2)),((0,1,1),(1,2,1),(2,0,3)),((0,6,1.5),(1.5,5,.5),(2,4,1),(3,3,2)),((0,4,2),(2,1,1),(3,0,2)))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: m.n("viola",t,52,B*1.5,.24,.32); m.n("oboe",t,71,b*2,.24,.3); m.n("oboe",t+2*b,69,b*1.2,.2,.26); m.n("flute",t+3.4*b,76,4,.2,.26); m.n("marimba",t+5*b,40,2,.3,.4)
                continue
            m.n("viola",t,hi(deg(S,0),50),B*1.04,.24*L,.32); m.n("cello",t,lo(deg(S,d),50),B*1.04,.28*L,.38); [m.n("marimba",t+q*b,hi(deg(S,d+v),45),.8,(.36 if q==0 else .22)*L,.44) for q,v in((0,0),(1.5,4),(3,7),(4,4))]
            i!=1 and k%2==0 and [m.n("oboe",t+q*b,hi(deg(S,v),67),b*e*.96,.34*L,.38) for q,v,e in M_[(k//2)%4]]
            i!=1 and k%2==1 and [m.n("flute",t+q*b,hi(deg(S,v),74),b*e*.94,.22*L,.28) for q,v,e in M_[(k//2)%4][-2:]]
            if i in(5,6): [m.n("vpizz",t+(q+.5)*b,hi(deg(S,d+(2,4,7,4,2)[q]),64),.3,.2*L,.3) for q in range(5)]
            if i in(3,4): m.n("horn",t,hi(deg(S,d+4),50),B*.98,.24*L,.3)
    if slug=="pipes":                  # C minor, a gaslit street in four: a heartbeat in timpani and plucked basses, high and low strings on two separate pipes, the horn asks, the organ answers at the end
        b,B,nb=bars(72,4); S=sc(48,MIN); P=[0,0,5,4,3,3,0,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); maj=i>=last-1
            if k>=nb-2:
                if k==nb-2: [m.n("organ",t,p,B*1.35,.26,.38) for p in(36,48,55,64)]; m.n("violins",t+b,67,B,.2,.26); m.n("timp",t+B,36,2,.24,.3)
                continue
            [m.n("timp",t+q*b,36,.6,v*L,.36) for q,v in((0,.34),(.35,.2),(2,.28),(2.35,.16))]; m.n("bpizz",t,lo(deg(S,d),46),.8,.42*L,.6); m.n("bpizz",t+2*b,lo(deg(S,d+4),46),.8,.32*L,.5)
            m.n("cello",t,hi(deg(S,d),48),B*1.02,.28*L,.38); [m.n("viola",t+q*b,hi(deg(S,d+v),55),b*1.9,.24*L,.32) for q,v in((0,2),(2,4))]
            if i in(2,3,4,7,last-1,last): [m.n("violins",t+q*b,hi(deg(S,v),67),b*e*.97,.26*L,.32) for q,v,e in(((0,4,2),(2,3,1),(3,2,1)),((0,4,4),),((0,5,2),(2,4,2)),((0,1,3),(3,2,1)))[k%4]]
            if i in(0,2,5,6): [m.n("horn",t+q*b,hi(deg(S,v),51),b*e*.94,.32*L,.36) for q,v,e in(((1,0,1),(2,2,2)),((0,1,3),),((1,3,1),(2,2,2)),((0,-1,3),))[k%4]]
            if i in(3,6): [m.n("clst" if 0 else "cpizz",t+(q+.5)*b,hi(deg(S,d+4),55),.25,.24*L,.36) for q in range(4)]
            if maj: m.n("organ",t,hi(deg(S,d),48),B*1.03,.18*L,.26)
    if slug=="street":                 # G major, two villages answer each other: marimba and clarinet on the left, xylophone and oboe on the right, first far apart, then together in a brisk four
        b,B,nb=bars(116,4); S=sc(55,MAJ); P=[0,4,5,3,0,4,3,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz",t+q*b/2,p,.5,.34,.5) for q,p in enumerate((67,71,74,79))]; m.n("marimba",t+2.5*b,55,1,.4,.5); m.n("cpizz",t+3*b,43,1.6,.44,.6); m.n("clar",t+3*b,67,3,.24,.3); m.n("oboe",t+3*b,71,3,.2,.26)
                continue
            m.n("cpizz",t,lo(deg(S,d),50),.6,.42*L,.6); m.n("cpizz",t+2*b,lo(deg(S,d+4),50),.5,.34*L,.5); m.n("bass",t,lo(deg(S,d),42),B*1.0,.24*L,.34)
            A=k%4<2 or i>=5; C_=k%4>=2 or i>=5
            if A: [m.n("marimba",t+q*b/2,hi(deg(S,d+(0,4,2,7,4,2,4,0)[q]),60),.3,(.34 if q%4==0 else .2)*L,.42) for q in range(8) if q not in(3,6)]
            if C_: [m.n("xylo",t+(q+.5)*b/2 if 0 else t+q*b/2,hi(deg(S,d+(4,2,0,2,7,4,2,4)[q]),74),.2,(.2 if q%4==0 else .13)*L,.26) for q in range(8) if q not in(1,4)]
            if i!=1 and k%4<2: [m.n("clar",t+q*b,hi(deg(S,v),64),b*e*.9,.34*L,.38) for q,v,e in(((0,0,1),(1,2,1),(2,4,1.5),(3.5,2,.5)),((0,3,1),(1,2,1),(2,1,2)))[k%2]]
            if i!=1 and k%4>=2: [m.n("oboe",t+q*b,hi(deg(S,v),71),b*e*.9,.30*L,.34) for q,v,e in(((0,4,1),(1,3,1),(2,2,1.5),(3.5,1,.5)),((0,2,1),(1,1,1),(2,0,2)))[k%2]]
            if i in(4,5,6): m.n("violins",t,hi(deg(S,d+2),62),B*1.02,.18*L,.24); k%2==0 and m.n("timp",t,43,1,.26*L,.32)
    if slug=="shadows":                # A lydian, light and dark: a bright melody of piano and glockenspiel, and its shadow an octave and a half lower in the cello, half a bar late and upside down
        b,B,nb=bars(80,4); S=sc(57,LYD); P=[0,1,0,1,4,1,5,4]; M_=(((0,4,1),(1,6,1),(2,7,2)),((0,8,1.5),(1.5,7,.5),(2,4,2)),((0,4,1),(1,3,1),(2,6,2)),((0,5,3),(3,4,1)))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*b/2,p,4,.36-.03*q,.54) for q,p in enumerate((45,57,64,71,75,81))]; m.n("cello",t+3*b,45,5,.24,.32); m.n("glock",t+3*b,93,2,.12,.18)
                continue
            m.n("piano",t,lo(deg(S,d),48),B,.36*L,.56); [m.n("piano",t+q*b/2,hi(deg(S,d+(0,4,8,6,4,8,6,4)[q]),54),.8,.18*L,.36) for q in range(1,8)]
            if i!=1: [(m.n("piano",t+q*b,hi(deg(S,v),76),b*e,.36*L,.5),m.n("glock",t+q*b,hi(deg(S,v),88),.8,.12*L,.16)) for q,v,e in M_[k%4]]
            if i not in(0,1): [m.n("cello",t+(2+q)*b,lo(deg(S,8-v),57),b*e*.98,.36*L,.44) for q,v,e in M_[k%4]]
            if i in(3,5,6): [m.n("violins",t,hi(deg(S,d+q),66),B*1.03,.15*L,.2) for q in(2,6)]
            if i in(5,6,last-1): m.n("flute",t+b,hi(deg(S,d+4),74),B*.7,.2*L,.26)
            if i in(4,6): m.n("harp",t,lo(deg(S,d),50),2,.3*L,.42)
    if slug=="studies":                # G minor, a slow waltz of an old study: a solo violin asks, plucked cellos count the papers, and each time one voice of the choir of strings is missing
        b,B,nb=bars(92,3); S=sc(43,MIN); P=[0,3,4,0,5,3,4,4]; M_=(((0,4,2),(2,5,1)),((0,7,2),(2,5,1)),((0,4,1.5),(1.5,3,.5),(2,2,1)),((0,4,3),))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("viola" if p>54 else "cello",t,p,B*1.8,.24,.32) for p in(43,50,58,62)]; m.n("solo",t+b,74,B*1.6,.24,.3); m.n("bpizz",t+2*B,43,2,.4,.5)
                continue
            m.n("bpizz",t,lo(deg(S,d),46),.9,.42*L,.6); [m.n("cpizz",t+q*b,hi(deg(S,d+v),50),.5,.30*L,.46) for q,v in((1,4),(2,2))]
            i!=1 and [m.n("solo",t+q*b,hi(deg(S,v),67),b*e*.96,.30*L,.36) for q,v,e in M_[k%4]]
            miss=(k//4)%4; [m.n(n_,t,hi(deg(S,d+v),o_),B*1.02,.20*L,.28) for j,(n_,v,o_) in enumerate((("cello",0,43),("viola",2,53),("viola",4,57),("violins",7,62))) if j!=miss]
            if i in(3,4,5): m.n("harp",t+1.5*b,hi(deg(S,d+4),67),1.2,.2*L,.34)
            if i in(5,6): k%2==0 and m.n("timp",t,43,1.4,.26*L,.32); m.n("bassoon",t,lo(deg(S,d),55),B*.98,.26*L,.34)
    if slug=="window":                 # F sharp dorian in seven: a small figure of three notes wanders through all registers like the window, xylophone and marimba; clarinet above, basses still
        b,B,nb=bars(152,7); S=sc(54,DOR); P=[0,0,3,3,6,6,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b,p,1,.4-.03*q,.5) for q,p in enumerate((42,54,61,64,66,73,78))]; m.n("bass",t,42,B*1.5,.28,.36); m.n("glock",t+B,90,2,.14,.2)
                continue
            m.n("bass",t,lo(deg(S,d),44),B*1.02,.32*L,.4); w=(k*2)%7
            [m.n("marimba",t+q*b,hi(deg(S,d+w+v),48),.4,(.36 if q%3==0 else .22)*L,.44) for q,v in enumerate((0,1,2,0,1,2,4))]
            if i!=1 and k%2: [m.n("xylo",t+(q+.5)*b,hi(deg(S,d+w+v),73),.25,.16*L,.24) for q,v in((1,2),(3,1),(5,0))]
            if i not in(1,2) and k%2==0: [m.n("clar",t+q*b,hi(deg(S,v),64),b*e*.95,.32*L,.38) for q,v,e in((((0,4,4),(4,5,3)),((0,7,4),(4,4,3)),((0,2,3),(3,3,4)),((0,1,7),))[(k//2)%4])]
            if i==2: k%2==0 and m.n("trem",t,hi(deg(S,d+4),61),B*2,.16*L,.22)
            if i in(5,6): m.n("violins",t,hi(deg(S,d+2),66),B*1.02,.18*L,.24); m.n("cello",t,hi(deg(S,d),48),B*1.02,.26*L,.34)
    if slug=="forecasts":              # E flat major, a round: the same tune starts again and again in another instrument, eight entries like eight worlds, over a light walking bass
        b,B,nb=bars(108,4); S=sc(51,MAJ); P=[0,5,3,4]; TU=(((0,0,1),(1,2,1),(2,4,1.5),(3.5,5,.5)),((0,4,2),(2,2,2)),((0,3,1),(1,5,1),(2,7,1),(3,5,1)),((0,4,3),)); V=("piano","vpizz","clar","marimba","flute","harp","oboe","glock")
        for k in range(nb):
            t=k*B; d=P[k%4]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*b/2,p,3,.36,.5) for q,p in enumerate((39,51,58,63,67,70))]; m.n("flute",t+3*b,75,3,.2,.26)
                continue
            [m.n("bpizz" if q%2 else "cpizz",t+q*b,lo(deg(S,d+(0,2,4,2)[q]),50),.5,(.4 if q==0 else .26)*L,.5) for q in range(4)]
            u=(k//4)%8; a_=V[u]; h_=78 if a_=="glock" else 60; i!=1 and [m.n(a_,t+q*b,hi(deg(S,v),h_),b*e*.92,(.30 if a_!="glock" else .16)*L,.38 if a_!="glock" else .2) for q,v,e in TU[k%4]]
            if i>=5 or i==1: a2=V[(u+3)%8]; h2=78 if a2=="glock" else 60; [m.n(a2,t+(q+2)*b,hi(deg(S,v),h2),b*e*.9,.18*L,.24) for q,v,e in TU[(k+2)%4][:2]]
            if i in(3,4,6): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.20*L,.28); m.n("violins",t,hi(deg(S,d+4),64),B*1.02,.15*L,.22)
            if i in(5,6): k%2==0 and m.n("timp",t,39 if d in(0,3) else 46,1,.24*L,.3)
    if slug=="world":                  # D minor, two groups: a warm chorale of horns and strings, and far away a single bassoon that nobody answers, until the last bars
        b,B,nb=bars(60,4); S=sc(50,MIN); P=[0,5,2,6,3,0,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); fin=i>=last-1
            if k>=nb-2:
                if k==nb-2: [m.n("cello" if p<55 else "viola",t,p,B*1.4,.24,.34) for p in(38,50,57,62)]; m.n("bassoon",t+b,57,b*2,.24,.3); m.n("horn",t+3*b,62,3.5,.24,.3)
                continue
            [m.n(n_,t,hi(deg(S,d+v),o_),B*1.03,e*L,.36) for n_,v,o_,e in(("cello",0,45,.28),("viola",4,53,.26),("horn",2,55,.26))]; m.n("bass",t,lo(deg(S,d),42),B*1.02,.3*L,.38)
            if k%2==(0 if not fin else k%2) and i!=1: [m.n("bassoon",t+(q+1)*b,hi(deg(S,v),57),b*e*.93,.34*L,.40) for q,v,e in((((0,4,1),(1,3,1),(2,2,1)),((0,7,2),(2,5,1)),((0,4,1),(1,5,.5),(1.5,4,1.5)),((0,1,1),(1,0,2)))[(k//2)%4])]
            if i in(1,4,5,7) or fin: m.n("violins",t,hi(deg(S,d+(4,2,7,4)[k%4]),65),B*1.03,.19*L,.26)
            if i in(2,3,6): [m.n("piano",t+q*b,hi(deg(S,d+v),62),1.4,.20*L,.38) for q,v in((.5,4),(1.5,7),(2.5,9),(3.5,7))]
            if i in(4,6) and k%2==0: m.n("timp",t,38,2,.28*L,.34)
    if slug=="next-word":              # C major with a flat seventh, a typewriter in four: plucked strings and piano finish each other's sentences, and the answer is not always the expected one
        b,B,nb=bars(124,4); S=[48+q for q in(0,2,4,5,7,9,10)]; P=[0,0,6,3,0,4,6,0]; r2=np.random.default_rng(9)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*b/2,p,.7,.36,.5) for q,p in enumerate((60,64,67,70,74))]; m.n("vpizz",t+3*b,79,.6,.34,.44); m.n("cpizz",t+3.5*b,48,1.4,.42,.56); m.n("glock",t+4*b,84,2,.14,.2)
                continue
            m.n("cpizz",t,lo(deg(S,d),50),.5,.42*L,.58); m.n("cpizz",t+2.5*b,lo(deg(S,d+4),50),.4,.30*L,.46); [m.n("vpizz",t+q*b/2,hi(deg(S,d+(0,2,4,2,7,4,2,4)[q]),64),.2,(.24 if q%2==0 else .15)*L,.32) for q in range(8) if (q+k)%3]
            if i!=1:
                if k%2==0: [m.n("piano",t+q*b,hi(deg(S,v),67),b*e*1.2,.30*L,.46) for q,v,e in((((0,4,.5),(.5,5,.5),(1,4,1),(2,2,1)),((0,2,.5),(.5,4,.5),(1,6,1.5)),((0,7,1),(1,5,.5),(1.5,4,1)),((0,4,.5),(.5,2,.5),(1,0,1.5)))[(k//2)%4])]
                else: z=int(r2.integers(0,7)); [m.n("clar",t+q*b,hi(deg(S,v),64),b*e*.94,.32*L,.38) for q,v,e in((1,4,.5),(1.5,2,.5),(2,z,2))]
            if i in(4,5,6): m.n("bassoon",t,lo(deg(S,d),55),B*.96,.24*L,.32); k%4==0 and m.n("horn",t,hi(deg(S,d+4),55),B*2,.18*L,.24)
            if i in(1,4,last-1): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.18*L,.26)
    if slug=="robust":                 # C minor in five: a hammer tests a bridge. Timpani and low piano strike, the strings hold a chord that does not break, and at the end it is in major
        b,B,nb=bars(112,5); S=sc(48,MIN); P=[0,0,5,3,0,6,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); fin=i>=last-1
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*.02,p,4,.40,.6) for q,p in enumerate((36,48,55,64,72))]; m.n("timp",t,36,3,.32,.4); [m.n("viola" if p<62 else "violins",t,p,B*1.4,.2,.28) for p in(55,64,67)]
                continue
            [m.n("piano",t+q*b,lo(deg(S,d),48),1.1,v*L,.62) for q,v in((0,.44),(3,.30))]; [m.n("piano",t+q*b,hi(deg(S,d+u),55),.5,.20*L,.42) for q,u in((1,4),(2,7),(3.5,4),(4,2))]
            if i not in(1,) or k%2==0: m.n("timp",t,36 if d in(0,3,5) else 43,1.2,.26*L,.34); k%2 and m.n("timp",t+3*b,43,.6,.18*L,.26)
            [m.n(n_,t,hi(deg(S,d+v),o_),B*1.03,.19*L,.28) for n_,v,o_ in(("cello",0,48),("viola",2,55))]
            if i in(1,3,4,last-1,last): [m.n("horn",t+q*b,hi(deg(S,v),53),b*e*.95,.30*L,.36) for q,v,e in(((0,0,3),(3,4,2)),((0,5,5),),((0,4,3),(3,3,2)),((0,2,5),))[k%4]]
            if i in(5,6): [m.n("xylo",t+(q+.5)*b,hi(deg(S,d+4+q),72),.15,.11*L,.2) for q in range(4)]
    if slug=="adapt":                  # A flat major, a chorale that stays the same; beside it, bar by bar, a small new voice writes its notes into the margin
        b,B,nb=bars(76,4); S=sc(44,MAJ); P=[0,4,5,3,0,3,4,0]; NW=(("glock",79),("flute",72),("vpizz",68),("clar",63))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("organ",t,p,B*1.3,.22,.32) for p in(44,56,60,63)]; m.n("glock",t+b,87,2,.14,.2); m.n("glock",t+2*b,92,2,.12,.18)
                continue
            [m.n(n_,t,hi(deg(S,d+v),o_),B*1.03,g_*L,.34) for n_,v,o_,g_ in(("cello",0,43,.30),("viola",2,53,.22),("violins",4,60,.17))]; m.n("bass",t,lo(deg(S,d),44),B,.26*L,.36); m.n("harp",t,hi(deg(S,d),50),1.6,.22*L,.4); m.n("harp",t+2*b,hi(deg(S,d+4),55),1.4,.16*L,.34)
            n_,o_=NW[(k//4)%4]; g=.13 if n_=="glock" else .28
            if i!=1: [m.n(n_,t+q*b,hi(deg(S,d+v),o_),b*e,g*L,.24 if n_=="glock" else .38) for q,v,e in(((1.5,4,.5),(2,5,.5),(2.5,7,1.4)),((.5,2,.5),(1,4,1),(2.5,1,1.2)),((1,7,.5),(1.5,5,.5),(2,4,1.8)),((0.5,0,.5),(1,2,.5),(1.5,4,2)))[k%4]]
            if i in(4,5,6): m.n("bassoon",t,lo(deg(S,d),56),B*.96,.22*L,.3)
    if slug=="trying":                 # E minor turning to G: a walk along an edge. Marimba steps wander up and down by chance, slowly they find a tune; low strings are the sea
        b,B,nb=bars(132,6); S=sc(52,MIN); P=[0,0,5,2,3,0,6,2]; r3=np.random.default_rng(21); w=4
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); know=min(1.,k/max(1,nb-6))
            if k>=nb-3:
                if k==nb-3: [m.n("marimba",t+q*b,p,1,.36,.48) for q,p in enumerate((55,62,67,71,74,79))]; m.n("cello",t,43,B*1.8,.26,.34); m.n("flute",t+6*b,79,4,.2,.28)
                continue
            m.n("bass",t,lo(deg(S,d),44),B*1.03,.30*L,.38); m.n("cello",t,hi(deg(S,d),47),B*1.03,.24*L,.32); k%2==0 and m.n("roll",t,36,B*1.2,.07*L,.14)
            for q in range(6):
                w=max(0,min(9,w+int(r3.integers(-2,3)))); v=(0,2,4,7,4,2)[q] if r3.random()<know else w
                if (q+k)%5: m.n("marimba",t+q*b,hi(deg(S,d+v),58),.4,(.32 if q in(0,3) else .20)*L,.44)
            if i in(1,3,5,6,last-1,last): [m.n("flute",t+q*b,hi(deg(S,v),71),b*e*.95,.24*L,.32) for q,v,e in(((0,4,3),(3,6,3)),((0,7,6),),((0,5,3),(3,4,3)),((0,2,6),))[k%4]]
            if i in(4,6): m.n("clar",t+3*b,hi(deg(S,d+4),64),b*2.8,.24*L,.32)
            if i in(5,6): m.n("violins",t,hi(deg(S,d+2),67),B*1.02,.16*L,.22)
    if slug=="speed":                  # B flat mixolydian, a machine that runs ever quicker: plucked strings in sixteenths, first one hand, then many, and a bassoon that has to wait for its turn
        b,B,nb=bars(126,4); S=[46+q for q in(0,2,4,5,7,9,10)]; P=[0,0,3,3,6,6,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); H=1+min(3,i//2)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz",t+q*b/4,p,.3,.32,.46) for q,p in enumerate((58,62,65,70,74,77,82,86))]; m.n("cpizz",t+2.5*b,46,1.6,.46,.6); m.n("bassoon",t+2.5*b,58,2.4,.26,.34)
                continue
            [m.n("cpizz",t+q*b,lo(deg(S,d+v),52),.4,g*L,.54) for q,v,g in((0,0,.42),(1.5,4,.26),(2,0,.32),(3,4,.26))]
            [m.n("vpizz",t+q*b/4,hi(deg(S,d+(0,4,2,7)[q%4]+(q//8)),62),.14,(.22 if q%4==0 else .11)*L,.28) for q in range(16) if (q%4==0 or H>1) and (H>2 or q%2==0)]
            if H>1: [m.n("marimba",t+(q+.5)*b,hi(deg(S,d+(7,4,2,4)[q]),58),.25,.20*L,.34) for q in range(4)]
            if H>2: [m.n("xylo",t+q*b/2,hi(deg(S,d+(4,7,4,9,7,4,2,4)[q]),77),.12,.09*L,.17) for q in range(8) if q%3]
            if i!=1 and k%4>=2: [m.n("bassoon",t+q*b,hi(deg(S,v),50),b*e*.9,.34*L,.42) for q,v,e in(((0,4,.5),(.5,4,.5),(1,6,1),(2,5,1.5)),((0,2,1),(1,3,.5),(1.5,1,.5),(2,0,2)))[k%2]]
            if i in(1,4,6,last): m.n("horn",t,hi(deg(S,d+4),54),B*.98,.22*L,.3)
            k%4==0 and i>3 and m.n("timp",t,46,.8,.26*L,.34)
    if slug=="people":                 # F major, a school bell and a child’s tune on the piano, with one wrong note in every fourth bar; oboe and violas are the adults who listen
        b,B,nb=bars(88,3); S=sc(53,MAJ); P=[0,0,3,4,0,5,4,0]; TU=(((0,4,1),(1,2,1),(2,0,1)),((0,1,1),(1,2,1),(2,4,1)),((0,5,1.5),(1.5,4,.5),(2,2,1)),((0,1,2),(2,None,1)))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("piano",t+q*b,p,2,.32,.46) for q,p in enumerate((77,74,72))]; m.n("piano",t+B,65,4,.34,.48); m.n("piano",t+B,53,4,.26,.4); m.n("glock",t+B+b,89,2,.12,.18); m.n("viola",t,60,B*2.2,.2,.28)
                continue
            m.n("piano",t,lo(deg(S,d),53),b*2,.26*L,.42); [m.n("piano",t+q*b,hi(deg(S,d+v),55),.7,.15*L,.32) for q,v in((1,2),(1,4),(2,4))]
            for q,v,e in TU[k%4]: m.n("piano",t+q*b,(hi(deg(S,4),72)+1) if v is None else hi(deg(S,v),72),b*e,.28*L if i!=1 or k%2 else .2*L,.46)
            m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.20*L,.28); m.n("cello",t,hi(deg(S,d),45),B*1.02,.22*L,.3)
            if i in(1,3,5,last-1,last): [m.n("oboe",t+q*b,hi(deg(S,v),67),b*e*.95,.24*L,.32) for q,v,e in(((0,2,3),),((0,4,2),(2,3,1)),((0,5,3),),((0,4,1),(1,3,1),(2,1,1)))[k%4]]
            if i in(4,6): k%2==0 and m.n("glock",t,hi(deg(S,d+4),84),1,.10*L,.16); m.n("clar",t,hi(deg(S,d+4),58),B*.96,.20*L,.28)
    if slug=="tools":                  # D dorian, a clerk who runs between the shelves: clarinet and bassoon hand each other short phrases, marimba counts the steps, a glockenspiel rings when something is found
        b,B,nb=bars(116,4); S=[50+q for q in(0,2,3,5,7,9,10)]; P=[0,3,0,4,5,3,6,0]; PH=(((0,0,.5),(.5,2,.5),(1,4,1)),((0,4,.5),(.5,3,.5),(1,1,1)),((0,2,.5),(.5,4,.5),(1,7,1)),((0,5,.5),(.5,4,.5),(1,0,1.4)))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*b/2,p,1.6,.32,.46) for q,p in enumerate((50,57,62,66,69,74))]; m.n("cello",t,50,B*1.6,.24,.32); m.n("glock",t+3*b,90,2,.13,.2)
                continue
            m.n("cpizz",t,lo(deg(S,d),50),.5,.40*L,.56); m.n("cpizz",t+2*b,lo(deg(S,d+4),50),.4,.28*L,.44)
            [m.n("marimba",t+q*b/2,hi(deg(S,d+(0,2,4,2,5,4,2,1)[q]),60),.25,(.24 if q%2==0 else .14)*L,.32) for q in range(8) if i!=1 or q%2==0]
            if i!=1: A_="clar" if k%2==0 else "bassoon"; [m.n(A_,t+(q+(0 if k%4<2 else 2))*b,hi(deg(S,v),64 if k%2==0 else 50),b*e*.92,.32*L,.4) for q,v,e in PH[k%4]]
            if k%4==3: m.n("glock",t+3*b,hi(deg(S,d+4),86),1.4,.11*L,.17)
            if i in(4,5,last): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.20*L,.28); m.n("horn",t,hi(deg(S,d),50),B*1.02,.17*L,.24)
    if slug=="trust":                  # B minor, fog: long string chords with one note that does not belong; the piano asks a rising question, and only at the end the flute answers it
        b,B,nb=bars(66,4); S=sc(47,MIN); P=[0,5,3,4,0,2,5,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); fin=i>=last
            if k>=nb-2:
                if k==nb-2: [m.n("violins" if p>62 else "viola",t,p,B*1.5,.18,.26) for p in(54,59,66)]; [m.n("piano",t+q*b,p,2.4,.30,.42) for q,p in enumerate((71,74,78))]; m.n("flute",t+3*b,83,3,.2,.28)
                continue
            [m.n(n_,t,hi(deg(S,d+v),o_),B*1.06,g_*L,.30) for n_,v,o_,g_ in(("cello",0,42,.26),("viola",2,53,.20),("violins",6 if not fin else 4,61,.13))]; k%2==0 and m.n("roll",t,35,B*1.1,.05*L,.1)
            if i!=1 or k%2: [m.n("piano",t+q*b,hi(deg(S,v),64),2.0,.26*L,.38) for q,v in(((1,0),(1.5,2),(2,6)),((1,1),(1.5,3),(2,7)),((1,2),(1.5,4),(2,8)),((1,0),(2,5)))[k%4]]
            if i in(3,4,5): m.n("vpizz",t+3*b,hi(deg(S,d+4),66),.3,.20*L,.3); m.n("bass",t,lo(deg(S,d),42),B,.24*L,.34)
            if fin or i==5: [m.n("flute",t+q*b,hi(deg(S,v),71),b*e*.95,.22*L,.3) for q,v,e in(((0,7,2),(2,6,2)),((0,4,4),),((0,5,2),(2,2,2)),((0,4,3),))[k%4]]
    if slug=="cluster":                # G major in seven, a hall at work: every bar one more plucked voice joins the same pattern, brass holds, and one voice always comes late
        b,B,nb=bars(168,7); S=sc(43,MAJ); P=[0,0,3,3,5,5,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); V_=2+min(5,(k%8)+(i>2)*2)
            if k>=nb-3:
                if k==nb-3: [m.n("cpizz" if p<60 else "vpizz",t+q*b/2,p,.4,.32,.46) for q,p in enumerate((43,50,55,59,62,67,71,74))]; m.n("horn",t+4*b,55,3,.24,.32); m.n("trombone" if 0 else "horn",t+4*b,62,3,.2,.28); m.n("timp",t+4*b,43,2,.3,.38)
                continue
            m.n("cpizz",t,lo(deg(S,d),46),.5,.42*L,.58); m.n("cpizz",t+3*b,lo(deg(S,d+4),50),.4,.28*L,.42); m.n("cpizz",t+5*b,lo(deg(S,d+2),50),.4,.26*L,.4)
            for v in range(V_): [m.n("vpizz" if v%2 else "marimba",t+q*b,hi(deg(S,d+(0,2,4,7,9,11,4)[v]),58+3*v),.18,.15*L,.24) for q in range(7) if (q+v)%3==0]
            m.n("xylo",t+6.5*b,hi(deg(S,d+4),79),.15,.13*L,.2)
            if i in(2,4,5,last): k%2==0 and [m.n("horn",t,hi(deg(S,d+v),o_),B*1.95,.20*L,.27) for v,o_ in((0,50),(2,55))]
            if i>1 and k%4==0: m.n("timp",t,43,.9,.28*L,.36)
            if i in(3,5,last) and k%4>=2: [m.n("clar",t+q*b,hi(deg(S,v),67),b*e*.95,.24*L,.32) for q,v,e in(((0,4,3),(3,2,4)),((0,1,3),(3,0,3)))[k%2]]
    if slug=="stream":                 # E flat major, water: harp and celesta-like glockenspiel in endless triplets that never quite repeat, a cello song above them
        b,B,nb=bars(72,3); S=sc(51,MAJ); P=[0,5,3,4,2,5,1,4]; r4=np.random.default_rng(31)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("harp",t+q*b/3,p,3,.24,.36) for q,p in enumerate((51,58,63,67,70,75,79,82,87))]; m.n("cello",t,51,B*2.4,.26,.34)
                continue
            m.n("bass",t,lo(deg(S,d),44),B*1.03,.24*L,.34); w=int(r4.integers(0,3))
            for q in range(9): m.n("harp",t+q*b/3,hi(deg(S,d+(0,4,7,9,7,4,2,4,7)[(q+w)%9]),56),1.2,(.22 if q%3==0 else .13)*L,.32)
            if i in(2,3,4,5,last): r4.random()<.6 and m.n("glock",t+int(r4.integers(0,6))*b/2,hi(deg(S,d+7),82),1.2,.07*L,.12)
            if i!=1: [m.n("cello",t+q*b,hi(deg(S,v),58),b*e*1.02,.34*L,.44) for q,v,e in(((0,4,2),(2,5,1)),((0,7,3),),((0,5,1),(1,4,1),(2,2,1)),((0,1,3),),((0,2,2),(2,4,1)),((0,5,3),),((0,3,2),(2,1,1)),((0,0,3),))[k%8]]
            if i in(3,5,last): m.n("viola",t,hi(deg(S,d+2),58),B*1.03,.18*L,.26); m.n("violins",t,hi(deg(S,d+4),67),B*1.03,.12*L,.18)
    if slug=="land":                   # A mixolydian, wide open: horn calls over high strings while one is up there, then oboe and plucked strings when one stands in the field
        b,B,nb=bars(92,4); S=[45+q for q in(0,2,4,5,7,9,10)]; P=[0,0,6,3,0,4,6,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); up=i<=2 or i==last-1
            if k>=nb-2:
                if k==nb-2: [m.n("horn",t,p,B*1.5,.2,.28) for p in(57,64)]; m.n("violins",t,73,B*1.5,.14,.2); m.n("oboe",t+b,76,3,.2,.28); m.n("cpizz",t,45,1.4,.4,.54)
                continue
            m.n("bass",t,lo(deg(S,d),45),B*1.02,.26*L,.36); m.n("viola",t,hi(deg(S,d+2),55),B*1.03,.19*L,.26)
            if up:
                [m.n("violins",t+q*b/2,hi(deg(S,d+(4,7)[q%2]),69),b*.55,.10*L,.16) for q in range(8)]
                if i!=1: [m.n("horn",t+q*b,hi(deg(S,v),52),b*e*.96,.32*L,.4) for q,v,e in(((0,0,1.5),(1.5,4,.5),(2,7,2)),((0,6,2),(2,4,2)),((0,3,1.5),(1.5,4,.5),(2,6,2)),((0,4,4),))[k%4]]
            else:
                [m.n("vpizz",t+q*b/2,hi(deg(S,d+(0,4,2,4,7,4,2,4)[q]),62),.25,(.24 if q%2==0 else .14)*L,.32) for q in range(8)]; m.n("cpizz",t,lo(deg(S,d),50),.5,.34*L,.48); m.n("cpizz",t+2*b,lo(deg(S,d+4),52),.4,.24*L,.38)
                [m.n("oboe",t+q*b,hi(deg(S,v),67),b*e*.95,.27*L,.35) for q,v,e in(((0,4,1),(1,5,.5),(1.5,4,.5),(2,2,2)),((0,1,1),(1,2,1),(2,4,2)),((0,7,1.5),(1.5,6,.5),(2,4,2)),((0,2,1),(1,1,1),(2,0,1.8)))[k%4]]
            if i in(3,4,last): k%4==0 and m.n("roll",t,33,B,.06*L,.12); m.n("cello",t,hi(deg(S,d),45),B*1.02,.20*L,.28)
    if slug=="software":               # C major in 6/8: the same small tune in six instruments, each one a little differently, and never quite together; at the end they agree
        b,B,nb=bars(150,6); S=sc(48,MAJ); P=[0,3,4,0,5,3,4,0]; TU=((0,4,1),(1,2,1),(2,4,1),(3,7,2),(5,5,1)); OR_=(("piano",64),("clar",64),("vpizz",67),("oboe",67),("xylo",76),("bassoon",50))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); n_,o_=OR_[k%6]; late=0 if i>=last-1 else (0,.12,-.0,.2,.06,.26)[k%6]*b
            if k>=nb-3:
                if k==nb-3: [m.n(q,t+j*.01,p,1.6,.24,.34) for j,(q,p) in enumerate((("piano",60),("clar",67),("vpizz",72),("oboe",76),("xylo",84),("bassoon",48)))]; m.n("cpizz",t+3*b,48,1.4,.4,.52)
                continue
            m.n("cpizz",t,lo(deg(S,d),48),.5,.38*L,.54); m.n("cpizz",t+3*b,lo(deg(S,d+4),50),.4,.26*L,.4); [m.n("piano",t+q*b,hi(deg(S,d+v),55),.6,.14*L,.28) for q,v in((1,2),(2,4),(4,2),(5,4))]
            if i!=1: [m.n(n_,t+q*b+late,hi(deg(S,d+v),o_),b*e*.92,(.15 if n_=="xylo" else .28)*L,.36 if n_!="xylo" else .24) for q,v,e in TU]
            if i in(4,5,last-1,last): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.17*L,.24)
    if slug=="storage":                # G minor, a slow lift in a high hall: bass and bassoon carry the boxes, a chain of plucked notes climbs shelf by shelf, horns mark the floors
        b,B,nb=bars(104,4); S=sc(43,MIN); P=[0,0,5,5,3,3,4,4]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("vpizz" if p>60 else "cpizz",t+q*b/2,p,.5,.32,.44) for q,p in enumerate((43,50,55,58,62,67,70,74))]; m.n("horn",t+4*b,55,3,.22,.3); m.n("bass",t+4*b,43,3,.3,.4)
                continue
            m.n("bass",t,lo(deg(S,d),44),B*.9,.30*L,.4); k%2==0 and m.n("timp",t,43,.9,.18*L,.28)
            [m.n("vpizz",t+q*b/2,hi(deg(S,d+(k%4)*2+(0,1,2,4,2,4,5,7)[q]),55),.2,(.23 if q%2==0 else .15)*L,.32) for q in range(8) if i!=1 or q%2==0]
            if i!=1: [m.n("bassoon",t+q*b,hi(deg(S,v),46),b*e*.9,.30*L,.38) for q,v,e in(((0,0,1.5),(1.5,1,.5),(2,2,2)),((0,4,2),(2,3,1),(3,2,1)))[k%2]]
            if k%4==0 and i>0: m.n("horn",t,hi(deg(S,d+4),53),B*1.8,.21*L,.28)
            if i in(3,4,5,last): m.n("cello",t,hi(deg(S,d+2),48),B*1.02,.20*L,.28); m.n("glock",t+3.5*b,hi(deg(S,d+4),81),1,.07*L,.12)
    if slug=="containers":             # D major, a harbour in the evening: a broad horn theme over rocking strings, hammering marimba on the off beat, and a steady beat that comes back whenever it is lost
        b,B,nb=bars(108,3); S=sc(50,MAJ); P=[0,0,3,3,4,4,5,4]; H_=(((0,0,2),(2,2,1)),((0,4,3),),((0,5,2),(2,4,1)),((0,3,3),),((0,4,2),(2,6,1)),((0,7,3),),((0,5,1),(1,4,1),(2,2,1)),((0,1,3),))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); gone=i==5 and k%8 in(4,5)
            if k>=nb-3:
                if k==nb-3: [m.n(q,t,p,B*2.6,g,.3) for q,p,g in(("horn",57,.22),("horn",66,.18),("cello",50,.24),("violins",74,.13))]; m.n("timp",t,38,2,.3,.38)
                continue
            m.n("bass",t,lo(deg(S,d),45),B*1.02,.28*L,.38); m.n("cello",t+(b if k%2 else 0),hi(deg(S,d+(4 if k%2 else 0)),47),2*b,.22*L,.3); m.n("viola",t,hi(deg(S,d+2),57),B*1.03,.16*L,.24)
            if not gone: [m.n("marimba",t+q*b,hi(deg(S,d+v),60),.25,.22*L,.34) for q,v in((.5,4),(1.5,2),(2.5,4))]
            if i!=1: [m.n("horn",t+q*b,hi(deg(S,v),50),b*e*.96,.31*L,.4) for q,v,e in H_[k%8]]
            if i in(4,5,last): m.n("violins",t,hi(deg(S,d+4),69),B*1.02,.12*L,.18); k%4==0 and m.n("timp",t,38,.8,.22*L,.3)
    if slug=="policy":                 # F sharp minor, a tango with a doubt: pizzicato and piano strike the rhythm, violins and clarinet argue, and a coin falls now and then
        b,B,nb=bars(120,4); S=sc(42,MIN); P=[0,0,3,4,0,5,4,0]; r5=np.random.default_rng(17)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*b,p,.8,.34,.5) for q,p in((0,54),(0,61),(1.5,66),(2,69),(3,73))]; m.n("piano",t+4*b,42,2,.4,.55); m.n("glock",t+4*b,90,2,.1,.16)
                continue
            [m.n("cpizz",t+q*b,lo(deg(S,d+v),50),.4,g*L,.56) for q,v,g in((0,0,.44),(1.5,4,.32),(2,0,.36),(3,4,.32))]; [m.n("piano",t+q*b,hi(deg(S,d+v),57),.3,.17*L,.32) for q in((0,1.5,3) if k%2 else (0,1.5,2.5)) for v in(2,4)]
            if i!=1: A_,o_=(("violins",68),("clar",62))[(k//2)%2]; [m.n(A_,t+q*b,hi(deg(S,v),o_),b*e*.9,(.20 if A_=="violins" else .30)*L,.38) for q,v,e in(((0,4,1.5),(1.5,3,.5),(2,2,1),(3,1,1)),((0,2,.5),(.5,1,.5),(1,0,2.5)),((0,7,1.5),(1.5,6,.5),(2,5,2)),((0,4,1),(1,2,1),(2,0,1.8)))[k%4]]
            r5.random()<(.55 if i in(4,5) else .2) and m.n("glock",t+int(r5.integers(0,8))*b/2,hi(deg(S,int(r5.integers(0,7))),86),1,.07*L,.12)
            if i in(3,5,last): m.n("viola",t,hi(deg(S,d+2),55),B*1.02,.17*L,.24)
    if slug=="answering":              # B flat major, a chorale for a table with nine chairs: voices come in one after the other, every one with its own line, until all of them sound
        b,B,nb=bars(72,4); S=sc(46,MAJ); P=[0,4,5,2,3,0,1,4]; VO=(("cello",0,45,.28),("viola",2,53,.21),("clar",4,62,.21),("bassoon",0,46,.20),("violins",7,65,.14),("horn",4,53,.17),("oboe",9,70,.15))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); V_=min(len(VO),2+i+(k%8)//4)
            if k>=nb-2:
                if k==nb-2: [m.n(n_,t,hi(deg(S,v),o_),B*1.4,g_*.9,.28) for n_,v,o_,g_ in VO]; m.n("piano",t+2*b,58,2.6,.28,.4); m.n("piano",t+3*b,70,2.6,.22,.32)
                continue
            for j,(n_,v,o_,g_) in enumerate(VO[:V_]):
                if j%2==0 or i>=last-1: m.n(n_,t+(j%3)*.03,hi(deg(S,d+v),o_),B*1.04,g_*L,.30)
                else: m.n(n_,t,hi(deg(S,d+v),o_),2*b,g_*L,.30); m.n(n_,t+2*b,hi(deg(S,d+v+(1 if k%2 else -1)),o_),2*b,g_*.92*L,.28)
            [m.n("piano",t+q*b,hi(deg(S,d+v),58),1.6,.17*L,.3) for q,v in(((.5,4),(1.5,7),(3,9)) if i!=1 else ((2,4),))]; m.n("bass",t,lo(deg(S,d),44),B*1.02,.24*L,.34)
    if slug=="writing":                # F lydian, a walk through an autumn wood in three: every phrase begins with the note on which the last one has ended, in another instrument
        b,B,nb=bars(86,3); S=sc(53,LYD); P=[0,0,4,1,5,3,4,0]; W_=(("oboe",67,.22),("clar",62,.30),("flute",72,.22),("horn",55,.24)); CH_=((0,2,4),(4,3,5),(5,7,6),(6,4,2),(2,4,1),(1,3,5),(5,4,3),(3,1,0))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-3:
                if k==nb-3: [m.n("harp",t+q*b*.5,p,2.4,.28,.4) for q,p in enumerate((41,53,60,64,69,72))]; m.n("oboe",t+b,72,B*1.6,.16,.36); m.n("cello",t,53,B*2.4,.2,.3)
                continue
            m.n("cpizz",t,lo(deg(S,d),48),.6,.40*L,.42); [m.n("harp",t+q*b,hi(deg(S,d+v),58),1.2,.20*L,.36) for q,v in((1,2),(1.5,4),(2,7))]; n_,o_,g_=W_[(k//2)%4]
            if i!=1: [m.n(n_,t+q*b,hi(deg(S,v),o_),b*1.02,g_*L,.40) for q,v in enumerate(CH_[k%8])]
            if i in(2,4,5,last): m.n("viola",t,hi(deg(S,d+2),55),B*1.03,.17*L,.26)
            if k%8==7: m.n("glock",t+2*b,hi(deg(S,4),84),1.2,.08*L,.16)
    if slug=="objects":                # A dorian, a workshop in four: hammer in xylophone, saw in bassoon, then six small rooms, each with its own two notes and one door
        b,B,nb=bars(118,4); S=sc(45,DOR); P=[0,0,3,3,6,6,4,4]; RM=(("marimba",60,0,2),("vpizz",64,4,5),("clar",60,2,3),("cpizz",48,0,4),("oboe",67,7,6),("glock",84,4,2))
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("marimba",t+q*b/2,p,.4,.32,.4) for q,p in enumerate((57,60,64,66,69,72,76))]; m.n("xylo",t+4*b,81,.5,.16,.3); m.n("cpizz",t+4*b,45,1,.42,.5)
                continue
            m.n("bpizz",t,lo(deg(S,d),45),.5,.42*L,.5); m.n("bpizz",t+2*b,lo(deg(S,d+4),50),.5,.34*L,.46); [m.n("xylo",t+q*b,hi(deg(S,d+v),72),.2,g*L,.24) for q,v,g in((1,0,.17),(1.5,0,.10),(3,2,.17))]
            if i!=1: [m.n("bassoon",t+q*b,hi(deg(S,d+v),45),b*e*.9,.30*L,.38) for q,v,e in(((0,0,.5),(.5,1,.5),(1,2,.5),(1.5,1,.5),(2,0,1),(3,4,1)) if k%2==0 else ((0,4,1),(1,3,.5),(1.5,2,.5),(2,1,2)))]
            if i>=4 or i==2:
                for j,(n_,o_,u,v) in enumerate(RM[:3 if i==2 else 6]): (k+j)%2==0 and [m.n(n_,t+(q+(j%3)*.5)*b,hi(deg(S,d+w),o_),.3 if n_ not in("clar","oboe") else b*.45,.15*L,.3) for q,w in((0,u),(2,v))]
            if i in(3,last): m.n("cello",t,hi(deg(S,d+2),50),B*1.02,.18*L,.26)
    if slug=="pipelines":              # C sharp minor, night in nine: nine small notes one after the other. In the middle the fourth one is missing, and the bar waits for it
        b,B,nb=bars(168,9); S=sc(49,MIN); P=[0,5,3,4,0,6,3,4]; N9=(0,2,4,7,4,5,9,7,4); bad=lambda i:i==3
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); br=bad(i) and k%4<2
            if k>=nb-2:
                if k==nb-2: [m.n("piano",t+q*b,hi(deg(S,v),61),1.2,.24,.36) for q,v in enumerate(N9)]; [m.n("glock",t+9*b,p,2.4,.09,.18) for p in(85,92)]; m.n("bass",t,37,B*1.6,.28,.36)
                continue
            for q,v in enumerate(N9):
                if br and q>=3: break
                n_=("piano","harp")[(k//4)%2]; m.n(n_,t+q*b,hi(deg(S,d+v),61),.9,(.24 if q%3==0 else .15)*L,.34)
            br and m.n("timp",t+3*b,37,1.6,.30*L,.4); m.n("bass",t,lo(deg(S,d),44),B*(.36 if br else 1.02),.28*L,.38)
            if not br: m.n("cello",t,hi(deg(S,d+4),49),B*1.02,.17*L,.26)
            if i>1 and not br: [m.n("clar",t+q*b,hi(deg(S,v),63),b*e*.96,.25*L,.38) for q,v,e in(((0,4,3),(3,5,1.5),(4.5,4,4)),((0,2,4.5),(4.5,1,4)),((0,7,3),(3,6,3),(6,4,3)),((0,4,6),))[k%4]]
            k%2==0 and m.n("glock",t+8*b,hi(deg(S,d+4),84),1,.05*L,.12)
    if slug=="failure":                # E minor, two ropes: two cellos wind around each other in a slow four; the storm shakes the timpani, and one of the two always holds on
        b,B,nb=bars(92,4); S=sc(40,MIN); P=[0,0,5,5,2,2,6,4]; r8=np.random.default_rng(23)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); st_=i==3
            if k>=nb-2:
                if k==nb-2: [m.n("cello",t+j*b,p,B*2-j*b,.26,.34) for j,p in((0,52),(1,59))]; m.n("horn",t+2*b,64,B*1.4,.2,.3); m.n("timp",t,40,2,.28,.36)
                continue
            for j in range(2): off=j*b*1.; [m.n("cello",t+off+q*b,hi(deg(S,d+v),48 if j==0 else 52),b*1.05,(.27 if j==0 else .23)*L,.34) for q,v in(((0,0),(1,2),(2,4),(3,2)) if (k+j)%2==0 else ((0,4),(1,3),(2,2),(3,3)))]
            m.n("bass",t,lo(deg(S,d),45),B*1.02,.27*L,.36)
            if st_: m.n("roll",t,40,B,.20*L*(1+(k%4)*.25),.34); [m.n("trem",t,hi(deg(S,d+v),64),B*1.02,.12*L,.22) for v in(0,2)]; [m.n("piano",t+int(q)*b/4,hi(deg(S,d+int(v)),72),.3,.12*L,.24) for q,v in zip(r8.integers(0,16,7),r8.integers(0,8,7))]
            elif i!=1: [m.n("horn",t+q*b,hi(deg(S,v),55),b*e*.96,.28*L,.38) for q,v,e in(((0,4,3),(3,5,1)),((0,4,2),(2,2,2)),((0,7,3),(3,6,1)),((0,4,4),))[k%4]]
            if i in(4,5,last): m.n("violins",t,hi(deg(S,d+4),71),B*1.03,.12*L,.18); k%2==0 and m.n("harp",t+b*2,hi(deg(S,d+2),64),1.6,.16*L,.3)
    if slug=="genes":                  # A flat lydian, a double spiral: harp and marimba run up and down against each other, four notes stand for four letters, a flute reads them
        b,B,nb=bars(76,4); S=sc(44,LYD); P=[0,4,1,5,0,2,5,4]; LT_=(0,2,4,5); r9=np.random.default_rng(29); BK_=[LT_[int(v)] for v in r9.integers(0,4,64)]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t)
            if k>=nb-2:
                if k==nb-2: [m.n("harp",t+q*b/2,hi(deg(S,q*2),56),2,.24,.36) for q in range(6)]; m.n("violins",t,75,B*1.7,.12,.2); m.n("bass",t,44,B*1.7,.26,.34); m.n("glock",t+4*b,92,2.4,.08,.16)
                continue
            for q in range(8): up=q if k%2==0 else 7-q; m.n("harp",t+q*b/2,hi(deg(S,d+up),56),1.4,(.20 if q%4==0 else .13)*L,.34); q%2 and m.n("marimba",t+q*b/2,hi(deg(S,d+7-up),68),.35,.13*L,.28)
            m.n("cello",t,hi(deg(S,d),46),B*1.03,.22*L,.30); m.n("viola",t,hi(deg(S,d+4),55),B*1.03,.14*L,.24); m.n("bass",t,lo(deg(S,d),44),B*1.02,.20*L,.3)
            if i!=1: [m.n("flute" if i<4 else "clar",t+q*b,hi(deg(S,BK_[(k*3+j)%64]+(2 if d in(1,4,5) else 0)),70 if i<4 else 63),b*e*.95,.24*L,.4) for j,(q,e) in enumerate(((0,1.5),(1.5,.5),(2,2)) if k%2==0 else ((0,1),(1,3)))]
            if i in(3,5,last): m.n("violins",t,hi(deg(S,d+2),72),B*1.03,.10*L,.16)
            k%4==3 and [m.n("glock",t+(2+q*.5)*b,hi(deg(S,LT_[q]),84),1,.06*L,.13) for q in range(4)]
    if slug=="regression":             # G major, a barrel organ on an empty square in the morning: a straight scale that is bent a little at its end, then deep water, then the scale again
        b,B,nb=bars(100,3); S=sc(43,MAJ); P=[0,3,4,0,5,1,4,0]
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); sea=i==4
            if k>=nb-3:
                if k==nb-3: [m.n("organ",t,p,B*2.2,.10,.34) for p in(55,59,62,67)]; [m.n("glock",t+q*b,p,1.6,.09,.2) for q,p in enumerate((79,83,86,91))]; m.n("cpizz",t,43,1,.42,.5)
                continue
            if sea: m.n("bass",t,lo(deg(S,d),43),B*1.04,.30*L,.42); m.n("cello",t,hi(deg(S,d+4),48),B*1.03,.22*L,.34); [m.n("harp",t+q*b,hi(deg(S,d+v),58),2,.18*L,.44) for q,v in((.5,2),(1.5,6),(2.5,4))]; k%2==0 and m.n("horn",t,hi(deg(S,d+2),52),B*1.9,.17*L,.34)
            else:
                m.n("cpizz",t,lo(deg(S,d),48),.6,.40*L,.42); [m.n("organ",t+q*b,hi(deg(S,d+v),60),b*.5,.055*L,.26) for q in(1,2) for v in(2,4)]
                if i!=1: [m.n("flute" if k%4<2 else "clar",t+q*b/2,hi(deg(S,(k%2)*3+q+(1 if q==5 and k%4==3 else 0)),72 if k%4<2 else 62),b*.48,(.18 if k%4<2 else .25)*L,.36) for q in range(6)]
            if i in(3,last): m.n("viola",t,hi(deg(S,d+2),55),B*1.03,.17*L,.26); m.n("violins",t,hi(deg(S,d+4),67),B*1.03,.10*L,.16)
            k%8==7 and m.n("glock",t+2*b,hi(deg(S,4),86),1.4,.08*L,.16)
    if slug=="production":             # C major, the last film: a waltz of the evening before, thin and tired on the piano; week by week it goes out of tune, then a garden theme that grows by one voice in every eight bars
        b,B,nb=bars(92,3); S=sc(48,MAJ); P=[0,5,3,4,0,2,3,4]; TH=((0,4,2),(2,2,1)),((0,5,3),),((0,4,1),(1,3,1),(2,1,1)),((0,2,3),),((0,4,2),(2,7,1)),((0,6,1),(1,5,2)),((0,3,1.5),(1.5,4,1.5)),((0,1,3),)
        for k in range(nb):
            t=k*B; d=P[k%8]; i=sec(t); L=lvl(t); old=i==3
            if k>=nb-4:
                if k==nb-4: [m.n(q,t+j*.12,p,B*3.1-j*.1,g,.34) for j,(q,p,g) in enumerate((("bass",36,.28),("cello",48,.24),("horn",55,.18),("viola",64,.15),("violins",72,.13),("violins",79,.10),("flute",84,.12)))]; [m.n("harp",t+q*b*.5,p,2.6,.24,.4) for q,p in enumerate((48,55,60,64,67,72,76,84))]; m.n("glock",t+2*B,96,3,.08,.2)
                continue
            m.n("piano",t,lo(deg(S,d),50),B*.9,.30*L,.42); [m.n("piano",t+q*b,hi(deg(S,d+v),59)+(-1 if old and k%4==3 and v==4 else 0),b*.8,.15*L,.32) for q in(1,2) for v in(2,4)]
            if i!=1: [m.n("piano" if i==0 else "oboe" if i<4 else "violins",t+q*b,hi(deg(S,v),71 if i!=2 else 64)+(1 if old and k%4==2 and q==0 else 0),b*e*.97,(.24 if i==0 else .19 if i<4 else .17)*L,.4) for q,v,e in TH[k%8]]
            if i>=4: m.n("cello",t,hi(deg(S,d),47),B*1.03,.22*L,.32); m.n("bass",t,lo(deg(S,d),43),B,.20*L,.3)
            if i>=5: m.n("horn",t,hi(deg(S,d+4),53),B*1.02,.17*L,.28); [m.n("harp",t+q*b/2,hi(deg(S,d+q*2),58),1.2,.12*L,.3) for q in range(6)]
            if i==last: m.n("viola",t,hi(deg(S,d+2),57),B*1.03,.17*L,.26); m.n("flute",t,hi(deg(S,d+7),76),B*.98,.12*L,.28)
            if old and k%8==5: m.n("timp",t,36,1.2,.24*L,.36)
    return m.done(dict(sql=.16,**{"fool-ourselves":.16,"survival":.34,"health":.38}).get(slug,.28))
def mix(x,out):
    T=x.D+x.E; n=int(T*SR); mu=build(x.slug if hasattr(x,"slug") else x.k,x)[:n]; v=np.zeros((n,2),np.float32); env=np.zeros(n//480+2)
    for t,d,w,_ in x.voice:
        y,r=sf.read(w); y=y if y.ndim==1 else y.mean(1); y=sg.resample_poly(y,SR,r); i=int(t*SR); y=y[:n-i]; v[i:i+len(y)]+=y[:,None]; env[int((t-.35)*100):int((t+d+.25)*100)]=1
    b,a=sg.butter(2,75,"high",fs=SR); v=sg.lfilter(b,a,v,axis=0); k=np.hanning(45); env=np.convolve(env,k/k.sum(),"same"); e=np.interp(np.arange(n)/480,np.arange(len(env)),env)[:,None]
    q=lambda z,m=None: np.sqrt((z[np.abs(z).max(1)>1e-3]**2).mean()); v*=.115/q(v); mu*=.075/q(mu); y=v+mu*(1-e*.62)
    y[-int(2.2*SR):]*=np.cos(np.linspace(0,np.pi/2,int(2.2*SR)))[:,None]; y[:int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]
    sf.write("/tmp/m_%s.wav"%out,y,SR,subtype="FLOAT"); return y
if __name__=="__main__":
    import films17 as f,subprocess,re,os
    for k in sys.argv[1:]:
        x=f.make(k); x.slug=k; mix(x,k); os.makedirs(f"out/{k}",exist_ok=True)
        p=subprocess.run(["ffmpeg","-hide_banner","-i",f"/tmp/m_{k}.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr; j=json.loads(p[p.rindex("{"):])
        g=-14.6-float(j["input_i"]); subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"/tmp/m_{k}.wav","-af",f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.72:attack=4:release=90:level=false,aresample=48000","-ac","2","-c:a","aac","-aac_coder","twoloop","-aac_pns","0","-aac_is","0","-b:a","192k",f"out/{k}/sound.m4a"],check=True); print(k,round(x.D+x.E,1),j["input_i"],j["input_tp"],flush=True)
