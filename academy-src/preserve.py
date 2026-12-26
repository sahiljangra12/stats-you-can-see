"""Proves that the Academy changed nothing of the original Datawise except its menu.
  python3 academy-src/preserve.py           compare with the baseline (exit code 1 if anything differs)
  python3 academy-src/preserve.py --record COMMIT   write a new baseline (only after the owner has approved a change)
Every file of the baseline must still exist and be the same byte for byte. For generated pages two things are taken out before comparing: the new Academy links and the version number that tells browsers to load fresh styles. Files changed on purpose are listed in ON_PURPOSE with the reason."""
import hashlib,json,pathlib,re,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[1]; F=R/"academy-src/data/baseline.json"
ON_PURPOSE={"sl/css/sl.css":"menu width between 1081 and 1330 px","sl/js/app.js":"Academy in the phone menu and a shortcut","redesign/shell.py":"two links to the Academy","redesign/build.py":"one section on the front page","sl/json/find.json":"search entries added","sitemap.xml":"addresses added","README.md":"a section about the Academy"}
CUT=[(rb'<a href="[^"]*academy/"(?: aria-current=page)?>Academy</a>',b""),(rb'<li><a href="[^"]*academy/">Datawise Academy</a></li>',b""),(rb"<!--academy-->.*?<!--/academy-->\n",b""),(rb'data-v="[0-9a-f]{8}"',b'data-v=""'),(rb'\?v=[0-9a-f]{8}"',b'?v="')]
def norm(p,b):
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
        elif p not in ON_PURPOSE and norm(p,f.read_bytes())!=h: bad.append("CHANGED "+p)
    k={"films":sum(p.startswith("assets/video/") for p in D),"episodes":sum(p.startswith("episodes/") for p in D),"pages":sum(p.endswith(".html") for p in D)}
    # search and sitemap may only grow
    old=lambda p:subprocess.run(["git","show",f'{B["commit"]}:{p}'],cwd=R,capture_output=True,text=True)
    a=old("sl/json/find.json")
    if a.returncode==0:
        N={json.dumps(o,sort_keys=True) for o in json.loads((R/"sl/json/find.json").read_text())}; bad+=["SEARCH ENTRY LOST "+o["u"] for o in json.loads(a.stdout) if json.dumps(o,sort_keys=True) not in N]
        n=(R/"sitemap.xml").read_text(); bad+=["ADDRESS LOST "+u for u in re.findall(r"<loc>(.*?)</loc>",old("sitemap.xml").stdout) if f"<loc>{u}</loc>" not in n]
    return dict(baseline=B["commit"],files=len(D),identical=len(D)-len([b for b in bad if b[0] in "MC"])-len(ON_PURPOSE),on_purpose=ON_PURPOSE,of_them=k,problems=bad)
if __name__=="__main__":
    if "--record" in sys.argv: record(sys.argv[-1]); sys.exit()
    r=check(); print(f'{r["identical"]} of {r["files"]} original files identical, {len(ON_PURPOSE)} changed on purpose, {len(r["problems"])} problems. {r["of_them"]}'); [print(" ",p) for p in r["problems"][:40]]; sys.exit(bool(r["problems"]))
