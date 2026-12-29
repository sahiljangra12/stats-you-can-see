import sys,films11 as f; from kit import *
k=sys.argv[1]; x=f.make(k); T=[]
for c in x.SC:
    if c.n=="title": T.append((c.n,0,2.6)); continue
    n=len(c.q); I=range(n) if len(sys.argv)<3 else [i for i in range(n)]
    T+=[(c.n,i,c.e[i]-c.q[i]+(.35 if i<n-1 else .6)) for i in I]
if len(sys.argv)>2 and sys.argv[2]=="half": pass
x.stills(T,f"/tmp/st_{k}.png"); print(len(T))
