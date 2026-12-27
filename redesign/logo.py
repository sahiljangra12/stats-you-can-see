"""The Datawise logo: a D drawn as a bell curve that lies on its side.  python3 redesign/logo.py  (needs fonttools, brotli, cairosvg, playwright)
Writes every file that carries the logo: sl/datawise.svg (still), sl/datawise-live.svg (header, draws itself), sl/icon.svg, sl/icon-*.png and sl/share.png; for the Academy, an A from the same curve: sl/academy.svg, sl/academy-live.svg, sl/academy-icon.svg. Lettering: Manrope Medium (SIL Open Font License, redesign/fonts), turned into shapes.
With reduced motion the moving version stands still. The PDF files take the logo when notes-src/make.py runs."""
import pathlib,asyncio,base64,math,random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R=pathlib.Path(__file__).resolve().parents[1]; S=R/"sl"; INK="#f5f5f7"
g0=math.exp(-(19.5/14)**3)
# the bell: height 25, flat enough on top to read as a D, and it runs out exactly on the stem
D="M9 24L9 4.5"+"".join(f"L{9+25*(math.exp(-(abs(y-24)/14)**3)-g0)/(1-g0):.2f} {y:.2f}" for y in [4.5+39*k/90 for k in range(1,90)])+"L9 43.5Z"
SIZE=32; TRACK=-.02; X0=47.5; BASE=35.6
def word(t,X0=X0):
    f=TTFont(R/"redesign/fonts/manrope-latin-500-normal.woff2"); g=f.getGlyphSet(); c=f.getBestCmap(); k=SIZE/f["head"].unitsPerEm; x=X0; o=[]
    for ch in t:
        n=c[ord(ch)]; p=SVGPathPen(g,ntos=lambda v:f"{v:.2f}".rstrip("0").rstrip(".")); g[n].draw(TransformPen(p,(k,0,0,-k,x,BASE))); o.append(p.getCommands()); x+=f["hmtx"][n][0]*k+TRACK*SIZE
    return "".join(o),x
W,END=word("Datawise"); VX,VY,VW,VH=6,2,math.ceil(END-6),44; WH=f'viewBox="{VX} {VY} {VW} {VH}" width="{VW*6}" height="{VH*6}"'
# the Academy: the same curve stands upright and a bar makes it an A
_g=math.exp(-1.42**2.35); _h=lambda t:(math.exp(-(abs(t)*1.42)**2.35)-_g)/(1-_g)
def _half(y,lo=0,hi=1):
    for _ in range(50): m=(lo+hi)/2; lo,hi=(m,hi) if 43.5-39*_h(m)<y else (lo,m)
    return 18.5*lo
AC="M"+"L".join(f"{27+18.5*(k/60-1):.2f} {43.5-39*_h(k/60-1):.2f}" for k in range(121)); ABAR=f"M{27-_half(31):.2f} 31L{27+_half(31):.2f} 31"; ABLUE="#8fc7ff"
amark=lambda w=3.6,x="",y="":f'<path d="{ABAR}" fill="none" stroke="{ABLUE}" stroke-width="{w}"{y}/><path d="{AC}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{x}/>'
line=lambda w=3.6,x="":f'<path d="{D}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"{x}/>'
HEAD='<svg xmlns="http://www.w3.org/2000/svg" '
def academy():
    a,e=word("Datawise",57); b,e=word("Academy",e+7.5); w=math.ceil(e-1.5); T=f'{HEAD}viewBox="4 2 {w} 44" width="{w*6}" height="264"><title>Datawise Academy</title>'; t=f'<path d="{a}" fill="{INK}"/><path d="{b}" fill="#a6a6ad"/></svg>'
    css="@media(prefers-reduced-motion:no-preference){.d{stroke-dasharray:1.02 1;animation:d 11s cubic-bezier(.45,0,.15,1) infinite}.b{stroke-dasharray:1.02 1;animation:b 11s cubic-bezier(.3,0,.1,1) infinite}}@keyframes d{0%{stroke-dashoffset:1.02;opacity:1}15%,94%{stroke-dashoffset:0;opacity:1}to{stroke-dashoffset:0;opacity:0}}@keyframes b{0%,12%{stroke-dashoffset:1.02;opacity:0}13%{opacity:1}20%,94%{stroke-dashoffset:0;opacity:1}to{stroke-dashoffset:0;opacity:0}}"
    (S/"academy.svg").write_text(T+amark()+t)
    (S/"academy-live.svg").write_text(T+f'<style>{css}</style><path d="{AC}" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" opacity=".26"/>'+amark(x=' class="d" pathLength="1"',y=' class="b" pathLength="1"')+t)
    (S/"academy-icon.svg").write_text(f'{HEAD}viewBox="0 0 512 512"><title>Datawise Academy</title><rect width="512" height="512" rx="116" fill="#0b0b0b"/><g transform="translate(53.5 76) scale(7.5)">{amark(4.1)}</g></svg>')
    print("academy",w*6)
def files():
    (S/"datawise.svg").write_text(f'{HEAD}{WH}><title>Datawise</title>{line()}<path d="{W}" fill="{INK}"/></svg>')
    css="""@media(prefers-reduced-motion:no-preference){.f{animation:f 11s linear infinite}.d{stroke-dasharray:1.02 1;animation:d 11s cubic-bezier(.45,0,.15,1) infinite}}@keyframes f{0%{opacity:.26}100%{opacity:.26}}@keyframes d{0%{stroke-dashoffset:1.02;opacity:1}17%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"""
    a=' class="f"'; b=' class="d" pathLength="1"'
    (S/"datawise-live.svg").write_text(f'{HEAD}{WH}><title>Datawise</title><style>{css}</style>{line(x=a)}{line(x=b)}<path d="{W}" fill="{INK}"/></svg>')
    icon=lambda r:f'{HEAD}viewBox="0 0 512 512"><rect width="512" height="512" rx="{r}" fill="#0b0b0b"/><g transform="translate(78 76) scale(7.5)">{line(4)}</g></svg>'
    (S/"icon.svg").write_text(icon(116))
    import cairosvg
    for n in(180,192,512): cairosvg.svg2png(bytestring=icon(0).encode(),write_to=str(S/f"icon-{n}.png"),output_width=n,output_height=n)
async def share():
    from playwright.async_api import async_playwright
    b=lambda p,m:f"data:{m};base64,"+base64.b64encode((S/p).read_bytes()).decode(); r=random.Random(4); n=[0]*61
    for _ in range(9000):
        i=round(r.gauss(30,9.5)); 0<=i<61 and n.__setitem__(i,n[i]+1)
    k=230/max(n); f=lambda x:9000*math.exp(-((x-30)/9.5)**2/2)/9.5/math.sqrt(2*math.pi)*k
    bars="".join(f'<rect x="{i*1200/61+2:.1f}" y="{250-v*k:.1f}" width="{1200/61-4:.1f}" height="{v*k:.1f}" fill="#2a4a70"/>' for i,v in enumerate(n)); cur="M"+"L".join(f"{(x/4+.5)*1200/61:.1f} {250-f(x/4):.1f}" for x in range(-2,243))
    h=f'''<style>@font-face{{font-family:I;src:url({b("fonts/inter-latin-opsz-normal.woff2","font/woff2")});font-weight:100 900}}*{{margin:0}}body{{width:1200px;height:630px;background:#000;color:#f5f5f7;font-family:I;position:relative;overflow:hidden}}.t{{display:flex;align-items:center;gap:30px;padding:58px 72px 0}}i{{width:1px;height:54px;background:#48484d}}h1{{font-size:92px;line-height:1.02;letter-spacing:-.045em;font-weight:680;padding:44px 72px 0}}h1 span{{color:#8e8e96}}svg{{position:absolute;left:0;bottom:0}}</style><div class="t"><img src="{b("datawise.svg","image/svg+xml")}" height="58"><i></i><img src="{b("sahil-lab.webp","image/webp")}" height="54"></div><h1>Statistics finally<br>makes <span>sense.</span></h1><svg width="1200" height="250">{bars}<path d="{cur}" fill="none" stroke="#8fc7ff" stroke-width="3.5"/></svg>'''
    async with async_playwright() as p:
        w=await p.chromium.launch(); g=await w.new_page(viewport=dict(width=1200,height=630)); await g.set_content(h); await g.evaluate("document.fonts.ready"); await g.wait_for_timeout(300); await g.screenshot(path=str(S/"share.png")); await w.close()
if __name__=="__main__": files(); academy(); asyncio.run(share()); print(f"logo {VW*6} x {VH*6}")
