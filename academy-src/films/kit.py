"""Drawing kit of the Academy films. A frame is a uint8 BGRA picture: a 3D plate that moves slowly, or a dark ground, and cairo on top."""
import cairocffi as C,numpy as np,cv2,math,json,subprocess,pathlib,hashlib,os,sys,soundfile as sf
from scripts import F
W,H,FPS=1920,1080,24; D=pathlib.Path("/home/claude/films")
INK=(.965,.945,.90); MUT=(.66,.625,.57); OR=(.957,.667,.231); BL=(.463,.682,.827); RD=(.86,.33,.24); GR=(.49,.76,.55); LN=(.33,.32,.30); BG=(.035,.035,.035)
cl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
def ez(x): x=cl(x); return x*x*(3-2*x)
def out(x): x=cl(x); return 1-(1-x)**3
def ramp(t,a,d=.7): return ez((t-a)/d)
def pulse(t,a,b,d=.5): return ramp(t,a,d)*(1-ramp(t,b,d))
mix=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
_P={}
def bloom(im,g=.55,lo=205):
    """the glow that a lens adds around lamps: done at quarter size"""
    q=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32); m=np.clip((q.max(2)-lo)/(255-lo),0,1)[...,None]**1.5; 
    if m.mean()>.03: return im
    b=q*m; sat=np.minimum(b,cv2.GaussianBlur(q,(0,0),3)*3); o=cv2.GaussianBlur(sat,(0,0),3)*1.2+cv2.GaussianBlur(sat,(0,0),12)*2.2+cv2.GaussianBlur(sat,(0,0),40)*3.5; o=cv2.resize(o*g,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC); return cv2.add(im,np.clip(o,0,255).astype(np.uint8))
def plate(n):
    if n not in _P:
        p=cv2.imread(str(D/f"plates/{n}.png")); p=p if p is not None else cv2.resize(cv2.imread(str(D/f"plates/t_{n}.png")),(2112,1188)); _P[n]=p if n in("tub","penguins","pool","fog_","bread","xray","xrayb","desk","deskb","workshop") else bloom(p)
    return _P[n]
def _ground():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); r=((x-W*.5)/(W*.75))**2+((y-H*.42)/(H*.8))**2; g=np.clip(1-r*.55,0,1); rn=np.random.default_rng(1).normal(0,.55,(H,W))
    im=np.stack([np.clip(k*g+rn,0,255) for k in(14.5,15,15.5)],-1); return cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2BGRA)
GROUND=_ground()
class K:
    """one frame"""
    def __init__(s,im): s.im=im; s.sf=C.ImageSurface.create_for_data(memoryview(im).cast("B"),C.FORMAT_RGB24,W,H,W*4); s.c=C.Context(s.sf); s.c.set_line_cap(C.LINE_CAP_ROUND); s.c.set_line_join(C.LINE_JOIN_ROUND)
    def col(s,c,a=1): s.c.set_source_rgba(*c,a)
    def font(s,z,f="s"):
        fam,sl,wt=dict(s=("Instrument Serif",0,0),i=("Instrument Serif",1,0),m=("Manrope",0,0),b=("Manrope",0,1))[f]; s.c.select_font_face(fam,sl,wt); s.c.set_font_size(z)
    def wd(s,t,z,f="s",tr=0): s.font(z,f); return s.c.text_extents(t)[4]+tr*len(t)
    def text(s,t,x,y,z,c=INK,f="s",a=1,al="l",tr=0,sh=False):
        if a<=.004: return 0
        w=s.wd(t,z,f,tr); x-= w/2 if al=="c" else w if al=="r" else 0
        if sh:
            for dx,dy,q in((0,3,.35),(0,0,.25),(2,5,.2)): s.c.move_to(x+dx,y+dy); s.col((0,0,0),a*q); s.c.show_text(t)
        s.col(c,a)
        if tr:
            for ch in t: s.c.move_to(x,y); s.c.show_text(ch); x+=s.c.text_extents(ch)[4]+tr
        else: s.c.move_to(x,y); s.c.show_text(t)
        return w
    def rise(s,t,x,y,z,t0,now,c=INK,f="s",al="l",sh=False,end=1e9,d=.75):
        """the words come up softly, one after another"""
        W_=t.split(" "); w=s.wd(t,z,f); sp=s.wd(" ",z,f); x-= w/2 if al=="c" else w if al=="r" else 0; o=1-ramp(now,end,.45)
        for i,q in enumerate(W_): u=out((now-t0-.07*i)/d); s.text(q,x,y+(1-u)*z*.22,z,c,f,u*o,sh=sh); x+=s.wd(q,z,f)+sp
    def line(s,P,c=INK,w=2,a=1,dash=None):
        if a<=.004 or len(P)<2: return
        s.c.new_path(); s.c.move_to(*P[0]); [s.c.line_to(*p) for p in P[1:]]; s.c.set_line_width(w); s.c.set_dash(dash or []); s.col(c,a); s.c.stroke(); s.c.set_dash([])
    def part(s,P,u,c=INK,w=2,a=1):
        """a line drawn up to the share u of its length"""
        if u<=0: return P[0]
        L=[0]; [L.append(L[-1]+math.dist(p,q)) for p,q in zip(P,P[1:])]; T=L[-1]*min(1,u); Q=[P[0]]
        for i in range(1,len(P)):
            if L[i]<=T: Q.append(P[i])
            else: v=(T-L[i-1])/max(1e-9,L[i]-L[i-1]); Q.append((P[i-1][0]+(P[i][0]-P[i-1][0])*v,P[i-1][1]+(P[i][1]-P[i-1][1])*v)); break
        s.line(Q,c,w,a); return Q[-1]
    def dot(s,x,y,r,c=INK,a=1): 
        if a>.004 and r>.05: s.c.new_path(); s.c.arc(x,y,r,0,7); s.col(c,a); s.c.fill()
    def bead(s,x,y,r,c=INK,a=1): s.dot(x,y,r,mix(c,(0,0,0),.22),a); s.dot(x-r*.12,y-r*.14,r*.8,c,a); s.dot(x-r*.3,y-r*.34,r*.3,mix(c,(1,1,1),.55),a*.8)
    def ring(s,x,y,r,c=INK,w=2,a=1): s.c.new_path(); s.c.arc(x,y,r,0,7); s.c.set_line_width(w); s.col(c,a); s.c.stroke()
    def rect(s,x,y,w,h,c=INK,a=1,r=0,st=0):
        if a<=.004 or w<=0 or h<=0: return
        s.c.new_path(); r=min(r,w/2,h/2)
        if r: s.c.arc(x+w-r,y+r,r,-1.5708,0); s.c.arc(x+w-r,y+h-r,r,0,1.5708); s.c.arc(x+r,y+h-r,r,1.5708,3.1416); s.c.arc(x+r,y+r,r,3.1416,4.7124); s.c.close_path()
        else: s.c.rectangle(x,y,w,h)
        s.col(c,a)
        if st: s.c.set_line_width(st); s.c.stroke()
        else: s.c.fill()
    def poly(s,P,c,a=1): s.c.new_path(); s.c.move_to(*P[0]); [s.c.line_to(*p) for p in P[1:]]; s.c.close_path(); s.col(c,a); s.c.fill()
    def arrow(s,x0,y0,x1,y1,c=INK,w=5,a=1,hd=22):
        d=math.hypot(x1-x0,y1-y0)
        if d<2 or a<=.004: return
        h=min(hd,d*.6); ux,uy=(x1-x0)/d,(y1-y0)/d; s.line([(x0,y0),(x1-ux*h*.8,y1-uy*h*.8)],c,w,a); s.poly([(x1,y1),(x1-ux*h-uy*h*.45,y1-uy*h+ux*h*.45),(x1-ux*h+uy*h*.45,y1-uy*h-ux*h*.45)],c,a)
    def head(s,t,t0,now,c=INK,end=1e9): s.rise(t,96,150,84,t0,now,c,end=end)
    def cap(s,t,a=1): s.text(t,96,1016,25,MUT,"m",a)
    def tex(s,k,cx,cy,h,a=1,al="c",clip=1.):
        """a formula, set by KaTeX and prepared as a picture"""
        q=TEX(k); z=h/q.get_height(); w=q.get_width()*z; x=cx-(w/2 if al=="c" else w if al=="r" else 0); s.c.save(); s.c.rectangle(x-4,cy-h,w*clip+4,h*2); s.c.clip(); s.c.translate(x,cy-h/2); s.c.scale(z,z); s.c.set_source_surface(q,0,0); s.c.get_source().set_filter(C.FILTER_BEST); s.c.paint_with_alpha(a); s.c.restore(); return x,w
_T={}
def TEX(k):
    if k not in _T: _T[k]=C.ImageSurface.create_from_png(str(D/f"tex/{k}.png"))
    return _T[k]
class S:
    """scene: name, picture or None, camera move (zoom from, to, dx, dy), darkness from/to, function that draws, silence before and after"""
    def __init__(s,n,draw=None,pl=None,mv=(1.0,1.045,0,0),dim=(0,0),pre=.7,post=.8,min=0,gap=.5,gaps={}): s.n,s.draw,s.pl,s.mv,s.dim,s.pre,s.post,s.min,s.gap,s.gaps=n,draw,pl,mv,dim,pre,post,min,gap,gaps
def wav(l): p=D/"voice"/(hashlib.md5((l.split("|")[-1]+"94").encode()).hexdigest()[:10]+".wav"); return p,sf.info(str(p)).duration
class Film:
    def __init__(s,k,SC):
        s.k=k; s.SC=SC; s.t=F[k]["t"]; s.s=F[k]["s"]; L=dict(F[k]["L"]); t=0; s.voice=[]
        assert [x.n for x in SC]==[a for a,_ in F[k]["L"]],([x.n for x in SC],[a for a,_ in F[k]["L"]])
        for c in SC:
            c.t0=t; u=c.pre; c.q=[]; c.e=[]
            for i,l in enumerate(L[c.n]): u+=c.gaps.get(i,0); p,d=wav(l); c.q.append(u); s.voice.append((t+u,d,p,l.split("|")[0])); u+=d; c.e.append(u); u+=c.gap
            c.d=max(c.min,(u-c.gap if L[c.n] else c.pre)+c.post); c.d=round(c.d*FPS)/FPS; t+=c.d
        s.D=t; s.E=12.0
    def shade(s,c,t):
        if c.pl:
            im=plate(c.pl); h,w=im.shape[:2]; u=cl(t/(c.d+.7)); u=u*u*(3-2*u)*.35+u*.65; z=(c.mv[0]+(c.mv[1]-c.mv[0])*u)*W/w*1.0; dx=c.mv[2]*(u-.5); dy=c.mv[3]*(u-.5); M=np.float32([[z,0,W/2-z*w/2+dx],[0,z,H/2-z*h/2+dy]]); o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            k=1-(c.dim(t) if callable(c.dim) else c.dim[0]+(c.dim[1]-c.dim[0])*ramp(t,.2,1.6))
            if k<.995: o=cv2.convertScaleAbs(o,alpha=k)
            im=cv2.cvtColor(o,cv2.COLOR_BGR2BGRA)
        else: im=GROUND.copy()
        if c.draw: c.draw(K(im),t,c)
        return im
    def frame(s,i,j):
        c=s.SC[i]; t=j/FPS; im=s.shade(c,t)
        if t<.6 and i: im=cv2.addWeighted(s.shade(s.SC[i-1],s.SC[i-1].d+t),1-ez(t/.6),im,ez(t/.6),0)
        if not i and t<1: im=cv2.convertScaleAbs(im,alpha=ez(t))
        return im
    def end(s,j):
        t=j/FPS; im=ENDBG.copy(); k=K(im); o=1-ramp(t,s.E-.9,.8); lg=LOGO(); w=380; z=w/lg.get_width(); dw=C.ImageSurface.create_from_png(str(D/"datawise.png")); k.c.save(); k.c.translate(W/2-430,166); k.c.scale(370/dw.get_width(),370/dw.get_width()); k.c.set_source_surface(dw,0,0); k.c.get_source().set_filter(C.FILTER_BEST); k.c.paint_with_alpha(ramp(t,.5,.9)*o); k.c.restore(); k.line([(W/2-14,170),(W/2-14,252)],MUT,2,ramp(t,.7,.9)*o*.6); k.c.save(); k.c.translate(W/2+34,150); k.c.scale(z,z); k.c.set_source_surface(lg,0,0); k.c.get_source().set_filter(C.FILTER_BEST); k.c.paint_with_alpha(ramp(t,.5,.9)*o); k.c.restore()
        k.text("DATAWISE ACADEMY",W/2,455,28,OR,"b",ramp(t,1.0)*o,"c",tr=5); k.rise("Now try it yourself",W/2,575,120,1.2,t,al="c",end=s.E-.9); k.text(s.s+"  ·  experiment, mathematics and code below the film",W/2,655,31,INK,"m",ramp(t,1.9)*o,"c")
        for i,l in enumerate(s.src): k.text(l,W/2,790+38*i,23,MUT,"m",ramp(t,2.4)*o,"c")
        if t<.8: im=cv2.addWeighted(s.shade(s.SC[-1],s.SC[-1].d+t),1-ez(t/.8),im,ez(t/.8),0)
        return im
    def pipe(s,p,n,fn):
        t=str(p)+".part.mp4"; e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf","23","-tune","animation","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709:out_range=tv","-g","48","-threads","2","-video_track_timescale","12288",t],stdin=subprocess.PIPE)
        for j in range(n): e.stdin.write(memoryview(fn(j)).cast("B"))
        e.stdin.close(); assert e.wait()==0; os.replace(t,p)
    def render(s,only=None):
        d=D/"out"/s.k; d.mkdir(parents=True,exist_ok=True); L=[]
        for i,c in enumerate(s.SC):
            p=d/f"{i:02d}-{c.n}.mp4"; L.append(p)
            if only is None or i in only or not p.exists(): s.pipe(p,round(c.d*FPS),lambda j,i=i:s.frame(i,j)); print(s.k,c.n,round(c.d,1),flush=True)
        p=d/"99-end.mp4"; L.append(p)
        if only is None or 99 in only or not p.exists(): s.pipe(p,round(s.E*FPS),s.end)
        (d/"l.txt").write_text("".join(f"file '{p}'\n" for p in L)); subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(d/"l.txt"),"-c","copy",str(d/"video.mp4")],check=True); print(s.k,"VIDEO",round(s.D+s.E,1),flush=True)
    def stills(s,T,p):
        """T: seconds in the film, or (scene, line, extra seconds)"""
        I=[]
        for x in T:
            if isinstance(x,tuple): i=[c.n for c in s.SC].index(x[0]); c=s.SC[i]; t=(c.q[x[1]] if c.q else 0)+x[2]
            else: i=max(q for q,c in enumerate(s.SC) if c.t0<=x); t=x-s.SC[i].t0
            I.append(cv2.cvtColor(s.frame(i,int(t*FPS)),cv2.COLOR_BGRA2BGR))
        n=3; h=-(-len(I)//n); O=np.zeros((h*546,n*970,3),np.uint8)
        for q,im in enumerate(I): O[q//n*546:q//n*546+540,q%n*970:q%n*970+960]=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA)
        cv2.imwrite(p,O)
def _eb():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); r=((x-W/2)/(W*.62))**2+((y-H*.36)/(H*.75))**2; g=np.clip(1-r*.75,0,1); rn=np.random.default_rng(2).normal(0,.5,(H,W)); return cv2.cvtColor(np.stack([np.clip(k*g+rn,0,255) for k in(34,19,13)],-1).astype(np.uint8),cv2.COLOR_BGR2BGRA)
ENDBG=_eb(); _L=[]
def LOGO():
    if not _L:
        import io; from PIL import Image; b=io.BytesIO(); Image.open("/home/claude/stats-you-can-see/sl/sahil-lab.webp").convert("RGBA").save(b,"PNG"); b.seek(0); _L.append(C.ImageSurface.create_from_png(b))
    return _L[0]
def title(k,t,c,name,sub):
    o=1-ramp(t,c.d-.9,.7); k.text("DATAWISE ACADEMY",98,806,25,OR,"b",ramp(t,.5)*o,tr=5); k.rise(name,96,925,112,.7,t,sh=True,end=c.d-.9); k.text(sub,98,985,31,INK,"m",ramp(t,1.4)*o)
def closing(a,b,y=500,i=-1):
    """last two lines of a film"""
    def f(k,t,c): z=min(112,112*1640/max(k.wd(a,112),k.wd(b,112,"i"))); k.rise(a,W/2,y,z,c.q[i]-.1,t,al="c",sh=True,end=c.d-.5); k.rise(b,W/2,y+130,z,(c.q[i]+c.e[i])/2+.1,t,OR,"i",al="c",sh=True,end=c.d-.5)
    return f
def axis(k,x0,x1,y,ticks,X,a=1,lab=None,f=str,z=25): 
    k.line([(x0,y),(x1,y)],MUT,2.5,a*.8)
    for v in ticks: k.line([(X(v),y),(X(v),y+9)],MUT,2,a*.8); k.text(f(v),X(v),y+42,z,MUT,"m",a,"c")
    if lab: k.text(lab,(x0+x1)/2,y+86,26,MUT,"m",a,"c")
