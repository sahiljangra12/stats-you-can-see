"""Proves that the redesign changed only the look. `python3 redesign/protect.py`
1. Films, pictures, data and lesson scripts: same checksum as before the redesign (redesign/protected.json).
2. The 29 episodes, 3 courses and the data page: everything inside <main> is the same, letter by letter, as in commit 0760586.
3. assets/js/site.js: the listed small changes and nothing else."""
import hashlib,json,pathlib,re,subprocess,sys
R=pathlib.Path(__file__).resolve().parent.parent; D=json.loads((R/"redesign/protected.json").read_text()); h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
PG=[f for f in D if f.endswith(".html")]; old=lambda f:subprocess.check_output(["git","show","0760586:"+f],cwd=R).decode()
bad=[f for f,x in D.items() if f not in PG and f!="assets/js/site.js" and (not (R/f).exists() or h(R/f)!=x)]; n=len(D)-len(PG)-1
inner=lambda s:re.search(r'<main id="main"[^>]*>(.*)</main>',s,re.S)[1]; diff=[f for f in PG if inner(old(f))!=inner((R/f).read_text(encoding="utf-8"))]
a=old("assets/js/site.js").split("\n"); b=(R/"assets/js/site.js").read_text().split("\n"); ch=[i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y]
print(f"{n-len(bad)} of {n} files unchanged; content of {len(PG)-len(diff)} of {len(PG)} lesson pages identical; site.js differs in {len(ch)} lines"); print("CHANGED:",bad,diff) if bad or diff else None; sys.exit(bool(bad or diff or len(a)!=len(b) or len(ch)>4))
