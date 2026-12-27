"""Gives the 29 episodes, the three courses and the data page the new look.
The text, films, formulas, data, exercises and questions are taken unchanged from commit 0760586: everything inside <main> is copied as it is."""
import re,subprocess,html
from shell import R,page,esc,ic
import course
SRC="0760586"
old=lambda p:subprocess.check_output(["git","show",f"{SRC}:{p}"],cwd=R).decode("utf-8")
def parts(h):
    m=re.search(r'<main id="main">(.*)</main>',h,re.S)[1]; g=lambda r:html.unescape(re.search(r,h)[1])
    js=[u for u in re.findall(r'<script defer src="\.\./(?:\.\./)?(assets/[^"?]*)',h)]
    return m,g(r"<title>(.*?)</title>"),g(r'<meta name="description" content="(.*?)">'),js,"katex.min.css" in h
CSS='<link rel="stylesheet" href="{up}assets/vendor/codemirror/codemirror.css"><link rel="stylesheet" href="{up}sl/css/ide.css?v=%s"><link rel="stylesheet" href="{up}sl/css/lesson.css?v=%s"><link rel="stylesheet" href="{up}sl/css/plus.css?v=%s">'
def pages(C):
    import shell as H
    def one(p,nav,k,js_extra=()):
        m,t,d,js,kx=parts(old(p)); hd=CSS%(H.VER,H.VER,H.VER)+('<link rel="stylesheet" href="{up}assets/vendor/katex/katex.min.css">' if kx else "")
        page(p,t.replace(": Stats You Can See",""),d,m,nav,tuple("/"+j for j in js)+("words.js","ide.js")+tuple(js_extra),head=hd,cls=f"les k{k}")
    for e in C["EP"]: one(f'episodes/{e["n"]}/index.html',"learn",e["ch"],("notes.js","work.js"))
    for k,c in (("python",6),("r",2),("excel",5)): one(f"learn/{k}/index.html","code",c,("track.js",))
    one("data/index.html","",1)
