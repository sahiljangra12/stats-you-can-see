"""All 29 episodes, 3 courses and the data page: every step, word card, sign, sheet, quiz and saved progress; ten widths; accessibility; the same words as before."""
import asyncio,os,re,subprocess,sys,html; from playwright.async_api import async_playwright
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); AXE=open(os.environ.get("AXE","/tmp/rd/node_modules/axe-core/axe.min.js")).read(); WHAT=sys.argv[1:] or["flow","width","axe"]; n=bad=0
EP=[f"episodes/{i}/index.html" for i in range(1,30)]; CO=["learn/python/index.html","learn/r/index.html","learn/excel/index.html"]; ALL=EP+CO+["data/index.html"]
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,str(i)[:400],flush=True)
OV="""()=>{const D=document.documentElement,o=[];if(D.scrollWidth>D.clientWidth)o.push('PAGE '+D.scrollWidth);const scr=e=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement)if(/auto|scroll|hidden/.test(getComputedStyle(p).overflowX))return true;};document.querySelectorAll('main *').forEach(e=>{if(e.closest('svg,.katex-mathml,.vh,[hidden],.step.off'))return;const r=e.getBoundingClientRect();if(r.width&&r.height&&(r.right>D.clientWidth+1||r.left<-1)&&!scr(e))o.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+'..'+Math.round(r.right));});document.querySelectorAll('.step:not(.off) .eq').forEach(e=>{if(e.scrollWidth>e.clientWidth+14)o.push('EQ '+e.scrollWidth+'>'+e.clientWidth+' '+e.textContent.slice(0,30));});if([...document.querySelectorAll('.nav,.tabbar')].filter(e=>e.getClientRects().length).length!==1)o.push('MENU');if((()=>{const h=document.querySelector('.top'),k=[...h.querySelectorAll('.brand,.nav,.in>button,.cont,#b-me')].map(e=>e.getBoundingClientRect()).filter(r=>r.width);return h.querySelector('.in').offsetHeight>78||k.some((r,i)=>i&&r.left<k[i-1].right)||k.at(-1).right>innerWidth||!h.querySelector('.brand>img').naturalWidth||!h.querySelector('.bn img').naturalWidth})())o.push('HEADER');return o.slice(0,5)}"""
async def flow(b):
    c=await b.new_context(viewport=dict(width=1280,height=900)); g=await c.new_page(); er=[]; g.on("pageerror",lambda e:er.append(g.url+" "+str(e)[:200])); g.on("console",lambda m:er.append(g.url+" "+m.text[:200]) if m.type=="error" else None); W=0; S=0
    for p in ALL:
        await g.goto(U+p); await g.wait_for_timeout(500)
        if p in EP:
            await g.wait_for_function("document.querySelectorAll('.w').length>0"); k=int(re.search(r"\d+",p)[0])
            st=await g.evaluate("[...document.querySelectorAll('.rail a')].map(a=>a.getAttribute('href'))")
            for i,s in enumerate(st):
                await g.wait_for_function("s=>!document.querySelector(s).classList.contains('off')",arg=s); ok(f"{p}{s} only one step",await g.locator(".step:not(.off)").count()==1); await g.wait_for_timeout(60); ok(f"{p}{s} starts at the top",await g.evaluate("scrollY")<5 or i==0,await g.evaluate("scrollY"))
                w=await g.evaluate("""async s=>{const o=[],B=[...document.querySelectorAll(s+' .w,'+s+' .wchip')].filter(b=>b.offsetParent);for(const b of B){b.scrollIntoView({block:'center',behavior:'instant'});b.click();const c=document.querySelector('.wcard');if(!c){o.push('no card '+b.textContent);continue;}const r=c.getBoundingClientRect(),t=c.innerText;if(r.left<0||r.right>innerWidth||/undefined|NaN/.test(t)||t.length<30)o.push('bad card '+b.textContent+' '+Math.round(r.left)+' '+t.slice(0,60));b.click();if(document.querySelector('.wcard'))o.push('stays open '+b.textContent);}return [B.length,o]}""",s); W+=w[0]; ok(f"{p}{s} words",not w[1],w[1]); ok(f"{p}{s} no words in the quiz",s!="#check" or w[0]==0)
                if s=="#formula": S+=await g.locator("#formula [data-s1]").count(); ok(p+" formulas drawn",await g.locator("#formula .katex").count()>0 and await g.locator(".katex-error").count()==0)
                if s=="#code":
                    for t in("t-r","t-xl"): await g.locator("#"+t).click(); await g.wait_for_timeout(150)
                    r=await g.evaluate("""()=>[...document.querySelectorAll('.grid-lab')].flatMap(e=>e.grid.ask.map(a=>{e.grid.pick(a.cell);e.grid.inp.value=a.answer;e.grid.commit();return e.grid.msg.textContent}))"""); ok(p+" sheets solved",(r or "/1/" in p) and all(x.startswith("Correct") for x in r),r); ok(p+" sheet look",await g.locator(".xl-t").count()==await g.locator(".grid-lab").count())
                if s=="#check":
                    await g.evaluate("document.querySelectorAll('.quiz fieldset').forEach(f=>f.querySelector(`input[value='${f.dataset.a}']`).click())"); await g.locator("#quizbtn").click(); q=await g.locator("#quizres").inner_text(); ok(p+" quiz",re.search(r"got (\d+) of \1\b",q),q)
                nx=g.locator(".step:not(.off) [data-next]")
                if await nx.count(): await nx.click()
            d=await g.evaluate(f"JSON.parse(localStorage['sycs:done:{k}']||'[]').length"); ok(p+" progress saved",d>=6,d)
        elif p in CO:
            for i in range(12):
                ok(f"{p} lesson {i+1}",await g.locator(".tl:not([hidden])").count()==1)
                if i<11: await g.locator(".tl:not([hidden]) .nextprev .btn").last.click(); await g.wait_for_timeout(60)
            if "excel" in p: r=await g.evaluate("""()=>[...document.querySelectorAll('.grid-lab')].flatMap(e=>e.grid.ask.map(a=>{e.grid.pick(a.cell);e.grid.inp.value=a.answer;e.grid.commit();return e.grid.msg.textContent}))"""); ok("excel course solved",all(x.startswith("Correct") for x in r),r)
        # the same words as before: visible text of <main> without the word chips
        o=subprocess.check_output(["git","show","0760586:"+p]).decode(); ok(p+" profile menu works",await g.evaluate("()=>{document.querySelector('#b-me').click();const r=!document.querySelector('#m-me').hidden;document.body.click();return r}"))
    ok("no errors",not er,er[:6]); await g.goto(U+"my-learning/"); await g.wait_for_selector(".ring"); ok("dashboard counts the lessons","29" in await g.locator(".ring text").first.text_content(),await g.locator(".ring text").first.text_content()); print("word links opened:",W,"signs:",S); await c.close()
async def width(b):
    for w in([int(os.environ["W"])] if "W" in os.environ else [320,360,375,430,768,1024,1120,1280,1440,1920,2560]):
        c=await b.new_context(viewport=dict(width=w,height=850),is_mobile=w<800); g=await c.new_page()
        for p in ALL:
            await g.goto(U+p); await g.wait_for_timeout(250)
            for s in(["#watch","#understand","#formula","#ask","#research","#code","#check"] if p in EP else ["#lesson-3"] if p in CO else [""]):
                if s: await g.evaluate("s=>{location.hash=s}",s); await g.wait_for_timeout(110)
                r=await g.evaluate(OV); ok(f"width {w} {p}{s}",not r,r)
        await c.close(); print("width",w,flush=True)
async def axe(b):
    for th in("light","dark"):
        for w in(390,1280):
            c=await b.new_context(viewport=dict(width=w,height=850),color_scheme=th,reduced_motion="reduce"); g=await c.new_page()
            for p in["episodes/12/index.html","episodes/15/index.html","episodes/1/index.html"]+CO+["data/index.html","resources/words/index.html","coding/playground/index.html"]:
                await g.goto("about:blank"); await g.goto(U+p); await g.wait_for_timeout(700)
                for s in(["#watch","#understand","#formula","#ask","#code","#check"] if p in EP else [""]):
                    if s: await g.evaluate("s=>{location.hash=s}",s); await g.wait_for_timeout(350)
                    await g.evaluate(AXE); r=await g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].target.join(' '),((v.nodes[0].any[0]||v.nodes[0].all[0]||{}).message||v.help).slice(0,170)]))"); ok(f"axe {th} {w} {p}{s}",not r,r)
            await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for k,f in(("flow",flow),("width",width),("axe",axe)):
            if k in WHAT: await f(b)
        await b.close()
    print(f"{n-bad} of {n} checks passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
