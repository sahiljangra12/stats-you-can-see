"""Makes a private preview copy of the front page, curriculum, episodes, notes, playground and Academy for a host without folder addresses. Everything else opens on the live site.  python3 academy-src/preview.py /some/folder"""
import glob,os,re,shutil,sys,json,posixpath
O=sys.argv[1]; LIVE="https://sahiljangra12.github.io/stats-you-can-see/"; used=set()
shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
EP=("6","11","21"); P=["index.html","curriculum/index.html","notes/index.html","playground/index.html","playground/regression/index.html","academy/index.html","academy/episodes/attention/index.html"]+[f"{k}/{n}/index.html" for n in EP for k in("episodes","notes")]+["notes/attention/index.html"]
JS='''<script>addEventListener("click",e=>{const a=e.target.closest("a[href]");if(!a||a.hasAttribute("download"))return;const R=new URL(document.documentElement.dataset.root||"./",location.href),u=new URL(a.href);if(!u.href.startsWith(R.href))return;const p=u.pathname.slice(R.pathname.length),q=p===""||p.endsWith("/")?p+"index.html":p;if(q.endsWith(".html")&&!PAGES.includes(q)){a.href="LIVE"+p+u.hash;a.target="_blank";}else if(q!==p){u.pathname=R.pathname+q;a.href=u.href;}},true)</script>'''.replace('PAGES',json.dumps(P)).replace('LIVE',LIVE)
for p in P:
    s=open(p,encoding="utf8").read(); d=posixpath.dirname(p)
    def f(m):
        k,u=m[1],m[2]
        if re.match(r"[a-z]+:|#|data:",u) or u=="": return m[0]
        b,sep,rest=re.match(r"([^?#]*)([?#]?)(.*)",u).groups(); t=posixpath.normpath(posixpath.join(d,b)) if b else p; t="" if t=="." else t
        q=t if t.endswith('.html') else (t+'/index.html').lstrip('/')
        if (os.path.isdir(t or '.') or t.endswith('.html')) and q not in P or t.endswith('.pdf') and not os.path.isfile(t): return f'{k}="{LIVE}{t}{sep}{rest}"'
        if t.endswith((".mp4",)): return f'{k}="{LIVE}{t}"'
        if os.path.isdir(t or "."): return f'{k}="{b}{"" if b.endswith("/") or not b else "/"}index.html{sep}{rest}"'
        if os.path.isfile(t): used.add(t)
        return m[0]
    s=re.sub(r'\b(href|src|poster)="([^"]*)"',f,s); s=s.replace('<main id="main"','<p style="margin:0;padding:9px 18px;text-align:center;font-size:.9rem;background:#151719;color:#fff;max-width:none">Private preview with a selection of pages. Everything else opens on the live site, still in the old look. Films do not play here.</p><main id="main"',1); s=s.replace("</head>",JS+"</head>",1); s=re.sub(r'<link rel="manifest"[^>]*>',"",s)
    os.makedirs(os.path.join(O,d),exist_ok=True); open(os.path.join(O,p),"w",encoding="utf8").write(s)
used={u for u in used if not u.endswith((".html",".ipynb",".vtt",".xlsx")) and (not u.endswith(".pdf") or u.count("/")>1 and u.split("/")[1] in(*EP,"attention")) and u!="manifest.webmanifest"}|set(glob.glob("academy/assets/*"))|set(glob.glob("academy/data/*"))|set(glob.glob("sl/json/*"))|set(glob.glob("sl/fonts/*.woff2"))|set(glob.glob("sl/css/*.css"))|set(glob.glob("assets/js/*.js"))|{f"notes/{n}/{k}.pdf" for n in(*EP,"attention") for k in("notes","practice")}|{"data/episode-21/heights.csv","data/episode-5/titanic.csv","data/python/gapminder.csv","sl/js/tools-c.js","sl/js/tools-a.js","sl/js/tools-b.js","sl/logo/python.svg","sl/logo/r.svg","data/episode-1/countries_2022.csv","data/episode-9/births.csv","assets/img/introduction.jpg"}|set(glob.glob("assets/fonts/jetbrains*"))|set(glob.glob("assets/vendor/katex/fonts/*.woff2"))
T=[u for u in used if u.startswith("sl/js/")]+["sl/js/store.js"]
while T:
    u=T.pop(); used.add(u); T+=[x for x in {posixpath.normpath("sl/js/"+m) for m in re.findall(r"""["'](\./[\w-]+\.js)["']""",open(u).read())} if x not in used]
for u in used:
    if os.path.isfile(u): os.makedirs(os.path.dirname(os.path.join(O,u)),exist_ok=True); shutil.copy(u,os.path.join(O,u))
    else: print("missing",u)
for q in glob.glob(O+"/sl/js/home.js"):
    s=open(q).read(); i=s.index('$("#intro").onclick'); s=s[:i]+'$("#intro").outerHTML=`<a class="btn" target="_blank" href="'+LIVE+'">Watch the introduction</a>`;'; s=s.replace('root+"curriculum/"','root+"curriculum/index.html"'); open(q,"w").write(s)
n=sum(len(f) for _,_,f in os.walk(O)); print(n,"files",sum(os.path.getsize(os.path.join(r,x)) for r,_,f in os.walk(O) for x in f)//1024,"KB")
