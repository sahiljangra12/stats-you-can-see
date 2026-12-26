"""Makes a private preview copy of the Academy and the front page for a host without folder addresses. Everything else opens on the live site.  python3 academy-src/preview.py /some/folder"""
import glob,os,re,shutil,sys,json,posixpath
O=sys.argv[1]; LIVE="https://sahiljangra12.github.io/stats-you-can-see/"; OLD=("episodes/","learn/","curriculum","playground","research","coding","resources","my-learning","about","data-ai-studio","data/"); used=set()
shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
P=["index.html"]+glob.glob("academy/**/*.html",recursive=True)
JS='<script>addEventListener("click",e=>{const a=e.target.closest("a[href]");if(!a||a.hasAttribute("download"))return;const R=new URL(document.documentElement.dataset.root||"./",location.href),u=new URL(a.href);if(!u.href.startsWith(R.href))return;const p=u.pathname.slice(R.pathname.length);if(/^(episodes|learn|curriculum|playground|research|coding|resources|my-learning|about|data-ai-studio|data)\\//.test(p)){a.href="'+LIVE+'"+p+u.hash;a.target="_blank";}else if(p===""||p.endsWith("/")){u.pathname+="index.html";a.href=u.href;}},true)</script>'
for p in P:
    s=open(p,encoding="utf8").read(); d=posixpath.dirname(p)
    def f(m):
        k,u=m[1],m[2]
        if re.match(r"[a-z]+:|#|data:",u) or u=="": return m[0]
        b,sep,rest=re.match(r"([^?#]*)([?#]?)(.*)",u).groups(); t=posixpath.normpath(posixpath.join(d,b)) if b else p; t="" if t=="." else t
        if t.startswith(OLD): return f'{k}="{LIVE}{t}{sep}{rest}"'
        if t.endswith((".mp4",)): return f'{k}="{LIVE}{t}"'
        if os.path.isdir(t or "."): return f'{k}="{b}{"" if b.endswith("/") or not b else "/"}index.html{sep}{rest}"'
        if os.path.isfile(t): used.add(t)
        return m[0]
    s=re.sub(r'\b(href|src|poster)="([^"]*)"',f,s); s=s.replace('<main id="main"','<p style="margin:0;padding:9px 18px;text-align:center;font-size:.9rem;background:#151719;color:#fff;max-width:none">Private preview of the Academy, not published. All other pages open on the live site. Downloads and the search in Europe PMC work only on the real website.</p><main id="main"',1); s=s.replace("</head>",JS+"</head>",1); s=re.sub(r'<link rel="manifest"[^>]*>',"",s)
    os.makedirs(os.path.join(O,d),exist_ok=True); open(os.path.join(O,p),"w",encoding="utf8").write(s)
used={u for u in used if not u.endswith((".html",".ipynb")) and u!="manifest.webmanifest"}|set(glob.glob("academy/assets/*"))|set(glob.glob("academy/data/*"))|set(glob.glob("sl/js/*.js"))|set(glob.glob("sl/json/*"))|set(glob.glob("sl/fonts/*.woff2"))|{"data/episode-1/countries_2022.csv","data/episode-9/births.csv","assets/img/introduction.jpg"}|set(glob.glob("assets/fonts/jetbrains*"))|set(glob.glob("assets/img/s/*-800.webp"))|set(glob.glob("assets/vendor/katex/fonts/*.woff2"))
for u in used:
    if os.path.isfile(u): os.makedirs(os.path.dirname(os.path.join(O,u)),exist_ok=True); shutil.copy(u,os.path.join(O,u))
    else: print("missing",u)
for q in glob.glob(O+"/sl/js/home.js"):
    s=open(q).read(); i=s.index('$("#intro").onclick'); s=s[:i]+'$("#intro").outerHTML=`<a class="btn" target="_blank" href="'+LIVE+'">Watch the introduction</a>`;'; s=s.replace('root+"curriculum/"','root+"curriculum/index.html"'); open(q,"w").write(s)
n=sum(len(f) for _,_,f in os.walk(O)); print(n,"files",sum(os.path.getsize(os.path.join(r,x)) for r,_,f in os.walk(O) for x in f)//1024,"KB")
