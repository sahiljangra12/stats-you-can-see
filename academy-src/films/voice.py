import sys,json,pathlib,hashlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro; from scripts import F
K=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin'); D=pathlib.Path('voice'); D.mkdir(exist_ok=True)
for f in sys.argv[1:] or F:
    for s,L in F[f]["L"]:
        for i,l in enumerate(L):
            t=l.split("|")[-1]; h=hashlib.md5((t+"94").encode()).hexdigest()[:10]; p=D/f"{h}.wav"
            if p.exists(): continue
            a,r=K.create(t,voice="af_heart",speed=.94,lang="en-us"); e=np.abs(a)>.006; j=np.where(e)[0]; a=a[max(0,j[0]-int(.03*r)):j[-1]+int(.09*r)]; a[-int(.05*r):]*=np.linspace(1,0,int(.05*r)); sf.write(p,a,r)
    print(f,"done",flush=True)
