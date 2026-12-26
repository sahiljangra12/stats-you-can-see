"""The same journey in WebKit (Safari's engine) and Firefox through Selenium. Usage: browsers.py webkit|firefox. Paths come from WEBKIT_BIN, WEBKIT_DRIVER, FIREFOX_BIN, GECKODRIVER."""
import sys,time,glob,os
from selenium import webdriver
U=os.environ.get("BASE","http://localhost:8123/stats-you-can-see/"); NAME=sys.argv[1]; E=os.environ.get
if NAME=="webkit":
    from selenium.webdriver.webkitgtk.options import Options
    from selenium.webdriver.webkitgtk.service import Service
    o=Options(); o.binary_location=E("WEBKIT_BIN","/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser"); o.add_argument("--automation"); d=webdriver.WebKitGTK(options=o,service=Service(E("WEBKIT_DRIVER","/usr/bin/WebKitWebDriver")))
else:
    from selenium.webdriver.firefox.options import Options
    from selenium.webdriver.firefox.service import Service
    o=Options(); o.add_argument("-headless"); o.binary_location=E("FIREFOX_BIN",""); d=webdriver.Firefox(options=o,service=Service(E("GECKODRIVER") or None))
print(NAME,d.capabilities.get("browserVersion"))
from selenium.webdriver.common.by import By
d.set_window_size(1280,900); 
SK=("assets/","data/","redesign/","videos/")
P=sorted(p for p in glob.glob("**/*.html",recursive=True) if not p.startswith(SK)); bad=0
def J(s,*a): return d.execute_script(s,*a)
def ok(w,c,i=""):
    global bad
    if not c: bad+=1; print("FAIL",w,str(i)[:300],flush=True)
for p in P:
    d.get(U+p); time.sleep(.35); r=J("const m=document.querySelector('main')||document.body;return [m.innerText.length,document.documentElement.scrollWidth-document.documentElement.clientWidth,/NaN|undefined/.test(m.innerText)]"); ok(p,r[0]>90 and r[1]<=0 and not r[2],r)
def until(s,t=15):
    for _ in range(t*10):
        if J("return "+s): return True
        time.sleep(.1)
    return False
import sys; sys.path[:0]=["redesign","redesign/content"]; import playground
for t in playground.TOOLS:
    d.get(U+f"playground/{t['s']}/"); ok("tool "+t["s"],until("!!document.querySelector('#rd b')")); J("document.querySelectorAll('[data-o]')[arguments[0]].click()",t["a"]); ok("prediction",J("return document.querySelector('#fb').innerText").startswith("Right"))
    for v in("min","max"):
        J("document.querySelectorAll('#cs input[type=range]').forEach(e=>{e.value=e[arguments[0]];e.dispatchEvent(new Event('input',{bubbles:true}))})",v); x=J("return document.querySelector('#rd').innerText"); ok(t["s"]+v,"NaN" not in x and "undefined" not in x,x)
    ok("canvas drawn "+t["s"],J("const c=document.querySelector('#cv'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;for(let i=3;i<d.length;i+=4)if(d[i])return true;return false"))
d.get(U+"curriculum/"); until("document.querySelectorAll('[data-ep]').length==29"); J("document.querySelector('#modes [data-v=cards]').click()"); d.save_screenshot(f"/tmp/{NAME}_cur.png") 
J("document.querySelector('[data-done=\"1\"]').click()"); d.refresh(); until("document.querySelectorAll('[data-ep]').length==29"); ok("kept",J("return document.querySelector('[data-st=\"1\"]').innerText")=="Completed")
J("document.querySelector('#b-find').click()"); until("document.querySelectorAll('#ql li').length>2"); q=d.find_element(By.CSS_SELECTOR,"#q"); q.send_keys("bayes"); ok("search","ayes" in J("return document.querySelector('#ql').innerText"))
d.get(U+"my-learning/notebook/"); time.sleep(.5); d.find_element(By.CSS_SELECTOR,"#nf [name=text]").send_keys("hello"); J("document.querySelector('#nsv').click()"); ok("note",until("document.querySelectorAll('#nl article').length==1"))
d.get(U+"my-learning/challenge/"); until("!!document.querySelector('[data-j]')"); J("document.querySelector('[data-j]').click()"); ok("challenge",until("!!document.querySelector('#nx')"))
d.get(U+"research/schools/"); until("!!document.querySelector('#panel h2')"); J("document.querySelectorAll('[data-step]')[8].click()"); ok("study","slope" in J("return document.querySelector('#panel').innerText"))
d.get(U+"my-learning/"); until("!!document.querySelector('.ring')"); J("document.querySelector('#ob').click()"); ok("dialog",J("return document.querySelector('dialog').open")); 
for n,p in(("home",""),("tool","playground/central-limit/")): d.get(U+p); time.sleep(1.5); d.save_screenshot(f"/tmp/{NAME}_{n}.png")
d.get(U+"episodes/12/index.html#understand"); ok("lesson words",until("document.querySelectorAll('.w').length>3")); J("document.querySelector('.step:not(.off) .w').click()"); ok("word card",J("const c=document.querySelector('.wcard');return !!c&&c.getBoundingClientRect().left>=0&&c.innerText.length>30")); d.save_screenshot(f"/tmp/{NAME}_lesson.png")
J("location.hash='#code'"); ok("editor look",until("!!document.querySelector('.lab-sb')")); ok("steps",J("return document.querySelectorAll('.step:not(.off)').length")==1); time.sleep(.5); J("document.querySelector('.lab').scrollIntoView()"); time.sleep(.5); d.save_screenshot(f"/tmp/{NAME}_code.png")
d.get(U+"learn/excel/index.html"); ok("sheet look",until("!!document.querySelector('.xl-t')")); d.get(U+"coding/playground/"); ok("editor",until("document.querySelectorAll('#elist li').length==5")); d.save_screenshot(f"/tmp/{NAME}_ide.png")
print("pages",len(P),"tools",len(playground.TOOLS),"failures",bad); d.quit()
