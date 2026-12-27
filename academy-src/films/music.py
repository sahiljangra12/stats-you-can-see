import json,numpy as np,scipy.signal as sg,sys,soundfile as sf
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
    import films as f,subprocess,re,os
    for k in sys.argv[1:]:
        x=f.make(k); x.slug=k; mix(x,k); os.makedirs(f"out/{k}",exist_ok=True)
        p=subprocess.run(["ffmpeg","-hide_banner","-i",f"/tmp/m_{k}.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr; j=json.loads(p[p.rindex("{"):])
        g=-14.6-float(j["input_i"]); subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"/tmp/m_{k}.wav","-af",f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.72:attack=4:release=90:level=false,aresample=48000","-ac","2","-c:a","aac","-aac_coder","twoloop","-aac_pns","0","-aac_is","0","-b:a","192k",f"out/{k}/sound.m4a"],check=True); print(k,round(x.D+x.E,1),j["input_i"],j["input_tp"],flush=True)
