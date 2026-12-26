"""Builds learn/excel/advanced/advanced-practice.xlsx from content/adv_excel.py: one sheet for each lesson, yellow cells to fill in, and the answers at the end."""
import re,html
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
NEW=["STDEV.S","VAR.S","T.TEST","CHISQ.TEST","F.DIST.RT","CONFIDENCE.T","T.DIST.2T","QUARTILE.INC","FORECAST.LINEAR","RANK.EQ"]
def x(f):
    for n in NEW: f=re.sub(r"(?<![A-Z.])"+re.escape(n)+r"\(","_xlfn."+n+"(",f)
    return f
val=lambda v:x(v) if isinstance(v,str) and v.startswith("=") else v
plain=lambda s:html.unescape(re.sub(r"<[^>]+>","",s))
def build(L,path,solved=False):
    wb=Workbook(); F=lambda **k:Font(name="Arial",size=10,**k); Y=PatternFill("solid",fgColor="FFF2B3"); H=PatternFill("solid",fgColor="E8EAEE"); thin=Side(style="thin",color="C9A400")
    a=wb.active; a.title="Start"; a["A1"]="Advanced Excel for data science"; a["A1"].font=Font(name="Arial",size=16,bold=True)
    for i,t in enumerate(["Datawise, by Sahil Lab. One sheet for each lesson. Write your formulas in the yellow cells.","The answers are on the last sheet. The data are described on the website under Data sources.",""]+[f"{i}. {l['t']}" for i,l in enumerate(L,1)],2): a.cell(i,1,t).font=F()
    a.column_dimensions["A"].width=100
    for i,l in enumerate(L,1):
        s=wb.create_sheet(f"{i}"); w={}
        for k,v in l["c"].items(): s[k]=val(v); s[k].font=F(bold=k[1:]=="1"); w[k[0]]=max(w.get(k[0],0),len(str(v)) if not str(v).startswith("=") else 9); s[k].fill=H if k[1:]=="1" and v!="" else PatternFill()
        for q in l["a"]: c=s[q["cell"]]; c.value=val(q["answer"]) if solved else None; c.fill=Y; c.font=F(); c.border=Border(left=thin,right=thin,top=thin,bottom=thin); w[q["cell"][0]]=max(w.get(q["cell"][0],0),11)
        for k,v in w.items(): s.column_dimensions[k].width=min(46,max(9,v+2))
        e=chr(ord(max(l["cols"]))+2); s[e+"1"]=f"{i}. {l['t']}"; s[e+"1"].font=F(bold=True); s[e+"2"]=plain(l["k"]); s[e+"2"].font=F(); s[e+"2"].alignment=Alignment(wrap_text=True,vertical="top"); s.merge_cells(f"{e}2:{e}12"); s.column_dimensions[e].width=64; s.freeze_panes="A2"
    z=wb.create_sheet("Answers"); [setattr(z.cell(1,j,t),"font",F(bold=True)) for j,t in enumerate(["Lesson","Cell","Formula"],1)]; r=2
    for i,l in enumerate(L,1):
        for q in l["a"]:
            for j,v in enumerate([i,q["cell"],"'"+q["answer"]],1): z.cell(r,j).font=F(); z.cell(r,j).value=v if j<3 else q["answer"]; 
            z.cell(r,3).data_type="s"; z.cell(r,3).quotePrefix=True; r+=1
    z.column_dimensions["C"].width=80; wb.save(path)
