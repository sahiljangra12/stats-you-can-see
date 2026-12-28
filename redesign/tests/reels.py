"""Tests the reels with the real films, in Chrome (plain Chromium cannot play H.264).
  python3 plus-src/tests/serve.py 8130 ..      first, in another window
  FILMS=/folder/with/reel-01.mp4 python3 redesign/tests/reels.py [folder for pictures]"""
import asyncio,os,re,sys,pathlib,math,json
from fractions import Fraction as F
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parents[2]; U="http://localhost:8130/stats-you-can-see/"; V=pathlib.Path(os.environ["FILMS"]); O=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else None
bad=[]; n_=0
def ok(t,c,x=""):
    global n_; n_+=1
    if not c: bad.append(t); print("FAIL",t,x)
# ---- the numbers in the answers
from itertools import product
C=math.comb
ok("2",sum((2,3,3,4,38))/5==10); ok("3",math.sqrt(sum((x-5)**2 for x in (3,3,7,7))/4)==2); ok("4",14+1.5*4==20); ok("5",round(1-(5/6)**6,2)==.67 and round((5/6)**6,2)==.33)
ok("6",F(45,50)==F(9,10)); ok("7",3*F(1,10)<F(1,2)); ok("8",round(.99**200,2)==.13); ok("9",(80-70)/5==2 and (90-80)/10==1)
ok("10",round(sum(C(10,k) for k in range(7,11))/2**10,2)==.17 and sum(C(1000,k) for k in range(700,1001))/2**1000<1e-30)
ok("13",abs(22-4.3*1.15-17)<.1 and abs(22+4.3*1.15-27)<.1); ok("14",sum(sorted(p)[1]==9 for p in product((1,2,9),repeat=3))==7); ok("15",F(1,2)**5*32==1); ok("19",F(10,60)==F(1,2)*F(1,5)/(F(1,2)*F(1,5)+F(1,2)) and round(10/60,2)==.17)
ok("21",5+10*2==25 and 5+2*520>1000); ok("22",10+6+5==21); ok("27",round(10/12,2)==.83); ok("28",20*2*2/2==40); lg=lambda h:1/(1+math.exp(-(-math.log(9)+h*2*math.log(9)/10))); ok("26",abs(lg(10)-.9)<1e-9 and lg(5)-lg(4)>10*(lg(15)-lg(14)) and lg(14)>.98)
async def serve(route):
    f=V/route.request.url.split("/")[-1].split("?")[0]
    if not f.exists(): return await route.fulfill(status=404)
    b=f.read_bytes(); r=re.match(r"bytes=(\d+)-(\d*)",route.request.headers.get("range","")); a=int(r[1]) if r else 0; z=min(len(b)-1,int(r[2]) if r and r[2] else a+4_000_000)
    await route.fulfill(status=206,body=b[a:z+1],headers={"content-type":"video/mp4","accept-ranges":"bytes","content-range":f"bytes {a}-{z}/{len(b)}"})
SIZES=dict(phone=(390,844,1),safari=(390,664,1),small=(320,568,1),se=(375,667,1),big=(430,932,1),side=(844,390,1),ipad=(820,1180,1),ipadl=(1180,820,1),laptop=(1280,720,0),desk=(1440,900,0),wide=(1920,1080,0))
ST="""()=>{const v=[...document.querySelectorAll('video')],x=[...document.querySelectorAll('.rs')].find(s=>!s.inert),c=x?.querySelector('video');return {n:+x.dataset.n,hash:location.hash,playing:v.filter(a=>!a.paused).length,count:v.length,t:c?.currentTime,muted:c?.muted,rate:c?.playbackRate,paused:c?.paused,on:c?.classList.contains('on'),dur:c?.duration}}"""
GEO="""()=>{const x=[...document.querySelectorAll('.rs')].find(s=>!s.inert),R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}},vis=e=>e&&getComputedStyle(e).visibility!=='hidden'&&e.getBoundingClientRect().width>0;const o={};for(const [k,s] of Object.entries({film:'.rv',info:'.ri',rail:'.rr',line:'.rp',quiz:'.rq'})){const e=x.querySelector(s);if(vis(e))o[k]=R(e)}const tb=document.querySelector('.tabbar');if(vis(tb))o.tab=R(tb);for(const [k,s] of [['top','.rg'],['arrows','.ra']]){const e=document.querySelector(s);if(vis(e))o[k]=R(e)}o.W=innerWidth;o.H=innerHeight;o.sw=document.documentElement.scrollWidth;o.cut=[...x.querySelectorAll('.ri *,.rq *')].filter(e=>vis(e)&&e.className!=='rqh'&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').length;o.who=[...x.querySelectorAll('.ri *,.rq *')].filter(e=>vis(e)&&e.className!=='rqh'&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+e.tagName+e.scrollWidth+'/'+e.clientWidth);return o}"""
hit=lambda a,b:a and b and min(a["r"],b["r"])-max(a["l"],b["l"])>1 and min(a["b"],b["b"])-max(a["t"],b["t"])>1
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--autoplay-policy=document-user-activation-required"])
        async def ctx(k,**a):
            w,h,t=SIZES[k]; c=await b.new_context(viewport=dict(width=w,height=h),has_touch=bool(t),is_mobile=bool(t),**a); await c.route("https://sahillab.com/datawise-reels/**",serve); q=await c.new_page(); q.err=[]; q.on("pageerror",lambda e:q.err.append(str(e))); q.on("console",lambda m:m.type=="error" and "ERR_" not in m.text and "Failed to load" not in m.text and q.err.append(m.text)); return c,q
        shot=lambda q,n:q.screenshot(path=str(O/f"{n}.png")) if O else asyncio.sleep(0)
        # ---- places and sizes
        for k in SIZES:
            c,q=await ctx(k); await q.goto(U+"reels/#22"); await q.wait_for_timeout(2600); s=await q.evaluate(ST); ok(k+" plays",s["n"]==22 and s["playing"]==1 and s["on"],s); g=await q.evaluate(GEO); f=g["film"]; cap=f["t"]+f["h"]*.815
            ok(k+" no sideways scroll",g["sw"]<=g["W"],g); ok(k+" captions free",hit(g["info"],dict(l=f["l"],r=f["r"],t=f["t"],b=cap)) in (False,None),(g["info"],cap)); ok(k+" captions on screen",cap<=g["H"],cap)
            for a,z in (("info","rail"),("info","tab"),("rail","tab"),("line","tab"),("info","top"),("rail","top"),("rail","arrows")): ok(f"{k} {a} over {z}",not hit(g.get(a),g.get(z)),(g.get(a),g.get(z)))
            ok(k+" text cut",g["cut"]==0,g["cut"]); ok(k+" buttons inside",g["rail"]["t"]>=0 and g["rail"]["b"]<=g["H"] and g["info"]["b"]<=g["H"] and g["info"]["l"]>=0,g); await shot(q,k)
            for n in range(1,30):
                await q.evaluate(f"location.hash='#{n}'"); await q.wait_for_timeout(110); g=await q.evaluate(GEO); f=g["film"]; ok(f"{k} {n} info",g["cut"]==0 and not hit(g["info"],g["rail"]) and not hit(g["info"],dict(l=f["l"],r=f["r"],t=f["t"],b=f["t"]+f["h"]*.815)) and g["info"]["t"]>=0,g["info"])
                await q.evaluate("[...document.querySelectorAll('.rs')].find(s=>!s.inert).querySelector('[data-a=quiz]').click()"); await q.evaluate("[...document.querySelectorAll('.rs')].find(s=>!s.inert).querySelector('.ro button').click()"); await q.evaluate("document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})"); g=await q.evaluate(GEO); z=g["quiz"]; ok(f"{k} {n} question fits",z["t"]>=0 and z["b"]<=g["H"] and z["l"]>=0 and z["r"]<=g["W"] and not hit(z,g.get("tab")) and g["cut"]==0,(z,g["who"]))
                if n in (6,27): await q.wait_for_timeout(450); await shot(q,f"{k}-q{n}")
                await q.evaluate("[...document.querySelectorAll('.rs')].find(s=>!s.inert).querySelector('[data-a=close]').click()")
            ok(k+" errors",not q.err,q.err); await c.close()
        # ---- fingers on a phone
        c,q=await ctx("phone"); await q.goto(U+"reels/"); await q.wait_for_timeout(2500); s=await q.evaluate(ST); ok("starts with 1, silent",s["n"]==1 and s["muted"] and s["playing"]==1,s); ok("offers sound","ask" in await q.get_attribute("[data-g=sound]","class"))
        cd=await c.new_cdp_session(q)
        async def swipe(d,x=190):
            y,r=(620,-1) if d>0 else (240,1); await cd.send("Input.dispatchTouchEvent",dict(type="touchStart",touchPoints=[dict(x=x,y=y)]))
            for i in range(1,8): await cd.send("Input.dispatchTouchEvent",dict(type="touchMove",touchPoints=[dict(x=x,y=y+r*i*34)])); await asyncio.sleep(.014)
            await q.evaluate("1"); await cd.send("Input.dispatchTouchEvent",dict(type="touchEnd",touchPoints=[])); await asyncio.sleep(1.5)
        await q.touchscreen.tap(190,330); await q.wait_for_timeout(500); s=await q.evaluate(ST); ok("first tap gives sound and does not stop",not s["muted"] and s["playing"]==1,s)
        for i in range(2,6):
            await swipe(1); s=await q.evaluate(ST); ok(f"swipe to {i}",s["n"]==i and s["playing"]==1 and not s["muted"] and s["count"]<=3 and s["hash"]==f"#{i}",s)
        await swipe(-1); s=await q.evaluate(ST); ok("swipe back",s["n"]==4 and s["playing"]==1,s)
        await q.touchscreen.tap(190,330); await q.wait_for_timeout(500); s=await q.evaluate(ST); ok("tap stops",s["paused"]); await shot(q,"paused"); await q.touchscreen.tap(190,330); await q.wait_for_timeout(500); ok("tap plays",not (await q.evaluate(ST))["paused"])
        await q.touchscreen.tap(190,330); await q.wait_for_timeout(70); await q.touchscreen.tap(190,330); await q.wait_for_timeout(200); await shot(q,"liked"); await q.wait_for_timeout(300); s=await q.evaluate(ST); ok("two taps like and go on",not s["paused"] and await q.get_attribute("#r4 [data-a=like]","aria-pressed")=="true",s)
        await cd.send("Input.dispatchTouchEvent",dict(type="touchStart",touchPoints=[dict(x=190,y=330)])); await q.wait_for_timeout(650); s=await q.evaluate(ST); ok("hold is double speed",s["rate"]==2,s); await cd.send("Input.dispatchTouchEvent",dict(type="touchEnd",touchPoints=[])); await q.wait_for_timeout(350); s=await q.evaluate(ST); ok("let go is normal speed",s["rate"]==1 and not s["paused"],s)
        r=await q.evaluate("(()=>{const r=document.querySelector('#r4 .rp').getBoundingClientRect();return [r.left,r.width,r.bottom-9]})()"); await q.touchscreen.tap(r[0]+r[1]/2,r[2]); await q.wait_for_timeout(700); s=await q.evaluate(ST); ok("line jumps to the middle",abs(s["t"]/s["dur"]-.5)<.04 and not s["paused"],s)
        await q.tap("#r4 [data-a=save]"); ok("saved",any(m["id"]=="reel-4" for m in await q.evaluate("JSON.parse(localStorage['sl:marks'])")))
        await q.wait_for_timeout(300); await q.tap("#r4 [data-a=text]"); await q.wait_for_timeout(700); ok("words",len(await q.inner_text("dialog.rtx"))>600); ok("film waits for the sheet",(await q.evaluate(ST))["paused"]); await shot(q,"words"); await q.click("dialog [data-close]"); await q.wait_for_timeout(500); ok("goes on",not (await q.evaluate(ST))["paused"])
        await q.tap("#r4 [data-a=more]"); await q.wait_for_timeout(500); await shot(q,"settings"); await q.click("dialog [data-k=rate] button:nth-child(4)"); await q.click("dialog .btn[data-close]"); await q.wait_for_timeout(500); ok("speed kept",(await q.evaluate(ST))["rate"]==1.5)
        await q.tap("[data-g=grid]"); await q.wait_for_timeout(900); ok("29 covers",await q.locator(".rgr button").count()==29); await shot(q,"grid"); await q.click("dialog [data-f=l]"); ok("liked list",await q.locator(".rgr button").count()==1); await q.click("dialog [data-f=all]"); await q.click(".rgr button[data-n='17']"); await q.wait_for_timeout(1500); s=await q.evaluate(ST); ok("grid opens 17",s["n"]==17 and s["playing"]==1 and not s["muted"],s)
        # the end of a film
        await q.evaluate("(()=>{const v=document.querySelector('#r17 video');v.currentTime=v.duration-1})()"); await q.wait_for_timeout(2300); ok("question at the end",await q.is_visible("#r17 .rq")); await q.tap("#r17 .ro button:nth-child(1)"); ok("wrong answer explained","Not quite" in await q.inner_text("#r17 .rw")); await shot(q,"wrong"); await q.tap("#r17 [data-a=next]"); await q.wait_for_timeout(1700); s=await q.evaluate(ST); ok("next",s["n"]==18 and s["playing"]==1,s); ok("watched",(await q.evaluate("JSON.parse(localStorage['sl:reels'])"))["w"].get("17"))
        await q.evaluate("location.hash='#17'"); await q.wait_for_timeout(900); await q.evaluate("(()=>{const v=document.querySelector('#r17 video');v.currentTime=v.duration-1})()"); await q.wait_for_timeout(2200); s=await q.evaluate(ST); ok("plays again after an answer",s["t"]<3 and not s["paused"] and not await q.is_visible("#r17 .rq"),s)
        await q.evaluate("location.hash='#29'"); await q.wait_for_timeout(900); await swipe(1); await shot(q,"end"); s=await q.evaluate(ST); ok("end page",s["n"]==30 and s["playing"]==0 and "of 29 watched" in await q.inner_text("#rz-n"),s); await swipe(-1); ok("back from the end",(await q.evaluate(ST))["n"]==29)
        await q.goto(U+"reels/"); await q.wait_for_timeout(1500); ok("comes back to the last reel",(await q.evaluate(ST))["n"]==29); await q.goto(U+"my-learning/"); await q.wait_for_timeout(900); t=await q.inner_text("main"); ok("history","Watched reel 17" in t and "undefined" not in t); await q.goto(U+"my-learning/notebook/"); await q.wait_for_timeout(700); ok("no errors on the way",not q.err,q.err)
        await q.goto(U+"reels/6/"); await q.wait_for_timeout(1500); s=await q.evaluate(ST); ok("shared link",s["n"]==6,s)
        # a film that is missing, and coming back
        await c.route("https://sahillab.com/datawise-reels/**/reel-11.mp4",lambda r:r.abort()); await q.evaluate("location.hash='#11'"); await q.wait_for_timeout(1200); ok("says that it could not load",await q.is_visible("#r11 .re")); await shot(q,"error"); await c.unroute("https://sahillab.com/datawise-reels/**/reel-11.mp4"); await q.tap("#r11 [data-a=retry]"); await q.wait_for_timeout(1800); s=await q.evaluate(ST); ok("tries again",s["playing"]==1 and not await q.is_visible("#r11 .re"),s); await c.close()
        # ---- a browser that moves the feed by itself while the page is built
        c,q=await ctx("safari"); await q.add_init_script("addEventListener('DOMContentLoaded',()=>{for(const t of [1,40,200,500])setTimeout(()=>{document.querySelector('.rf').scrollTop=0},t)})"); await q.goto(U+"reels/#12"); await q.wait_for_timeout(2400); s=await q.evaluate(ST); ok("stays with the reel of the link",s["n"]==12 and s["hash"]=="#12" and s["playing"]==1 and abs(await q.evaluate("document.querySelector('.rf').scrollTop-document.querySelector('#r12').offsetTop"))<2,s); await c.close()
        # ---- keys and mouse
        c,q=await ctx("desk"); await q.goto(U+"reels/#3"); await q.wait_for_timeout(2000); await q.keyboard.press("ArrowDown"); await q.wait_for_timeout(1300); ok("key down",(await q.evaluate(ST))["n"]==4); await q.mouse.move(720,450); await q.mouse.wheel(0,300); await q.wait_for_timeout(1500); s=await q.evaluate(ST); ok("wheel",s["n"]==5,s); await q.click("[data-g=up]"); await q.wait_for_timeout(1300); ok("arrow button",(await q.evaluate(ST))["n"]==4); await q.keyboard.press(" "); await q.wait_for_timeout(300); ok("space",(await q.evaluate(ST))["paused"]); await q.keyboard.press("m"); await q.wait_for_timeout(500); ok("m",not (await q.evaluate(ST))["muted"]); a=(await q.evaluate(ST))["t"]; await q.keyboard.press("ArrowRight"); await q.wait_for_timeout(300); ok("seek",(await q.evaluate(ST))["t"]>a+4); ok("errors",not q.err,q.err)
        for pg,k in (("index.html","phone"),("curriculum/","small"),("episodes/6/index.html","phone"),("academy/","phone"),("curriculum/","ipad")):
            c2,q=await ctx(k); await q.goto(U+pg); await q.wait_for_timeout(900); r=await q.evaluate("(()=>{const t=document.querySelector('.tabbar'),r=t.getBoundingClientRect(),b=document.querySelector('.brand').getBoundingClientRect(),A=[...t.children].filter(e=>e.offsetWidth).map(e=>e.getBoundingClientRect());return {out:r.left<0||r.right>innerWidth,cut:[...t.querySelectorAll('span')].some(e=>e.scrollWidth>e.clientWidth+1),n:A.length,over:A.some((a,i)=>i&&a.left<A[i-1].right-1),brand:r.top<60&&r.left<b.right,sw:document.documentElement.scrollWidth>innerWidth}})()"); ok(f"tab bar {pg} {k}",r["n"]==(5 if k=="ipad" else 6) and not any(r[x] for x in("out","cut","over","brand","sw")),r); await shot(q,f"tab-{k}-{pg.split('/')[0]}"); await c2.close()
        await b.close()
asyncio.run(main()); print(f"{n_-len(bad)} of {n_} passed"); sys.exit(bool(bad))
