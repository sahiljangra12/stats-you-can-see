"""The advanced courses in a real browser. `advanced.py python|r|excel|look`: every example runs, every answer is accepted, no unfinished start code is accepted, progress is saved; then all lessons at many widths and accessibility."""
import asyncio,os,sys; from playwright.async_api import async_playwright
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); WHAT=sys.argv[1:] or["python","r","excel","look"]; N=dict(python=22,r=21,excel=18); n=bad=0
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,str(i)[:500],flush=True)
async def code(b,k):
    g=await b.new_page(viewport=dict(width=1280,height=900)); er=[]; g.on("pageerror",lambda e:er.append(str(e)[:200]))
    await g.goto(U+f"learn/{k}/advanced/")
    RUN="""async([i,j,sol])=>{const x=document.querySelectorAll('#lesson-'+i+' .lab')[j];if(sol)x.lab.cm.setValue(x.dataset.solution);const p=new Promise(r=>x.addEventListener('ran',r,{once:true}));x.lab.go();await p;const o=x.querySelector('.lab-out');return {s:x.dataset.ran,t:o.innerText,pic:o.querySelectorAll('img,canvas').length,ok:!!o.querySelector('.ok'),w:o.querySelector('canvas')?[...o.querySelectorAll('canvas')].every(c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;for(let i=0;i<d.length;i+=4)if(d[i]<200)return true;return false}):true}}"""
    for i in range(1,N[k]+1):
        await g.evaluate("i=>{location.hash='lesson-'+i}",i); await g.wait_for_function("i=>[...document.querySelectorAll('#lesson-'+i+' .lab')].length===2&&[...document.querySelectorAll('#lesson-'+i+' .lab')].every(l=>l.lab)",arg=i)
        src=await g.evaluate("i=>document.querySelector('#lesson-'+i+' .lab').lab.cm.getValue()",i); pic="plot" in src or "hist(" in src or "pairs(" in src
        a=await g.evaluate(RUN,[i,0,False]); ok(f"{k} {i} example",a["s"]=="ok" and (a["pic"]>0 or not pic) and a["w"] and (len(a["t"])>20 or a["pic"]>0),a)
        s=await g.evaluate(RUN,[i,1,False]); ok(f"{k} {i} start code is not accepted",not s["ok"],s)
        c=await g.evaluate(RUN,[i,1,True]); ok(f"{k} {i} answer accepted",c["ok"] and c["s"]=="ok",c); print(k,i,"ok" if a["s"]=="ok" and c["ok"] else "PROBLEM",a["pic"],"|",a["t"][-90:].replace("\n"," / "),flush=True)
    await g.wait_for_timeout(300); d=await g.evaluate(f"JSON.parse(localStorage['sycs:track:{k}-2']).length"); ok(k+" progress",d==N[k],d); t=await g.locator(".lv").inner_text(); ok(k+" level bar",f"{N[k]} of {N[k]} done" in t,t); ok(k+" no page errors",not er,er); await g.close()
async def excel(b):
    g=await b.new_page(viewport=dict(width=1280,height=900)); er=[]; g.on("pageerror",lambda e:er.append(str(e)[:200])); await g.goto(U+"learn/excel/advanced/")
    r=await g.evaluate("""()=>[...document.querySelectorAll('.grid-lab')].flatMap((e,i)=>e.grid.ask.map(a=>{e.grid.pick(a.cell);e.grid.inp.value='=1+1';e.grid.commit();const w=e.grid.msg.textContent;e.grid.pick(a.cell);e.grid.inp.value=a.answer;e.grid.commit();return [i+1,a.cell,w,e.grid.msg.textContent,e.querySelectorAll('td.bad').length]}))""")
    for i,c,w,t,x in r: ok(f"excel {i} {c}",t.startswith("Correct") and "Correct" not in w,(w,t))
    L={}; [L.__setitem__(i,x) for i,c,w,t,x in r]; ok("excel: no error cells once solved",not any(L.values()),L); d=await g.evaluate("JSON.parse(localStorage['sycs:track:excel-2']).length"); ok("excel progress",d==18,d); ok("excel no page errors",not er,er)
    await g.goto(U+"my-learning/"); await g.wait_for_timeout(600); ok("My Learning counts","18 of 30" in await g.locator("main").inner_text()); await g.goto(U+"coding/"); await g.wait_for_timeout(600); ok("Coding page counts","18 of 30" in await g.locator("main").inner_text()); await g.close()
async def look(b):
    src=open("redesign/tests/lessons.py").read(); OV=src.split('OV="""')[1].split('"""')[0]; AXE=open(os.environ.get("AXE","/tmp/rd/node_modules/axe-core/axe.min.js")).read()
    P=[(f"learn/{k}/advanced/",m) for k,m in N.items()]+[(f"learn/{k}/",0) for k in N]+[("coding/",0),("coding/spss/",0),("coding/stata/",0)]
    for w in(320,360,390,430,768,1024,1100,1101,1280,1440,1920):
        c=await b.new_context(viewport=dict(width=w,height=850),is_mobile=w<800); g=await c.new_page()
        for p,m in P:
            await g.goto(U+p); await g.wait_for_timeout(500)
            for i in range(1,m+1) if m else [0]:
                if i: await g.evaluate("i=>{location.hash='lesson-'+i}",i); await g.wait_for_timeout(110)
                r=await g.evaluate(OV); ok(f"width {w} {p} {i}",not r,r)
                r=await g.evaluate("""()=>[...document.querySelectorAll('.btn')].filter(e=>e.offsetParent&&(e.scrollWidth>e.clientWidth+1||e.offsetHeight>66)).map(e=>e.textContent.trim()+' '+e.offsetWidth+'x'+e.offsetHeight)"""); ok(f"buttons {w} {p} {i}",not r,r)
        await c.close(); print("width",w,flush=True)
    for th in("light","dark"):
        for w in(390,1280):
            c=await b.new_context(viewport=dict(width=w,height=850),color_scheme=th,reduced_motion="reduce"); g=await c.new_page()
            for p,m in P+[("",0),("my-learning/",0),("playground/",0),("research/",0),("resources/",0)]:
                await g.goto(U+p); await g.wait_for_timeout(700)
                for i in((1,10) if m else (0,)):
                    if i: await g.evaluate("i=>{location.hash='lesson-'+i}",i); await g.wait_for_timeout(300)
                    await g.evaluate(AXE); r=await g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].target.join(' '),((v.nodes[0].any[0]||v.nodes[0].all[0]||{}).message||v.help).slice(0,170)]))"); ok(f"axe {th} {w} {p} {i}",not r,r)
            await c.close()
async def main():
    async with async_playwright() as p:
        px={"proxy":{"server":os.environ["HTTPS_PROXY"],"bypass":"localhost,127.0.0.1"}} if os.environ.get("HTTPS_PROXY") and {"python","r"}&set(WHAT) else {}
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],**px)
        for k in WHAT: await (code(b,k) if k in("python","r") else excel(b) if k=="excel" else look(b))
        await b.close()
    print(f"{n-bad} of {n} checks passed"); sys.exit(bool(bad))
asyncio.run(main())
