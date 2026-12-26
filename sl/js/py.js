/* Python for the coding playground: one worker that remembers its variables, like a real session. */
import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";
let py,ready,ns,buf=[];const have=new Set(),say=(t,x={})=>postMessage({t,...x});
async function boot(){say("status",{msg:"Starting Python…"});py=await loadPyodide();py.setStdout({batched:s=>buf.push(s+"\n")});py.setStderr({batched:s=>buf.push(s+"\n")});say("status",{msg:"Loading pandas and charts…"});await py.loadPackage(["numpy","pandas","matplotlib"]);
await py.runPythonAsync(`
import warnings, sys, types, json, io, base64, matplotlib; matplotlib.use("AGG")
import matplotlib.pyplot as plt, pandas as pd, numpy as np
warnings.filterwarnings("ignore")
pd.set_option("display.max_rows", 14, "display.max_columns", 12, "display.width", 100)
plt.rcParams.update({"figure.figsize":(7.2,4.4),"figure.dpi":130,"axes.spines.top":False,"axes.spines.right":False,"font.size":11,"axes.prop_cycle":plt.cycler(color=["#6366f1","#f59e0b","#10b981","#ec4899","#f97360"])})
plt.show = lambda *a, **k: None
def _show(r):
    if r is None or type(r).__module__.startswith("matplotlib") or (isinstance(r,(list,tuple)) and len(r) and type(r[0]).__module__.startswith("matplotlib")): return None
    if type(r).__name__=="ndarray" and r.dtype==object: return None
    return repr(r.item() if isinstance(r,np.generic) else r)
def _figs():
    o=[]
    for n in plt.get_fignums():
        b=io.BytesIO(); plt.figure(n).savefig(b,format="png",bbox_inches="tight"); o.append(base64.b64encode(b.getvalue()).decode())
    plt.close("all"); return o
def _vars(ns):
    o=[]
    for k,v in list(ns.items()):
        if k.startswith("_") or isinstance(v,types.ModuleType): continue
        t=type(v).__name__; view=0
        try:
            if isinstance(v,pd.DataFrame): s=f"{v.shape[0]:,} rows, {v.shape[1]} columns"; view=1
            elif isinstance(v,pd.Series): s=f"{len(v):,} values"; view=1
            elif isinstance(v,np.ndarray): s="shape "+" × ".join(map(str,v.shape)); view=1 if v.ndim in (1,2) and v.size else 0
            elif isinstance(v,(list,tuple,dict,set)): s=f"{len(v)} items: "+repr(v)
            elif callable(v): s="function"
            else: s=repr(v.item() if isinstance(v,np.generic) else v)
        except Exception: s=""
        o.append([k,t,s[:80],view])
    return json.dumps(o)
def _view(v):
    d=v if isinstance(v,pd.DataFrame) else v.to_frame(v.name if v.name is not None else "value") if isinstance(v,pd.Series) else pd.DataFrame(v)
    return json.dumps({"n":len(d),"csv":d.head(200).to_csv()})
`);ns=fresh();say("ready",{v:"Python "+py.runPython("sys.version.split()[0]")});}
const fresh=()=>{const d=py.globals.get("dict")();d.set("__name__","__main__");return d;};
const tidy=e=>{const L=String(e.message||e).trim().split("\n"),k=L.findIndex(x=>x.includes('File "<code>"'));return (k>=0?["Traceback (most recent call last):",...L.slice(k)]:L.slice(-3)).join("\n");};
async function need(code){for(const [re,pk] of [[/\bscipy\b/,"scipy"],[/\bsklearn\b/,"scikit-learn"],[/\bstatsmodels\b/,"statsmodels"]])if(re.test(code)){say("status",{msg:"Loading "+pk+"…"});await py.loadPackage(pk,{messageCallback:()=>{}});}}
onmessage=async m=>{const d=m.data;try{await (ready??=boot());}catch(e){ready=null;return say("done",{id:d.id,err:"Python could not start. Check your internet connection and try again.",dead:true});}
 if(d.t==="view"){let r=null;try{const f=py.globals.get("_view");r=f(ns.get(d.name));f.destroy();}catch(e){}return say("done",{id:d.id,view:r});}
 buf=[];let err=null,text=null,pass=null;
 try{for(const f of d.files||[]){if(have.has(f.name))continue;say("status",{msg:"Opening "+f.name+"…"});const r=await fetch(f.url);if(!r.ok)throw new Error("Could not open "+f.name);py.FS.writeFile(f.name,new Uint8Array(await r.arrayBuffer()));have.add(f.name);}
  await need(d.code);buf=[];say("status",{msg:"Running…"});if(d.t==="run"){ns.destroy();ns=fresh();}
  try{const r=await py.runPythonAsync(d.code,{globals:ns,filename:"<code>"}),f=py.globals.get("_show");text=f(r)??null;f.destroy();if(r&&r.destroy)r.destroy();}catch(e){err=tidy(e);}
  if(!err&&d.check){try{pass=!!(await py.runPythonAsync("bool("+d.check+")",{globals:ns}));}catch(e){pass=false;}}
  const a=py.globals.get("_figs"),q=a(),figs=q.toJs();q.destroy();a.destroy();const v=py.globals.get("_vars"),vars=v(ns);v.destroy();say("done",{id:d.id,out:buf.join(""),text,err,figs,pass,vars:JSON.parse(vars)});
 }catch(e){say("done",{id:d.id,err:String(e.message||e)});}};
