"""Protected content. `python3 redesign/protect.py save` once at the start, `check` at any time.
Protected: every file that existed before the redesign, except index.html, 404.html and README.md."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parent.parent; F=R/"redesign/protected.json"; FREE={"index.html","404.html","README.md"}
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1]=="save":
    L=[f for f in subprocess.check_output(["git","ls-files"],cwd=R,text=True).split("\n") if f and f not in FREE and not f.startswith("redesign/")]
    F.write_text(json.dumps({f:h(R/f) for f in L},indent=0)); print(len(L),"files protected")
else:
    D=json.loads(F.read_text()); bad=[f for f,x in D.items() if not (R/f).exists() or h(R/f)!=x]
    n=sum(f.startswith("episodes/") for f in D); print(f"{len(D)-len(bad)} of {len(D)} protected files unchanged ({n} episode pages)"); print("CHANGED:",bad) if bad else None; sys.exit(bool(bad))
