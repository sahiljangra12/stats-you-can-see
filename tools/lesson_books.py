"""Excel workbooks for the lessons from Episode 2 on. Run: python3 tools/lesson_books.py"""
import pathlib,re
from openpyxl import Workbook
from openpyxl.styles import PatternFill,Font,Border,Side,Alignment
import lessons_a,lessons_b,lessons_c,lessons_d,lessons_e,lessons_f,lessons_g,lessons_h
R=pathlib.Path(__file__).resolve().parent.parent; Y=PatternFill("solid",fgColor="FFF2B8"); HD=PatternFill("solid",fgColor="E9E4D8"); s=Side(style="thin",color="D8D1C4"); B=Border(s,s,s,s)
ND=re.compile(r"(?<![A-Z.])(STDEV\.S|STDEV\.P|QUARTILE\.INC|POISSON\.DIST|NORM\.DIST|BINOM\.DIST|T\.INV\.2T|T\.DIST\.2T)\(")
def fx(v): return ND.sub(r"_xlfn.\1(",v) if isinstance(v,str) and v.startswith("=") else v
for L in lessons_a.L+lessons_b.L+lessons_c.L+lessons_d.L+lessons_e.L+lessons_f.L+lessons_g.L+lessons_h.L:
    n=L["n"]; w=Workbook(); w.remove(w.active); i=w.create_sheet("Start"); i["A1"]=f'Episode {n}: {L["title"]}'; i["A1"].font=Font(bold=True,size=16); i["A2"]=re.sub("<.*?>","",L["xl"]["about"]); i["A3"]="Type your formula in the yellow cells. The answers are in the sheets that end with “answers”."; i["A4"]="Stats You Can See: https://sahiljangra12.github.io/stats-you-can-see/"
    for k,(h,t,sp) in enumerate(L["xl"]["steps"]): i[f"A{6+2*k}"]=f"Step {k+1}: {h}"; i[f"A{6+2*k}"].font=Font(bold=True); i[f"A{7+2*k}"]=re.sub("<.*?>","",t).replace(chr(92)+"(","").replace(chr(92)+")","").replace("&lt;","<").replace("&gt;",">")
    i.column_dimensions["A"].width=120
    for r in range(1,12): i[f"A{r}"].alignment=Alignment(wrap_text=True,vertical="top")
    for ans in(False,True):
        for k,(h,t,sp) in enumerate(L["xl"]["steps"]):
            x=w.create_sheet(f"Step {k+1}"+(" answers" if ans else "")); 
            for c,v in sp["cells"].items(): x[c]=fx(v); x[c].border=B; q=int(re.sub(r"\D","",c)); x[c].font=Font(bold=q==1); 
            for a in sp["ask"]: x[a["cell"]].fill=Y; x[a["cell"]].border=B; x[a["cell"]]=fx(a["answer"]) if ans else None
            for c in sp["cols"]: x.column_dimensions[c].width=20 if c in "AEFG" else 15; x[f"{c}1"].fill=HD if x[f"{c}1"].value else PatternFill()
            x.freeze_panes="A2"
    p=R/f"data/episode-{n}/episode-{n}-excel.xlsx"; w.save(p); print(p.name)
