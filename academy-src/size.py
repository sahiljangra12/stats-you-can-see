"""Stops a change before a site gets too large. GitHub Pages allows 1 GB for each site, we stop at 900 MB.

python academy-src/size.py [folder ...]    counts the files that git would publish. Without a folder: this site."""
import pathlib,subprocess,sys
LIMIT,ONE=900e6,95e6      # the whole site, and one file (GitHub refuses files above 100 MiB)
def size(folder):
    f=[pathlib.Path(folder)/x for x in subprocess.check_output(["git","-C",str(folder),"ls-files","-z","--cached","--others","--exclude-standard"],text=True).split("\0") if x]
    s={p:p.stat().st_size for p in f if p.is_file()}; return sum(s.values()),[p for p,v in s.items() if v>ONE]
def main(a):
    bad=False
    for d in a or [pathlib.Path(__file__).resolve().parents[1]]:
        t,big=size(d); stop=t>LIMIT or bool(big); bad|=stop
        print(f"{pathlib.Path(d).resolve().name}: {t/1e6:.0f} MB of {LIMIT/1e6:.0f} MB, room for about {max(0,(LIMIT-t)/16.3e6):.0f} films. {'TOO LARGE' if stop else 'ok'}",*[f"too large: {p}" for p in big])
    return bad
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
