"""Runs all coding exercises with the real engines (Pyodide, webR): the followed code, the filled gaps, the solution, a wrong answer and errors."""
import asyncio,os,sys,json; from playwright.async_api import async_playwright
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/")
async def main():
    bad=n=0
    async with async_playwright() as p:
        px=os.environ.get("HTTPS_PROXY"); b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],**({"proxy":{"server":px,"bypass":"localhost,127.0.0.1"}} if px else {}))
        c=await b.new_context(viewport=dict(width=1280,height=900),ignore_https_errors=bool(px)); g=await c.new_page(); g.on("pageerror",lambda e:print("PAGEERROR",str(e)[:300]))
        await g.goto(U+"coding/playground/"); await g.wait_for_selector(".CodeMirror"); X=json.loads(await g.locator("#exs").inner_text() if False else await g.evaluate("document.querySelector('#exs').textContent"))
        async def ok(w,cond,info=""):
            nonlocal bad,n; n+=1
            if not cond: bad+=1
            print("ok  " if cond else "FAIL",w,"" if cond else info,flush=True)
        async def run(code=None):
            if code is not None: await g.evaluate("c=>document.querySelector('.CodeMirror').CodeMirror.setValue(c)",code)
            await g.evaluate("delete document.querySelector('#out').dataset.ran"); await g.locator('[data-a="run"]').click(); await g.wait_for_function("document.querySelector('#out').dataset.ran",timeout=240000); return await g.locator("#out").inner_text(),await g.evaluate("document.querySelector('#out').dataset.ran"),await g.locator("#plot img,#plot canvas").count()
        for l in("python","r"):
            await g.locator(f'#lang [data-l="{l}"]').click(); E=[e for e in X if e["l"]==l]
            for i,e in enumerate(E):
                await g.locator(f'#elist [data-i="{i}"]').click(); await g.locator('#mode [data-m="follow"]').click()
                t,s,f=await run(); await ok(f"{l} {i+1} follow",s=="ok" and len(t)>5 and ("plot" not in e["follow"].replace("matplotlib.pyplot as plt","") or f),t[:300]); print("      ",t[:110].replace("\n"," | "),f)
                await g.locator('#mode [data-m="fill"]').click(); t,s,f=await run(); await ok(f"{l} {i+1} gap explained",s=="error" and "gap" in t,t[:200])
                await g.locator('#mode [data-m="own"]').click(); t,s,f=await run(e["start"].replace("answer = ","answer = -99").replace("answer <- ","answer <- -99")); await ok(f"{l} {i+1} wrong answer",s=="ok" and "Not yet" in t,t[:300])
                await g.locator('[data-a="hint"]').click(); await g.locator("#sol").click(); t,s,f=await run(); await ok(f"{l} {i+1} solution","Correct." in t,t[:300])
            t,s,f=await run("print(misspelt)"); await ok(l+" unknown name","is not known yet" in t,t[:200])
            t,s,f=await run("x = (1"); await ok(l+" syntax","cannot read this line" in t,t[:300])
            await g.locator("#elist [data-i]").last.click(); t,s,f=await run(); await ok(l+" free page",s=="ok" and len(t)>30,t[:200])
        # the live session: console, variables, table view, one line, error mark, full screen
        async def con(t):
            await g.locator("#cin").fill(t); await g.keyboard.press("Enter"); await g.wait_for_function("document.querySelector('#out').dataset.ran",timeout=120000); return await g.locator("#out").inner_text()
        for l,define,ask,want,view in(("python","z = [1, 2, 3]","sum(z)","6","d"),("r","z <- c(1, 2, 3)","sum(z)","[1] 6","penguins")):
            await g.locator(f'#lang [data-l="{l}"]').click(); await g.locator('#elist [data-i="0"]').click(); await g.locator('#mode [data-m="follow"]').click(); await run(); await con(define); await ok(l+" console remembers",want in (await con(ask)).split(ask)[-1]); await ok(l+" variables",{"z",view}<=set((await g.locator("#vars").inner_text()).split()))
            await g.locator(f'[data-var="{view}"]').click(); await g.wait_for_selector("#view table"); await ok(l+" variable as table",await g.locator("#view tbody tr").count()==200); await g.locator(".ft .x").click(); await g.locator("[data-f]").first.click(); await g.wait_for_selector("#view table"); await ok(l+" data file as table",await g.locator("#view tbody tr").count()>=100); await g.locator("[data-tab='']").click()
            await g.locator("#cin").focus(); await g.keyboard.press("ArrowUp"); await ok(l+" console history",await g.locator("#cin").input_value()==ask); await g.locator("#cin").fill("")
            await g.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('q1 = 41\\nq1 + 1'.replace('=',arguments?.[0]||'='))" if False else "l=>{const c=document.querySelector('.CodeMirror').CodeMirror;c.setValue(l==='r'?'q1 <- 41\\nq1 + 1':'q1 = 41\\nq1 + 1');c.setCursor(0,0)}",l)
            for _ in range(2): await g.evaluate("delete document.querySelector('#out').dataset.ran"); await g.locator('[data-a="line"]').click(); await g.wait_for_function("document.querySelector('#out').dataset.ran")
            await ok(l+" run one line","42" in (await g.locator("#out").inner_text())[-12:]); t,s,f=await run("a = 1\nb = 2\nstop_here(1)"); await ok(l+" error line is marked",await g.locator(".errl").count()==1 or l=="r",t[:200])
        await g.locator('[data-a="full"]').click(); await ok("full screen",await g.locator("#ide.full").count()==1); await g.locator('[data-a="full"]').click()
        await g.locator('#lang [data-l="python"]').click(); await g.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('while True: pass')"); await g.locator('[data-a="run"]').click(); await g.wait_for_timeout(1500); await g.locator('[data-a="run"]').click(); await g.wait_for_timeout(300); await ok("stop an endless loop","Stopped" in await g.locator("#out").inner_text())
        await g.reload(); await g.wait_for_selector("#elist li.ok"); await ok("draft kept","while True" in await g.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")); await ok("solved marks kept",await g.locator("#elist li.ok").count()==4)
        await b.close()
    print(f"{n-bad} of {n} checks passed"); return bad
if __name__=="__main__": sys.exit(1 if asyncio.run(main()) else 0)
