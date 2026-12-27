"""The main ways through the site in the engines of Firefox and Safari (Gecko and WebKit, as built by Playwright for Linux). This is not Safari on an iPhone, but the same engine.
ENGINE=firefox python3 plus-src/tests/engines.py"""
import os,sys,re
from playwright.sync_api import sync_playwright as P
B=os.environ.get("BASE","http://localhost:8130/stats-you-can-see/"); K=os.environ.get("ENGINE","chromium"); ok=bad=0
def t(c,n):
    global ok,bad
    if c: ok+=1
    else: bad+=1; print("FAIL",K,n,flush=True)
WIDE="document.documentElement.scrollWidth-document.documentElement.clientWidth"
with P() as p:
    b=getattr(p,K).launch(); E=[]
    for w,h in ((390,844),(1280,850)):
        c=b.new_context(viewport=dict(width=w,height=h),has_touch=w<800); g=c.new_page(); g.on("pageerror",lambda e:E.append(g.url[-40:]+" "+str(e)[:200]) if "ResizeObserver loop" not in str(e) else None)   # WebKit reports a size change that it handles one picture later. It is a notice, nothing stops
        for u in ("","curriculum/","playground/","mistakes/","research/datasets/","my-learning/","my-learning/paths/","coding/","learn/python/","learn/excel/","about/","academy/","academy/atlas/","academy/pathways/","academy/journey/"):
            g.goto(B+u); g.wait_for_timeout(500); t(g.locator("h1").count()>=1 and g.evaluate(WIDE)<=0,f"{w} {u or 'home'} opens and fits")
        for n in range(1,30):
            g.goto(B+f"episodes/{n}/index.html"); g.wait_for_selector(".wkb"); g.wait_for_timeout(250); t(g.evaluate(WIDE)<=0,f"{w} lesson {n} fits"); t(g.locator(".katex").count()>0,f"{w} lesson {n} formulas")
            for s in ("understand","formula","check"): g.click(f".rail a[href='#{s}']"); g.wait_for_timeout(120); t(g.locator("#"+s).is_visible(),f"{w} lesson {n} {s}")
        g.click(".nt-bar [data-v=notes]"); g.wait_for_selector("article.nt:visible"); t(len(g.inner_text("article.nt"))>400,f"{w} notes"); g.click(".nt-bar [data-v=practice]"); q=g.locator("fieldset.nt-q").first; q.locator("label").first.click(); t(q.locator(".nt-w").is_visible(),f"{w} practice answers"); g.click(".nt-bar [data-v=deeper]"); t(g.locator("#nt-deeper").is_visible(),f"{w} deeper"); g.click(".nt-bar [data-v=lesson]")
        g.click(".wkb"); g.wait_for_selector("[data-off]"); g.click("[data-k=more]"); t(g.evaluate("document.body.dataset.size")=="1",f"{w} text size"); g.click("[data-k=script]"); g.wait_for_selector(".wk-t button"); t(g.locator(".wk-t button").count()>10,f"{w} transcript"); g.keyboard.press("Escape")
        g.goto(B+"playground/"); L=sorted(set(re.findall(r"playground/([a-z-]+)/",g.content())))
        for s in L:
            g.goto(B+f"playground/{s}/"); g.wait_for_selector("#rd .rd"); a=g.inner_text("#rd"); R=g.locator("#cs input[type=range]")
            for i in range(R.count()): R.nth(i).evaluate("e=>{e.value=e.max;e.dispatchEvent(new Event('input',{bubbles:true}))}")
            x=g.inner_text("#rd"); t("NaN" not in x and "undefined" not in x and g.evaluate(WIDE)<=0,f"{w} tool {s}")
        for s in ("eigen","dag","attention","survival","join","kmeans","btree","trial","paths"):
            g.goto(B+f"academy/lab/{s}/"); g.wait_for_selector(".srd b"); R=g.locator(".sim input[type=range]")
            for i in range(R.count()): R.nth(i).evaluate("e=>{e.value=e.max;e.dispatchEvent(new Event('input'))}")
            g.locator(".sim [data-b]").first.click(); x=g.inner_text(".srd"); t("NaN" not in x and "undefined" not in x and g.evaluate(WIDE)<=0,f"{w} experiment {s}"); t(g.evaluate("(()=>{const c=document.querySelector('.sim canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>0;return n})()")>500,f"{w} picture {s}")
        for s in ("eigenvectors","causal-graphs","attention","survival","sql","clustering","database","health","fool-ourselves"):
            g.goto(B+f"academy/episodes/{s}/"); g.wait_for_selector(".q0"); t(g.evaluate(WIDE)<=0 and g.locator(".katex").count()>2,f"{w} academy {s}"); g.locator(".q0").first.locator("button").first.click(); t(bool(re.search("Right.|Not quite.",g.locator(".q0").first.inner_text())),f"{w} question {s}"); f=g.locator(".film.js .playbig"); t(f.is_visible() and g.evaluate("(()=>{const r=document.querySelector('.film').getBoundingClientRect();return Math.abs(r.width/r.height-16/9)})()")<.02,f"{w} film {s}"); g.locator(".aft summary").first.click(); t(g.locator(".aft [data-at]").count()>20 and g.locator(".aft [data-at]").first.is_visible(),f"{w} transcript {s}")
        if w>800:
            g.goto(B+"academy/episodes/sql/"); r=g.locator(".run").first; r.locator("[data-r]").click(); r.locator("[data-s]",has_text=re.compile("Calculated|stopped")).wait_for(timeout=180000); t("Europe" in r.locator("[data-o]").inner_text() and r.locator("[data-o].bad").count()==0,"Python runs: "+r.locator("[data-o]").inner_text()[-200:])
        g.goto(B); g.keyboard.press("/"); g.wait_for_selector("#q"); g.fill("#q","average"); g.wait_for_timeout(300); t("ean" in g.inner_text("#ql"),f"{w} search"); g.keyboard.press("Escape"); c.close()
    t(not E,f"page errors {E[:4]}"); b.close()
print(f"{K}: {ok} passed, {bad} failed"); sys.exit(bool(bad))
