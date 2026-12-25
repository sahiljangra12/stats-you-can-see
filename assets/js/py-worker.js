import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";
let py,ready,buf=[];const have=new Set();
const say=(t,x={})=>postMessage({t,...x});
async function boot(){say("status",{msg:"Starting Python…"});py=await loadPyodide();py.setStdout({batched:s=>buf.push(s+"\n")});py.setStderr({batched:s=>buf.push(s+"\n")});
 say("status",{msg:"Loading pandas and charts…"});await py.loadPackage(["numpy","pandas","matplotlib"]);
 await py.runPythonAsync(`
import warnings, matplotlib; matplotlib.use("AGG")
import matplotlib.pyplot as plt, pandas as pd, io, base64
warnings.filterwarnings("ignore")
pd.set_option("display.max_rows", 14, "display.max_columns", 12, "display.width", 110)
plt.rcParams.update({"figure.figsize":(7.2,4.2),"figure.dpi":130,"axes.spines.top":False,"axes.spines.right":False,"font.size":11,"axes.prop_cycle":plt.cycler(color=["#1257d6","#c9580a","#0b7d58","#8a3ffc","#c2255c"])})
plt.show = lambda *a, **k: None
def _show(r):
    if r is None: return None
    if isinstance(r, pd.Series): r = r.to_frame(r.name if r.name is not None else "value")
    if isinstance(r, pd.DataFrame): return ("html", r.to_html(max_rows=12, border=0, classes="df"))
    if type(r).__module__.startswith("matplotlib") or (isinstance(r,(list,tuple)) and len(r) and type(r[0]).__module__.startswith("matplotlib")): return None
    if type(r).__name__ in ("ndarray",) and r.dtype==object: return None
    return ("text", repr(r) if not hasattr(r,"item") else repr(r.item()))
def _figs():
    o=[]
    for n in plt.get_fignums():
        b=io.BytesIO(); plt.figure(n).savefig(b, format="png", bbox_inches="tight"); o.append(base64.b64encode(b.getvalue()).decode())
    plt.close("all"); return o
`);say("ready");}
function tidy(e){const L=String(e.message||e).trim().split("\n");const k=L.findIndex(x=>x.includes('File "<exec>"'));return (k>=0?["Something went wrong:",...L.slice(k)]:L.slice(-4)).join("\n").replace(/File "<exec>", line/g,"Line").replace(/, in <module>/g,"");}
onmessage=async m=>{const d=m.data;try{await (ready??=boot());}catch(e){ready=null;return say("done",{id:d.id,err:"Python could not start. Check your internet connection and try again."});}
 if(d.t==="boot")return;buf=[];
 try{for(const f of d.files||[]){if(have.has(f.name))continue;say("status",{msg:"Opening "+f.name+"…"});const r=await fetch(f.url);if(!r.ok)throw new Error("Could not open "+f.name);py.FS.writeFile(f.name,new Uint8Array(await r.arrayBuffer()));have.add(f.name);}
  if(/\bscipy\b/.test(d.code)){say("status",{msg:"Loading the statistics library…"});await py.loadPackage("scipy",{messageCallback:()=>{}});buf=[];}
  for(const [re,pk] of [[/\bsklearn\b/,"scikit-learn"],[/\bstatsmodels\b/,"statsmodels"]])if(re.test(d.code)){say("status",{msg:"Loading "+pk+", only the first time…"});await py.loadPackage(pk,{messageCallback:()=>{}});buf=[];}
  say("status",{msg:"Running…"});const ns=py.globals.get("dict")();ns.set("__name__","__main__");let err=null,html=null,text=null;
  try{const r=await py.runPythonAsync(d.code,{globals:ns,filename:"<exec>"});const f=py.globals.get("_show");const s=f(r);if(s){const a=s.toJs();a[0]==="html"?html=a[1]:text=a[1];s.destroy();}if(r&&r.destroy)r.destroy();}catch(e){err=tidy(e);}
  const fg=py.globals.get("_figs")(),figs=fg.toJs();fg.destroy();let pass=null;
  if(!err&&d.check){try{pass=!!(await py.runPythonAsync("bool("+d.check+")",{globals:ns}));}catch(e){pass=false;}}
  ns.destroy();say("done",{id:d.id,out:buf.join(""),html,text,figs,err,pass});}
 catch(e){say("done",{id:d.id,out:buf.join(""),err:String(e.message||e)});}};
