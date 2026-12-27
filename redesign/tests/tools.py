"""Every playground tool in a real browser: extremes, buttons, reset, exports, challenge, and a comparison with independent calculations."""
import asyncio,json,os,sys,re,numpy as np
from scipy import stats as s
from playwright.async_api import async_playwright
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); sys.path[:0]=["redesign","redesign/content"]; import playground
WIN={"mean-median":[("ed","18, 22, 25, 27, 29, 31, 34, 38, 95, 95, 95, 95, 95, 95")],"spread":[("ed","22, 30, 38, 50, 62, 70, 78")],"outliers":[("seg","z"),("far",70)],"probability":[("a",50),("b",50)],"coins-dice":[("n",20000)],"bayes":[("sp",99.5),("se",100)],"normal":[("s",8),("a",154),("b",186)],"sampling":[("seg","near"),("n",250)],"central-limit":[("n",100),("k",10000)],"confidence":[("c",95),("n",60)],"bootstrap":[("seg","mean"),("ed",", ".join(str(v) for v in [12,15,18,18,21,24,25,28,30,34,41,55,90,14,16,19,20,22,26,27,31,33,36,44,52,71]))],"hypothesis-test":[("n",150),("sd",4),("d",3)],"p-value":[("d",.7),("n",33)],"power":[("d",.3),("n",240)],"correlation":[("seg","curve"),("r",.9)],"regression":[("a",1.8),("b",.55)],"residuals":[("seg","curve"),("seg","2")],"overfitting":[("d",12),("n",80),("e",.5)],"classification":[("t",100)],"multiple-testing":[("m",60),("re",30),("d",4.5),("seg","bh")],"simpson":[("a",.7),("g",-6),("o",3)],"calibration":[("q",2),("b",4)],"regularization":[("n",60),("p",9),("l",.3)]}
SET="(a)=>{const e=document.getElementById('c-'+a[0]);e.value=a[1];e.dispatchEvent(new Event('input',{bubbles:true}))}"
f=lambda t:float(re.sub(r"[^\d.\-−]","",t).replace("−","-") or "nan")
async def main():
    bad=0; n=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); c=await b.new_context(viewport=dict(width=1280,height=900),accept_downloads=True); g=await c.new_page(); er=[]
        g.on("pageerror",lambda e:er.append(str(e)[:200])); g.on("console",lambda m:er.append(m.text[:200]) if m.type=="error" and "ERR_" not in m.text else None)
        rd=lambda:g.evaluate("[...document.querySelectorAll('#rd .rd')].map(e=>[e.querySelector('span').textContent,e.querySelector('b').textContent])")
        async def ok(name,cond,info=""):
            nonlocal bad,n; n+=1
            if not cond: bad+=1; print("FAIL",name,info)
        for t in playground.TOOLS:
            k=t["s"]; await g.goto(U+f"playground/{k}/"); await g.wait_for_selector("#cv"); await g.locator("[data-o]").nth(t["a"]).click(); await ok(k+" prediction",(await g.locator("#fb").inner_text()).startswith("Right."))
            segs=await g.evaluate("[...document.querySelectorAll('#cs .seg button')].length"); rs=await g.evaluate("[...document.querySelectorAll('#cs input[type=range]')].map(e=>[e.id.slice(2),e.min,e.max])")
            async def sane(w):
                T=" ".join(sum(await rd(),[]))+(await g.locator("#why").inner_text()); await ok(f"{k} {w}",not re.search(r"NaN|undefined|Infinity",T),T[:160])
            for i in range(max(1,segs)):
                if segs: await g.locator("#cs .seg button").nth(i).click(); await sane(f"seg {i}")
                for r,lo,hi in rs:
                    for v in(lo,hi): await g.evaluate(SET,[r,v]); await sane(f"seg{i} {r}={v}")
            for i in range(await g.locator("[data-b]").count()): await g.locator("[data-b]").nth(i).click(); await sane(f"button {i}")
            if await g.locator("#ns").count(): await g.locator("#ns").click(); await sane("new data")
            await g.locator("#reset").click(); a=await rd(); await g.locator("#reset").click(); await ok(k+" reset repeats",a==await rd())
            for i in("#csv","#png"):
                async with g.expect_download() as d: await g.locator(i).click()
                P=await (await d.value).path(); await ok(k+" export "+i,os.path.getsize(P)>150)
            await g.locator("#keep").click(); await g.locator("#start").click()
            for a in WIN[k]:
                if a[0]=="ed": await g.locator("#ed").fill(a[1])
                elif a[0]=="seg": await g.locator(f'#cs .seg button[data-k="{a[1]}"]').last.click()
                else: await g.evaluate(SET,list(a))
            await ok(k+" challenge solvable",(await g.locator("#goal").inner_text()).startswith("Solved"),str(await rd()))
            await g.locator("#cv").focus(); 
            for q in("]","ArrowRight","ArrowUp"): await g.keyboard.press(q)
            await g.locator("#big").click(); await ok(k+" full screen",await g.evaluate("document.getElementById('xp').classList.contains('full')")); await g.keyboard.press("Escape")
        # independent checks of displayed numbers
        async def go(q): await g.goto(U+"playground/"+q); await g.wait_for_selector("#rd b"); return dict(await rd())
        r=await go("power/?d=0.5&n=64&a=5"); await ok("power",abs(f(r["power: chance to find it"])/100-(s.norm.sf(1.959964-.5*32**.5)+s.norm.cdf(-1.959964-.5*32**.5)))<6e-4,r); await ok("n for 80%",r["per group for 80% power"]=="63",r)
        r=await go("bayes/?pr=1&se=90&sp=91"); await ok("bayes",r["ill, if the test is positive"]=="9.2%",r)
        r=await go("normal/?m=170&s=8&a=154&b=186"); await ok("normal",r["between the two marks"]=="95.45%",r)
        r=await go("mean-median/"); await ok("mean",r["mean"]=="28.0" and r["median"]=="28.0",r)
        r=await go("probability/?a=50&b=50"); await ok("or",r["A or B, calculated"]=="75.0%",r)
        r=await go("spread/"); d=[38,44,47,50,53,56,62]; await ok("sd",abs(f(r["standard deviation"])-np.std(d,ddof=1))<.006,r)
        r=await go("confidence/?n=10&c=95&k=2000"); await ok("t*",r["critical value"]=="2.262",r); await ok("coverage 95%",abs(f(r["intervals that contain the truth"])-95)<1.6,r)
        r=await go("p-value/?d=0&n=30&k=10000"); await ok("5% false alarms",abs(f(r["studies with p < 0.05"])-5)<.7,r)
        r=await go("p-value/?d=0.5&n=64&k=10000"); await ok("power by simulation",abs(f(r["studies with p < 0.05"])-f(r["calculated share"]))<1.5,r)
        r=await go("central-limit/?n=50&k=10000"); await ok("sigma/sqrt n",abs(f(r["spread, seen"])/f(r["spread, predicted: σ/√n"])-1)<.03,r)
        r=await go("coins-dice/?p=30&k=10&n=20000"); await ok("binomial mean",abs(f(r["average of the throws"])-3)<.05,r)
        await g.goto(U+"playground/regression/"); await g.locator('[data-b="best"]').click(); r=dict(await rd()); D=[tuple(map(float,l.split())) for l in (await g.locator("#ed").input_value()).split("\n")]; L=s.linregress(*zip(*D)); m=re.findall(r"−?[\d.]+",r["best line"]); await ok("regression line",abs(f(m[1])-L.slope)<.02 and abs(f(r["r²"])-L.rvalue**2)<.02,(r,L))
        await g.goto(U+"playground/correlation/"); r=dict(await rd()); D=[tuple(map(float,l.split())) for l in (await g.locator("#ed").input_value()).split("\n")]; await ok("correlation",abs(f(r["Pearson correlation r"])-s.pearsonr(*zip(*D))[0])<.011 and abs(f(r["Spearman (ranks)"])-s.spearmanr(*zip(*D))[0])<.011,r)
        for e in er: bad+=1; print("ERROR",e)
        await b.close()
    print(f"{n-bad} of {n} checks passed on {len(playground.TOOLS)} tools"); return bad
if __name__=="__main__": sys.exit(1 if asyncio.run(main()) else 0)
