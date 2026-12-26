"""The moving Datawise logo of the page header: python3 redesign/logo.py  (needs svgpathtools)
Takes sl/datawise.svg, leaves every shape as it is, and lets the four blades of the mark open like a fan. Writes sl/datawise-live.svg. With reduced motion it stands still."""
import re,pathlib
from svgpathtools import parse_path
S=pathlib.Path(__file__).resolve().parents[1]/"sl"; P=list(parse_path(re.search(r'<path d="([^"]*)"',(S/"datawise.svg").read_text())[1]).continuous_subpaths())
def d(c):
    n=lambda z:f"{z.real*.025:.1f} {313-z.imag*.025:.1f}"; o="M"+n(c[0].start)
    for s in c: o+="L"+n(s.end) if type(s).__name__=="Line" else "C"+" ".join(n(z) for z in (s.control1,s.control2,s.end))
    return o+"Z"
B=[0,1,7,16]; W="".join(d(c) for i,c in enumerate(P) if i not in B)
A=[0,-21,-43,-64]  # folded: every blade lies on the first one
K="".join(f"@keyframes o{k}{{from{{transform:rotate({a}deg)}}}}@keyframes w{k}{{0%,{4+k*.8:.1f}%,{26+k*.8:.1f}%,to{{transform:none}}{13+k*.8:.1f}%{{transform:rotate({a*.13:.1f}deg)}}}}.b{k}{{animation:o{k} 1.3s cubic-bezier(.16,1,.3,1) both,w{k} 11s cubic-bezier(.45,0,.25,1) 5s infinite}}" for k,a in enumerate(A) if k)
(S/"datawise-live.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1054 313" width="1054" height="313"><title>Datawise</title><style>.b{{transform-origin:3px 310px}}.g{{transform:translateX(-420px)}}@media(prefers-reduced-motion:no-preference){{{K}@keyframes g{{0%,12%{{transform:translateX(-420px)}}34%,to{{transform:translateX(1100px)}}}}.g{{animation:g 11s cubic-bezier(.4,0,.3,1) 5s infinite}}}}</style><defs><clipPath id="c"><use href="#t"/></clipPath><linearGradient id="l"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><g fill="#f6ebda">{"".join(f'<path class="b b{k}" d="{d(P[i])}"/>' for k,i in enumerate(B))}<path id="t" d="{W}"/></g><g clip-path="url(#c)"><rect class="g" width="400" height="313" fill="url(#l)"/></g></svg>''')
