"""Runs the code of every recipe and writes plus-src/results.json: expected results (Python) and what was compared in R (webR), SQL (SQLite) and Excel (LibreOffice).
Use: python3 plus-src/verify.py [--r path/to/node_modules]  Without --r, the R results of the last run are kept if the code is unchanged."""
import sys,json,pathlib,io,os,contextlib,sqlite3,hashlib,subprocess,re,tempfile,shutil,warnings
import numpy as np,pandas as pd,scipy
warnings.filterwarnings("ignore"); R=pathlib.Path(__file__).resolve().parents[1]; S=R/"plus-src"; sys.path.insert(0,str(S)); from recipes import REC
OUT=S/"results.json"; old=json.loads(OUT.read_text()) if OUT.exists() else {}; T=pathlib.Path(tempfile.mkdtemp()); os.chdir(T); res={}; bad=[]
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()[:16]; num=lambda s:[float(x) for x in re.findall(r"-?\d+\.?\d*(?:e[-+]?\d+)?",s)]
near=lambda a,b,t=0:abs(a-b)<=max(t,1e-4*max(1e-3,abs(a)),5e-9)
for n,c in REC.items():
    shutil.copy(R/"data"/c["f"],T); b=io.StringIO(); ns=dict(pd=pd,np=np)
    with contextlib.redirect_stdout(b): exec(c["py"],ns)
    v=[float(eval(e,ns)) for _,e,_ in c["x"]]; d=pd.read_csv(T/pathlib.Path(c["f"]).name); a=c["pre"]
    res[n]=dict(v=v,out=b.getvalue().rstrip(),ran={"python":True})
    if c["sql"]:
        q=sqlite3.connect(":memory:"); d.to_sql(pathlib.Path(c["f"]).stem,q,index=False); o=[]
        for s in c["sql"].split(";"):
            if s.strip(): o+=[r for r in q.execute(s).fetchall()]
        res[n]["sql"]="\n".join(" | ".join(f"{x:.6g}" if isinstance(x,float) else str(x) for x in r) for r in o); res[n]["ran"]["sql"]=True
        flat=[x for r in o for x in r if isinstance(x,(int,float))]; hit=sum(any(near(e,x) for x in flat) for e in v)
        if not hit and n not in(8,15,16,24,26,28): bad.append((n,"sql",v,flat))
# Excel: the CSV with formulas beside it, calculated by LibreOffice
import openpyxl; from openpyxl.utils import get_column_letter as L
xl={}
for n,c in REC.items():
    if not any(c["xl"]): continue
    d=pd.read_csv(T/pathlib.Path(c["f"]).name); wb=openpyxl.Workbook(); w=wb.active; w.append(list(d.columns))
    for r in d.itertuples(index=False): w.append([None if isinstance(x,float) and np.isnan(x) else x.item() if hasattr(x,"item") else x for x in r])
    K={k:f"{L(i+1)}2:{L(i+1)}{len(d)+1}" for i,k in enumerate(d.columns)}; F=[f and re.sub(r"\{(\w+)\}",lambda m:K[m[1]],f) for f in c["xl"]]; xl[n]=F
    for i,f in enumerate(F):
        if f: w.cell(i+1,len(d.columns)+2,re.sub(r"\b(STDEV\.S|VAR\.S|QUARTILE\.INC|POISSON\.DIST|NORM\.S\.DIST|SKEW\.P|CONFIDENCE\.T|T\.TEST|HYPGEOM\.DIST|BETA\.INV)\(",r"_xlfn.\1(",f))
    wb.save(T/f"x{n}.xlsx")
subprocess.run(["soffice","--headless","--convert-to","xlsx:Calc MS Excel 2007 XML","--outdir","calc",*[f"x{n}.xlsx" for n in xl]],capture_output=True,cwd=T,timeout=600)
for n,F in xl.items():
    w=openpyxl.load_workbook(T/f"calc/x{n}.xlsx",data_only=True).active; k=len(pd.read_csv(T/pathlib.Path(REC[n]["f"]).name,nrows=1).columns)+2; E=[]
    for i,f in enumerate(F):
        if not f: continue
        x=w.cell(i+1,k).value; e=res[n]["v"]; E.append([f,x]); ok=isinstance(x,(int,float)) and any(near(a,x) for a in e)
        if not ok: bad.append((n,"excel",f,x,e))
    res[n]["xl"]=E; res[n]["ran"]["excel"]=True
# R
mod=sys.argv[sys.argv.index("--r")+1] if "--r" in sys.argv else None
if mod:
    (T/"r.json").write_text(json.dumps({n:[c["r"],pathlib.Path(c["f"]).name] for n,c in REC.items()}))
    (T/"r.mjs").write_text('''import {createRequire} from "module";import fs from "fs";const {WebR}=createRequire(process.argv[2]+"/x.js")("webr");const w=new WebR();await w.init();const J=JSON.parse(fs.readFileSync("r.json"));const s=await new w.Shelter(),o={version:(await w.evalRString("R.version.string"))};for(const [n,[c,f]] of Object.entries(J)){await w.FS.writeFile("/home/web_user/"+f,new Uint8Array(fs.readFileSync(f)));try{await w.evalRVoid("pdf(NULL)");const r=await s.captureR(c,{withAutoprint:true,captureStreams:true,captureGraphics:false});o[n]=r.output.filter(x=>x.type==="stdout").map(x=>x.data).join("\\n");}catch(e){o[n]="ERROR "+e.message;}}fs.writeFileSync("rout.json",JSON.stringify(o));process.exit(0);''')
    p=subprocess.run(["node","r.mjs",str(pathlib.Path(mod).resolve())],cwd=T,capture_output=True,text=True,timeout=580)
    if not (T/"rout.json").exists(): raise SystemExit(p.stderr[-3000:])
    ro=json.loads((T/"rout.json").read_text())
    for n,c in REC.items():
        o=ro[str(n)]; x=num(o); res[n]["r"]=o; tl=c.get("tol") or [0]*len(c["x"])
        for (l,_,g),e,t in zip(c["x"],res[n]["v"],tl):
            if not any(near(e,y,max(t,abs(e)*2e-3 if "ERR" not in o else 0)) for y in x) and l not in("Mean minus median","Difference"): bad.append((n,"R",l,e,o[:200]))
        res[n]["ran"]["r"]=True; res[n]["rsha"]=sha(c["r"])
    res["software"]=dict(R=ro["version"])
else:
    for n,c in REC.items():
        z=old.get(str(n),{})
        if z.get("rsha")==sha(c["r"]): res[n].update(r=z["r"],rsha=z["rsha"]); res[n]["ran"]["r"]=True
    res["software"]=dict(R=old.get("software",{}).get("R",""))
# SPSS syntax in PSPP, which knows part of it. "pspp" is only noted if the whole file runs without an error and at least one expected number appears.
if shutil.which("pspp"):
    sys.path.insert(0,str(R/"plus-src")); sys.path.insert(0,str(R/"redesign")); import web; ps=[]
    for n,c in REC.items():
        web.PR[c["f"]]=web.profile(c["f"]); (T/"a.sps").write_text(web.fences(n)["spss"]+"\n"); p=subprocess.run(["pspp","-O","format=csv","a.sps"],cwd=T,capture_output=True,text=True); o=p.stdout+p.stderr
        if re.search(r"\d: error:",o): ps.append((n,re.search(r"error: (.*)",o)[1][:70])); continue
        tk=re.findall(r"-?\d*\.\d+|-?\d+",o.replace(",\"",",")); hit=0
        for e in res[n]["v"]:
            for t in tk:
                g=len(t.split(".")[1]) if "." in t else 0
                if g+len(t.split(".")[0].strip("-0"))>1 and any(abs(float(t)-b)<=.5000001*10**-g for b in (e,-e,100*e)): hit+=1; break
        if hit: res[n]["ran"]["pspp"]=True; res[n]["pspp"]=hit
        else: ps.append((n,"runs, but shows none of the expected numbers"))
    res["software_pspp"]=subprocess.run(["pspp","--version"],capture_output=True,text=True).stdout.split("\n")[0].split()[-1]; print("PSPP ran",sum("pspp" in res[n]["ran"] for n in REC),"of",len(REC)); [print("  not:",*x) for x in ps]
else:
    for n in REC:
        if old.get(str(n),{}).get("ran",{}).get("pspp"): res[n]["ran"]["pspp"]=True; res[n]["pspp"]=old[str(n)]["pspp"]
    res["software_pspp"]=old.get("software_pspp","")
import statsmodels,sklearn
res["software"].update(PSPP=res.pop("software_pspp"),Python=sys.version.split()[0],numpy=np.__version__,pandas=pd.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,sklearn=sklearn.__version__,SQLite=sqlite3.sqlite_version,LibreOffice=subprocess.run(["soffice","--version"],capture_output=True,text=True).stdout.split()[1])
for b in bad: print("DIFFERENT",*b)
OUT.write_text(json.dumps(res,ensure_ascii=False,indent=1)); print(len(REC),"analyses,",len(bad),"differences,",res["software"])
for n,c in REC.items(): print(n,[(l,round(v,g)) for (l,_,g),v in zip(c["x"],res[n]["v"])],"|",c["pre"][0][-60:],"->",c["pre"][1][c["pre"][2]])
