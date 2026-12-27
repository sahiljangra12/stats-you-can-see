"""pictures that are put on 3D things"""
import json,numpy as np,cv2
P=np.loadtxt("/home/claude/stats-you-can-see/data/academy/picture.csv",delimiter=","); U,s,V=np.linalg.svd(P,full_matrices=False)
for k in (1,2,5,10,20,96): cv2.imwrite(f"tx/l{k}.png",cv2.resize(np.clip((U[:,:k]*s[:k])@V[:k],0,255).astype(np.uint8),None,fx=8,fy=8,interpolation=cv2.INTER_NEAREST))
# land from Natural Earth (public domain)
t=json.load(open("/tmp/wa/package/land-50m.json")); sc,tr=t["transform"]["scale"],t["transform"]["translate"]; A=[]
for a in t["arcs"]: A.append(np.cumsum(np.array(a),0)*sc+tr)
def ringp(r): L=[]; [L.extend((A[i] if i>=0 else A[~i][::-1])[1 if L else 0:]) for i in r]; return np.array(L)
W,H=4096,2048; m=np.zeros((H,W),np.uint8); gs=t["objects"]["land"]["geometries"]
for g in gs:
    for poly in (g["arcs"] if g["type"]=="MultiPolygon" else [g["arcs"]]):
        for j,r in enumerate(poly): p=ringp(r); q=np.stack([(p[:,0]+180)/360*W,(90-p[:,1])/180*H],1).round().astype(np.int32); cv2.fillPoly(m,[q],255 if j==0 else 0)
r=np.random.default_rng(1); n=sum(cv2.resize(r.random((8*2**k,16*2**k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/1.7**k for k in range(7)); n=(n-n.min())/(n.max()-n.min()); lat=np.abs(np.linspace(90,-90,H))[:,None]
dry=np.exp(-((lat-24)/9)**4)*np.clip(.55+1.1*(n-.4),0,1); wet=np.exp(-(lat/14)**2); land=(np.stack([.05+.05*n,.13+.10*n,.09+.07*n],-1)*(1-dry[...,None])+np.stack([.16+.08*n,.36+.10*n,.52+.12*n],-1)*dry[...,None])*(1-.45*wet[...,None]); ice=np.clip((lat-62+18*(n-.5))/8,0,1)[...,None]; land=land*(1-ice)+np.array([.82,.80,.78])*ice; sea=np.array([.16,.07,.022])*(.7+.5*n[...,None]); a=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)[...,None]/255
im=sea*(1-a)+land*a; c=sum(cv2.resize(r.random((6*2**k,12*2**k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/1.55**k for k in range(8)); c=(c-c.min())/(c.max()-c.min()); c=np.clip((c-.53)*4.2,0,1)[...,None]*.75; im=im*(1-c)+.86*c
cv2.imwrite("tx/earth.png",(np.clip(im,0,1)**(1/2.2)*255).astype(np.uint8)); cv2.imwrite("tx/rough.png",(255*(.22+.6*np.maximum(a,c)))[...,0].astype(np.uint8))
# corona of the eclipse
S=2048; y,x=np.mgrid[0:S,0:S].astype(np.float32); x=(x-S/2)/(S/2); y=(y-S/2)/(S/2); R=np.hypot(x,y); th=np.arctan2(y,x); rr=.16; q=np.random.default_rng(5); st=np.zeros_like(R)
for k in range(46): b=q.uniform(-np.pi,np.pi); w=q.uniform(.03,.16); st+=q.uniform(.2,1)*np.exp(-((np.angle(np.exp(1j*(th-b)))/w)**2))*np.exp(-(R-rr)/q.uniform(.06,.3))
d=np.clip(R-rr,0,9); I=np.exp(-d/.035)*1.4+.55*np.exp(-d/.11)+.35*st; I[R<rr]=0; I=np.clip(I,0,1.6)/1.6; I*=np.clip(1-R/.98,0,1)**1.6; I=np.where(R<rr,0,I); cv2.imwrite("tx/corona.png",(np.stack([I*1.0,I*.95,I*.90],-1)**(1/2.2)*255).clip(0,255).astype(np.uint8))
