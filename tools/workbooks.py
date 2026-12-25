"""Builds the two Excel workbooks. Run: python3 tools/workbooks.py"""
import pathlib,pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.chart import BarChart,Reference
import tracks as T
from build import xl_rows
import re
R=pathlib.Path(__file__).resolve().parent.parent; B=Font(name="Calibri",bold=True,size=12); H=Font(name="Calibri",bold=True,size=16,color="1257D6"); Y=PatternFill("solid",fgColor="FFF3C9"); G=PatternFill("solid",fgColor="E9EDF4"); N=Font(name="Calibri",size=12); W=Alignment(wrap_text=True,vertical="top")
def put(ws,c,v,f=N,fill=None,nf=None):
    x=ws[c]; x.value=v; x.font=f
    if fill: x.fill=fill
    if nf: x.number_format=nf
def widths(ws,d):
    for k,v in d.items(): ws.column_dimensions[k].width=v
def episode():
    d=pd.read_csv(R/"data/episode-1/companies.csv"); n=len(d); e=n+1; wb=Workbook()
    ws=wb.active; ws.title="Read me"; put(ws,"A1","Episode 1: Who did you ask? In Excel",H)
    for i,t in enumerate([f"The population: {n} large US companies. Question: how much does one sell in a year, on average?","1. Data: one row is one company. Column E gives each company a random number.","2. Sample: a random sample of 30, and a bad sample of the 30 biggest. Press F9 (Mac: Fn + F9) to draw again.","3. Many samples: 200 samples at once, and their pile.","4. Your turn: a small task. 5. Answers.","Revenue and profit are in billions of US dollars, for the latest fiscal year each company had filed (almost all 2025 or 2026).","Source: SEC EDGAR filings and Wikipedia's list of S&P 500 companies, collected by DataHub (github.com/datasets/s-and-p-500-companies-financials), CC BY-SA 4.0. This workbook has the same licence."]): put(ws,f"A{i+3}",t); ws[f"A{i+3}"].alignment=W
    widths(ws,{"A":110})
    da=wb.create_sheet("Data")
    for c,t in zip("ABCDE",("Company","Industry","Revenue (billion $)","Profit (billion $)","Random number")): put(da,c+"1",t,B,G)
    for i,r in enumerate(d.itertuples(),2):
        da[f"A{i}"]=r.company; da[f"B{i}"]=r.industry; da[f"C{i}"]=r.revenue_billion; da[f"D{i}"]=r.profit_billion; da[f"E{i}"]="=RAND()"; da[f"C{i}"].number_format=da[f"D{i}"].number_format="#,##0.0"; da[f"E{i}"].number_format="0.0000"
    widths(da,{"A":38,"B":38,"C":20,"D":18,"E":16}); da.freeze_panes="B2"; da.auto_filter.ref=f"A1:D{e}"
    s=wb.create_sheet("Sample"); put(s,"A1","Two samples of 30",H); put(s,"A3","Truth: average of all companies",B); put(s,"C3",f"=AVERAGE(Data!C2:C{e})",B,None,"#,##0.0"); put(s,"A4","Random sample: average",B); put(s,"C4","=AVERAGE(C8:C37)",B,Y,"#,##0.0"); put(s,"A5","Bad sample, the 30 biggest: average",B); put(s,"C5","=AVERAGE(F8:F37)",B,None,"#,##0.0")
    for c,t in zip("ABCEF",("No.","Random company","Revenue","Biggest company","Revenue")): put(s,c+"7",t,B,G)
    for k in range(1,31):
        r=k+7; put(s,f"A{r}",k); put(s,f"B{r}",f"=INDEX(Data!A$2:A${e},MATCH(SMALL(Data!E$2:E${e},A{r}),Data!E$2:E${e},0))"); put(s,f"C{r}",f"=INDEX(Data!C$2:C${e},MATCH(SMALL(Data!E$2:E${e},A{r}),Data!E$2:E${e},0))",N,None,"#,##0.0"); put(s,f"E{r}",f"=INDEX(Data!A$2:A${e},MATCH(LARGE(Data!C$2:C${e},A{r}),Data!C$2:C${e},0))"); put(s,f"F{r}",f"=LARGE(Data!C$2:C${e},A{r})",N,None,"#,##0.0")
    widths(s,{"A":10,"B":38,"C":14,"D":4,"E":38,"F":14}); s.freeze_panes="A8"
    m=wb.create_sheet("Many samples"); put(m,"A1","200 random samples of 30 companies",H); put(m,"A2","Each row draws 30 companies. The same company can be drawn twice, which makes almost no difference here.")
    put(m,"A4","Truth",B); put(m,"B4","=Sample!C3",B,None,"#,##0.0"); put(m,"A5","Average of the 200 samples",B); put(m,"B5","=AVERAGE(E5:E204)",B,None,"#,##0.0")
    put(m,"A7","Sample average from",B,G); put(m,"B7","How many samples",B,G)
    for k in range(16): r=8+k; put(m,f"A{r}",5*(k+1)); put(m,f"B{r}",f"=COUNTIFS(E$5:E$204,\">=\"&A{r},E$5:E$204,\"<\"&A{r}+5)")
    put(m,"D4","Sample",B,G); put(m,"E4","Average",B,G); put(m,"F4","The 30 draws",B,G)
    from openpyxl.utils import get_column_letter as L
    for k in range(200):
        r=5+k; m[f"D{r}"]=k+1; m[f"E{r}"]=f"=AVERAGE(F{r}:{L(35)}{r})"; m[f"E{r}"].number_format="#,##0.0"
        for c in range(6,36): m.cell(r,c,f"=INDEX(Data!$C$2:$C${e},RANDBETWEEN(1,{n}))").number_format="#,##0.0"
    ch=BarChart(); ch.title="Where 200 samples land"; ch.legend=None; ch.add_data(Reference(m,min_col=2,min_row=8,max_row=23)); ch.set_categories(Reference(m,min_col=1,min_row=8,max_row=23)); ch.gapWidth=8; ch.height=9; ch.width=17; ch.x_axis.title="Average revenue, from (billion $)"; ch.y_axis.title="Samples"; ch.x_axis.delete=False; ch.y_axis.delete=False; ch.series[0].graphicalProperties.solidFill="FFB347"; m.add_chart(ch,"A26"); widths(m,{"A":30,"B":18,"C":4,"D":9,"E":11})
    q=wb.create_sheet("Your turn"); put(q,"A1","Which share of companies made a loss?",H)
    for i,t in enumerate(["Write a formula in each yellow cell. A loss means profit is below 0.","Hint 1: COUNTIF(range,\"<0\") counts losses. Hint 2: divide by how many there are."]): put(q,f"A{3+i}",t)
    put(q,"A7","Profits of your 30 random companies are in column D.",N); put(q,"A9","Share in your sample",B); put(q,"B9",None,B,Y,"0.0%"); put(q,"A10","Share in the whole population (truth)",B); put(q,"B10",None,B,Y,"0.0%"); put(q,"D8","Profit",B,G)
    for k in range(1,31): put(q,f"D{8+k}",f"=INDEX(Data!D$2:D${e},MATCH(SMALL(Data!E$2:E${e},{k}),Data!E$2:E${e},0))",N,None,"#,##0.0")
    widths(q,{"A":60,"B":14,"C":4,"D":14})
    a=wb.create_sheet("Answers"); put(a,"A1","Answers",H); put(a,"A3","Share in your sample",B); put(a,"B3","=COUNTIF('Your turn'!D9:D38,\"<0\")/30",B,None,"0.0%"); put(a,"A4","Share in the whole population",B); put(a,"B4",f"=COUNTIF(Data!D2:D{e},\"<0\")/COUNT(Data!D2:D{e})",B,None,"0.0%"); put(a,"A6","Your sample is often 0%, 3% or 7%. Rare things need bigger samples."); widths(a,{"A":70,"B":14})
    wb.save(R/"data/episode-1/episode-1-excel.xlsx")
def course():
    wb=Workbook(); wb.remove(wb.active); ans=wb.create_sheet("Answers"); put(ans,"A1","Answers",H); k=3
    for i,(t,w,task,sp) in enumerate(T.excel(xl_rows()),1):
        ws=wb.create_sheet(f"{i}",i-1)
        for c,v in sp["cells"].items(): put(ws,c,v,B if c[1:]=="1" else N,G if c[1:]=="1" else None)
        clean=lambda s:re.sub("<.*?>","",s).replace("&gt;",">").replace("&lt;","<")
        put(ws,"A16",f"Lesson {i}: {t}",H); put(ws,"A17",clean(task)); ws["A17"].alignment=Alignment(wrap_text=False)
        for a in sp["ask"]: ws[a["cell"]].fill=Y; put(ans,f"A{k}",f"Lesson {i}, cell {a['cell']}"); put(ans,f"B{k}","'"+a["answer"] if False else a["answer"].replace("=","= ",1) ); ans[f"B{k}"].data_type="s"; k+=1
        widths(ws,{"A":18,"B":16,"C":13,"D":15,"E":17,"F":17,"G":15,"H":13})
    put(ans,"A2","Type them without the space after the equals sign."); widths(ans,{"A":26,"B":60}); wb.save(R/"learn/excel/excel-practice.xlsx")
episode(); course(); print("workbooks ok")
