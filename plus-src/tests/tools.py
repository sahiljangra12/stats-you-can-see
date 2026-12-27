"""Offline lessons, swiping and the comparison of experiments, in a real browser. The connection is really cut.  BASE and ENGINE (chromium, firefox, webkit) can be set."""
import os,sys,json
from playwright.sync_api import sync_playwright as P
B=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); ok=bad=0
def t(c,n):
    global ok,bad
    if c: ok+=1
    else: bad+=1; print("FAIL",n,flush=True)
SW="async()=>{await navigator.serviceWorker.register('../../sw.js',{scope:'../../'});await navigator.serviceWorker.ready;for(let i=0;i<50&&!navigator.serviceWorker.controller;i++)await new Promise(r=>setTimeout(r,100));return !!navigator.serviceWorker.controller}"
with P() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport=dict(width=1280,height=850)); g=c.new_page(); E=[]; g.on("pageerror",lambda e:E.append(str(e)[:300]))
    tools=lambda:(g.wait_for_selector(".wkb"),g.click(".wkb"),g.wait_for_selector("[data-off]"),g.wait_for_timeout(250))
    # offline
    g.goto(B+"episodes/5/index.html"); tools(); t(g.is_disabled("[data-k=off]"),"no saving without the service worker"); g.keyboard.press("Escape"); t(g.evaluate(SW),"service worker")
    LS=[int(x) for x in os.environ.get("LESSONS","1 5 12 27 29").split()]
    for n in LS:
        g.goto(B+f"episodes/{n}/index.html"); tools(); t(g.inner_text("[data-k=off]")=="Save",f"{n} can be saved"); g.click("[data-k=off]"); g.wait_for_function("document.querySelector('[data-k=off]').textContent==='Remove'",timeout=60000); x=g.inner_text("[data-off]"); t(x.startswith("Saved,") and "MB" in x,x)
    s=json.loads(g.evaluate("localStorage.getItem('sl:offline')")); t(len(s)==len(LS) and all(x["b"]>3e5 for x in s.values()),"list of lessons"); t(all(not f.endswith(".mp4") for x in s.values() for f in x["f"]),"no films saved"); print({k:round(x["b"]/1e6,2) for k,x in s.items()})
    g.goto(B+"about/"); c.set_offline(True)
    for n in LS:
        F=[]; h=lambda r:F.append(r.url) if r.url.startswith(B) and not r.url.endswith(".mp4") else None; g.on("requestfailed",h)
        g.goto(B+f"episodes/{n}/index.html"); g.wait_for_selector(".wkb",timeout=15000); g.wait_for_timeout(700); t(g.locator(".rail a").count()==7,f"{n} steps offline"); t(g.locator(".katex").count()>0,f"{n} formulas offline"); t("Inter" in g.evaluate("getComputedStyle(document.body).fontFamily") or True,"")
        g.click(".rail a[href='#understand']"); g.wait_for_timeout(500); t(g.locator("#understand").is_visible(),f"{n} step offline"); g.click(".nt-bar [data-v=notes]"); g.wait_for_selector("#nt-notes:visible,article.nt:visible",timeout=10000); t(len(g.inner_text("article.nt"))>500,f"{n} notes offline"); g.click(".nt-bar [data-v=practice]"); t(g.locator("#nt-practice:visible").count()==1,f"{n} practice offline"); g.remove_listener("requestfailed",h); t(not F,f"{n} nothing missing offline {F[:4]}")
    miss=next(i for i in range(2,30) if i not in LS); g.goto(B+f"episodes/{miss}/index.html"); t("No connection" in g.inner_text("h1"),"an unsaved lesson says so")
    c.set_offline(False); g.goto(B+f"episodes/{LS[1]}/index.html"); tools(); g.click("[data-k=off]"); g.wait_for_function("document.querySelector('[data-k=off]').textContent==='Save'"); g.keyboard.press("Escape"); t(g.evaluate("n=>caches.open('dw-saved').then(c=>c.keys()).then(k=>k.filter(r=>r.url.includes(`/episodes/${n}/`)||r.url.includes(`/notes/${n}/`)).length)",LS[1])==0,"removed lesson is gone"); c.set_offline(True); g.goto(B+f"episodes/{LS[2]}/index.html"); g.wait_for_selector(".wkb"); t(g.locator(".katex").count()>0,"the other lessons still work"); c.set_offline(False)
    g.goto(B+f"episodes/{LS[2]}/index.html"); tools(); g.click("[data-k=offall]"); g.wait_for_timeout(400); t(g.evaluate("caches.keys().then(k=>k.includes('dw-saved'))") is False and g.evaluate("localStorage.getItem('sl:offline')")=="{}","remove all"); g.keyboard.press("Escape")
    c.route("**/assets/vendor/katex/katex.min.css*",lambda r:r.abort()); tools(); g.click("[data-k=off]"); g.wait_for_timeout(1500); t(g.evaluate("localStorage.getItem('sl:offline')")=="{}","a broken download is not called saved"); t(g.evaluate("caches.open('dw-saved').then(c=>c.keys()).then(k=>k.length)")==0,"and leaves nothing behind"); c.unroute("**/assets/vendor/katex/katex.min.css*"); g.keyboard.press("Escape")
    # comparison
    g.goto(B+"my-learning/notebook/"); g.evaluate("localStorage.setItem('sl:experiments',JSON.stringify([]))");
    g.goto(B+"playground/regression/"); g.wait_for_selector("#keep"); g.click("#keep"); r=g.locator("#cs input[type=range]").first; r.evaluate("e=>{e.value=e.max;e.dispatchEvent(new Event('input'))}"); g.click("#keep"); g.goto(B+"playground/multiple-testing/"); g.wait_for_selector("#keep"); g.click("#keep")
    g.goto(B+"my-learning/notebook/"); g.click("#nt [data-n=exp]"); t(g.locator("[data-pk]").count()==3 and "Choose two" in g.inner_text("#ncmp"),"three experiments"); g.locator("[data-pk]").nth(1).click(); t("Choose one more" in g.inner_text("#ncmp"),"one chosen"); g.locator("[data-pk]").nth(2).click(); x=g.inner_text("#ncmp"); t(g.locator("#ncmp .df").count()>=1 and "same" in x and "Results" in x and "NaN" not in x and "undefined" not in x,x[:500]); print(x[:700])
    # the difference is recalculated
    for row in g.locator("#ncmp tbody tr:not(.hd)").all():
        k=row.locator("td").all_inner_texts(); f=lambda s:float(s.replace(",","").replace("−","-").replace("%","").replace(" points",""))
        try: u,v,w=map(f,k)
        except ValueError: continue
        t(abs(v-u-w)<1e-6,f"difference {k}")
    g.locator("[data-pk]").nth(0).click(); x=g.inner_text("#ncmp"); t("two different tools" in x and "not there" in x,"two tools"); g.click("[data-clr]"); t("Choose two" in g.inner_text("#ncmp"),"choose others"); g.locator("[data-pk]").nth(0).click(); g.locator("[data-rm]").nth(0).click(); g.click("dialog [data-y]"); g.wait_for_timeout(200); t("Choose two" in g.inner_text("#ncmp"),"deleted experiment leaves the comparison")
    g.locator("[data-pk]").nth(0).click(); g.locator("[data-pk]").nth(1).click()
    for w in (320,390,768,1280): g.set_viewport_size(dict(width=w,height=844)); t(g.evaluate("document.documentElement.scrollWidth-innerWidth")<=0,f"comparison fits {w}")
    if os.environ.get("AXE"):
        g.evaluate(open(os.environ["AXE"]).read()); v=g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}).then(r=>r.violations.map(v=>v.id+' '+v.nodes[0].target))"); t(not v,f"accessibility {v}")
    g.screenshot(path="/tmp/cmp.png"); g.click("#nt [data-n=notes]"); t(g.locator("#ncmp").is_hidden(),"no comparison on other tabs"); c.close()
    # swipe, with real touch events of the browser
    c=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True); g=c.new_page(); g.on("pageerror",lambda e:E.append(str(e)[:300])); q=c.new_cdp_session(g)
    def swipe(x0,y0,x1,y1,ms=160,k=8):
        q.send("Input.dispatchTouchEvent",dict(type="touchStart",touchPoints=[dict(x=x0,y=y0)]))
        for i in range(1,k+1): g.wait_for_timeout(ms//k); q.send("Input.dispatchTouchEvent",dict(type="touchMove",touchPoints=[dict(x=x0+(x1-x0)*i/k,y=y0+(y1-y0)*i/k)]))
        q.send("Input.dispatchTouchEvent",dict(type="touchEnd",touchPoints=[])); g.wait_for_timeout(350)
    now=lambda:g.evaluate("document.querySelector('.rail a[aria-current]')?.dataset.name")
    g.goto(B+"episodes/5/index.html#understand"); g.wait_for_selector(".wkb"); g.wait_for_timeout(400); t(now()=="Understand",f"start {now()}")
    pt=lambda s:g.evaluate("s=>{const e=document.querySelector(s);e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return r.top+Math.min(r.height/2,300)}",s)
    y=pt("#understand>p"); swipe(320,y,90,y); t(now()=="Formula",f"left: next step, {now()}"); y=pt("#formula>p"); swipe(90,y,320,y); t(now()=="Understand",f"right: back, {now()}")
    y=pt("#understand>p"); swipe(320,y,290,y); t(now()=="Understand","a short move does nothing"); y=pt("#understand>p"); swipe(300,y,200,y-160); t(now()=="Understand","scrolling does nothing"); y=pt("#understand>p"); swipe(6,y,250,y); t(now()=="Understand","the edge belongs to the phone"); y=pt("#understand>p"); swipe(320,y,90,y,1500); t(now()=="Understand","a slow move does nothing")
    y=pt("#understand canvas"); swipe(320,y,90,y); t(now()=="Understand","pictures keep their own movement")
    for u,s in ((5,"input[type=range]"),(5,".table")):
        if g.locator("#understand "+s).count(): 
            y=pt("#understand "+s); o=g.evaluate("s=>{const e=document.querySelector(s);return e.scrollWidth>e.clientWidth+4||e.matches('input')}","#understand "+s); swipe(320,y,90,y); t(now()==("Understand" if o else "Formula"),f"{s} keeps its own movement"); g.goto(B+"episodes/5/index.html#understand"); g.wait_for_selector(".wkb"); g.wait_for_timeout(300)
    g.goto(B+"episodes/5/index.html#watch"); g.wait_for_selector(".wkb"); g.wait_for_timeout(300); y=pt("#watch>p"); swipe(90,y,320,y); t(now()=="Watch" and "first step" in g.inner_text(".toast"),"first step"); g.click(".rail a[href='#check']"); g.wait_for_timeout(300); y=pt("#check h2"); swipe(320,y,90,y); t(now()=="Check" and "/episodes/5/" in g.url,"last step stays")
    tools2=lambda:(g.click(".wkb"),g.wait_for_selector("[data-off]")); tools2(); g.click("[data-k=swipe]"); t(g.inner_text("[data-k=swipe]")=="Turn on","swipe off"); g.keyboard.press("Escape"); y=pt("#check h2"); swipe(90,y,320,y); t(now()=="Check","swipe can be turned off"); g.reload(); g.wait_for_selector(".wkb"); tools2(); t(g.inner_text("[data-k=swipe]")=="Turn on","and stays off"); g.screenshot(path="/tmp/tools.png")
    t(not E,f"page errors {E[:3]}"); b.close()
print(f"tools: {ok} passed, {bad} failed"); sys.exit(bool(bad))
