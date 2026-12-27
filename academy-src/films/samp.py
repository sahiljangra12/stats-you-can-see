import numpy as np,soundfile as sf,re,glob,json,os,scipy.signal as sg
R="vsco/"; SR=48000
DIR=dict(piano="Keys/Upright Piano",organ="Keys/Organ/Quiet",glock="Percussion/Glock",marimba="Percussion/Marimba",timp="Percussion/Timpani",roll="Percussion/Timpani/Rolls",xylo="Percussion/Xylo",cpizz="Strings/Cello Section/pizzT",cello="Strings/Cello Section/susvib",harp="Strings/Harp",bpizz="Strings/Solo Contrabass/Pizz",bass="Strings/Solo Contrabass/SusVib",solo="Strings/Solo Violin/Arco Vib",viola="Strings/Viola Section/susvib",vpizz="Strings/Violin Section/Pizz",trem="Strings/Violin Section/Trem",violins="Strings/Violin Section/susVib",bnst="Woodwinds/Bassoon/stac",bassoon="Woodwinds/Bassoon/vib",clst="Woodwinds/Clarinet/stac",clar="Woodwinds/Clarinet/susLong",flute="Woodwinds/Flute/susvib",oboe="Woodwinds/Oboe/Vib",horn="Brass/F Horn/sus")
N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def load(f):
    y,r=sf.read(f,always_2d=True); y=y.astype(np.float32); y=y if y.shape[1]==2 else np.repeat(y,2,1); m=np.abs(y).max(1); p=m.max(); i=int(np.argmax(m>p*.04)); i=max(0,i-int(.004*r)); y=y[i:]
    return (sg.resample_poly(y,SR,r,axis=0).astype(np.float32) if r!=SR else y)/max(p,1e-6)
def pitch(y,guess=None):
    m=y.mean(1); a=m[int(.12*SR):int(.12*SR)+32768]; 
    if len(a)<8000: a=m[:16384]
    n=1<<18; S=np.abs(np.fft.rfft(a*np.hanning(len(a)),n)); f=lambda q:q*n/SR; c=np.arange(24,100,.05); s=np.zeros(len(c)); L=np.log(S/S.max()+1e-3)+6.91
    for h in(1,2,3,4,5): x=f(440*2**((c-69)/12)*h); x=np.minimum(x,len(L)-2).astype(int); s+=np.maximum.reduce([L[x-1],L[x],L[x+1]])*(1,.8,.6,.45,.35)[h-1]
    for h in(.5,1.5,): x=np.minimum(f(440*2**((c-69)/12)*h),len(L)-2).astype(int); s-=L[x]*.45
    if guess is not None: s=np.where(abs(c-guess)<.8,s,-9)
    return float(c[int(s.argmax())])
if __name__=="__main__":
    J={}
    for k,d in DIR.items():
        L=[]
        for f in sorted(glob.glob(R+d+"/*.wav")):
            b=os.path.basename(f); mm=re.search(r"_([A-G]#?)(-?\d)[_.]",b); num=None
            if mm: num=N[mm[1][0]]+("#" in mm[1])+12*(int(mm[2])+1)
            elif k=="piano": num=21+int(re.search(r"_(\d+)\.wav",b)[1])*2
            elif k=="organ": num=int(re.search(r"_(\d{3})_",b)[1])%100 if 0 else int(re.search(r"_(\d{3})_",b)[1])-100
            v=re.search(r"(?:v|dyn)(\d)",b); L.append([f,num,int(v[1]) if v else 1,pitch(load(f))])
        D=[x[3]-x[1] for x in L if x[1] is not None]
        off=0
        if D: h=np.round(np.array(D)); u,c=np.unique(h,return_counts=True); off=float(u[c.argmax()]); print(k,len(L),"offset",off,"share",round(c.max()/len(D),2),"range",min(x[1] for x in L)+off,max(x[1] for x in L)+off,dict(zip(u,c)) if c.max()/len(D)<.8 else "")
        else: print(k,[(os.path.basename(x[0])[:18],round(x[3],1)) for x in L])
        J[k]=[[f,(pitch(load(f),n+off) if n is not None else p),v] for f,n,v,p in L]
    json.dump(J,open("samp.json","w"))
