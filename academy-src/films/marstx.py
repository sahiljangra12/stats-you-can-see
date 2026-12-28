import numpy as np,cv2
r=np.random.default_rng(4); W,H=6000,3000; lat=(np.arange(H)+.5)/H*np.pi-np.pi/2; lon=(np.arange(W)+.5)/W*2*np.pi
from scipy.ndimage import map_coordinates,gaussian_filter
G=[r.normal(size=(64,64,64)).astype(np.float32) for _ in range(3)]
clat=np.cos(lat)[:,None]; X=clat*np.cos(lon); Y=clat*np.sin(lon); Z=np.repeat(np.sin(lat)[:,None],W,1)
def ns(f,g,sx=1): return map_coordinates(g,[(X*f*sx+100.3)%64,(Y*f*sx+77.7)%64,(Z*f+51.1)%64],order=1,mode="wrap")
a=sum(ns(f,G[i%3])/f**.85 for i,f in enumerate((1.6,3.1,6.3,12.7,25,51,101,203))); a=(a-a.mean())/a.std()
b=sum(ns(f,G[(i+1)%3])/f**.6 for i,f in enumerate((9,18,37,75,150,300))); b=(b-b.mean())/b.std()
h=.45*b+.3*a
for _ in range(1500):
    la=np.arcsin(r.uniform(-.97,.97)); lo=r.uniform(0,2*np.pi); R=.0035*r.pareto(1.7)+.0035; R=min(R,.09); i0=int((la+np.pi/2)/np.pi*H); j0=int(lo/2/np.pi*W); di=int(2*R/np.pi*H)+2; dj=int(2*R/np.cos(la)/2/np.pi*W)+2; I=np.arange(max(0,i0-di),min(H,i0+di)); J=np.arange(j0-dj,j0+dj)%W
    d=np.sqrt((lat[I][:,None]-la)**2+(((lon[J]-lo+np.pi)%(2*np.pi)-np.pi)*np.cos(la))**2)/R; s=min(1.6,.6+R*22); p=np.where(d<1,-1.5+2.2*d**2,.7*np.exp(-((d-1)/.22)**2))*s; h[np.ix_(I,J)]+=p*(d<1.9)*np.clip(1.2-r.random()*.8,0,1)
t=1/(1+np.exp(-2.1*(a-.15)))[...,None]; c=np.array((.62,.30,.145))*(1-t)+np.array((.23,.105,.062))*t; c=c*(1+.10*b[...,None]+.05*h[...,None]); pol=1/(1+np.exp(-(np.abs(Z)-.955+.012*a)*160))[...,None]; c=c*(1-pol)+np.array((.82,.80,.78))*pol
cv2.imwrite("tx/mars.png",(np.clip(c,0,1)[...,::-1]**(1/1.6)*255).astype(np.uint8)); h=(h-h.min())/(h.max()-h.min()); cv2.imwrite("tx/marsh.png",(h*65535).astype(np.uint16))
