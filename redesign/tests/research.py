"""Every pair of variables in all ten datasets: result in the browser against SciPy and statsmodels. Then every study is done from start to finish."""
import asyncio,json,os,re,sys,warnings,itertools; import numpy as np,pandas as pd
from scipy import stats as s; import statsmodels.api as sm
from playwright.async_api import async_playwright
warnings.filterwarnings("ignore"); U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); DS=json.load(open("sl/json/datasets.json"))
JS="""async ({f,pairs,V,flt})=>{const R=await import('/stats-you-can-see/sl/js/research.js');let rows=R.csv(await (await fetch('/stats-you-can-see/data/'+f)).text());if(flt)rows=rows.filter(r=>r[flt[0]]===String(flt[1]));const M=Object.fromEntries(V.map(v=>[v.c,v]));return pairs.map(([x,y])=>{const a=R.analyse(rows,M[x],M[y]),w=R.words(a,M[x],M[y]);const t=JSON.stringify(w);return {bad:/NaN|undefined|Infinity/.test(t)?t:"",k:a.kind,n:a.n,v:a.kind==="numnum"?[a.l.r,a.l.b,a.l.se,a.l.p,a.sp]:a.kind==="two"?[a.w.d,a.w.lo,a.w.hi,a.w.p]:a.kind==="many"?[a.a.f,a.a.eta2,a.a.p]:a.kind==="logit"?[a.m.or,a.m.lo,a.m.hi,a.m.p]:[a.c.x,a.c.p,...(a.d?[a.d.d]:[])]};});}"""
def truth(d,x,y,V):
    X,Y=V[x],V[y]; q=d[[x,y]].copy()
    for c,v in((x,X),(y,Y)): q[c]=pd.to_numeric(q[c],errors="coerce") if v["ty"]=="num" else q[c]
    q=q.dropna(); yes=lambda c,v:"1" if "1" in set(q[c]) else sorted(set(q[c]))[-1]
    if X["ty"]=="num" and Y["ty"]=="num": l=s.linregress(q[x],q[y]); return "numnum",len(q),[l.rvalue,l.slope,l.stderr,l.pvalue,s.spearmanr(q[x],q[y])[0]]
    if Y["ty"]=="num":
        g=[a[y].values for _,a in sorted(q.groupby(x),key=lambda t:t[0])]
        if len(g)==2: t=s.ttest_ind(g[1],g[0],equal_var=False); c=t.confidence_interval(); return "two",len(q),[g[1].mean()-g[0].mean(),c.low,c.high,t.pvalue]
        a=s.f_oneway(*g); m=q[y].mean(); return "many",len(q),[a[0],sum(len(h)*(h.mean()-m)**2 for h in g)/((q[y]-m)**2).sum(),a[1]]
    b=(q[y]==yes(y,Y)).astype(float)
    if X["ty"]=="num":
        z=(q[x]-q[x].mean())/q[x].std(); m=sm.Logit(b,sm.add_constant(z)).fit(disp=0,maxiter=200,tol=1e-12); k=q[x].std(); ci=m.conf_int().iloc[1]/k; return "logit",len(q),[np.exp(m.params.iloc[1]/k),np.exp(ci[0]),np.exp(ci[1]),m.pvalues.iloc[1]]
    T=[[b[q[x]==k].sum(),(1-b[q[x]==k]).sum()] for k in sorted(set(q[x]))]; c=s.chi2_contingency(T,correction=False); return "table",len(q),[c[0],c[1]]+([T[1][0]/sum(T[1])-T[0][0]/sum(T[0])] if len(T)==2 else [])
async def main():
    bad=n=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); c=await b.new_context(viewport=dict(width=1280,height=900),accept_downloads=True); g=await c.new_page(); er=[]; g.on("pageerror",lambda e:er.append(str(e)[:300])); g.on("console",lambda m:er.append(m.text[:200]) if m.type=="error" else None)
        for D in DS:
            V={v["c"]:v for v in D["V"]}; use=[v for v in D["V"] if v["ty"]!="id"]; P=[(x["c"],y["c"]) for y in use if y["ty"]!="cat" for x in use if x["c"]!=y["c"]]
            flt=D.get("filter"); P=[q for q in P if not(flt and flt[0] in q)]; d=pd.read_csv("data/"+D["f"],dtype=str,keep_default_na=False,na_values=[""])
            if flt: d=d[d[flt[0]]==str(flt[1])]
            await g.goto(U+"privacy/" if os.path.exists("privacy") else U+"about/"); R=await g.evaluate(JS,dict(f=D["f"],pairs=P,V=D["V"],flt=flt))
            for (x,y),r in zip(P,R):
                n+=1; k,N,t=truth(d,x,y,V)
                good=r["k"]==k and r["n"]==N and not r["bad"] and all((v is not None) and (np.isclose(v,w,rtol=2e-3,atol=1e-9) or (w<1e-12 and v<1e-9)) for v,w in zip(r["v"],t))
                if not good: bad+=1; print("FAIL",D["s"],x,y,k,N,r,t)
            # full study
            await g.goto(U+f"research/{D['s']}/"); await g.wait_for_selector("#panel h2"); nx=lambda:g.locator("[data-go]").last.click()
            async def ok(w,cond):
                nonlocal n,bad; n+=1
                if not cond: bad+=1; print("FAIL",D["s"],w)
            await nx(); await g.locator("[data-idea]").first.click(); await nx(); await g.locator('[data-take="question"]').click(); await nx()
            await g.locator('[data-k="population"]').fill("P <b>x</b>"); await g.locator('[data-k="sample"]').fill("S"); await nx(); await nx(); await g.locator("[data-c]").first.check(); await nx(); await g.locator('[data-take="hyp"]').click(); await nx()
            await g.locator('[data-r="method"]').last.click(); await ok("wrong method is explained",await g.locator(".note.no").count()==1); await g.locator('[data-r="method"]').first.click(); await ok("right method is confirmed",await g.locator(".note.ok").count()==1); await nx()
            t=await g.locator("#panel").inner_text(); await ok("results",not re.search("NaN|undefined",t)); await g.locator('[data-k="interp"]').fill("I"); await nx(); await g.locator('[data-c]').first.check(); await nx()
            await g.locator("[data-fin]").click(); await ok("missing part named","summary" in await g.locator("body").inner_text()); await g.locator('[data-k="summary"]').fill("Sum"); await g.locator("[data-fin]").click(); await ok("finished",(await g.locator("[data-fin]").inner_text())=="Finished")
            async with g.expect_download() as dl: await g.locator('[data-rep="md"]').click()
            f=open(await (await dl.value).path()).read(); await ok("report",all(q in f for q in("P <b>x</b>","Sum","## Limitations",D["lic"])) and "undefined" not in f and "NaN" not in f)
            await g.reload(); await g.wait_for_selector("#rep"); await ok("kept after reload",await g.locator('[data-k="summary"]').input_value()=="Sum")
        await g.goto(U+"research/"); await ok("list of studies",await g.locator("#mine li").count()==len(DS))
        for e in er: bad+=1; print("ERROR",e)
        await b.close()
    print(f"{n-bad} of {n} checks passed on {len(DS)} datasets"); return bad
if __name__=="__main__": sys.exit(1 if asyncio.run(main()) else 0)
