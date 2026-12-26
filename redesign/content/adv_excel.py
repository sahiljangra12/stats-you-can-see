"""Advanced Excel course: practice sheets built from the site's own small datasets."""
import csv,pathlib
D=pathlib.Path(__file__).resolve().parents[2]/"data"
G=["Clean and summarise","Compare groups","Multiple analysis"]
def num(v):
    try: f=float(v); return int(f) if f==int(f) and "." not in v else f
    except ValueError: return v
def sheet(f,cols,names,rows=None):
    """cells from a CSV: header in row 1, data from A2"""
    d=list(csv.DictReader(open(D/f,encoding="utf-8"))); d=d[:rows] if rows else d; c={}
    for j,(k,n) in enumerate(zip(cols,names)):
        L=chr(65+j); c[L+"1"]=n
        for i,r in enumerate(d): c[f"{L}{i+2}"]=num(r[k])
    return c,len(d)
def put(c,**k): c={**c}; c.update(k); return c
T12={"A1":"Country","B1":"GDP per person","C1":"CO₂ per person","D1":"Renewable %"}
_w=["India","China","United States","Indonesia","Pakistan","Nigeria","Brazil","Mexico","Japan","Egypt","Germany","Kenya"]
_c={r["country"]:r for r in csv.DictReader(open(D/"python/countries_2022.csv",encoding="utf-8"))}
for i,n in enumerate(_w): r=_c[n]; T12.update({f"A{i+2}":n,f"B{i+2}":round(float(r["gdp_per_person"])),f"C{i+2}":round(float(r["co2_per_person"]),2),f"D{i+2}":round(float(r["renewable_electricity_pct"]),1)})
tit,_=sheet("episode-5/titanic.csv",["Class","Sex","Age","Survived","People"],["Class","Sex","Age","Survived","People"])
ear,_=sheet("episode-12/earth.csv",["reading","density"],["Reading","Density"])
pla,_=sheet("episode-16/plants.csv",["control","treatment_1","treatment_2"],["Control","Treatment 1","Treatment 2"])
sho,_=sheet("episode-13/shoes.csv",["boy","material_A","material_B"],["Boy","Material A","Material B"])
tre,_=sheet("episode-23/trees.csv",["girth_in","height_ft","volume_ft3"],["Girth","Height","Volume"])
bee,_=sheet("episode-24/beer.csv",["student","beers","bac"],["Student","Beers","Alcohol"])
rac,_=sheet("episode-23/races.csv",["race","miles","climb_ft","minutes"],["Race","Miles","Climb ft","Minutes"])
cho,_=sheet("episode-20/cholera.csv",["district","height_ft","deaths_per_10000","water"],["District","Height ft","Deaths","Water"])
A=lambda cell,answer,hint:dict(cell=cell,answer=answer,hint=hint)
L=[
dict(g=0,t="Clean text and numbers",p="Lists typed by hand hold extra spaces, mixed letters and numbers stored as text. <code>TRIM</code> removes the extra spaces, <code>PROPER</code> gives each word a capital letter, <code>SUBSTITUTE</code> swaps signs, <code>VALUE</code> turns text into a number. Put one inside the other. The list is invented.",
 k="E2: a clean city from A2. F2: the price in B2 as a number. The comma there is a decimal comma, so swap it for a point first. F6: the average of the clean prices F2 to F5.",
 c={"A1":"City, as typed","B1":"Price, as typed","E1":"City","F1":"Price","A2":"  new   DELHI ","B2":"2,50","A3":"cairo ","B3":"1,90","A4":" LIMA","B4":"3,10","A5":"kyoto","B5":"4,20","E3":'=PROPER(TRIM(A3))',"E4":'=PROPER(TRIM(A4))',"E5":'=PROPER(TRIM(A5))',"F3":'=VALUE(SUBSTITUTE(B3,",","."))',"F4":'=VALUE(SUBSTITUTE(B4,",","."))',"F5":'=VALUE(SUBSTITUTE(B5,",","."))',"E6":"Average"},
 a=[A("E2","=PROPER(TRIM(A2))","PROPER( TRIM( … ) )"),A("F2",'=VALUE(SUBSTITUTE(B2,",","."))','SUBSTITUTE(cell, ",", ".") inside VALUE( )'),A("F6","=AVERAGE(F2:F5)","The usual average.")],
 w="Keep the typed columns. Clean in new columns beside them. If the average looks strange, a number is probably still text: it sticks to the left side of its cell."),
dict(g=0,t="A pivot table made of formulas",p="A pivot table answers “how many, for each combination”. You can click one together in Excel (Insert, PivotTable), or write it with <code>SUMIFS</code>, which updates by itself. The sheet holds the people on the Titanic.",
 k="H2: people in first class (G2) who <b>survived</b>. I2: all people in that class. J2: the share. Lock the columns with dollar signs, so that the formula could be copied down.",
 c=put(tit,G1="Class",H1="Survived",I1="All",J1="Share",G2="1st",G3="2nd",G4="3rd",G5="Crew",**{f"H{r}":f'=SUMIFS($E$2:$E$33,$A$2:$A$33,G{r},$D$2:$D$33,"Yes")' for r in(3,4,5)},**{f"I{r}":f"=SUMIF($A$2:$A$33,G{r},$E$2:$E$33)" for r in(3,4,5)},**{f"J{r}":f"=H{r}/I{r}" for r in(3,4,5)}),
 a=[A("H2",'=SUMIFS($E$2:$E$33,$A$2:$A$33,G2,$D$2:$D$33,"Yes")','SUMIFS(what to add, first column, its value, second column, "Yes")'),A("I2","=SUMIF($A$2:$A$33,G2,$E$2:$E$33)","One condition: SUMIF(column, value, what to add)"),A("J2","=H2/I2","Survived divided by all.")],
 w="Rows of this table are <b>groups</b>, not people. <code>COUNTIFS</code> would count groups. That is why we add the column People."),
dict(g=0,t="Look up in two directions",p="<code>MATCH</code> finds the position, <code>INDEX</code> goes there. With one MATCH for the row and one for the column, you can read any table by two names. The table: hair and eye colour of 592 students.",
 k="H3: how many students have the hair in H1 and the eyes in H2? H4: what share of all students is that?",
 c={"A1":"Hair","B1":"Blue","C1":"Brown","D1":"Green","E1":"Hazel","A2":"Black","B2":20,"C2":68,"D2":5,"E2":15,"A3":"Blond","B3":94,"C3":7,"D3":16,"E3":10,"A4":"Brown","B4":84,"C4":119,"D4":29,"E4":54,"A5":"Red","B5":17,"C5":26,"D5":14,"E5":14,"G1":"Hair","H1":"Blond","G2":"Eyes","H2":"Blue","G3":"Students","G4":"Share"},
 a=[A("H3","=INDEX(B2:E5,MATCH(H1,A2:A5,0),MATCH(H2,B1:E1,0))","INDEX(numbers, MATCH(hair, …, 0), MATCH(eyes, …, 0))"),A("H4","=H3/SUM(B2:E5)","Divide by the sum of the whole table.")],
 w="The 0 at the end of MATCH means “exactly”. Without it, Excel may quietly return a neighbour."),
dict(g=0,t="Quartiles and unusual values",p="35 hill races in Scotland, with the record time of each. A common rule: a value is <b>unusual</b> when it lies more than 1.5 times the middle half away from the middle half.",
 k="G2 and G3: first and third quartile of the minutes. G4: the upper fence, quartile 3 plus 1.5 times the distance between the quartiles. G5: how many races lie above it?",
 c=put(rac,F2="Quartile 1",F3="Quartile 3",F4="Upper fence",F5="Above it"),
 a=[A("G2","=QUARTILE.INC(D2:D36,1)","QUARTILE.INC(range, 1)"),A("G3","=QUARTILE.INC(D2:D36,3)","The same with a 3."),A("G4","=G3+1.5*(G3-G2)","Quartile 3 plus 1.5 times (quartile 3 minus quartile 1)"),A("G5",'=COUNTIF(D2:D36,">"&G4)','COUNTIF(range, ">"&cell)')],
 w="Look at them in the sheet: all are very long or very steep races. “Unusual” is a reason to look, not a reason to delete."),
dict(g=0,t="Put different units on one scale",p="Money, tonnes and percent cannot be compared directly. A <b>z-score</b> says how many standard deviations a value lies above or below the average. You need it for nearly everything in the last part of this course.",
 eq=r"z=\frac{x-\bar x}{s}",say="Value minus average, divided by the standard deviation.",
 k="F2: the z-score of India’s CO₂ (C2). Use STANDARDIZE and lock the ranges. F14: the average of all z-scores in F2 to F13. F15: their standard deviation. What do you expect?",
 c=put(T12,F1="z of CO₂",E14="Average",E15="Std. dev.",**{f"F{r}":f"=STANDARDIZE(C{r},AVERAGE($C$2:$C$13),STDEV.S($C$2:$C$13))" for r in range(3,14)}),
 a=[A("F2","=STANDARDIZE(C2,AVERAGE($C$2:$C$13),STDEV.S($C$2:$C$13))","STANDARDIZE(value, average, standard deviation)"),A("F14","=AVERAGE(F2:F13)","It should be 0, apart from rounding inside the computer."),A("F15","=STDEV.S(F2:F13)","It should be 1.")],
 w="A z-score of 2 is not automatically rare. That depends on the shape of the data."),
dict(g=1,t="How sure is an average?",p="In 1798 Henry Cavendish measured the density of the Earth 29 times, in grams for each cubic centimetre. His average is one number, but another 29 readings would give another one. <code>CONFIDENCE.T</code> gives the <b>half width</b> of the 95% interval.",
 eq=r"\bar x\pm t\cdot\frac{s}{\sqrt n}",say="The average, plus and minus a t-value times the standard error.",
 k="E2: the average density. E3: the half width for 95% (alpha is 0.05). E4 and E5: lower and upper end. Today we know the true value: 5.513.",
 c=put(ear,D2="Average",D3="Half width",D4="Lower end",D5="Upper end"),
 a=[A("E2","=AVERAGE(B2:B30)","The average of column B."),A("E3","=CONFIDENCE.T(0.05,STDEV.S(B2:B30),COUNT(B2:B30))","CONFIDENCE.T(0.05, standard deviation, how many)"),A("E4","=E2-E3","Average minus half width."),A("E5","=E2+E3","Average plus half width.")],
 w="The true value lies inside the interval. The interval covers chance errors only. A badly built scale would move all readings, and no formula would notice."),
dict(g=1,t="Two groups: T.TEST",p="Ten plants grew normally, ten with treatment 2. <code>T.TEST</code> needs the two ranges, then <b>2</b> for a two-sided question, then the type: <b>3</b> means two separate groups without assuming equal spread.",
 k="F2: the difference of the averages, treatment 2 minus control. F3: the p-value. F4: Cohen’s d, the difference divided by the average spread, here the square root of the mean of the two variances.",
 c=put(pla,E2="Difference",E3="p-value",E4="Cohen’s d"),
 a=[A("F2","=AVERAGE(C2:C11)-AVERAGE(A2:A11)","Average of C minus average of A."),A("F3","=T.TEST(A2:A11,C2:C11,2,3)","T.TEST(range 1, range 2, 2, 3)"),A("F4","=F2/SQRT((VAR.S(A2:A11)+VAR.S(C2:C11))/2)","F2 / SQRT( (VAR.S(…)+VAR.S(…))/2 )")],
 w="The p-value is just below 0.05 and the difference is large. With only ten plants for each group, you would want to see the experiment repeated."),
dict(g=1,t="Pairs: before and after",p="Ten boys wore shoes with material A on one foot and B on the other. Wear was measured. Each boy is his own comparison, so the type in <code>T.TEST</code> is <b>1</b>.",
 k="D2: the difference B minus A for the first boy. G2: the average difference. G3: the p-value for pairs. G4: the p-value you would get if you wrongly treated them as two groups (type 3).",
 c=put(sho,D1="B − A",F2="Average",F3="p, pairs",F4="p, wrong",**{f"D{r}":f"=C{r}-B{r}" for r in range(3,12)}),
 a=[A("D2","=C2-B2","Material B minus material A."),A("G2","=AVERAGE(D2:D11)","Average of the differences."),A("G3","=T.TEST(B2:B11,C2:C11,2,1)","The last number is 1 for pairs."),A("G4","=T.TEST(B2:B11,C2:C11,2,3)","The last number is 3 for separate groups.")],
 w="Same numbers, 0.009 or 0.72. The design of the study decides which test is right, not the p-value you like better."),
dict(g=1,t="Categories: CHISQ.TEST",p="After a cardiac arrest and CPR, 90 patients got a blood thinner or not. The outcome: survived or died. Chi-square compares what we see with what we would expect <b>without any effect</b>.",
 eq=r"\text{expected}=\frac{\text{row total}\cdot\text{column total}}{\text{all}}",say="Row total times column total, divided by everybody.",
 k="B7: expected survivors with the blood thinner, from the totals, with locked cells. G2: the p-value from the seen table B2:C3 and the expected table B7:C8. G3: the difference in survival, blood thinner minus control.",
 c={"A1":"Seen","B1":"Survived","C1":"Died","D1":"Total","A2":"Blood thinner","B2":14,"C2":26,"D2":"=SUM(B2:C2)","A3":"Control","B3":11,"C3":39,"D3":"=SUM(B3:C3)","A4":"Total","B4":"=SUM(B2:B3)","C4":"=SUM(C2:C3)","D4":"=SUM(B4:C4)","A6":"Expected","B6":"Survived","C6":"Died","A7":"Blood thinner","A8":"Control","C7":"=$D2*C$4/$D$4","B8":"=$D3*B$4/$D$4","C8":"=$D3*C$4/$D$4","F2":"p-value","F3":"Difference"},
 a=[A("B7","=$D2*B$4/$D$4","Row total D2 × column total B4 ÷ all D4. Lock D, 4 and D4."),A("G2","=CHISQ.TEST(B2:C3,B7:C8)","CHISQ.TEST(seen, expected)"),A("G3","=B2/D2-B3/D3","Share of the first row minus share of the second.")],
 w="13 percentage points more survivors, yet p is about 0.17. The study is too small to decide. That is not the same as “it does not work”."),
dict(g=1,t="Three groups: ANOVA by hand",p="Excel has a ready ANOVA in the Analysis ToolPak. Build it once by yourself and you will always know what it says. <code>DEVSQ</code> gives the sum of squared distances from the average.",
 eq=r"F=\frac{SS_{\text{between}}/(k-1)}{SS_{\text{within}}/(n-k)}",say="Spread between the groups for each degree of freedom, divided by spread inside the groups for each degree of freedom.",
 k="F2: the total sum of squares of all 30 plants. F3: inside the groups, the sum of the three DEVSQ. F4: between, total minus inside. F5: F, with 2 and 27 degrees of freedom. F6: the p-value with F.DIST.RT.",
 c=put(pla,E2="SS total",E3="SS inside",E4="SS between",E5="F",E6="p-value"),
 a=[A("F2","=DEVSQ(A2:C11)","DEVSQ over all three columns."),A("F3","=DEVSQ(A2:A11)+DEVSQ(B2:B11)+DEVSQ(C2:C11)","Three DEVSQ added."),A("F4","=F2-F3","Total minus inside."),A("F5","=(F4/2)/(F3/27)","(between / 2) / (inside / 27)"),A("F6","=F.DIST.RT(F5,2,27)","F.DIST.RT(F, 2, 27)")],
 w="p is about 0.016: some group differs. Which one? Compare pairs, and divide your limit of 0.05 by the number of pairs."),
dict(g=2,t="A table of correlations",p="Now several columns at once. Before any model, look at every pair. The sheet holds 31 black cherry trees: girth in inches, height in feet, volume of wood in cubic feet.",
 k="Fill the three empty places of the table: F3 girth and height, F4 girth and volume, G4 height and volume.",
 c=put(tre,F1="Girth",G1="Height",H1="Volume",E2="Girth",E3="Height",E4="Volume",F2=1,G3=1,H4=1),
 a=[A("F3","=CORREL(A2:A32,B2:B32)","CORREL(column A, column B)"),A("F4","=CORREL(A2:A32,C2:C32)","CORREL(column A, column C)"),A("G4","=CORREL(B2:B32,C2:C32)","CORREL(column B, column C)")],
 w="Girth is almost the whole story (0.97). Height is linked with volume too, but also with girth. Only a multiple regression can take the two apart."),
dict(g=2,t="A line and a forecast",p="Sixteen students drank a number of beers drawn by lot. Half an hour later their blood alcohol was measured. <code>SLOPE</code> and <code>INTERCEPT</code> want <b>y first</b>, then x.",
 k="F2: the slope. F3: R². F4: the forecast for 6 beers with FORECAST.LINEAR. F5: the typical miss (STEYX).",
 c=put(bee,E2="Slope",E3="R²",E4="6 beers",E5="Typical miss"),
 a=[A("F2","=SLOPE(C2:C17,B2:B17)","SLOPE(y, x): alcohol first."),A("F3","=RSQ(C2:C17,B2:B17)","RSQ(y, x)"),A("F4","=FORECAST.LINEAR(6,C2:C17,B2:B17)","FORECAST.LINEAR(6, y, x)"),A("F5","=STEYX(C2:C17,B2:B17)","STEYX(y, x)")],
 w="One beer more goes with 0.018 points more. The line says nothing reliable about 20 beers: nobody drank that many."),
dict(g=2,t="Multiple regression with LINEST",p="Back to the 35 hill races. The record time depends on the distance <b>and</b> on the climb. <code>LINEST</code> takes several x columns at once. It returns a whole table, and <code>INDEX</code> picks one number from it.",
 eq=r"\text{minutes}=b_0+b_1\cdot\text{miles}+b_2\cdot\text{climb}",say="The time is a start value, plus so many minutes for each mile, plus so many for each foot of climb.",
 k="LINEST lists the slopes <b>backwards</b>: position 1 is the climb, 2 the miles, 3 the start value. G2: minutes for each mile. G3: minutes for each foot of climb. G4: the start value.",
 c=put(rac,F2="Per mile",F3="Per foot",F4="Start value"),
 a=[A("G2","=INDEX(LINEST(D2:D36,B2:C36),1,2)","INDEX( LINEST(minutes, miles and climb), 1, 2 )"),A("G3","=INDEX(LINEST(D2:D36,B2:C36),1,1)","The same with position 1."),A("G4","=INDEX(LINEST(D2:D36,B2:C36),1,3)","The same with position 3.")],
 w="6.2 minutes for each mile, when the climb stays the same, and 1.1 minutes for each 100 feet, when the distance stays the same. The x columns must stand side by side."),
dict(g=2,t="Which slopes are real?",p="Give LINEST two more arguments, <code>TRUE,TRUE</code>, and it adds rows: row 2 holds the standard errors, row 3 begins with R², row 4 with F, and beside F stand the degrees of freedom.",
 eq=r"t=\frac{b}{SE_b}",say="The slope divided by its own uncertainty. Beyond about 2 it is hard to explain by luck.",
 k="H2: the standard error of the climb. I2: its t-value. J2: its p-value with 32 degrees of freedom. H4: R² of the model.",
 c=put(rac,F1="Part",G1="Slope",H1="Std. error",I1="t",J1="p-value",F2="Climb",G2="=INDEX(LINEST(D2:D36,B2:C36,TRUE,TRUE),1,1)",F3="Miles",G3="=INDEX(LINEST(D2:D36,B2:C36,TRUE,TRUE),1,2)",H3="=INDEX(LINEST(D2:D36,B2:C36,TRUE,TRUE),2,2)",I3="=G3/H3",J3="=T.DIST.2T(ABS(I3),32)",G4="R²"),
 a=[A("H2","=INDEX(LINEST(D2:D36,B2:C36,TRUE,TRUE),2,1)","Row 2, position 1."),A("I2","=G2/H2","Slope divided by standard error."),A("J2","=T.DIST.2T(ABS(I2),32)","T.DIST.2T( ABS(t), 32 )"),A("H4","=INDEX(LINEST(D2:D36,B2:C36,TRUE,TRUE),3,1)","Row 3, position 1.")],
 w="The degrees of freedom are the rows minus the numbers learned: 35 − 3 = 32."),
dict(g=2,t="Find the race that does not fit",p="A model is also a detective. Predict every race, subtract, and look for the largest <b>miss</b>. One of these 35 races has a strange record.",
 k="E2: the predicted time of the first race from the numbers in H2 to H4, with locked cells. F2: its miss, real minus predicted. H6: the largest miss. H7: the name of that race.",
 c=put(rac,E1="Predicted",F1="Miss",G2="Start",H2="=INDEX(LINEST(D2:D36,B2:C36),1,3)",G3="Per mile",H3="=INDEX(LINEST(D2:D36,B2:C36),1,2)",G4="Per foot",H4="=INDEX(LINEST(D2:D36,B2:C36),1,1)",G6="Largest miss",G7="Race",**{f"E{r}":f"=$H$2+$H$3*B{r}+$H$4*C{r}" for r in range(3,37)},**{f"F{r}":f"=D{r}-E{r}" for r in range(3,37)}),
 a=[A("E2","=$H$2+$H$3*B2+$H$4*C2","Start + per mile × miles + per foot × climb"),A("F2","=D2-E2","Real minus predicted."),A("H6","=MAX(F2:F36)","The largest number in column F."),A("H7","=INDEX(A2:A36,MATCH(H6,F2:F36,0))","INDEX(names, MATCH(largest, misses, 0))")],
 w="Knock Hill: 3 miles in 78 minutes. The time was very likely 18.65 minutes, and somebody typed a 7 for a 1. One wrong cell moves the whole model."),
dict(g=2,t="Is the bigger model better?",p="Back to the trees. R² never falls when you add a column. The <b>adjusted</b> R² charges a price for each one, so it can fall.",
 eq=r"R^2_{\text{adj}}=1-(1-R^2)\,\frac{n-1}{n-k-1}",say="Take what is not explained, make it a little larger for each extra column, and subtract it from one.",
 k="F2: R² with girth alone. F3: R² with girth and height. G2 and G3: the adjusted values, with n = 31 and k = 1 or 2.",
 c=put(tre,F1="R²",G1="Adjusted",E2="Girth",E3="+ height"),
 a=[A("F2","=RSQ(C2:C32,A2:A32)","RSQ(volume, girth)"),A("F3","=INDEX(LINEST(C2:C32,A2:B32,TRUE,TRUE),3,1)","Row 3, position 1 of the LINEST table."),A("G2","=1-(1-F2)*(31-1)/(31-1-1)","1-(1-R²)*30/29"),A("G3","=1-(1-F3)*(31-1)/(31-2-1)","1-(1-R²)*30/28")],
 w="Height earns its place, but only just: 0.933 becomes 0.944. A forester who can only measure the girth loses little."),
dict(g=2,t="One score from many columns",p="Rankings of countries, universities and cities are made this way: z-scores, weights, sum. The weights are a <b>decision</b>, not a fact. Here is a small “clean and rich” score of 12 countries. CO₂ counts with a minus.",
 k="F2: the score of India: the three z-scores (H2, I2, J2) times the weights in H15 to J15, with SUMPRODUCT. G2: its rank among F2 to F13. H17: which country is first?",
 c=put(T12,F1="Score",G1="Rank",H1="z GDP",I1="z CO₂",J1="z renew.",G15="Weights",H15=0.4,I15=-0.3,J15=0.3,G17="First",
   **{f"{z}{r}":f"=STANDARDIZE({x}{r},AVERAGE({x}$2:{x}$13),STDEV.S({x}$2:{x}$13))" for z,x in(("H","B"),("I","C"),("J","D")) for r in range(2,14)},**{f"F{r}":f"=SUMPRODUCT(H{r}:J{r},$H$15:$J$15)" for r in range(3,14)},**{f"G{r}":f"=RANK.EQ(F{r},$F$2:$F$13)" for r in range(3,14)}),
 a=[A("F2","=SUMPRODUCT(H2:J2,$H$15:$J$15)","SUMPRODUCT(z-scores, weights)"),A("G2","=RANK.EQ(F2,$F$2:$F$13)","RANK.EQ(score, all scores)"),A("H17","=INDEX(A2:A13,MATCH(1,G2:G13,0))","INDEX(names, MATCH(1, ranks, 0))")],
 w="Before you believe any ranking, change the weights and see who moves. In your own Excel, try 0.2, −0.5 and 0.3."),
dict(g=2,t="Capstone: cholera in London, 1849",p="William Farr believed that cholera came from bad air, which lies thick in low places. John Snow blamed the water. The sheet: 38 districts with their height above the Thames, deaths for each 10,000 people, and the source of the water. Use everything you have learned.",
 k="D2: 1 if the water came from Battersea, otherwise 0. H2: the correlation of height and deaths. H3: average deaths with water from Battersea. H4: the same for all the others. H5: from one regression with height and Battersea, the effect of the <b>Battersea water</b> at the same height.",
 c={"A1":"District","B1":"Deaths","C1":"Height ft","D1":"Battersea","E1":"Water",**{f"A{r}":cho[f"A{r}"] for r in range(2,40)},**{f"B{r}":cho[f"C{r}"] for r in range(2,40)},**{f"C{r}":cho[f"B{r}"] for r in range(2,40)},**{f"E{r}":cho[f"D{r}"] for r in range(2,40)},**{f"D{r}":f'=IF(E{r}="Battersea",1,0)' for r in range(3,40)},"G2":"Correlation","G3":"Battersea","G4":"Others","G5":"Effect"},
 a=[A("D2",'=IF(E2="Battersea",1,0)','IF(E2="Battersea", 1, 0)'),A("H2","=CORREL(C2:C39,B2:B39)","CORREL(height, deaths)"),A("H3",'=AVERAGEIF(E2:E39,"Battersea",B2:B39)','AVERAGEIF(water, "Battersea", deaths)'),A("H4",'=AVERAGEIF(E2:E39,"<>Battersea",B2:B39)','Use "<>Battersea" for all the others.'),A("H5","=INDEX(LINEST(B2:B39,C2:D39),1,1)","LINEST(deaths, height and Battersea). The last column comes first.")],
 w="Low places had more deaths, so Farr had a real pattern. But at the same height, Battersea water still goes with far more deaths. The low districts drank the dirtiest water of the Thames. A link was real, its explanation was wrong."),
]
for l in L:
    ks=list(l["c"])+[a["cell"] for a in l["a"]]; m=max(ord(k[0]) for k in ks); l["cols"]=[chr(i) for i in range(65,m+1)]; l["rows"]=list(range(1,max(int(k[1:]) for k in ks)+1))
