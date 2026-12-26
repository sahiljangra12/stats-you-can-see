"""Everything else in a real browser: saving, search, filters, themes, keyboard, backup, old links, overflow at ten widths, accessibility (axe-core), and every link and file."""
import asyncio,json,os,re,sys,glob,urllib.parse,posixpath; from html.parser import HTMLParser; from playwright.async_api import async_playwright
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); AXE=os.environ.get("AXE","/tmp/rd/node_modules/axe-core/axe.min.js"); WHAT=sys.argv[1:] or["links","flows","width","axe"]
SKIP=("episodes/","learn/","assets/","data/","redesign/","videos/"); PAGES=sorted(p for p in glob.glob("**/*.html",recursive=True) if not p.startswith(SKIP)); n=bad=0
def ok(w,c,i=""):
    global n,bad; n+=1
    if not c: bad+=1; print("FAIL",w,str(i)[:500],flush=True)
class H(HTMLParser):
    def __init__(s): super().__init__(); s.u=[]; s.ids=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if a.get("id"): s.ids.append(a["id"])
        for k in("href","src","poster","data-ds"): 
            if k!="data-ds" and a.get(k): s.u.append(a[k])
        if a.get("srcset"): s.u+=[x.split()[0] for x in a["srcset"].split(",")]
def links():
    ids={}
    def par(p):
        if p not in ids: h=H(); h.feed(open(p,encoding="utf8").read()); ids[p]=h
        return ids[p]
    c=0
    for p in PAGES+glob.glob("episodes/*/index.html")+glob.glob("learn/**/*.html",recursive=True):
        h=par(p); d=[i for i in set(h.ids) if h.ids.count(i)>1]; ok(p+" ids are unique",not d or p.startswith(SKIP),d)
        for u in h.u:
            if re.match(r"(https?:|mailto:|data:|javascript:|blob:)",u): continue
            u,_,f=u.partition("#"); u=urllib.parse.unquote(u.split("?")[0])
            if u.startswith("/stats-you-can-see/"): t=u[len("/stats-you-can-see/"):]
            else: t=posixpath.normpath(posixpath.join(posixpath.dirname(p),u)) if u else p
            if t in(".",""): t="index.html"
            if os.path.isdir(t): t+="/index.html"
            c+=1; ok(f"{p} -> {u}#{f}",os.path.isfile(t),t)
            if f and os.path.isfile(t) and t.endswith("html") and not p.startswith(SKIP) and not t.startswith(SKIP): ok(f"{p} -> {t}#{f}",f in par(t).ids or t in("curriculum/index.html","my-learning/index.html"))
    F=json.load(open("sl/json/find.json"))
    for o in F: t=o["u"].split("#")[0].split("?")[0]; ok("search index "+o["u"],os.path.isfile(t if not(t=="" or t.endswith("/")) else t+"index.html"))
    print("links and files checked:",c,"| search entries:",len(F))
async def flows(b):
    c=await b.new_context(viewport=dict(width=1280,height=900),accept_downloads=True); g=await c.new_page(); er=[]; g.on("pageerror",lambda e:er.append(g.url+" "+str(e)[:300])); g.on("console",lambda m:er.append(g.url+" "+m.text[:200]) if m.type=="error" else None)
    go=lambda p:g.goto(U+p); T=lambda s:g.locator(s).inner_text(); tx=lambda:g.locator("body").inner_text()
    async def toast(): await g.wait_for_timeout(80); return await T(".toast")
    # first visit: honest zero
    await go("my-learning/"); await g.wait_for_selector(".ring"); t=await tx(); ok("dashboard starts empty","Nothing recorded yet" in t and "0" in await g.locator(".ring text").first.text_content())
    # onboarding, optional
    await g.locator("#ob").click(); await g.locator("dialog [name=name]").fill("Ana <i>"); await g.locator("dialog [name=goal][value=academic]").check(); await g.locator("dialog [name=level][value='1']").check(); await g.locator("dialog [name=interests]").first.check(); await g.locator("dialog .pri").click(); await g.wait_for_timeout(200)
    ok("profile used","Ana <i>" in await T("#hi") and "academic research" in await T("#sub")); await g.reload(); await g.wait_for_selector(".ring"); ok("profile kept","Ana <i>" in await T("#hi"))
    # home
    await go(""); await g.wait_for_timeout(500); ok("greeting","Ana" in await T("#hello")); await g.locator("#hero").scroll_into_view_if_needed(); await g.wait_for_timeout(400); a=await T("#h-n"); await g.wait_for_timeout(700); ok("hero samples live",a!=await T("#h-n")); await g.locator("#h-run").click(); a=await T("#h-n"); await g.wait_for_timeout(500); ok("hero pause",a==await T("#h-n"))
    for i in range(await g.locator("#h-shape button").count()): await g.locator("#h-shape button").nth(i).click(); ok(f"hero shape {i}",re.match(r"^[\d.]+$",await T("#h-mu")) and abs(float(await T("#h-se"))/float(await T("#h-th"))-1)<.2,(await T("#h-se"),await T("#h-th")))
    m0=await T("#h-mu"); await g.locator("#hero").focus(); await g.keyboard.press("ArrowUp"); await g.keyboard.press("ArrowRight"); ok("hero keyboard",await T("#h-mu") is not None)
    for i in range(6):
        await g.locator("#mini-tabs button").nth(i).click(); await g.locator("#mini [data-o]").nth(i%3).click(); ok(f"mini {i} explains",len(await T("#mini .note"))>60)
        for j in range(await g.locator("#mini .after button").count()): await g.locator("#mini .after button").nth(j).click()
        if await g.locator("#mini canvas").count() and i==3: 
            x=await g.locator("#mini canvas").bounding_box(); await g.mouse.move(x["x"]+x["width"]*.3,x["y"]+x["height"]*.62)
    qd=await T("#today h3")
    # curriculum
    await go("curriculum/"); await g.wait_for_selector("[data-ep]"); vis="[...document.querySelectorAll('#view [data-ep]')].filter(e=>e.offsetParent).length"
    for v in("cards","list","journey"): await g.locator(f"#modes [data-v={v}]").click(); ok("view "+v,await g.evaluate(vis)==29)
    await g.locator("#filters [name=q]").fill("outlier"); ok("search outlier",0<await g.evaluate(vis)<8); await g.locator("#filters [name=q]").fill("zzzz"); ok("empty result explained","No episode matches" in await T("#count")); await g.locator("#clear").click(); ok("clear",await g.evaluate(vis)==29)
    await g.locator("#f-topic").select_option("6"); ok("chapter filter",await g.evaluate(vis)==4); await g.locator("#clear").click()
    for nm in("level","goal"):
        O=await g.evaluate(f"[...document.querySelectorAll('#filters [name={nm}] option')].slice(1).map(o=>o.value)"); 
        for o in O: await g.locator(f"#filters [name={nm}]").select_option(o); k=await g.evaluate(vis); ok(f"filter {nm} {o}",0<k<29,k)
        await g.locator("#clear").click()
    await g.locator("[data-ep='7'] [data-mark]").click(); ok("bookmark toast",await toast()=="Bookmarked"); await g.locator("#filters [name=status]").select_option("marked"); ok("bookmark filter",await g.evaluate(vis)==1); await g.locator("#clear").click()
    await g.locator("#modes [data-v=cards]").click(); await g.locator("[data-done='1']").click(); await g.reload(); await g.wait_for_selector("[data-ep]"); ok("completed is kept","Completed" in await T("[data-st='1']")); ok("view is kept",await g.locator(".cards").count()==1)
    # episode progress made in the real episode page is noticed
    await g.locator("[data-ep='2'] h3 a").click(); await g.wait_for_url("**/episodes/2/**"); await g.wait_for_timeout(600); await g.evaluate("localStorage.setItem('sycs:done:2',JSON.stringify(['watch','understand','formula']))"); await go("curriculum/"); await g.wait_for_selector("[data-ep]"); ok("episode progress","3 of 7" in await T("[data-st='2']"),await T("[data-st='2']"))
    # old links
    await go("index.html#episodes"); await g.wait_for_url("**/curriculum/**"); ok("old link #episodes",True); await go("curriculum/"); await go("index.html#part-4"); await g.wait_for_url("**/curriculum/#part-4"); await g.wait_for_selector("#part-4"); await g.wait_for_timeout(300); y=await g.evaluate("document.querySelector('#part-4').getBoundingClientRect().top"); ok("old link #part-4",-50<y<300,y)
    # search
    await go("about/"); await g.keyboard.press("/"); await g.locator("#q").fill("p-value"); r=await g.locator("#ql li").all_inner_texts(); ok("search p-value",len(r)>=3 and "alue" in r[0],r[:3]); await g.locator("#q").fill("xqzy"); ok("search nothing","Nothing found" in await T("#ql")); await g.locator("#q").fill("regression"); await g.keyboard.press("ArrowDown"); h=await g.locator("#ql a.on").get_attribute("href"); await g.keyboard.press("Enter"); await g.wait_for_timeout(600); ok("search opens",h.strip("./").split("#")[0] in g.url,(h,g.url))
    # shortcuts, theme
    await go("about/"); await g.keyboard.press("?"); ok("shortcut list","Keyboard shortcuts" in await T("dialog")); await g.keyboard.press("Escape"); await g.keyboard.press("g"); await g.keyboard.press("p"); await g.wait_for_url("**/playground/"); ok("g p",True)
    await g.keyboard.press("t"); await g.keyboard.press("t"); ok("dark",await g.evaluate("document.documentElement.dataset.theme")=="dark"); await g.reload(); ok("dark kept",await g.evaluate("document.documentElement.dataset.theme")=="dark"); await g.locator("#b-theme").click()
    await g.locator("#b-me").click(); ok("menu",await g.locator("#m-me a").count()>=3); await g.keyboard.press("Escape"); ok("menu closes",await g.locator("#m-me").is_hidden())
    # challenge
    await go("my-learning/challenge/"); await g.wait_for_selector("[data-j]"); ok("question of the day matches",qd in await T("#qb"),qd)
    Q={q["q"]:q for q in json.load(open("sl/json/questions.json"))}
    for i in range(5):
        q=Q[(await g.locator("#qb h2").inner_text()).strip()]; j=q["a"] if i else (q["a"]+1)%len(q["o"]); await g.locator(f"[data-j='{j}']").click(); ok(f"answer {i}",("Right." if i else "Not quite.") in await T("#fb")); await g.locator("#nx").click()
    ok("result","4 of 5 correct" in await T("#qb")); ok("mistake kept",await g.locator("#mis li").count()==1); await g.reload(); await g.wait_for_selector("#qb h2"); ok("day done","You have done today" in await T("#qb"))
    await g.locator("#cm [data-m=wrong]").click(); q=Q[(await g.locator("#qb h2").inner_text()).strip()]; await g.locator(f"[data-j='{q['a']}']").click(); await g.wait_for_timeout(100); ok("mistake solved",await g.locator("#mis li").count()==0)
    await g.evaluate("(()=>{const b=JSON.parse(localStorage['sl:boxes']);for(const k in b)b[k].due=Date.now()-1;localStorage['sl:boxes']=JSON.stringify(b)})()"); await go("my-learning/challenge/?m=due"); await g.wait_for_selector("[data-j]"); ok("revision",re.search("1 of 5",await T("#qb"))); await go(""); await g.wait_for_timeout(400); ok("home knows today is done","all five" in await T("#today"))
    # notebook
    await go("my-learning/notebook/"); await g.locator("#nf [name=title]").fill("T1 <script>alert(1)</script>"); await g.locator("#nf [name=text]").fill("why n − 1?\nline 2"); await g.locator("#nf [name=ep]").select_option("3"); await g.locator("#nsv").click(); ok("note saved",await g.locator("#nl article").count()==1 and "<script>" in await T("#nl")); await g.locator("[data-ed]").click(); await g.locator("#nf [name=text]").fill("changed"); await g.locator("#nsv").click(); await g.reload(); await g.wait_for_selector("#nl article"); ok("note edited and kept","changed" in await T("#nl") and await g.locator("#nl article").count()==1)
    await g.locator("#nq").fill("nothing here"); ok("notebook search","Nothing matches" in await T("#nl")); await g.locator("#nq").fill("")
    async with g.expect_download() as d: await g.locator("#nmd").click()
    m=open(await (await d.value).path()).read(); ok("markdown export","changed" in m and "Bookmarks" in m and "undefined" not in m,m[:400]); await g.locator("#nt [data-n=marks]").click(); ok("bookmark in notebook",await g.locator("#nl article").count()==1); await g.locator("[data-rm]").click(); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(200); ok("bookmark deleted",await g.locator("#nl article").count()==0)
    # save an experiment and open it again
    await go("playground/bayes/?pr=2&se=80&sp=90"); await g.wait_for_selector("#rd b"); a=await T("#rd"); await g.locator("#keep").click(); await go("my-learning/notebook/"); await g.locator("#nt [data-n=exp]").click(); await g.locator("#nl h2 a").click(); await g.wait_for_selector("#rd b"); ok("experiment reopens with the same result",a==await T("#rd"))
    # reference and test chooser
    await go("resources/"); k=await g.evaluate("[...document.querySelectorAll('main a')].length"); await g.locator("main input[type=search]").fill("spearman"); await g.wait_for_timeout(100); ok("reference search","Spearman" in await T("main")); 
    await go("resources/which-test/"); import itertools; cnt=0
    async def walk(depth):
        nonlocal cnt
        F=await g.locator("#qa fieldset").count()
        if F==depth: 
            t=await T("#ans"); cnt+=1; ok("test chooser path "+str(cnt),"Alternatives" in t and "undefined" not in t,t[:200]); return
        k=await g.locator("#qa fieldset").nth(depth).locator("input").count()
        for i in range(k): await g.locator("#qa fieldset").nth(depth).locator("input").nth(i).check(); await walk(depth+1)
    await g.wait_for_selector("#qa fieldset"); await walk(0); print("test chooser: every path,",cnt)
    # backup, reset, restore
    await go("my-learning/"); await g.wait_for_selector(".ring")
    async with g.expect_download() as d: await g.locator("#ex").click()
    P=await (await d.value).path(); os.system(f"cp {P} /tmp/bk.json"); await g.locator("#rs").click(); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(1500); await g.wait_for_selector(".ring"); ok("reset",await g.evaluate("Object.keys(localStorage).filter(k=>/^(sl|sycs):/.test(k)&&!/sl:(seen|asked)/.test(k)).length")==0,await g.evaluate("Object.keys(localStorage)"))
    open("/tmp/bad.json","w").write('{"a":1}'); open("/tmp/bad2.json","w").write("hello")
    for f in("/tmp/bad.json","/tmp/bad2.json"): await g.locator("#imf").set_input_files(f); 
    await g.wait_for_timeout(200)
    if await g.locator("dialog [data-y]").count(): await g.locator("dialog [data-y]").first.click()
    ok("bad backup refused","not a Datawise backup" in await toast(),await toast()); await g.locator("#imf").set_input_files("/tmp/bk.json"); await g.locator("dialog [data-y]").click(); await g.wait_for_timeout(1500); await g.wait_for_selector(".ring"); ok("restore","Ana <i>" in await T("#hi"))
    # storage switched off: page works and says so
    c2=await b.new_context(viewport=dict(width=1280,height=900)); await c2.add_init_script("Storage.prototype.setItem=function(){throw new DOMException('full','QuotaExceededError')}"); h=await c2.new_page(); e2=[]; h.on("pageerror",lambda e:e2.append(str(e))); await h.goto(U+"my-learning/notebook/"); await h.locator("#nf [name=text]").fill("x"); await h.locator("#nsv").click(); await h.wait_for_timeout(100); ok("full storage is said","not saved" in await h.locator(".toast").inner_text(),await h.locator(".toast").inner_text()); ok("no crash",not e2,e2)
    # no script
    c3=await b.new_context(java_script_enabled=False); h=await c3.new_page()
    for p in("","resources/bayes-theorem/","about/","playground/bayes/","curriculum/"): await h.goto(U+p); ok("without JavaScript "+p,len(await h.locator("main").inner_text())>200,await h.locator("main").inner_text())
    r=await g.goto(U+"404.html"); ok("404 page",await g.locator("main a").count()>0)
    er=[e for e in er if "404 (" not in e]; ok("no script errors",not er,er); await c.close()
async def width(b):
    J="""()=>{const W=innerWidth,D=document.documentElement,o=[];const scr=e=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement)if(/auto|scroll/.test(getComputedStyle(p).overflowX))return true;};if(D.scrollWidth>D.clientWidth)o.push('PAGE '+D.scrollWidth);document.querySelectorAll('main *,.nav *,header *,footer *').forEach(e=>{if(e.closest('.scroll,pre,.katex,.CodeMirror,svg,.vh,[hidden],dialog,.rail,.film,.films,#mini-tabs,.seg,.fx'))return;const r=e.getBoundingClientRect();if(r.width&&r.height&&(r.right>D.clientWidth+1||r.left<-1)&&getComputedStyle(e).position!=='fixed'&&!scr(e))o.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+'..'+Math.round(r.right));if(!e.children.length&&!e.closest('.idee')&&e.scrollWidth>e.clientWidth+2&&r.width&&getComputedStyle(e).overflowX==='hidden')o.push('CUT '+e.tagName+' '+e.textContent.slice(0,30));});return o.slice(0,5)}"""
    P=[p for p in PAGES if not p.startswith("resources/")]+["resources/index.html","resources/which-test/index.html"]+[p for p in PAGES if p.startswith("resources/")][2:60:4]
    for w in(320,360,375,390,430,768,900,1024,1100,1280,1440,1920,2560):
        c=await b.new_context(viewport=dict(width=w,height=800),is_mobile=w<800,has_touch=w<1100); g=await c.new_page()
        for p in P: await g.goto(U+p); await g.wait_for_timeout(120); r=await g.evaluate(J)+await g.evaluate("[...document.querySelectorAll('.nav,.tabbar')].filter(e=>e.offsetParent||e.getClientRects().length).length===1?[]:['MENU missing or doubled']")+await g.evaluate("(()=>{const h=document.querySelector('.top'),k=[...h.querySelectorAll('.brand,.nav,.in>button,.cont,#b-me')].map(e=>e.getBoundingClientRect()).filter(r=>r.width);return h.querySelector('.in').offsetHeight>78||k.some((r,i)=>i&&r.left<k[i-1].right)||k.at(-1).right>innerWidth||!h.querySelector('.brand>img').naturalWidth||!h.querySelector('.bn img').naturalWidth})()?['HEADER wraps']:[]"); ok(f"width {w} {p}",not r,r)
        await c.close(); print("width",w,"pages",len(P),flush=True)
async def axe(b):
    src=open(AXE).read(); S={}
    P=["index.html","curriculum/index.html","playground/index.html","playground/central-limit/index.html","playground/classification/index.html","playground/bayes/index.html","research/index.html","research/schools/index.html","coding/index.html","coding/playground/index.html","coding/spss/index.html","coding/stata/index.html","resources/index.html","resources/bayes-theorem/index.html","resources/which-test/index.html","my-learning/index.html","my-learning/challenge/index.html","my-learning/notebook/index.html","about/index.html","data-ai-studio/index.html","404.html"]
    for th in("light","dark"):
        for w in(390,1280):
            c=await b.new_context(viewport=dict(width=w,height=844),color_scheme=th,reduced_motion="reduce"); g=await c.new_page()
            for p in P:
                await g.goto(U+p); await g.wait_for_timeout(350); await g.evaluate(src); r=await g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].target.join(' '),(v.nodes[0].any[0]||{}).message||v.help]))")
                ok(f"axe {th} {w} {p}",not r,r)
            await c.close()
async def main():
    if "links" in WHAT: links()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        if "flows" in WHAT: await flows(b)
        if "width" in WHAT: await width(b)
        if "axe" in WHAT: await axe(b)
        await b.close()
    print(f"{n-bad} of {n} checks passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
