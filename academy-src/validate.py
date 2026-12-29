"""Content checks. Every line that says FAIL blocks a release. Run after build.py:  python3 academy-src/validate.py
A pass means: complete, consistent, calculated correctly where a machine can calculate. It does not mean that a lesson is good science. That needs a person."""
import json,os,re,sys,pathlib,hashlib,html,urllib.parse,urllib.request,posixpath
import numpy as np,jsonschema
S=pathlib.Path(__file__).resolve().parent; R=S.parent; sys.path[:0]=[str(S/"content")]
import curriculum as CU,books as BK,papers as PA,concepts as CO,datasets as DS,labs as LB,lessons as LE,quiz as QZ
SC=json.loads((S/"schemas/academy.schema.json").read_text()); n=0; bad=[]
def ok(w,c,i=""):
    global n; n+=1
    if not c: bad.append(w); print("FAIL",w,str(i)[:300])
def fits(kind,o,name):
    e=list(jsonschema.Draft202012Validator({"$ref":f"#/$defs/{kind}","$defs":SC["$defs"]}).iter_errors(json.loads(json.dumps(o)))); ok(f"schema {kind} {name}",not e,e[0].message if e else "")
E={e["id"]:e for e in CU.EPISODES}; B={b["n"] for b in BK.BOOKS}
# --- structure
for k,v in CU.SCHOOLS.items(): fits("school",list(v),k)
for e in CU.EPISODES: fits("episode",e,e["id"]); [ok(f'{e["id"]} needs {p}',p in E) for p in e["pre"]]; ok(f'{e["id"]} books',set(e["books"])<=B)
for c in CO.C: fits("concept",c,c["s"])
for b in BK.BOOKS: fits("book",b,b["n"])
for k,p in PA.P.items(): fits("paper",p,k)
for d in DS.D: fits("dataset",d,d["s"]); ok(d["s"]+" lessons",set(d["eps"])<=set(E)); ok(d["s"]+" file",not d["here"] or (R/"data"/d["here"]).exists())
for w in CU.PATHWAYS: fits("pathway",w,w["id"]); ok(w["id"]+" episodes",set(w["eps"])<=set(E)); seen=[]; [ (ok(f'{w["id"]} order {i}',not [p for p in E[i]["pre"] if p in w["eps"] and p not in seen]),seen.append(i)) for i in w["eps"]]
for l in LB.L: fits("laboratory",list(l),l[0]); ok(l[0]+" data",set(l[2])<={d["s"] for d in DS.D})
for q in QZ.Q: fits("assessment",q,q["id"]); ok(q["id"]+" answer",q["a"]<len(q["o"]))
for k,l in LE.L.items(): fits("lesson",l,k); ok(k+" papers",set(l["papers"])<=set(PA.P)); ok(k+" four questions",sum(q["e"]==k for q in QZ.Q)==4)
ok("nine schools",len(CU.SCHOOLS)==9); ok("90 episodes",len(E)==90); ok("49 books",len(B)==49); ok("15 pathways",len(CU.PATHWAYS)==15); ok("12 laboratories",len(LB.L)==12)
state={}
def walk(i):
    if state.get(i)==1: return False
    if state.get(i)==2: return True
    state[i]=1; r=all(walk(p) for p in E[i]["pre"]); state[i]=2; return r
ok("no circle in the prerequisites",all(walk(i) for i in E))
br=json.loads((S/"data/brief_topics.json").read_text()); have=[t for e in CU.EPISODES for t in e["topics"]]; want=[t for v in br.values() for t in v["topics"]]
ok("every topic of the brief has one place",sorted(have)==sorted(want),set(want)^set(have)); ok("every book is used",{b for e in CU.EPISODES for b in e["books"]}==B)
ids=[p.get("doi") or p.get("arxiv") or p.get("url") for p in PA.P.values()]; ok("no paper twice",len(ids)==len(set(ids)))
# --- numbers: concept examples and every worked number in the lessons
for c in CO.C: ok("example "+c["s"],bool(eval(c["chk"],{"np":np})))
A=np.array([[.8,.1],[.2,.9]]); P=np.linalg.matrix_power; r=lambda x,k=2:round(float(x),k); sm=lambda s:np.exp(s)/np.exp(s).sum()
F={"bikes after 1, 2, 3 days":[r((P(A,k)@[90,0])[0],1) for k in (1,2,3)]==[72,59.4,50.6],"bikes at rest":np.allclose(P(A,300)@[90,0],[30,60]),"formula for the bikes":all(np.isclose((P(A,k)@[90,0])[0],30+60*.7**k) for k in range(40)),"rest after 30 days":r(60*.7**30,3)==.001,"trace and determinant":r(np.trace(A),1)==1.7 and r(np.linalg.det(A))==.7,"exercise 2 of eigenvectors":r(.99**30)==.74,"exercise 1 of eigenvectors":np.allclose(np.linalg.eigvalsh([[2,1],[1,2]]),[1,3]),
"one direction only":np.linalg.matrix_rank(np.array([[1,1],[0,1]])-np.eye(2))==1,"quarter turn":np.allclose(np.sort_complex(np.linalg.eigvals([[0,-1],[1,0]])),[-1j,1j]),
"helicopter table":(400+100,120+2,100+900,40+27)==(500,122,1000,67) and [r(100*x,1) for x in (122/500,67/1000)]==[24.4,6.7],"helicopter corrected":[r(x,3) for x in (.3/3+.02*2/3,.4/3+.03*2/3)]==[.113,.153],"helicopter differences":r(24.4-6.7,1)==17.7 and r(100*((.4-.3)/3+(.03-.02)*2/3),1)==4.0,"fork, pipe, collider with 1, 1, 0.5":[.5+1/2,.5+1,(.5-1)/2]==[1,1.5,-.25],
"softmax of 2, 1, 0":np.allclose(sm(np.array([2.,1,0])),[.665,.245,.090],atol=5e-4),"powers of e":[r(np.exp(2),3),r(np.exp(1),3),r(np.exp([2,1,0]).sum(),3)]==[7.389,2.718,11.107],"softmax after dividing by 2":np.allclose(sm(np.array([1.,.5,0])),[.506,.307,.186],atol=5e-4),"eight times the text":8**2==64,"square root of 1024":1024**.5==32}
lg=np.log; sq=np.sqrt
F|={"bulbs":np.mean([2,3,5,6,8,9])==5.5 and np.isclose(np.prod([9/10,8/9,7/8,6/7,5/6,4/5]),.4) and np.isclose(np.prod([9/10,8/9,7/8,6/7,5/6]),.5) and r(.8*6/7,3)==.686 and np.isclose(.8*7/8,.7),"survival exercise":r(.8*2/3,3)==.533 and r(.8/3,3)==.267,
"join of the shop":1*2+1*1+1*1==4,"join exercise":2*1+1*2==4 and 2*1+1*2+1==5,"every sixth country":r(142/24,0)==6 and r(142/25,0)==6,"India twice":r(2348260634/1e9)==2.35 and r(1237864303/1e9)==1.24,
"k-means by hand":(2+3+8+9+10)/5==6.4 and np.mean([1,2,3])==2 and np.mean([8,9,10])==9 and sum((np.array([1,2,3])-2)**2)+sum((np.array([8,9,10])-9)**2)==4,"silhouette by hand":(6-1.5)/6==.75 and (5+6+7)/3==6,"penguins on the wrong side":24+5==29 and 151+68==219,
"height of the tree":r(9/np.log10(200))==3.91 and np.ceil(lg(1e9)/lg(200))==4 and np.ceil(lg(2e11)/lg(200))==5 and 1e9/200==5e6,"tree exercise":r(np.log10(5e6)/2)==3.35 and 1e6/50==20000,"thirty-one years":int(1e9/(365.25*86400))==31,
"polio risks":[r(1e5*a/b,1) for a,b in ((33,200745),(115,201229))]==[16.4,57.1] and r(1e5*(115/201229-33/200745),1)==40.7 and r(16.4/57.1)==.29 and round(1/(115/201229-33/200745))==2456,"polio error":r(sq(1/33-1/200745+1/115-1/201229),1)==.2,"health exercise":r(1/(.02-.015),0)==200 and r(.015/.02)==.75,"polio, 1,000 children":1000*115/201229<1,
"false alarms":[r(1-.95**k) for k in (10,20,24)]==[.40,.64,.71],"five times":r(16.4/3.2,0)==5}
F|={"tablecloth":100+100==200,"layers: exercise 1":1000+500+1==1501 and 1501*333<500000<1501*334,"layers: exercise 2":r(45/49)==.92 and 6**2+3**2+2**2==49,"layers of the picture":r(20*(96+144+1)/(96*144))==.35 and 96*241>96*144,"pure noise":r(25*(sq(96)+sq(144)),0)==545,
"one tenth of the error":r(1/np.e,4)==.3679,"games: exercise 1":r(sq(.25/400),3)==.025 and round(.25/.005**2)==10000,"islands":1500/6000==.25,
"twice subtracted":r((26.28-27.13)-(45.89-44.49),2)==-2.25,"speed limit":(60-80)-(170-200)==10 and r(-25-(-15))==-10,
"cut off against round":round(.5*1e6/(sq(1e6)/sq(12)))==1732,"half a thousandth":r((1098.892-454.733)/1288000,5)==.0005,"bank":.005*5e6*12==300000,"24 digits":2**24==16777216 and np.float32(16777216)+np.float32(1)==16777216 and np.spacing(np.float32(212135217))==16,"ten times 0.1":.1+.1+.1+.1+.1+.1+.1+.1+.1+.1<1 and 1e16+1==1e16 and np.spacing(1e16)==2,"three digits":r(1+.004*3)==1.01,"Vancouver minus":1288000*.0005==644,
"gini exercise":r(.6*2*(1/6)*(5/6),3)==.167,"votes":np.isclose(.4+.6/10,.46) and np.isclose(.4+.6/1000,.4006),"three advisers":r(.7**3+3*.49*.3,3)==.784,
"salt and pepper":1000*500/1e6==.5 and r(lg(80),1)==4.4,"cosine":24/25==.96,"coin rule":np.isclose((.4-.25)/.5,.3) and r(.225/.4)==.56 and np.isclose(.3*.75+.7*.25,.4) and r(lg(3),1)==1.1,"guess with epsilon one half":r(np.exp(0))==1,
"push of one watt":r(1/1.3)==.77 and 8/1.3<10,"years of doubt":1915-1859==56,"coin from far away":39<.02/np.radians(42.98/415/3600)/1000<41 and r(42.98/415,3)==.104,"betting":np.isclose((1/5)/(1/1000),200),"half the bending":r(1.75/2,3)==.875,"best years":np.isclose(1.95/1,1.95)}# the lesson on regression: worked numbers, and the results that its text gives for changes the reader can make
import pandas as pd,statsmodels.api as sm
od=lambda q:q/(1-q); ch=lambda o:o/(1+o); fi=pd.read_csv(R/"data/episode-28/fish.csv"); ri=pd.read_csv(R/"data/episode-26/orings.csv")
def late(d,nb=False,cov="nonrobust"):
    X=sm.add_constant(np.column_stack([d.depth_m/1000,d.years=="2000-2002"]).astype(float)); f=sm.NegativeBinomial(d.fish,X,offset=np.log(d.area_m2)).fit(disp=0) if nb else sm.GLM(d.fish,X,family=sm.families.Poisson(),offset=np.log(d.area_m2)).fit(cov_type=cov); return float(np.exp(f.params.iloc[2])),np.exp(np.asarray(f.conf_int())[2])
z1,z2,z3=fi[fi.depth_m<1600],fi[(fi.depth_m>=1600)&(fi.depth_m<2500)],fi[fi.depth_m>=2500]; w=lambda c:float(np.diff(c[1])[0]); nb=late(z3,True)
F|={"juice, straight":20+6*(15-20)==-10 and (80-20)/10==6 and 35+(85-35)/10*(35-20)==110,"juice, bent":np.isclose(20*4**-.5,10) and 20*4**2==320,"odds in steps of two":[round(100*ch(o)) for o in (.25,.5,1,2,4)]==[20,33,50,67,80] and np.diff([20,33,50,67,80]).tolist()==[13,17,17,13] and r(lg(2))==.69,"crossings":12/3==4 and 10/5==2 and r(lg(4))==1.39 and r(lg(.5))==-.69,
"regression exercise 1":np.isclose(ch(od(.2)*4),.5) and r(ch(od(.2)*8))==.67,"regression exercise 2":30/10==3 and 24/6==4 and r(4/3)==1.33 and r(lg(4/3))==.29,"regression exercise 3":np.isclose(np.exp(np.mean(lg([100,400]))),200) and np.mean([100,400])==250,
"shuttle flights":len(ri)==23 and ri.damage.sum()==7 and ri.temp_f.min()==53 and (31-32)*5/9<0,"trawls":(fi.years=="1977-1989").sum()==97 and len(fi)==147 and (fi.years=="2000-2002").sum()==50 and (fi.depth_m.min(),fi.depth_m.max())==(804,4865) and 25<fi.area_m2.max()/fi.area_m2.min()<30,
"fish in three zones":[r(late(z)[0]) for z in (z1,z2,z3)]==[.56,.43,1.09] and len(z1)==51,"fourteen times too narrow":round(w(late(fi,cov="HC1"))/w(late(fi)))==14,"one net":z1.fish.max()==fi.fish.max()==1230 and z1[z1.fish==1230].years.tolist()==["2000-2002"] and r(late(z1[z1.fish<1230])[0])==.43,"negative binomial":r(nb[0])==.86 and nb[1][0]<1<nb[1][1],
"quiz of regression":r(np.exp(-.94))==.39 and sq(100)==10}
for k,v in F.items(): ok("number: "+k,bool(v))
O=json.loads((S/"data/outputs.json").read_text())
T={"m6_2":["164 of 218","0.963"],"r7_2":["981 births, 114","-269 g","-406 to  -131","-175 g"],"r7_3":["896 g"],"a5_3":["1024","1.12","6.97","0.0053"],"r7_1":["alone 1.00   holding Z constant 0.50","holding Z constant -0.25"],
"s11_1":["12 unfinished","0 unfinished","   23        6         1       0.448","    8       12         4       0.381"],"s11_2":["12.1 weeks","39.9 weeks"],"s11_3":["expected 19.3","relapses with 6-MP: 9","p = 0.000042","6-MP: 4.6"],"c3_1":["Europe         30   77.6"],"c3_2":["70.7            69.4","2348260634"],"c3_3":["1704 rows -> 142","Zimbabwe   Africa      -5.0","Swaziland  Africa      -1.8","Zambia     Africa       0.3","2002                   25","1992                   24","1997                   23"],
"d7_1":["Adelie     24  127    0","Chinstrap  63    5    0","Gentoo      0    0  123"],"d7_2":["     2       0.53    0.37","     3       0.45    0.27"],"d7_3":["1 of 342 penguins, by luck we would expect 0.3","25.6  bill 58.0 x 17.8 mm, flipper 181 mm"],"e2_2":["SCAN diamonds","COVERING INDEX"],"e2_3":["+ 23%","+ 90%","on average 10,788.0","on average      4.6","on average    197.6"],
"p2_2":["71% fewer","62% fewer","2,456 children","0.29 (0.20 to 0.42)","risk ratio 1.60"],"p2_3":["by symptoms: 5%","by the test: 70%"],"t3_1":["same data        : 24",": 5% of studies",": 36% of studies"],"t3_2":["10 or more + man                    16.4      1.3","gap 3.2 points. 39 groups"],"t3_3":["found : 11.0 points","again    : 2.6 points"],"s8_1":["1.162   e^slope  3.20","e^slope  0.79","e^slope  0.39"],"s8_2":["7 flights with damage, at 53","16 flights without","175%       99.96%        48%","-12%"],"s8_3":["0.56      213","0.43       74","1.09       26   1.02 to 1.17     0.73 to 1.64","0.32 to 0.98","0.29 to 0.65"]}
T|={"m8_1":["24.50000","19.60049"],"m8_2":["fallen(3) = 44.1","19.895197"],"m8_3":["12.35 m/s = 44.4 km/h","from 60 to  70 m: 12.23 to 12.47","86% of the possible races"],"s1_1":["7.50   2.03      0.82"],"s1_2":["correlation 1.0","spread of x = 0.0"],"s1_3":["1562  downward: 102","-20.4  (to 23.6 years)","1952    49.1","2007    67.0"],"s2_1":["4995",": 2.0%"],"s2_2":["test 2: 28.6%","test 3: 88.9%"],"s2_3":["30 dives:  27%","30 dives:   4%","30 dives:  51%"],"c1_1":["(1, 2)","does not know the word 'f'"],"c1_2":["9 and 0","By halves: 17  at most: 20"],"c1_3":["500 of 500","454 of 500","295 of 500","85 of 500"],"t1_1":["3.16 times"],"t1_2":["7.3 millionths"],"t1_3":[":   30 should",":  423",":  399",":  412"]}
T|={"s3_1":["7.0   variance: 5.8333","variance 11.6"],"s3_2":["226.1","68.2%  within two 95.5%"],"s3_3":["mean: 0.61  variance: 0.611","109    108.7","65     66.3","by chance alone: 51%","about 0.90"],"m9_1":["[5. 8.]","58.0 degrees, slope 9.43"],"m9_2":["0.33: after 50 steps the height is 1.78e+03","after 30 steps"],"m9_3":["error inf","error 2016","16.59 more years.  Exact formula: 16.59"],"r1_1":["9.9%           3.9%","778 deaths instead of 1,989"],"r1_2":["6 of 6 years","5 of 6 years","9.1 to 11.2","1.3%"],"r1_3":["2.72","2.99","1.14"],"t2_1":["18,999,981"],"t2_2":["believed:  700","missed:  300","said 90%, was right in 60%"],"t2_3":["distance 5.6","distance 97.5","below 15.6","distance 506.0"],"d1_1":["18.7","26.3","13.7","10.0"],"d1_2":["331.5","334.2","7.8 more"],"d1_3":["322.7","329.0","350.3","305.2","201.2","232.7"]}
T|={"s4_1":["1024        0.053       0.053","0.4992           -844"],"s4_2":["96.7%   0.30","-1.0 to +1.1"],"s4_3":["2,870      0.0 to   4.3","16.1 to  55.3","478,096      8.7 to  11.4","4.5%","5.8"],"r2_1":["41 of 42 =  98%","4 of 49 =   8%","3 of 31 =  10%","89%","61%"],"r2_2":["fits        1 times"],"r2_3":["3                  2                          22%                        97%","35%","59%"],"d2_1":["sees them: 7","as they are: 0.66"],"d2_2":["changes: 9","5.38"],"d2_3":["54 of 218","123,706","0.91","0.76","0.93","Sudan, Somalia, South Sudan"],"t5_1":["4397.0","60 degrees around the pole at 42 N, 30 W","103 km"],"t5_2":["1.1 cm per year on each side","227 million"],"t5_3":["3.6          5.2","4.6          8.1","1600"],"e1_1":["Garden Lane 2","0 answers"],"e1_2":["customer -> street","price -> item","3 copies too many"],"e1_3":["nothing is lost: True","FOREIGN KEY constraint failed","CHECK constraint failed"]}
T|={"s5_1":["94.7%","1,000         3.0%","1.38%","1.56%"],"s5_2":["251             65            0%","300             50            0%","20%"],"s5_3":["42.9% for Roosevelt from 2,266,566","0.06%","62.2%","19.3%","16% of one side answer, and 34%","6.3 people"],"r4_1":["odds ratio 14.0","between 3.3 and 59"],"r4_2":["nobody at all in 78%","odds ratio 5.1"],"r4_3":["0.41      0.40","Repaired: 2.01"],"d3_1":["4%","22%","64%","91%"],"d3_2":["tested: 90% right","50% right"],"d3_3":["lot: 100% right","lot: 51% right","95%             63%","50%             64%"],"c7_1":["200%         25.0"],"c7_2":["31.6 30.0 27.5 28.7"],"c7_3":["27      1.7","23      1.4","26      1.5","5.2","19.3"],"m11_1":["cheapest: 16.5, with 4.5 bread and 2.5 beans","4.6e+11"],"m11_2":["20.9%","3.5%","0.1%"],"m11_3":["energy 0.00, protein 0.50, iron 1.50","at least 16.5"]}
T|={"s7_1":["1 of 70 ways =  1.4%"],"s7_2":["in 64% of the cases","123     47","8      0 =   0%             92","33      1 =   3%"],"s7_3":["20            16%                    40%                       2.6","175            81%"],"r5_1":["on average   7.87"],"r5_2":["7% with streptomycin, 27%","0.64%"],"r5_3":["0.99                   2.5%","10.6%","20.1%"],"c8_1":["3b18e512dba7"],"c8_2":["3 network"],"c8_3":["9.0370","9.8995","same? False","same? True","60 packages: after 1 year  16%, after 5 years   0%"],"d4_1":["mean        379","formula         163","flats       87"],"d4_2":["1                     100%                     72%"],"d4_3":["100,000                80%           60%        53%","0.0: 85%","1.0: 64%"],"m12_1":["4.70 bits","4.16 bits","4.18"],"m12_2":["2.28","1.44","about 4.4"],"m12_3":["11.23","9.04","8.61","0.501","0.460: 92%","o ---"]}
T|={"s6_1":["1,000                 0.1534","has 1,000 fish","579 to 2,081"],"s6_2":["100              1.29                  3.05","5000            -41.50                  2.97","53% of the cases, the most likely place in 0%"],"s6_3":["9 relapses in 359 weeks: most likely rate 0.025","21 relapses in 182 weeks: most likely rate 0.115","0.083 instead of 0.025"],"r6_1":["12.00               0.50                 11.50","-8.00               3.50                -11.50","all 70 ways   2.00               2.00                  0.00"],"r6_2":["9.03","2.92","2.97","6.31"],"r6_3":["+1794","-635","+1598","+1440"],"c9_1":["[69, 53]","shrunk to: [0, 1]","(2000, None)"],"c9_2":["6.00","31.50"],"c9_3":["3 tests catch  7 of 12","5 tests catch  8 of 12","7 tests catch 12 of 12"],"d9_1":["3                0.150                0.165          0.174","5                0.132                0.152          0.213","degree 5. The simplest one that is hardly worse: degree 3"],"d9_2":["57% right","51% right"],"d9_3":["55.7%","58.9%","66.3%          50.6%"],"a2_1":["w 0.960, b 0.640"],"a2_2":["62% right","4 hidden cells:    96%"],"a2_3":["2.5e-13","1.0e-03","1.0e+00","1.0e+03"]}
T|={"m7_1":["22.19 14.86","2 of 4 layers, mean error 0.47"],"m7_2":["96 x 144 = 13,824 numbers","     1            241                2%                  94.9%","    20          4,820               35%                  99.9%             6.1"],"m7_3":["  5 layers kept: error  20.0","best number of layers: 12 with error 16.0",": 544.9","above it : 14"],
"s10_1":["100,000   0.9542","0.3681   exact: 0.3679"],"s10_2":["    50 days  [0.14 0.28 0.16"],"s10_3":["  A     28 ± 15       11.7 ± 8.4","  C     -3 ± 16        6.2 ± 7.9",": 0.69"],"r10_1":["44.49  45.89        1.39","27.13  26.28       -0.85","-2.25 points"],"r10_2":["+0.61 points","-0.17 points"],"r10_3":["New Hampshire           -4.75","South Carolina          -2.64","California is number 3 from below","5 of 27 states","is -1.77"],
"c6_1":["0.30000000000000004"],"c6_2":["1098.892","1098.699","454.733","lost per step           0.00050"],"c6_3":["off by     591","off by     -17","off by      -1","16 dollars"],"d5_1":["4,601 mails, 39.4%","1,130 mails, 88% spam","3,471 mails, 24% spam"],"d5_2":["5.5% wrong on mails it knows, 14.9% on new ones","15.6% on new ones"," 60 careless trees: 13.3%"," 10 careless trees: 13.5%"],"d5_3":["exclamation   13.1 points","39% of the test mails","wrong on twins: 8.7%, on mails without a twin: 15.9%"],
"a4_1":["bread   221   293  104     19      0     9"],"a4_2":["happy   -> pleased 0.89, sorry 0.88","bread   -> wine 0.93, meat 0.82, corn 0.79"],"a4_3":["bank -> hill 0.76, mountain 0.69","hill, shore : 0.44","gold, silver: 0.33","94 words","by luck 8%   raw counts 63%   surprise, 600 numbers 76%","   10 directions: 86%","   50 directions: 71%"],
"e7_1":["state + age + sex                82%"],"e7_2":["82.4%","0.2%"],"e7_3":["192 191 -> person 1 is married","    0.5                             56%                          2.0",": 0.92"],"p1_1":["human          2.23","sun            0.03","volcanoes      0.38","[0.12 0.64 0.77 0.77]"],"p1_2":["nature alone       0.35         0.38 °C         0.40 °C   1.06 °C","both               1.95         0.14 °C"],"p1_3":["predicted 1.12 °C, measured 1.06 °C","model -0.21 °C, measured -0.20 °C","co2           0.33 °C","particles     1.63 °C"],
"t4_1":["Mercury   42.98"],"t4_2":["2.0000001597","16.83","10.35"],"t4_3":["'half (Newton)': 6.2, 'full (Einstein)': 1.3","294,631,084","Principe alone: 3.7","0.93: factor 0.19","1.52: factor 2.49"]}
for k,L in T.items(): [ok(f"text quotes the output of {k}: {t}",t in O[k]["out"]) for t in L]
for g in CU.WRITTEN:
    ks=[k for k in O if k.startswith(g+"_")]; ok(g+" three pieces of code",len(ks)==3); h=hashlib.sha256("".join((S/f"content/code/{k}.py").read_text() for k in ks).encode()).hexdigest(); ok(g+" output belongs to the code",all(O[k]["sha"]==h for k in ks))
RUN=(R/"academy/assets/run.js").read_text()
for d in DS.D:
    if d["here"] and any(f'"{d["here"].split("/")[1]}"' in p.read_text() for p in (S/"content/code").glob("*.py")): ok("the browser finds the data of "+d["s"],f'"{d["here"].split("/")[1]}":"{d["here"]}"' in RUN)
# --- pages
PG=sorted((R/"academy").rglob("*.html")); txt={p:p.read_text(encoding="utf-8") for p in PG}; idc={}
def ids_of(p):
    if p not in idc: idc[p]=set(re.findall(r'\sid="?([^"\s>]+)',p.read_text(encoding="utf-8")))
    return idc[p]
links=0; ext=set()
for p,s in txt.items():
    rel=p.relative_to(R).as_posix(); ok(rel+" has no leftover marks",not re.search("\x01|\x02|\\{up\\}|undefined|None</|nan<",s)); ok(rel+" has one h1",len(re.findall("<h1",s))==1)
    d=re.findall(r'\sid="([^"]+)"',s); ok(rel+" ids unique",len(d)==len(set(d)),[x for x in d if d.count(x)>1][:4])
    m=re.search(r'<meta name="description" content="(.*?)">',s); ok(rel+" description",m and 30<len(html.unescape(m[1]))<320,m and len(m[1]))
    for u in re.findall(r'(?:href|src)="?([^"\s>]+)',s):
        u=html.unescape(u)
        if re.match(r"(https?:)",u): ext.add(u); continue
        if re.match(r"(data:|mailto:|blob:|javascript:)",u): continue
        u,_,f=u.partition("#"); u=urllib.parse.unquote(u.split("?")[0]); t=posixpath.normpath(posixpath.join(posixpath.dirname(rel),u)) if u else rel; q=R/t; q=q/"index.html" if q.is_dir() else q
        links+=1; ok(f"{rel} -> {u}#{f}",q.is_file())
        if f and q.is_file() and "academy" in q.as_posix(): ok(f"{rel} -> {t}#{f}",f in ids_of(q) or ("atlas" in t and f in E))
FILMS=pathlib.Path(os.environ.get("DATAWISE_FILMS",R.parent/"datawise-films")); _S={}
def stored():
    """Checksums of the film store: from a copy next to this repository if there is one, otherwise from GitHub."""
    if not _S:
        q=FILMS/"SHA256SUMS"; t=q.read_text() if q.exists() else urllib.request.urlopen("https://raw.githubusercontent.com/sahiljangra12/datawise-films/main/SHA256SUMS",timeout=60).read().decode()
        _S.update((l.split()[1].split("/")[-1],l.split()[0]) for l in t.splitlines() if l.strip())
    return _S
def film(e,page):
    """A film is claimed only where its files exist, are the recorded ones, and the captions, the transcript and the length agree."""
    f=json.loads((S/"data/films.json").read_text()).get(e["slug"]); n="academy-"+e["slug"]; i=e["id"]
    if not f: ok(i+" no film claimed","There is no film for this lesson yet" in page and "<video" not in page); return
    v,p=R/f"assets/video/{n}.vtt",R/f"assets/img/{n}.jpg"; ok(i+" captions and poster",v.exists() and p.exists()); ok(i+" film is not in this repository",not (R/f"assets/video/{n}.mp4").exists())
    ok(i+" film is the recorded one",stored().get(n+".mp4")==f["sha"]); ok(i+" address of the film",page.count(f"https://sahillab.com/datawise-films/video/{n}.mp4")==2)
    m=FILMS/f"video/{n}.mp4"
    if m.exists():
        b=m.read_bytes(); ok(i+" film file",hashlib.sha256(b).hexdigest()==f["sha"]); ok(i+" film size",2e6<len(b)<4e7,len(b)); ok(i+" film starts fast",0<b.find(b"moov")<b.find(b"mdat"))
        k=b.find(b"mvhd"); ts,du=int.from_bytes(b[k+16:k+20],"big"),int.from_bytes(b[k+20:k+24],"big"); ok(i+" film length",abs(du/ts-f["s"])<.3,(du/ts,f["s"]))
    s=v.read_text(); T=[sum(float(x)*60**(2-j) for j,x in enumerate(t.split(":"))) for t in re.findall(r"\d\d:\d\d:\d\d\.\d{3}",s)]; ok(i+" caption times",len(T)>20 and T==sorted(T) and T[-1]<=f["s"]); L=[x for x in s.splitlines()[1:] if x and "-->" not in x and not x.isdigit()]; ok(i+" caption lines are short",max(map(len,L))<=46,max(map(len,L)))
    w=lambda x:re.sub(r"\W+"," ",x).split(); ok(i+" captions are the transcript",w(" ".join(L))==w(" ".join(c[1] for c in f["c"]))); ok(i+" player and transcript",page.count("data-at=")==len(f["c"]) and f'{n}.mp4"' in page and f'{n}.vtt"' in page and "computer voice" in page and "Nobody outside the lab has reviewed" in page)
(S/"reports").mkdir(exist_ok=True); (S/"reports/external_links.json").write_text(json.dumps(sorted(ext),indent=0))
for e in CU.EPISODES:
    if e["status"]=="lesson":
        q=R/f'academy/episodes/{e["slug"]}'; ok(e["id"]+" page exists",(q/"index.html").exists()); nb=json.loads((R/f'academy/notebooks/{e["slug"]}.ipynb').read_text()); fits("notebook",nb,e["slug"]); film(e,(q/"index.html").read_text())
import svg as SV
CV=[SV.cover(e["id"]) for e in CU.EPISODES if e["status"]=="lesson"]; ok("every lesson card has its own picture",len(set(CV))==len(CV))
for _p in sorted((R/"academy/episodes").glob("*/index.html")):
    _t=_p.read_text(); ok(f"{_p.parent.name}: no formula cut in two","<b>In words:</b> |" not in _t and all(x.count(r"\lvert")==x.count(r"\rvert") and x.replace(r"\|","").count("|")%2==0 for x in re.findall(r'<annotation encoding="application/x-tex">(.*?)</annotation>',_t,re.S)))
from math import log2,ceil
for _k,_v in {"tank":6*6/2==18,"stone after 3 s":round(9.8*3,1)==29.4 and round(4.9*9,1)==44.1,"slope of x2+5x":2*2+5==9,"billionaire":np.mean([20,22,25,28,30])==25 and np.mean([20,22,25,28,30,1e6])==166687.5 and np.median([20,22,25,28,30,1e6])==26.5,"51 positive":round(1/51,2)==.02 and round(999*.05)==50,"prize":round(20/23,2)==.87 and .05*60==3,"two squares":round(.1/.6,2)==.17,"false coin":round(8/9,2)==.89,"halves":ceil(log2(1e6))==20 and ceil(log2(1000))==10,"giant":10**3/10**2==10,"60% of light":abs(1/(1-.36)**.5-1.25)<1e-9,"model aeroplane":abs(.1**3/.1**2-.1)<1e-9,"Bolt":round(100/9.58,2)==10.44}.items(): ok("worked example: "+_k,_v)
for _k,_v in {"poll of 1,600":round(196*(.25/1600)**.5,2)==2.45,"taxis":80*1.25-1==99,"well":60*80/(40*20)==6,"twenty cases":200000/10000==20,"clock at six":np.allclose([np.sin(np.pi/2),np.cos(np.pi/2)],[1,0]),"90 and 93":(93-88)/(90-88)==2.5,"axis at 49":(54-49)/(50-49)==5,"4 bread and 3 beans":2*4+3*3==17,"stigler":round(39.93-39.69,2)==.24,"three numbers":90*(1+1/3)-1==119,"300 times":19.3/.06>300}.items(): ok("worked example: "+_k,_v)
for _k,_v in {"14 ideas":round(1-.95**14,2)==.51,"twenty ideas":round(1-.95**20,2)==.64,"ten cups":round(1/252,3)==.004,"four p-values":[p<=q for p,q in zip((.004,.02,.03,.4),(.0125,.025,.0375,.05))]==[True,True,True,False],"vaccine":round((30-18)/30,2)==.4 and 8<1/.12<9,"six patients":20==720//36,"twenty packages":round(.98**20,2)==.67,"bisect":2**10>1000,"three flats":(700+820+760)/3==760,"two exceptions":round(2*.1*.9,2)==.18,"four kinds":.5+.5+.375+.375==1.75,"30 packages":round(.95**30,2)==.21,"look into the drawer":(11.23-9.04)/(11.23-8.61)>.8}.items(): ok("worked example: "+_k,_v)
for _k,_v in {"birds":60*50/6==500,"seven heads":round(.7**7*.3**3/.5**10,1)==2.3,"three people":round((2+0+3)/3,2)==1.67,"effect and start":(14-12,12-10)==(2,2),"range of the lot":round(1794-1.96*671)==479,"halving 500":2**9==512>500,"80 models":10*8==80,"one standard error":.215<.20+.02,"best of 20 coins":abs(np.random.default_rng(1).binomial(100,.5,(40000,20)).max(1).mean()-59.3)<.3,"wheels":3*.5*4==6,"ten layers":9e-7<.25**10<1e-6,"slope":2*(2*2-6)*2==-8,"earned before":2<5619/2096<3,"survey and course":round(.8432,2)==.84}.items(): ok("worked example: "+_k,_v)
for _k,_v in {"36 people":12/36**.5==2,"half the error":1.6/4**.5==.8,"two of two":abs(.1*.1-.01)<1e-12,"ten filled":np.isclose(np.var([5,-5]*5+[0]*10),12.5),"age of the ocean":5000*100000/2.5==200e6,"pairs":40*40==1600 and 2*(40*39//2)==1560,"12,800 turns":25*16*32==12800,"124 thousand":round(123705.5/1000)==124}.items(): ok("worked example: "+_k,_v)
from math import exp,sqrt
for _k,_v in {"lottery":100**2*.01-1==99,"no printing error":round(exp(-.5),2)==.61,"X minus Y":round(sqrt(13),1)==3.6,"gradient of x2y":(2*3*2,3**2)==(12,9),"3 and 4":sqrt(9+16)==5 and 3*4-4*3==0,"border of the step":round(2/np.linalg.eigvalsh([[2,1],[1,6]])[1],2)==.32,"one mother in":round(20042/1989)==10 and round(17791/691)==26 and round(3556/45)==79,"lives":1989-778>1200,"two problems":100*.05==5 and 20*.4==8,"nine times better":1/9*9==1,"80% five times":abs((4*.04+.64)/5-.16)<1e-9,"newspaper":abs(.5/2.5-.2)<1e-9,"first digits":round(np.log10(2),2)==.30 and np.log10(10/9)<.05,"what each step brings":round(331.5-322.7)==9 and round(329.0-322.7)==6 and round(334.2-305.2)==29 and round(350.3-334.2)==16 and round(232.7-201.2)==32}.items(): ok("worked example: "+_k,_v)
C=json.loads((R/"academy/data/coverage.json").read_text()); ok("counts are counted",(C["ready"],C["concepts"],C["books"],C["datasets"],C["papers"],C["topics"])==(sum(e["status"]=="lesson" for e in CU.EPISODES),len(list((R/"academy/concepts").glob("*/index.html"))),len(B),len(DS.D),len(PA.P),len(want)))
# --- security of the automation and of the pages
OKH={"learn.sahillab.com","studio.sahillab.com","github.com","www.instagram.com","schema.org"}
for p,s in txt.items():
    for u in re.findall(r'<(?:script|link|iframe|img)[^>]*(?:src|href)="(https?://[^"]+)',s): ok("outside code in "+p.name,urllib.parse.urlparse(u).hostname in OKH,u)
for w in (R/".github/workflows").glob("*.yml"):
    s=w.read_text(); [ok(f"{w.name} pinned: {u}",bool(re.search(r"@[0-9a-f]{40}$",u))) for u in re.findall(r"uses:\s*(\S+)",s)]
    ok(w.name+" limits its rights","\npermissions:" in s); ok(w.name+" has a time limit",s.count("timeout-minutes:")>=s.count("runs-on:")); ok(w.name+" does not overlap","concurrency:" in s); ok(w.name+" no risky trigger","pull_request_target" not in s and "secrets." not in s)
print(f"{n-len(bad)} of {n} content checks passed. {len(PG)} pages, {links} internal links, {len(ext)} outside addresses."); sys.exit(bool(bad))
