"""Browser test of notes and practice sheets, in the lessons and on their own pages. Serve the parent folder on port 8123, then: python3 notes-src/tests/notes.py [axe.min.js]"""
import asyncio,sys,pathlib,subprocess
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1])); from common import R,N,KIND,lessons,mix,check
from playwright.async_api import async_playwright
U="http://localhost:8123/stats-you-can-see/"; ok=0; bad=[]
def t(c,m):
    global ok; ok+=bool(c); c or (bad.append(m),print("FAIL",m,flush=True))
OV="document.documentElement.scrollWidth-innerWidth"; CLIP="[...document.querySelectorAll('.nt-p :is(p,h3,li,dt,dd,label,legend,figcaption)')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline').map(e=>e.textContent.slice(0,50))"
async def main():
    t(not check(),"content check")
    for l in lessons():
        for f,s in(("notes",[l["t"].split(" ")[0]]),("practice",["Answers","True","False"])):
            p=R/"notes"/l["slug"]/f"{f}.pdf"; x=subprocess.run(["pdftotext",str(p),"-"],capture_output=True,text=True).stdout if p.exists() else ""; t(all(w in x for w in s) and "??" not in x,f"PDF {p}")
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); axe=pathlib.Path(sys.argv[1]).read_text() if len(sys.argv)>1 else ""
        for l in lessons():
            u=l["u"] if l["slug"].isdigit() else l["u"]
            c=await b.new_context(viewport=dict(width=1280,height=900)); g=await c.new_page(); er=[]; g.on("pageerror",lambda e:er.append(str(e)[:150])); g.on("response",lambda r:er.append(f"{r.status} {r.url}") if r.status>=400 else None)
            await g.goto(U+u); await g.wait_for_selector(".nt-bar .seg"); before=await g.evaluate("localStorage.getItem('sycs:last')")
            await g.click('.nt-bar [data-v=notes]'); await g.wait_for_selector("#nt-notes",state="visible"); t(await g.locator("#nt-notes .nt-g svg").count()==1 and await g.locator("#nt-notes .katex").count()>2 and not await g.locator(".katex-error").count(),u+" notes shown")
            t((await g.get_attribute(".nt-bar [data-pdf]","href")).endswith(f'notes/{l["slug"]}/notes.pdf'),u+" pdf link"); t(await g.locator(".rail,.lrail").first.is_hidden(),u+" lesson hidden")
            await g.click('.nt-bar [data-v=practice]'); q=N[l["id"]]; F=g.locator("fieldset.nt-q"); t(await F.count()==8 and await g.locator("#nt-practice textarea").count()==4,u+" 12 questions")
            for i in range(8):  # first four right, one wrong, three right
                a=mix(l["id"],i,q["mcq"][i][1],q["mcq"][i][2])[1] if i<4 else (0 if q["tf"][i-4][1] else 1); await F.nth(i).locator("label").nth(1-a if i==4 else a).click()
            t("7 of 8 right" in await g.inner_text("#nt-practice [data-s]"),u+" score: "+await g.inner_text("#nt-practice [data-s]")); t(await g.locator(".nt-w:visible").count()==8,u+" reasons")
            await g.locator("#nt-practice textarea").first.fill("my way"); await g.wait_for_timeout(350); await g.locator("#nt-practice summary").first.click(); t(await g.locator("#nt-practice details p").first.is_visible(),u+" solution")
            await g.reload(); await g.wait_for_selector("#nt-practice",state="visible"); t("7 of 8" in await g.inner_text("#nt-practice [data-s]") and await g.locator("#nt-practice textarea").first.input_value()=="my way",u+" saved"); await g.click("#nt-practice [data-r]"); t("2 open" in await g.inner_text("#nt-practice [data-s]"),u+" reset")
            await g.click('.nt-bar [data-v=lesson]'); t(await g.locator(".rail,.lrail").first.is_visible() and await g.locator("article.nt").is_hidden(),u+" lesson back"); t(before==await g.evaluate("localStorage.getItem('sycs:last')"),u+" place in the lesson kept")
            if l["slug"].isdigit(): await g.click(".rail li:nth-child(3) a"); await g.wait_for_timeout(400); t(await g.locator("#formula").is_visible(),u+" steps still work"); await g.click('.nt-bar [data-v=notes]'); await g.evaluate("location.hash='#check'"); await g.wait_for_timeout(400); t(await g.locator("#check").is_visible() and await g.locator(".nt-end").is_visible(),u+" step link leaves the notes")
            t(not er,f"{u} errors {er[:3]}"); await c.close()
        for th in("light","dark"):
            for w in(320,390,600,820,1100,1440,1920):
                c=await b.new_context(viewport=dict(width=w,height=900),color_scheme=th); g=await c.new_page()
                for l in lessons():
                    if th=="dark" and w not in(390,1440): continue
                    for v in("notes","practice"):
                        u=f'notes/{l["slug"]}/?view={v}'; await g.goto(U+u); await g.wait_for_selector(f"#nt-{v}",state="visible"); await g.evaluate("document.fonts.ready"); t(await g.evaluate(OV)<=0,f"{u} {w} too wide"); k=await g.evaluate(CLIP); t(not k,f"{u} {w} cut {k[:2]}")
                        if axe and w in(390,1440) and l["slug"] in("1","6","20","attention","causal-graphs"):
                            await g.wait_for_timeout(500); await g.evaluate(axe); z=await g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa']}).then(r=>r.violations.map(v=>v.id+' '+v.nodes.length+' '+v.nodes[0].html.slice(0,140)+' '+(v.nodes[0].any[0]?.message||'').slice(0,120)))"); t(not z,f"axe {u} {w} {th} {z}")
                for u in("notes/","episodes/11/index.html","episodes/11/index.html?view=practice","academy/episodes/attention/?view=notes"): await g.goto(U+u); await g.wait_for_timeout(400); t(await g.evaluate(OV)<=0,f"{u} {w} too wide")
                await c.close()
        await b.close()
    print(f"{ok} of {ok+len(bad)} passed"); sys.exit(bool(bad))
asyncio.run(main())
