import json; from playwright.sync_api import sync_playwright as P
O="\\color{#f4aa3b}"; B="\\color{#76aed3}"
T={"sqd":r"{%s\div\sqrt d}"%O,"l1":r"{%s\lambda=1}"%O,"l07":r"{%s\lambda=0.7}"%B,"eig":r"A\,{%s\mathbf v}={%s\lambda}\,{%s\mathbf v}"%(O,B,O),
"decay":r"\text{park}_k = 30\cdot 1^k + 60\cdot {%s0.7^{\,k}}"%B,
"km":r"\hat S(t)=\prod_{t_i\le t}\Big(1-\frac{{%s d_i}}{{%s n_i}}\Big)"%(O,B),
"rows":r"\text{rows}=\sum_{k} {%s a_k}\,{%s b_k}"%(B,O),
"att":r"\text{softmax}\!\left(\frac{{%s Q}{%s K}^{\top}}{\sqrt{d}}\right){V}"%(O,B),
"odds":r"\frac{P(\text{answer}\mid {%s\text{right}})}{P(\text{answer}\mid {%s\text{wrong}})}"%(O,B),
"log":r"\text{pages}=\big\lceil \log_{{%s200}} {%s n}\,\big\rceil"%(B,O),
"sil":r"s=\frac{{%s b}-{%s a}}{\max(a,b)}"%(B,O),
"do":r"P\big(Y\mid do(X)\big)=\sum_z P(Y\mid X,\,z)\,P(z)"}
V="/home/claude/stats-you-can-see/assets/vendor/katex/"
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=2600,height=1200)); g.goto("file://"+V+"katex.min.css"); open("/tmp/k.html","w").write(f'<!doctype html><link rel=stylesheet href="file://{V}katex.min.css"><script src="file://{V}katex.min.js"></script><body style="background:transparent;margin:40px;color:#f6f1e6;font-size:150px"><span id=x style="display:inline-block;padding:6px 10px"></span>'); g.goto("file:///tmp/k.html")
    for k,t in T.items(): g.evaluate("t=>katex.render(t,document.getElementById('x'),{displayMode:false,throwOnError:true})","\\displaystyle "+t); g.evaluate("document.fonts.ready.then(()=>1)"); g.wait_for_timeout(150); g.locator("#x").screenshot(path=f"tex/{k}.png",omit_background=True); print(k,g.locator("#x").bounding_box()["width"])
