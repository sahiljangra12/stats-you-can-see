import json,numpy as np
from samp import load,SR
J=json.load(open("samp.json")); n=1<<19
for k,L in J.items():
    if k in("timp","roll"): continue
    D=[]
    for x in L:
        g=round(x[1]); 
        if k=="clst": g=round(x[1]+.45)
        if k=="clar" and x[1]>89: g=90
        y=load(x[0]).mean(1); y=y[int(.1*SR):int(1.6*SR)]; S=abs(np.fft.rfft(y*np.hanning(len(y)),n)); F=np.fft.rfftfreq(n,1/SR); e=[];w=[]
        for h in(1,2,3,4):
            c=440*2**((g-69)/12)*h; m=np.where((F>c*2**(-.7/12))&(F<c*2**(.7/12)))[0]
            if not len(m): continue
            j=m[S[m].argmax()]; e.append(69+12*np.log2(F[j]/h/440)); w.append(S[j])
        i=int(np.argmax(w)); p=e[i]; D.append((p-g,p-x[1])); x[1]=float(p)
    D=np.array(D); print(k,"tuning",np.round(np.percentile(D[:,0],[0,25,50,75,100]),2),"largest change",round(abs(D[:,1]).max(),2))
json.dump(J,open("samp.json","w"))
