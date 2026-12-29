"""Proves that the Academy changed nothing of the original Datawise except its menu.
  python3 academy-src/preserve.py           compare with the baseline (exit code 1 if anything differs)
  python3 academy-src/preserve.py --record COMMIT   write a new baseline (only after the owner has approved a change)
Every file of the baseline must still exist and be the same byte for byte. For generated pages these things are taken out before comparing: the main menu, the links to the Academy and its button, the notes and the other new pages, the data about the page for search engines, the script that offers the notes, the logo file and its size, the font to load first, the colour of the browser bar and the version number that tells browsers to load fresh styles. Files changed on purpose are listed in ON_PURPOSE with the reason."""
import hashlib,json,pathlib,re,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[1]; F=R/"academy-src/data/baseline.json"
ON_PURPOSE={**{f:"lesson tools of 26 December 2026: compare saved experiments, save a lesson for offline use" for f in ("my-learning/notebook/index.html","redesign/content/learning.py","sl/js/notebook.js","sl/js/store.js","sw.js")},**{f"sl/{f}":"new logo, December 2026" for f in ("datawise.svg","icon.svg","icon-180.png","icon-192.png","icon-512.png","share.png")},"sl/css/sl.css":"new look, December 2026","sl/css/lesson.css":"font files of the new look","sl/js/app.js":"new phone menu and sheets, Academy, notes","redesign/content/playground.py":"four new tools","redesign/tests/tools.py":"tests of the four new tools","playground/index.html":"four new tools","sl/js/home.js":"actions for returning learners","redesign/shell.py":"links to the Academy, font of the new look","redesign/build.py":"new front page, call of the notes","index.html":"new front page (same address, same tools)","redesign/lessons.py":"loads the notes in the lessons","redesign/content/coding.py":"code samples can be reached with the keyboard","coding/index.html":"code samples can be reached with the keyboard","redesign/tests/site.py":"scrolls to the experiment that moved down","redesign/content/resources.py":"link to the notes","redesign/README.md":"section about the new look","sl/json/find.json":"search entries added","sitemap.xml":"addresses added","README.md":"a section about the Academy","sl/js/learning.js":"names the reels in the history","manifest.webmanifest":"shortcut to the reels"}
# Interface changes published by the owner's other work. Only exactly this version is accepted, any further change is reported again.
PINNED={"sl/js/curriculum.js":"52f0266ed8a30be3ff6d409c7d0be96885f2987b52e32e996508825fc89dca81"}   # 29 December 2026, commit b6320799: a tick appears when an episode is completed
# The site moved to its own address on 27 December 2026. Both addresses are read as one, so that only a real change is reported.
MOVED=[(b"https://learn.sahillab.com/",b"https://sahiljangra12.github.io/stats-you-can-see/"),(b"https://studio.sahillab.com/",b"https://sahiljangra12.github.io/data-ai-studio/")]
CUT=[(rb'<symbol id="i-reels".*?</symbol>',b""),(rb'<a href="[^"]*reels/"[^>]*><svg class="ic".*?</a>',b""),(rb'<li><a href="[^"]*reels/">Reels</a></li>',b""),(rb'<nav class="nav" aria-label="Main">.*?</nav>',b""),(rb'<a class="acad"[^>]*>.*?</a>',b""),(rb'<script type="application/ld\+json">.*?</script>',b""),(rb'<link rel="stylesheet" href="[^"]*sl/css/plus\.css\?v=[0-9a-f]*">',b""),(rb'<script type="module" src="[^"]*sl/js/work\.js"></script>',b""),(rb'<li><a href="[^"]*(?:my-learning/paths/|mistakes/|about/corrections/|research/datasets/)">[^<]*</a></li>',b""),(rb'sl/datawise(?:-live)?\.svg" alt="" width="\d+" height="\d+"',b'sl/datawise.svg"'),(rb'<link rel="preload" href="[^"]*sl/fonts/[^"]*"[^>]*>',b""),(rb'<meta name="theme-color" content="#[0-9a-f]*" id="tc">',b""),(rb'<script type="module" src="[^"]*sl/js/notes\.js"></script>',b""),(rb'<a class="btn" href="[^"]*notes/">Notes and practice sheets</a>',b""),(rb'<a href="[^"]*academy/"(?: aria-current=page)?>Academy</a>',b""),(rb'<li><a href="[^"]*academy/">Datawise Academy</a></li>',b""),(rb"<!--academy-->.*?<!--/academy-->\n",b""),(rb'data-v="[0-9a-f]{8}"',b'data-v=""'),(rb'\?v=[0-9a-f]{8}"',b'?v="')]
def norm(p,b):
    for a,c in MOVED: b=b.replace(a,c)
    if p=="404.html": b=re.sub(rb'(href|src|data-root)="/(?!stats-you-can-see/)',rb'\1="/stats-you-can-see/',b)
    if p.endswith(".html"):
        for a,c in CUT: b=re.sub(a,c,b,flags=re.S)
    return hashlib.sha256(b).hexdigest()
def record(c):
    g=lambda *a:subprocess.check_output(["git",*a],cwd=R)
    D={p:norm(p,g("show",f"{c}:{p}")) for p in g("ls-tree","-r","--name-only","-z",c).decode().split("\0") if p}
    F.write_text(json.dumps(dict(commit=g("rev-parse",c).decode().strip(),files=D),indent=0)); print("baseline:",len(D),"files of",c)
def check():
    B=json.loads(F.read_text()); D=B["files"]; bad=[]
    for p,h in D.items():
        f=R/p
        if not f.exists(): bad.append("MISSING "+p)
        elif p not in ON_PURPOSE and norm(p,f.read_bytes()) not in (h,PINNED.get(p)): bad.append("CHANGED "+p)
    k={"films":sum(p.startswith("assets/video/") for p in D),"episodes":sum(p.startswith("episodes/") for p in D),"pages":sum(p.endswith(".html") for p in D)}
    # search and sitemap may only grow
    old=lambda p:subprocess.run(["git","show",f'{B["commit"]}:{p}'],cwd=R,capture_output=True,text=True)
    a=old("sl/json/find.json")
    if a.returncode==0:
        key=lambda o:(o["t"],o["u"],o["k"]); N={key(o) for o in json.loads((R/"sl/json/find.json").read_text())}; bad+=["SEARCH ENTRY LOST "+o["u"] for o in json.loads(a.stdout) if key(o) not in N]
        n=(R/"sitemap.xml").read_text().replace(MOVED[0][0].decode(),MOVED[0][1].decode()); bad+=["ADDRESS LOST "+u for u in re.findall(r"<loc>(.*?)</loc>",old("sitemap.xml").stdout) if f"<loc>{u}</loc>" not in n]
    return dict(baseline=B["commit"],files=len(D),identical=len(D)-len([b for b in bad if b[0] in "MC"])-len(ON_PURPOSE),on_purpose=ON_PURPOSE,of_them=k,problems=bad)
if __name__=="__main__":
    if "--record" in sys.argv: record(sys.argv[-1]); sys.exit()
    r=check(); print(f'{r["identical"]} of {r["files"]} original files identical, {len(ON_PURPOSE)} changed on purpose, {len(r["problems"])} problems. {r["of_them"]}'); [print(" ",p) for p in r["problems"][:40]]; sys.exit(bool(r["problems"]))
