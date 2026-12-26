"""Figures and PDF files of the notes and practice sheets.  python3 notes-src/make.py [ids]
Needs numpy, scipy, matplotlib, pdflatex with tcolorbox and Latin Modern. Recalculates the numbers of every worked example first and stops if one is wrong. The pages are written by redesign/build.py, which only needs the figures saved here."""
import re,sys,subprocess,shutil,tempfile,pathlib
from concurrent.futures import ThreadPoolExecutor
from common import R,N,KIND,lessons,mix,check
H=pathlib.Path(__file__).resolve().parent
ESC={"&":r"\&","#":r"\#","_":r"\_","%":r"\%","€":r"\texteuro{}","−":"$-$","°":r"\textdegree{}","²":r"\textsuperscript{2}","→":r"$\to$"}
def tx(s):
    o=[]
    for i,p in enumerate(re.split(r"(?<!\\)\$",s)):
        if i%2: o.append(f"${p}$")
        else: o.append(re.sub(r"\*\*(.+?)\*\*",r"\\textbf{\1}","".join(ESC.get(c,c) for c in p.replace("%","%"))))
    return "".join(o)
HEAD=r"""\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern,microtype,textcomp,amsmath,amssymb,graphicx,xcolor,enumitem,array}
\usepackage[top=24mm,bottom=21mm,left=23mm,right=23mm,headheight=15pt]{geometry}\usepackage{fancyhdr}\usepackage[most]{tcolorbox}\usepackage{needspace}
\usepackage[hidelinks,pdftitle={PDFTITLE},pdfauthor={Sahil Lab}]{hyperref}
\definecolor{ink}{HTML}{1B1B1F}\definecolor{mut}{HTML}{62626A}\definecolor{ln}{HTML}{D3D3D9}\definecolor{blu}{HTML}{0A50A8}\definecolor{cor}{HTML}{B83A25}\definecolor{pap}{HTML}{F5F6F8}
\color{ink}\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}\setlist{nosep,itemsep=3pt,leftmargin=1.5em}\emergencystretch=2em\clubpenalty=9000\widowpenalty=9000\tolerance=2500\hbadness=10000
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyhead[L]{\includegraphics[height=11pt]{logo}}\fancyhead[R]{\small\sffamily\color{mut}RIGHTHEAD}\fancyfoot[L]{\footnotesize\sffamily\color{mut}Sahil Lab \enspace sahiljangra12.github.io/stats-you-can-see}\fancyfoot[R]{\footnotesize\sffamily\color{mut}\thepage}
\newcommand{\head}[1]{\par\Needspace*{7\baselineskip}\vspace{11pt}{\sffamily\bfseries\large\color{blu}#1}\par\nopagebreak\vspace{1pt}}
\newcommand{\titel}[3]{{\sffamily\color{mut}#1}\par\vspace{3pt}{\sffamily\bfseries\fontsize{25}{29}\selectfont #2\par}\vspace{5pt}{\sffamily\color{mut}#3}\par\vspace{5pt}{\color{ln}\hrule height .8pt}\vspace{9pt}}
\newtcolorbox{idea}{enhanced,colback=pap,colframe=pap,boxrule=0pt,arc=3pt,left=11pt,right=11pt,top=8pt,bottom=8pt,borderline west={2.5pt}{0pt}{blu}}
\newtcolorbox{ex}{enhanced,breakable,colback=white,colframe=ln,boxrule=.7pt,arc=3pt,left=11pt,right=11pt,top=8pt,bottom=8pt}
\newcommand{\lines}[1]{\par\vspace{2pt}\foreach \n in {1,...,#1}{\vspace{17pt}{\color{ln}\hrule height .4pt}}\vspace{7pt}}
\newcommand{\bx}{\raisebox{-1pt}{\fcolorbox{mut}{white}{\rule{0pt}{6pt}\rule{6pt}{0pt}}}\enspace}
\begin{document}
"""
def doc(l,right,body): return HEAD.replace("PDFTITLE",f'{l["t"]}: {right}').replace("RIGHTHEAD",right)+body+"\n\\end{document}\n"
def notes(l):
    n=N[l["id"]]; o=r"\titel{%s \enspace\textbar\enspace %s}{%s}{Notes: ideas, formulas, a worked example, conditions and common mistakes}"%(l["no"],tx(l["ch"]),tx(l["t"]))
    o+=r"\begin{idea}%s\end{idea}"%tx(n["big"])
    o+="\\head{Key terms}\\begin{description}[style=nextline,leftmargin=0pt,itemsep=3pt,font=\\normalfont\\bfseries]"[:0]+"\\head{Key terms}\\renewcommand{\\arraystretch}{1.25}\\begin{tabular}{@{}>{\\raggedright\\arraybackslash\\bfseries}p{.27\\linewidth}@{\\hspace{.02\\linewidth}}>{\\raggedright\\arraybackslash}p{.70\\linewidth}@{}}"+"\\\\\n".join(f"{tx(a)} & {tx(b)}" for a,b in n["defs"])+"\\end{tabular}"
    o+="\\head{Formulas}"+"\n".join("\\begin{minipage}{\\linewidth}\\[\\displaystyle %s\\]\\vspace{-7pt}{\\centering\\color{mut}\\itshape %s\\par}\\end{minipage}\\vspace{5pt}\\par"%(e,tx(w)) for e,w in n["eqs"])
    o+="\\head{The picture}\\begin{minipage}{\\linewidth}\\centering\\includegraphics[width=%s\\linewidth]{fig}\\par\\vspace{3pt}{\\small\\color{mut}%s\\par}\\end{minipage}"%(".74" if l["id"]=="eigen" else ".94",tx(n["cap"]))
    o+="\\head{Worked example}\\begin{ex}%s\\end{ex}"%tx(n["ex"])
    o+="\\head{When you may use it}\\begin{itemize}%s\\end{itemize}"%"".join("\\item "+tx(x) for x in n["use"])
    o+="\\head{Common mistakes}\\begin{itemize}[label={\\color{cor}$\\times$}]%s\\end{itemize}"%"".join("\\item \\textit{%s} %s"%(tx(a),tx(b)) for a,b in n["bad"])
    return doc(l,"Notes",o)
def practice(l):
    n=N[l["id"]]; i=l["id"]; k=0; Q=[]; A=[]; W=dict(KIND); it="\\item[\\bfseries %d.] "; pts=dict(mcq=1,tf=1,calc=3,open=5)
    o=r"\titel{%s \enspace\textbar\enspace %s}{%s}{Practice sheet: 12 questions, 24 points. Answers begin on a new page.}"%(l["no"],tx(l["ch"]),tx(l["t"]))+r"{\sffamily\small Name\enspace{\color{ln}\rule{7.4cm}{.5pt}}\hfill Date\enspace{\color{ln}\rule{3.6cm}{.5pt}}\hfill Points\enspace{\color{ln}\rule{1.2cm}{.5pt}}\,/\,24}\par"
    L="\\begin{list}{}{\\leftmargin=1.8em\\labelwidth=1.5em\\labelsep=.3em\\itemsep=7pt\\topsep=3pt\\parsep=0pt}"
    for key,name in KIND:
        o+="\\head{%s \\normalfont\\small\\sffamily\\color{mut}\\enspace %d point%s each}%s"%(name,pts[key],"s" if pts[key]>1 else "",L); A.append("\\head{%s}%s"%(name,L))
        for j,q in enumerate(n[key]):
            k+=1; b="\\begin{minipage}[t]{\\linewidth}"
            if key=="mcq": P,a=mix(i,j,q[1],q[2]); o+=it%k+b+tx(q[0])+"\\par\\vspace{3pt}"+"\\par ".join("\\makebox[1.4em][l]{%s)}\\parbox[t]{.9\\linewidth}{\\raggedright %s}\\vspace{1.5pt}"%("abcd"[m],tx(p)) for m,p in enumerate(P))+"\\end{minipage}"; A.append(it%k+"\\textbf{%s)} %s"%("abcd"[a],tx(q[3])))
            elif key=="tf": o+=it%k+b+tx(q[0])+"\\hfill\\mbox{\\bx True\\quad\\bx False}\\end{minipage}"; A.append(it%k+"\\textbf{%s.} %s"%(q[1],tx(q[2])))
            else: o+=it%k+b+tx(q[0])+"\\lines{%d}\\end{minipage}"%(4 if key=="calc" else 6); A.append(it%k+("\\textit{A good answer:} " if key=="open" else "")+tx(q[1]))
        o+="\\end{list}"; A.append("\\end{list}")
    return doc(l,"Practice sheet",o+"\\clearpage{\\sffamily\\bfseries\\fontsize{19}{22}\\selectfont Answers\\par}\\vspace{4pt}{\\color{mut}Try every question first. For the last two there is no single right text: compare your answer with the points listed.\\par}"+"".join(A))
def compile(l):
    out=R/"notes"/l["slug"]; out.mkdir(parents=True,exist_ok=True); r=[]
    for name,f in (("notes",notes),("practice",practice)):
        with tempfile.TemporaryDirectory() as t:
            t=pathlib.Path(t); (t/"a.tex").write_text(f(l),encoding="utf-8"); shutil.copy(H/"fig/logo.pdf",t/"logo.pdf"); p=H/"fig"/f'{l["id"]}.pdf'; p.exists() and shutil.copy(p,t/"fig.pdf")
            for _ in range(1): x=subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error","a.tex"],cwd=t,capture_output=True,text=True,errors="replace",env={**__import__("os").environ,"SOURCE_DATE_EPOCH":"1798243200","FORCE_SOURCE_DATE":"1"})
            if x.returncode: r.append(f'{l["id"]} {name}: '+x.stdout[-900:]); continue
            g=(t/"a.log").read_text(errors="replace"); r+=[f'{l["id"]} {name}: {m}' for m in re.findall(r"Overfull \\hbox \((?:[5-9]|\d\d+)[^\n]*|Missing character[^\n]*",g)]; shutil.copy(t/"a.pdf",out/f"{name}.pdf")
    return r
if __name__=="__main__":
    b=check(); L=lessons(); w=sys.argv[1:]
    if b: sys.exit("\n".join(b))
    import figs; (H/"fig").mkdir(exist_ok=True); import cairosvg
    cairosvg.svg2pdf(bytestring=(R/"sl/datawise.svg").read_bytes().replace(b"#f5f5f7",b"#1b1b1f"),write_to=str(H/"fig/logo.pdf"))
    for l in L:
        if w and l["id"] not in w: continue
        figs.pdf(l["id"],H/"fig"/f'{l["id"]}.pdf'); (H/"fig"/f'{l["id"]}.svg').write_text(figs.svg(l["id"]),encoding="utf-8")
    with ThreadPoolExecutor(2) as e: r=[x for y in e.map(compile,[l for l in L if not w or l["id"] in w]) for x in y]
    print("\n".join(r) or "no LaTeX problems")
    if not w:
        for name,f in (("notes",notes),("practice",practice)):
            with tempfile.TemporaryDirectory() as t:
                t=pathlib.Path(t); shutil.copy(H/"fig/logo.pdf",t/"logo.pdf"); o=""
                for l in L: shutil.copy(H/"fig"/f'{l["id"]}.pdf',t/f'f{l["id"]}.pdf'); o+="\\clearpage\\phantomsection\\pdfbookmark{%s: %s}{x%s}"%(l["no"],l["t"],l["id"])+f(l).split("\\begin{document}")[1].replace("\\end{document}","").replace("{fig}","{f%s}"%l["id"])
                (t/"a.tex").write_text(doc(dict(t="All lessons"),dict(notes="Notes",practice="Practice sheets")[name],o),encoding="utf-8")
                for _ in "12": x=subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error","a.tex"],cwd=t,capture_output=True,text=True,errors="replace",env={**__import__("os").environ,"SOURCE_DATE_EPOCH":"1798243200","FORCE_SOURCE_DATE":"1"})
                if x.returncode: r.append(x.stdout[-900:]); print(r[-1]); continue
                shutil.copy(t/"a.pdf",R/"notes"/f"datawise-{name}.pdf")
    sys.exit(bool(r))
