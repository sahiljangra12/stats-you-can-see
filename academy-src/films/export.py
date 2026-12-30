"""Join the scenes, add the sound, write captions, poster and the record for the lesson page.  python3 export.py slug..."""
import films16 as f,sys,subprocess,json,hashlib,pathlib,re,textwrap,cv2,shutil
R=pathlib.Path("/home/claude/stats-you-can-see"); J=R/"academy-src/data/films.json"; STORE=pathlib.Path("/home/claude/datawise-films")
def run(*a): subprocess.run(["ffmpeg","-y","-loglevel","error",*a],check=True)
ts=lambda t:f"{int(t)//3600:02d}:{int(t)//60%60:02d}:{t%60:06.3f}"
for k in sys.argv[1:]:
    x=f.make(k); T=x.D+x.E; o=pathlib.Path("out")/k; n=f"academy-{k}"; m=STORE/"video"/f"{n}.mp4"; own=not m.exists(); m=R/f"assets/video/{n}.mp4" if own else m     # the film store is full. Newer films lie in the site itself
    run("-i",str(o/"video.mp4"),"-i",str(o/"sound.m4a"),"-map","0:v","-map","1:a","-c:v","copy","-c:a","copy","-movflags","+faststart",str(m))
    L=["WEBVTT",""]; q=0; C=[]
    for t,d,w,s in x.voice:
        s=s.split("|")[0]; C.append([round(t,2),s]); W=textwrap.wrap(s,42,break_on_hyphens=False); G=[W[i:i+2] for i in range(0,len(W),2)]
        if len(G)>1 and len(G[-1])==1 and len(G[-1][0])<16: W=textwrap.wrap(s,max(30,len(s)//(2*len(G))+5),break_on_hyphens=False); G=[W[i:i+2] for i in range(0,len(W),2)]
        z=sum(len(" ".join(g)) for g in G); a=t
        for g in G: q+=1; e=a+d*len(" ".join(g))/z; L+=[str(q),f"{ts(a)} --> {ts(min(T,e-.02 if g is not G[-1] else e+.15))}",*g,""]; a=e
    (R/f"assets/video/{n}.vtt").write_text("\n".join(L)); tt=[c for c in x.SC if c.n=="title"][0]; v=cv2.VideoCapture(str(m)); v.set(cv2.CAP_PROP_POS_MSEC,(tt.t0+tt.d*.62)*1000); ok,im=v.read(); assert ok; cv2.imwrite(str(R/f"assets/img/{n}.jpg"),cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,86,cv2.IMWRITE_JPEG_PROGRESSIVE,1])
    b=m.read_bytes(); D=json.loads(J.read_text()) if J.exists() else {}; s=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(m)])); D[k]=dict(t=x.t,s=round(s,2),date="2026-12-30",sha=hashlib.sha256(b).hexdigest(),src=x.src,c=C,**({"own":True} if own else {})); J.write_text(json.dumps(D,ensure_ascii=False,indent=1)+"\n"); print(k,round(s,1),"s",round(len(b)/1e6,1),"MB",q,"captions",flush=True)
V=sorted((STORE/"video").glob("*.mp4")); q=(STORE/"SHA256SUMS"); old=q.read_text().split("\n")[0].split()[-1] if q.exists() else ""; q.write_text("".join(f"{hashlib.sha256(v.read_bytes()).hexdigest()}  {('video/' if '/' in old else '')+v.name}\n" for v in V)); print(len(V),"films in the store")
