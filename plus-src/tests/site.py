"""The pages and lesson tools of 26 December 2026 in a real browser. Needs the site on BASE (with byte ranges, for the films) and axe-core at AXE.
The film is really played and moved, and the zip file is really opened."""
import sys,json,os,tempfile,pathlib
from playwright.sync_api import sync_playwright as P
B=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); AXE=os.environ.get("AXE",""); TMP=tempfile.mkdtemp(); ok=bad=0
def t(c,n):
    global ok,bad
    if c: ok+=1
    else: bad+=1; print("FAIL",n)
with P() as p:
    b=p.chromium.launch(args=["--use-gl=swiftshader"]); c=b.new_context(viewport=dict(width=1280,height=850),accept_downloads=True); g=c.new_page(); E=[]; g.on("pageerror",lambda e:E.append(e.stack[:400]))
    g.goto(B+"mistakes/"); g.wait_for_timeout(500); n=g.locator("[data-mis]").count(); t(n==12,"12 mistakes")
    for i in range(12):
        a=g.locator("[data-mis]").nth(i); r=int(a.locator(".mi-q").get_attribute("data-a")); a.locator(".mi-q button").nth(r).click(); s0=a.locator(".mi-s").inner_text(); t("right" in a.locator(".mi-v").inner_text(),f"{i} verdict"); t(len(s0)>30 and "NaN" not in s0 and "NaN" not in a.locator(".mi-o").inner_text(),f"{i} text {s0}")
        for k in range(a.locator("input").count()):
            for q in ("min","max"):
                a.locator("input").nth(k).evaluate("(e,q)=>{e.value=e[q];e.dispatchEvent(new Event('input'))}",q); x=a.locator(".mi-o").inner_text()+a.locator(".mi-s").inner_text(); t("NaN" not in x and "Infinity" not in x and "undefined" not in x,f"{i} slider {k} {q}: {x}")
        a.locator("[data-reset]").click(); t(a.locator(".mi-s").inner_text()==s0,f"{i} reset gives the same numbers")
        w=int(a.locator(".mi-t").get_attribute("data-a")); a.locator(".mi-t button").nth((w+1)%3).click(); t(a.locator(".mi-w").get_attribute("data-t")=="Not yet. ",f"{i} transfer")
    g.reload(); g.wait_for_timeout(400); t(g.locator(".mi-lab:visible").count()==12,"answers are kept")
    # paths
    g.goto(B+"my-learning/paths/"); g.wait_for_selector("[data-p]"); t(g.locator("[data-p]").count()==13,"13 paths")
    for k in g.locator("[data-p]").evaluate_all("e=>e.map(x=>x.dataset.p)"):
        g.goto(B+"my-learning/paths/#"+k); g.reload(); g.wait_for_selector(".pa-o li"); x=g.locator("#paths").inner_text(); t("undefined" not in x and g.locator(".pa-o .now").count()==1,"path "+k)
    g.evaluate("localStorage.setItem('sl:path',JSON.stringify({id:'exam',level:2}))"); g.goto(B+"my-learning/paths/"); g.reload(); g.wait_for_selector(".pa-o li"); t(g.locator(".opt0").count()>3,"level makes lessons optional"); g.click("[data-rm]"); t(g.locator("[data-p]").count()==13 and g.evaluate("localStorage.getItem('sl:path')") is None,"path removed")
    # register
    g.goto(B+"research/datasets/"); g.fill("#ds-q","baby weight"); g.fill("#ds-q","wage"); t(g.locator(".ds:visible").count()>=1,"register search")
    # reproduction
    g.goto(B+"research/reproduce/"); g.click("#rp-run"); g.wait_for_selector("#rp-out p"); t("6.45 of 100" in g.inner_text("#rp-out") and "1.50" in g.inner_text("#rp-out"),g.inner_text("#rp-out")); g.click("#rp-shuf"); g.wait_for_function("document.querySelector('#rp-sh').textContent"); t("of 2,000 shuffles" in g.inner_text("#rp-sh"),"shuffles")
    # search
    g.goto(B+"index.html"); g.keyboard.press("Control+k"); g.wait_for_selector("#q")
    for q,w in (("standart deviaton","deviation"),("bootsrap","ootstrap"),("σ","tandard deviation"),("χ²","hi-square"),("average","ean"),("ci","onfidence"),("regresion","egression"),("cause","cause"),("probabilty","robability"),("credit","redit"),("logit","ogistic"),("eigen","igen"),("p-value","-value"),("correlaton","orrelation")):
        g.fill("#q",q); g.wait_for_timeout(120); r=g.inner_text("#ql"); t(w in r[:500],f"search {q}: {r[:160]}")
    g.fill("#q","zzzzqq"); g.wait_for_timeout(80); t("Nothing found" in g.inner_text("#ql"),"nothing found")
    g.keyboard.press("Escape"); g.keyboard.press("Escape"); g.wait_for_timeout(200)
    # menu
    for i in range(4):
        x=g.locator(".gb button").nth(i); x.click(); t(g.locator(".gp:visible").count()==1,"menu opens one"); t(g.evaluate("[...document.querySelectorAll('.gp:not([hidden])')].every(e=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth})"),"menu inside")
    g.keyboard.press("Escape"); t(g.locator(".gp:visible").count()==0,"menu closes")
    # lesson
    g.goto(B+"episodes/12/index.html"); g.wait_for_selector(".wkb"); g.click(".nt-bar [data-v=deeper]"); g.wait_for_selector("#nt-deeper:visible"); t(g.locator("#nt-notes:visible,#nt-practice:visible").count()==0,"only deeper"); t(g.locator("#nt-deeper .katex").count()>2,"formulas"); t("view=deeper" in g.url,"address"); g.hover("#nt-deeper .dp-f"); g.wait_for_timeout(80); t(g.locator("#nt-deeper .wk-c").count()==1,"copy formula"); g.click(".nt-bar [data-v=lesson]")
    g.click(".wkb"); g.click("[data-k=more]"); t(g.evaluate("document.body.dataset.size")=="1","text size"); g.click("[data-k=script]"); g.wait_for_selector(".wk-t button"); m=g.locator(".wk-t button").count(); t(m>15,"transcript"); g.locator(".wk-t button").nth(5).click(); g.wait_for_timeout(1500); ti=g.evaluate("document.querySelector('.film video').currentTime"); t(ti>5,f"film jumps to the sentence, at {ti}")
    g.keyboard.press("Escape"); g.evaluate("document.querySelector('.film video').pause()"); g.evaluate("document.activeElement.blur()"); g.keyboard.press("b"); g.wait_for_selector(".wk-n textarea"); g.fill(".wk-n textarea","Look here again"); g.click(".wk-n .pri"); t("Look here again" in g.inner_text(".wk-n ul"),"note"); g.click(".wk-n [data-close]")
    g.wait_for_selector("dialog",state="detached"); g.keyboard.press("f"); g.wait_for_timeout(900); 0 and print(g.evaluate("(()=>{const e=document.querySelector(\".panel\");const r=e.getBoundingClientRect();return [r.width,r.height,document.querySelector(\".ep\").className,getComputedStyle(e).visibility,location.href]})()"),g.locator(".panel:visible").count(),g.evaluate("[document.body.className,document.activeElement.tagName,document.querySelectorAll(\"dialog\").length]")); t(g.locator("header.top:visible").count()==0 and g.locator(".panel:visible").count()==1,"focus "+str(g.evaluate("[document.body.className,document.activeElement.tagName,document.querySelectorAll('dialog').length,!!document.fullscreenElement,location.href]"))); g.click(".wk-x"); g.wait_for_timeout(300); t(g.locator("header.top:visible").count()==1,"focus off")
    g.click(".wkb"); g.click("dialog [data-studio]"); g.wait_for_selector(".sd"); t(g.get_attribute("[data-open]","href").endswith("#/datawise/12/practice"),"link"); g.click("[data-m=research]"); t(g.get_attribute("[data-open]","href").endswith("/12/research"),"mode")
    with g.expect_download() as d: g.click("[data-pk]")
    d.value.save_as(TMP+"/p.zip"); import zipfile; z=zipfile.ZipFile(TMP+"/p.zip"); t(z.testzip() is None and "analysis.py" in z.namelist() and len(z.namelist())==8,f"zip {z.namelist()}")
    open(TMP+"/r.json","w").write(json.dumps(dict(spec="datawise-result",version="1.0.0",episode=12,title="Test",question="Q?",results=[dict(label="Mean",value="1")],notes="n<b>"))); open(TMP+"/r2.json","w").write("{}")
    g.set_input_files(".sd input[type=file]",TMP+"/r2.json"); g.wait_for_timeout(200); t("not a result" in g.inner_text(".toast"),"bad result refused"); g.set_input_files(".sd input[type=file]",TMP+"/r.json"); g.wait_for_timeout(300); t(any(x["kind"]=="Result" for x in g.evaluate("JSON.parse(localStorage.getItem('sl:notes'))")),"result kept")
    # an answer can be practised in the Studio, from every lesson
    for n in range(1,30): g.goto(B+f"episodes/{n}/index.html?view=deeper"); g.wait_for_selector("#nt-deeper .dp-i",state="visible"); t(g.locator(".wkb").count()==1 and "undefined" not in g.inner_text("#nt-deeper"),f"lesson {n} deeper")
    # sizes, contrast, names
    P=["mistakes/","about/corrections/","my-learning/paths/","research/datasets/","research/reproduce/","index.html","episodes/12/index.html?view=deeper","notes/12/?view=deeper","playground/multiple-testing/","playground/regularization/"]
    for w,h in ((320,640),(360,740),(375,667),(390,844),(393,852),(414,896),(430,932),(768,1024),(820,1180),(1024,768),(1280,720),(1366,768),(1440,900),(1536,864),(1920,1080),(2560,1440)):
        g.set_viewport_size(dict(width=w,height=h)); g.evaluate("localStorage.removeItem('sl:path')")
        for u in P:
            g.goto(B+u); g.wait_for_timeout(350); t(g.evaluate("document.documentElement.scrollWidth-innerWidth")<=0,f"{u} fits {w}")
            if u=="index.html": t(g.evaluate("document.querySelector('#go').getBoundingClientRect().bottom<=innerHeight"),f"first action visible at {w}x{h}")
    if AXE:
        for th in ("light","dark"):
            for w in (390,1280):
                g.set_viewport_size(dict(width=w,height=850)); g.evaluate(f"localStorage.setItem('sl:theme','\"{th}\"')")
                for u in P:
                    g.goto(B+u); g.wait_for_timeout(400)
                    if u=="mistakes/": g.evaluate("localStorage.removeItem('sl:mis')"); g.reload(); g.wait_for_timeout(300); [g.locator(".mi-q").nth(i).locator("button").first.click() for i in range(3)]
                    if u.startswith("research/datasets"): g.locator(".ds").first.locator("summary").click()
                    g.add_script_tag(path=AXE); v=g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>v.id+' '+v.nodes.length+' '+v.nodes[0].html.slice(0,140)))"); t(not v,f"axe {u} {w} {th} {v}")
    t(not E,"page errors "+str(E[:3])); print(ok,"ok",bad,"bad")
sys.exit(1 if bad else 0)
