"""Small data for the experiments: writes academy/assets/sim-data.js from the open files in data/academy/.  python3 academy-src/sim_data.py"""
import base64,json,pathlib
import numpy as np,pandas as pd
R=pathlib.Path(__file__).resolve().parents[1]; D=R/"data/academy"; b=lambda a:base64.b64encode(a.tobytes()).decode()
P=np.loadtxt(D/"picture.csv",delimiter=","); p=P.reshape(48,2,72,2).mean((1,3)).round().astype("uint8")
w=pd.read_csv(D/"words.csv",index_col="word_"); g=w.group_.drop("ALL"); total=w.loc["ALL"].iloc[1:].to_numpy(float); N=w.drop("ALL").iloc[:,1:].to_numpy(float)
S=np.maximum(0,np.log(np.maximum(N,1e-9)/(N.sum(1,keepdims=True)*total/total.sum())))
def arrows(M,k):
    U,s,_=np.linalg.svd(M,full_matrices=False); E=U[:,:k]*np.sqrt(s[:k]); m=abs(E).max(); return (E/m*32767).round().astype("<i2")
raw=N/np.linalg.norm(N,axis=1,keepdims=True); cos=raw@raw.T
c=pd.read_csv(D/"climate.csv")
o=dict(pic=b(p),words=list(g.index),group=list(g),arrows=b(arrows(S,50)),raw=b((cos.clip(0,1)*65535).round().astype("<u2")),
 climate={k:[round(float(x),3) for x in c[k]] for k in ("temperature","co2","other_gases","particles","volcanoes","sun")})
f=R/"academy/assets/sim-data.js"; f.write_text("/* Written by academy-src/sim_data.py from data/academy/. Do not edit. */\nexport default "+json.dumps(o,ensure_ascii=False,separators=(",",":"))+";\n"); print(f.stat().st_size)
