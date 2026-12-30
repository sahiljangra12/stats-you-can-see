"""The Academy in a real browser. Serve the parent folder on port 8123 first.  python3 academy-src/tests/site.py [pages axe flows code old]"""
import asyncio,json,os,pathlib,re,sys
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parents[2]; U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); AXE=os.environ.get("AXE",""); WHAT=sys.argv[1:] or ["pages","axe","flows","code","old"]
PG=sorted(p.relative_to(R).as_posix().replace("index.html","") for p in (R/"academy").rglob("*.html")); n=bad=0
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,str(i)[:400],flush=True)
def watch(g,er): g.on("pageerror",lambda e:er.append(g.url+" "+str(e)[:200])); g.on("console",lambda m:er.append(g.url+" "+m.text[:200]) if m.type=="error" else None); g.on("response",lambda r:er.append(f"{r.status} {r.url}") if r.status>=400 and "localhost" in r.url else None)
OV="""()=>{const w=document.documentElement.clientWidth,o=[];if(document.documentElement.scrollWidth>w+1)o.push('page '+document.documentElement.scrollWidth);for(const e of document.querySelectorAll('main *')){const r=e.getBoundingClientRect();if(r.width<2||r.right<=w+1.5||e.closest('.mapw,.tw,.eq2,.run,.acn,pre,.vh,svg,.katex-mathml'))continue;let q=e.parentElement,h=0;while(q&&q.tagName!=='MAIN'){if(/auto|scroll/.test(getComputedStyle(q).overflowX)&&q.getBoundingClientRect().right<=w+1.5){h=1;break;}q=q.parentElement;}if(h)continue;o.push(e.tagName+'.'+e.className+' '+Math.round(r.right));if(o.length>3)break;}return o}"""
CUT="""()=>[...document.querySelectorAll('main button,main .btn,main .seg button')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1&&!e.closest('.CodeMirror')).map(e=>e.textContent.trim().slice(0,40))"""
async def pages(b):
    g=await b.new_page(); er=[]; watch(g,er)
    for p in PG:
        for w in (320,360,390,600,768,820,1000,1024,1180,1280,1440,1920):
            await g.set_viewport_size(dict(width=w,height=900))
            if w==320: await g.goto(U+p); await g.wait_for_load_state("networkidle")
            await g.wait_for_timeout(60); o=await g.evaluate(OV); ok(f"{p} fits {w}",not o,o); c=await g.evaluate(CUT); ok(f"{p} buttons {w}",not c,c)
    ok("no errors on any page",not er,er); await g.close()
async def axe(b):
    src=open(AXE).read()
    for th in ("light","dark"):
        c=await b.new_context(viewport=dict(width=1280,height=900),color_scheme=th,reduced_motion="reduce"); g=await c.new_page()
        for p in PG:
            await g.goto(U+p); await g.wait_for_load_state("networkidle"); await g.evaluate("document.querySelectorAll('details').forEach(d=>{d.removeAttribute('name');d.open=true})"); await g.evaluate(src); r=await g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}).then(r=>r.violations.map(v=>v.id+' '+v.nodes.slice(0,3).map(n=>n.target+' '+(n.any[0]?.message||'').slice(0,140)).join(' | ')))"); ok(f"accessibility {th} {p}",not r,r)
        await c.close()
FILMS=pathlib.Path(os.environ.get("DATAWISE_FILMS",R.parent/"datawise-films"))/"video"
async def local(route):
    """A copy of the film store next to this repository is used in place of the public one, so that films can be tested before they are published."""
    d=(FILMS/route.request.url.split("/")[-1]).read_bytes(); m=re.match(r"bytes=(\d+)-(\d*)",route.request.headers.get("range","")); i=int(m[1]) if m else 0; j=int(m[2]) if m and m[2] else len(d)-1
    await route.fulfill(status=206 if m else 200,body=d[i:j+1],headers={"content-type":"video/mp4","accept-ranges":"bytes",**({"content-range":f"bytes {i}-{j}/{len(d)}"} if m else {})})
async def flows(b):
    c=await b.new_context(viewport=dict(width=1280,height=900),accept_downloads=True); 
    if FILMS.is_dir(): await c.route("https://sahillab.com/datawise-films/**",local)
    g=await c.new_page(); er=[]; watch(g,er); go=lambda p:g.goto(U+p); T=lambda s:g.locator(s).first.inner_text()
    # experiments: every control at both ends, every shape and tick, reset, goals, link, keyboard, drag
    for k in ("eigen","dag","attention","survival","join","kmeans","btree","trial","paths","svd","walk","did","digits","forest","words","coin","earth","theory","glm","cards","squares","arrows","birthday","grid","slope","quartet","wreck","robot","lightclock","machines","downhill","problems","firstdigit","bakery","funnel","hans","holes","drift","onefact","poll","design","peek","honest","diet","hunt","locks","stranger","neighbours","bits","lake","curtain","mutants","board","blame","pull","twin","growth","umbrella","puzzle","prey","river","threshold","widest","shadow","pool","window","charts","cutoffs","parrot","hidden","patch","cliff","cores","exam","chain","doubt","shuffle","late","pixels","quartile","shelf","queue","market","meeting","panel","ripple","night","storm","pileup","launch"):
        await go(f"academy/lab/{k}/"); await g.wait_for_selector(".srd b"); first=await T(".srd"); segs=await g.locator(".sim .seg button").count(); rng=g.locator(".sim input[type=range]"); cks=g.locator(".sim input[type=checkbox]")
        for s in range(max(1,segs)):
            if segs: await g.locator(".sim .seg button").nth(s).click()
            for q in range(2**await cks.count()):
                for j in range(await cks.count()): await cks.nth(j).set_checked(bool(q>>j&1))
                for i in range(await rng.count()):
                    for a in ("min","max"):
                        await rng.nth(i).evaluate("(e,a)=>{e.value=e[a];e.dispatchEvent(new Event('input'))}",a); t=await T(".srd"); ok(f"{k} shape {s} ticks {q} control {i} {a}",not re.search("NaN|undefined|Infinity|–",t) and len(await T(".swhy"))>30,t)
        await g.locator("[data-reset]").click(); ok(k+" reset",await T(".srd")==first,(first,await T(".srd")))
        await rng.first.focus(); await g.keyboard.press("ArrowRight"); ok(k+" keyboard",await T(".srd")!=first); await g.locator("[data-reset]").click()
        
        if k=="coin": await g.locator("[data-c=k]").evaluate("e=>{e.value=4;e.dispatchEvent(new Event('input'))}"); first=await T(".srd")   # with 100 people two draws are equal by chance too often
        if k=="grid": await g.locator("[data-c=a]").evaluate("e=>{e.value=1.2;e.dispatchEvent(new Event('input'))}"); first=await T(".srd")
        if k=="birthday": await g.locator("[data-c=n]").evaluate("e=>{e.value=60;e.dispatchEvent(new Event('input'))}"); first=await T(".srd")
        if k=="cards": await g.locator(".sim input[type=checkbox]").first.check(); first=await T(".srd")
        if k=="btree": await g.locator("[data-c=q]").evaluate("e=>{e.value=60;e.dispatchEvent(new Event('input'))}"); first=await T(".srd")
        await g.locator(".sim [data-b]").nth(1 if k=="arrows" else 0).click()   # other arrows often read the same, one seat each never does
        for _ in range(4):   # two draws can be equal by chance, five in a row cannot
            if await T(".srd")==first: await g.locator(".sim [data-b]").first.click()
        ok(k+" button",await T(".srd")!=first)
    await go("academy/lab/eigen/?sim=eigen&a=2&b=0&c=0&d=0.5&t=0&m="); await g.wait_for_selector(".srd b"); ok("settings from a link","2.00, 0.50" in await T(".srd"),await T(".srd"))
    await go("academy/lab/eigen/?sim=eigen&a=99&t=abc"); await g.wait_for_selector(".srd b"); ok("nonsense in a link is ignored","NaN" not in await T(".srd"))
    await go("academy/lab/eigen/"); await g.wait_for_selector(".srd b"); await g.locator("[data-c=t]").evaluate("e=>{e.value=63;e.dispatchEvent(new Event('input'))}"); ok("goal is noticed",await g.locator(".goals li.ok").count()==1)
    await g.locator("canvas").scroll_into_view_if_needed(); a=await g.evaluate("(()=>{const c=document.querySelector('.sim canvas'),r=c.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"); s=min(a[2],a[3])/2/1.35*.94; import math; x=a[0]+a[2]/2+s*math.cos(math.radians(63)); y=a[1]+a[3]/2-s*math.sin(math.radians(63)); await g.mouse.move(x,y); await g.mouse.down(); await g.mouse.move(a[0]+a[2]/2-s,a[1]+a[3]/2,steps=6); await g.mouse.up(); ok("drag the arrow",abs(int(await g.locator("[data-c=t]").input_value())-180)<=2,await g.locator("[data-c=t]").input_value())
    async def start(s,V):
        """Press play. The films come from another server: one stalled download gets a second try and is named, two are an error."""
        for k in (1,2):
            await g.locator(".playbig").click()
            try: await g.wait_for_function(V+".currentTime>.4",timeout=60000); return
            except Exception:
                print(f"NOTE {s}: film did not start, try {k}:",await g.evaluate("(()=>{const v="+V+";return [v.currentSrc,v.networkState,v.readyState,v.error&&v.error.message,v.buffered.length?v.buffered.end(0):0]})()"),flush=True)
                if k==2: raise
                await g.reload(); await g.wait_for_selector(".playbig"); await g.wait_for_load_state("networkidle")
    async def film(s):
        """The film is really loaded, played, moved with the transcript and remembered."""
        d=json.loads((R/"academy-src/data/films.json").read_text())[s]; V="document.querySelector('.film video')"
        ok(s+" film waits for a press",await g.evaluate(V+".networkState")!=2 and await g.evaluate(V+".currentTime")==0); await start(s,V); ok(s+" film length",abs(await g.evaluate(V+".duration")-d["s"])<.4); ok(s+" film size",await g.evaluate(V+".videoWidth")==1920)
        ok(s+" captions",await g.evaluate(V+".textTracks[0].kind")=="captions"); await g.locator(".aft summary").first.click(); n=len(d["c"])//2; await g.locator(".aft [data-at]").nth(n).click(); await g.wait_for_function(f"Math.abs({V}.currentTime-{d['c'][n][0]})<3&&!{V}.seeking"); await g.wait_for_timeout(700)
        ok(s+" transcript follows",await g.evaluate("[...document.querySelectorAll('.aft [data-at]')].findIndex(e=>e.hasAttribute('aria-current'))") in (n,n+1)); await g.evaluate(V+".pause()"); ok(s+" place is kept",abs(await g.evaluate("Object.values(JSON.parse(localStorage.getItem('dwa:films')))[0]")-d["c"][n][0])<5); await g.evaluate("localStorage.removeItem('dwa:films')"); await g.locator(".aft summary").first.click()
    # lesson: levels, questions, film
    for s,e in (("eigenvectors","m6"),("counterfactual","r6"),("causal-graphs","r7"),("attention","a5"),("survival","s11"),("sql","c3"),("clustering","d7"),("database","e2"),("health","p2"),("fool-ourselves","t3"),("svd","m7"),("monte-carlo","s10"),("before-after","r10"),("machine-numbers","c6"),("forests","d5"),("embeddings","a4"),("privacy","e7"),("climate","p1"),("theories","t4"),("regression","s8"),("logic","m1"),("proof","m2"),("functions","m3"),("counting","m4"),("matrices","m5"),("calculus","m8"),("looking","s1"),("bayes","s2"),("steps","c1"),("ground","t1"),("shapes","s3"),("downhill","m9"),("science","r1"),("doubt","t2"),("project","d1"),("bell","s4"),("hypothesis","r2"),("cleaning","d2"),("ideas","t5"),("once","e1"),("sample","s5"),("watching","r4"),("leaks","d3"),("charts","c7"),("optimum","m11"),("chance","s7"),("envelope","r5"),("workbench","c8"),("examples","d4"),("surprise","m12"),("likelihood","s6"),("testing","c9"),("winner","d9"),("backprop","a2"),("shrinkage","s9"),("twins","r8"),("growth","c4"),("seventy","d10"),("search","a1"),("sharks","m10"),("nile","s12"),("pipes","r9"),("street","d6"),("shadows","d8"),("studies","r3"),("window","a3"),("forecasts","d11"),("world","d12"),("next-word","a6"),("robust","r11"),("adapt","a7"),("trying","a9"),("speed","c10"),("people","p6"),("tools","a8"),("trust","a10"),("cluster","e5"),("stream","e6"),("land","p5"),("software","c2"),("storage","e3"),("containers","e8"),("policy","p4"),("answering","t6"),("writing","r12"),("objects","c5"),("pipelines","e4"),("failure","e9"),("genes","p3"),("production","e10")):
        await go(f"academy/episodes/{s}/"); await g.wait_for_selector(".q0"); ok(s+" four questions",await g.locator(".q0").count()==4); await g.wait_for_load_state("networkidle"); ok(s+" offers notes only if there are some",(await g.locator(".nt-bar").count()==1)==(R/"notes"/s/"index.html").exists())
        Q=[q for q in json.loads((R/"academy/data/quiz.json").read_text()) if q["e"]==e]
        for i,q in enumerate(Q): j=q["a"] if i else (q["a"]+1)%3; await g.locator(".q0").nth(i).locator("button").nth(j).click(); ok(f"{s} answer {i}",("Right." if i else "Not quite.") in await g.locator(".q0").nth(i).inner_text())
        await g.locator("[data-fin]").first.click(); ok(s+" level","Level finished" in await T("[data-fin]") and await g.locator(".lrail i.ok").count()==1); await g.reload(); await g.wait_for_selector(".q0"); ok(s+" level kept","Level finished" in await T("[data-fin]"))
        FM=json.loads((R/"academy-src/data/films.json").read_text())
        if s in FM: await film(s)
        else: ok(s+" says that there is no film","There is no film for this lesson yet" in await T("main") and await g.locator("video").count()==0)
        await g.locator(".ex summary").first.click(); ok(s+" solution opens",await g.locator(".ex p").first.is_visible())
        await g.locator(".lrail a[href='#discover']").click(); await g.wait_for_timeout(1800); y=await g.evaluate("document.querySelector('#discover').getBoundingClientRect().top"); ok(s+" jump",60<y<220,y)
    # pathway and journey
    await go("academy/pathways/#phd"); ok("link opens a pathway",await g.locator("#phd[open]").count()==1); await g.locator("#phd [data-path]").click(); ok("pathway chosen","This is your" in await T("#phd [data-path]"))
    await go("academy/journey/"); await g.wait_for_selector(".jg"); t=await T("#jr"); ok("journey knows it","PhD preparation" in t and "3 of 4" in t and re.search(r"\d of 270 goals",t),t[:600]); ok("one mistake per lesson is due","90 questions are due" in t,t[:700])
    await g.locator("#rv").click(); 
    for i in range(await g.locator("#rb .q0").count()): await g.locator("#rb .q0").nth(i).locator("button").first.click()
    ok("review ends","Review finished" in await T("#rb")); await g.locator("#wf [name=t]").fill("<b>Test</b> & more"); await g.locator("#wf [name=u]").fill("https://example.org/a"); await g.locator("#wf [name=d]").fill("Line 1\nLine 2"); await g.locator("#wf button").click(); ok("portfolio entry is text, not code","<b>Test</b> & more" in await T("#jr") and await g.locator("#jr h3 b").count()==0)
    async with g.expect_download() as d: await g.locator("#md").click()
    ok("portfolio export","## <b>Test</b> & more" in open(await (await d.value).path()).read())
    async with g.expect_download() as d: await g.locator("#ex").click()
    f=await (await d.value).path(); B=json.loads(open(f).read()); ok("backup holds only Academy data",B["data"] and all(k.startswith("dwa:") for k in B["data"]))
    await g.evaluate("localStorage.setItem('sycs:done:2','[\"watch\"]');localStorage.setItem('sl:marks','[]')"); await g.locator("#rs").click(); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(200); k=await g.evaluate("Object.keys(localStorage)"); ok("delete touches only the Academy",not [x for x in k if x.startswith("dwa:")] and "sycs:done:2" in k and "sl:marks" in k,k); ok("starts empty again","Nothing yet" in await T("#jr"))
    await g.locator("#im").set_input_files(dict(name="b.json",mimeType="application/json",buffer=open(f,"rb").read())); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(200); ok("backup restored","PhD preparation" in await T("#jr"))
    for nm,x in (("wrong app",{"app":"x","data":{}}),("foreign key",{"app":"Datawise Academy","data":{"sl:theme":"1"}})): await g.locator("#im").set_input_files(dict(name="b.json",mimeType="application/json",buffer=json.dumps(x).encode())); await g.wait_for_timeout(150); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(200); ok("refuses "+nm,"PhD preparation" in await T("#jr"))
    # atlas
    await go("academy/atlas/"); await g.wait_for_selector(".fc"); 
    for q,w in (("kafka","Data that never stops"),("PCA","Fewer dimensions"),("zzzz","Nothing found")): await g.locator("#aq").fill(q); ok("atlas search "+q,w in await T("#ar"),await T("#ar"))
    await g.locator("#aq").fill("kafka"); await g.keyboard.press("Enter"); await g.wait_for_timeout(300); ok("atlas opens the find","Data that never stops" in await T("#focus h2") and "complete preparation" in await T("#focus")); await g.locator("#aq").fill(""); await g.locator("#al").select_option("5"); ok("atlas level",await g.locator("#ar button").count()==2); await g.locator("#al").select_option("")
    await g.locator('.ep0[data-id="a5"]').click(); ok("atlas dot","Attention" in await T("#focus h2") and await g.locator(".ep0.pre").count()>5 and await g.locator(".ep0.nxt").count()>3)
    for i in json.loads((R/"academy/data/atlas.json").read_text())["eps"]: await g.evaluate(f"location.hash='{i}'"); await g.wait_for_timeout(15); ok("atlas "+i,await g.locator(".ep0.me").get_attribute("data-id")==i)
    # filters
    await go("academy/library/"); await g.locator("#bf").check(); ok("free books",await g.locator(".books li:visible").count()==sum(1 for _ in re.findall('data-free="1"',(R/"academy/library/index.html").read_text()))); await g.locator("#bq").fill("pearl"); ok("book not free",await g.locator(".books li:visible").count()==0 and "Nothing" in await T("#bn")); await g.locator("#bf").uncheck(); ok("book found",await g.locator(".books li:visible").count()==1)
    await go("academy/data/"); await g.locator("#dd button",has_text="Climate").click(); ok("climate data",await g.locator(".ds:visible").count()==4); await g.locator("#dq").fill("nasa"); ok("nasa",await g.locator(".ds:visible").count()==2)
    await go("academy/concepts/"); await g.locator("#cq").fill("bias"); ok("concept search",await g.locator("#cl li:visible,#ol li:visible").count()>=1)
    # today: every day of two years gives a full set, repeated days are equal
    await go("academy/today/"); await g.wait_for_selector("#td article"); ok("today has five parts",await g.locator("#td article").count()==5 and "undefined" not in await T("#td"))
    r=await g.evaluate("""async()=>{const m=await import('../assets/today.js'),T=await(await fetch('../data/today.json')).json();let b=0;const s=new Set();for(let i=0;i<730;i++){const n=m.dayNo(new Date(2026,11,26+i));if(n!==m.dayNo(new Date(2026,11,26+i,23,59)))b++;for(const k of ['concepts','insight','papers','data','labs'])for(const st of [3,5])if(!m.choose(T[k],n,st))b++;s.add(m.choose(T.concepts,n,5).t);}return [b,s.size,T.concepts.length]}"""); ok("two years of days",r[0]==0 and r[1]==r[2],r)
    # search of the whole site finds the Academy and still finds the old pages
    await go("academy/"); await g.keyboard.press("/"); await g.locator("#q").fill("eigenvectors"); await g.wait_for_function("w=>document.querySelector('#ql').innerText.toLowerCase().includes(w)",arg="eigenvectors",timeout=15000); ok("site search","Eigenvectors" in await T("#ql")); await g.locator("#q").fill("p-value"); await g.wait_for_function("w=>document.querySelector('#ql').innerText.toLowerCase().includes(w)",arg="p-value",timeout=15000); ok("old search","p-value" in (await T("#ql")).lower()); await g.keyboard.press("Escape"); await g.keyboard.press("g"); await g.keyboard.press("a"); await g.wait_for_timeout(300); ok("shortcut",g.url.endswith("/academy/"))
    ok("no errors",not er,er); await c.close()
    c=await b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True); g=await c.new_page(); await g.goto(U); await g.locator("#b-more").click(); await g.locator("dialog a[href$='academy/']").click(); await g.wait_for_url("**/academy/"); ok("phone menu leads to the Academy",True); await c.close()
async def code(b):
    g=await b.new_page(viewport=dict(width=1280,height=900)); er=[]; watch(g,er); O=json.loads((R/"academy-src/data/outputs.json").read_text())
    for p in [x for x in PG if "/episodes/" in x or re.search("concepts/.+",x)]:
        await g.goto(U+p); await g.wait_for_selector(".run .CodeMirror")
        for i in reversed(range(await g.locator(".run").count())):   # last block first: it has to run what it needs by itself
            e=g.locator(".run").nth(i); k=await e.get_attribute("data-k"); await e.locator("[data-r]").click(); await e.locator("[data-s]",has_text=re.compile("Calculated|stopped")).wait_for(timeout=180000); t=(await e.locator("[data-o]").inner_text()).rstrip(); bad0=await e.locator("[data-o].bad").count()
            ok(f"{k} runs in the browser",not bad0 and len(t)>0,t[-300:])
            if k in O: 
                N=lambda s:[float(x) for x in re.findall(r"-?\d+\.?\d*",s)]; a,z=N(t),N(O[k]["out"]); ok(f"{k} same numbers as our run",len(a)==len(z) and all(abs(x-y)<=.011*max(1,abs(y)) for x,y in zip(a,z)),t)
    e=g.locator(".run").first; await e.locator(".CodeMirror").evaluate("c=>c.CodeMirror.setValue('1/0')"); await e.locator("[data-r]").click(); await e.locator("[data-s]",has_text="stopped").wait_for(timeout=60000); ok("a mistake is shown","ZeroDivisionError" in await e.locator("[data-o]").inner_text()); await e.locator("[data-z]").click(); ok("original code back","1/0" not in await e.locator(".CodeMirror").inner_text())
    await e.locator(".CodeMirror").evaluate("c=>c.CodeMirror.setValue('while True: pass')"); await e.locator("[data-r]").click(); await g.wait_for_timeout(800); await e.locator("[data-r]").click(); await e.locator("[data-s]",has_text="stopped").wait_for(timeout=10000); ok("stop button",True); ok("no errors while running code",not er,er); await g.close()
async def old(b):
    """The original pages still open without errors, films are served, and progress survives."""
    g=await b.new_page(viewport=dict(width=1280,height=900)); er=[]; watch(g,er); P=[""]+[f"episodes/{i}/index.html" for i in range(1,30)]+["learn/python/","learn/r/","learn/excel/","learn/python/advanced/","curriculum/","playground/","playground/regression/","research/","coding/","coding/playground/","resources/","my-learning/","about/","data/index.html"]
    await g.goto(U); await g.evaluate("localStorage.setItem('sycs:done:5',JSON.stringify(['watch','understand']))")
    for p in P:
        await g.goto(U+p); await g.wait_for_timeout(150); ok("old page "+p,await g.locator("h1").count()>=1 and await g.locator(".top a.acad[href$='academy/']").count()==1)
        for v in await g.evaluate("[...document.querySelectorAll('video')].flatMap(v=>[v.src,v.poster,...[...v.querySelectorAll('source,track')].map(s=>s.src)]).filter(Boolean)"): r=await g.request.head(v); ok("film file "+v[-30:],r.status==200)
    ok("old progress kept",await g.evaluate("localStorage.getItem('sycs:done:5')")=='["watch","understand"]')
    for w in (1081,1120,1166,1240,1331,1366): await g.set_viewport_size(dict(width=w,height=800)); await g.goto(U+"episodes/3/index.html"); r=await g.evaluate("(()=>{const a=document.querySelector('.brand').getBoundingClientRect(),n=document.querySelector('.nav').getBoundingClientRect();return [n.left-a.right,document.documentElement.scrollWidth-innerWidth]})()"); ok(f"menu fits {w}",r[0]>=8 and r[1]<=0,r)
    ok("no errors on old pages",not er,er); await g.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w in WHAT:
            if w=="axe" and not AXE: print("axe-core not given, accessibility skipped"); continue
            a,z=n,bad; await globals()[w](b); print(f"{w}: {n-a-(bad-z)} of {n-a}",flush=True)
        await b.close()
    print(f"{n-bad} of {n} browser checks passed"); sys.exit(bool(bad))
asyncio.run(main())
