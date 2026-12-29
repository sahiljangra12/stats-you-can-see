"""Content of the notes and practice sheets, in one list. Used by make.py (figures, PDF, checks) and web.py (pages)."""
import sys,pathlib,hashlib,random
R=pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import part1,part2,part3,part4,part5,part6,part7,part8,part9,part10,part11,part12,part13,part14
N={**part1.N,**part2.N,**part3.N,**part4.N,**part5.N,**part6.N,**part7.N,**part8.N,**part9.N,**part10.N,**part11.N,**part12.N,**part13.N,**part14.N}
ACADEMY=dict(eigen=("eigenvectors","Eigenvalues and eigenvectors"),causal=("causal-graphs","Causal graphs"),attention=("attention","Attention"),survival=("survival","Missing data and survival"),sql=("sql","SQL and reshaping data"),clustering=("clustering","Finding groups and strangers"),database=("database","Inside a database"),health=("health","Health and disease"),fool=("fool-ourselves","How we fool ourselves"),svd=("svd","Singular value decomposition"),montecarlo=("monte-carlo","Bayesian modelling and Monte Carlo"),beforeafter=("before-after","Before, after and elsewhere"),machinenumbers=("machine-numbers","Numbers inside a machine"),forests=("forests","Trees, forests and boosting"),embeddings=("embeddings","Turning language into numbers"),privacy=("privacy","Data people can rely on"),climate=("climate","Climate, environment and energy"),theories=("theories","How knowledge changes"),logic=("logic","Logic: what follows from what"),proof=("proof","Proof: how to be certain"),functions=("functions","Sets, functions and relations"),counting=("counting","Discrete mathematics"),matrices=("matrices","Vectors and matrices"),calculus=("calculus","Calculus of one variable"),looking=("looking","Looking before testing"),bayes=("bayes","Probability and Bayes’ theorem"),steps=("steps","Thinking in steps, with Python"),ground=("ground","Starting from the ground"),shapes=("shapes","Random variables and distributions"),downhill=("downhill","Calculus of many variables"),science=("science","How science works"),doubt=("doubt","Doubt as a tool"),project=("project","The whole path of a data project"),bell=("bell","Large numbers and the bell curve"),hypothesis=("hypothesis","From curiosity to a hypothesis"),cleaning=("cleaning","Cleaning and exploring"),ideas=("ideas","Having ideas worth testing"),once=("once","Tables without contradictions"),sample=("sample","Sampling and estimation"),watching=("watching","Watching and measuring"),leaks=("leaks","Features and leaks"),charts=("charts","Showing data honestly"),optimum=("optimum","Optimization"),chance=("chance","Hypothesis tests, power and many tests"),envelope=("envelope","Experiments"),workbench=("workbench","The scientist’s workbench"),examples=("examples","Learning from examples"),surprise=("surprise","Information, entropy and KL divergence"),likelihood=("likelihood","Maximum likelihood"),counterfactual=("counterfactual","Potential outcomes"),testing=("testing","Code you can trust"),winner=("winner","Choosing a model honestly"),backprop=("backprop","How a network learns"),shrinkage=("shrinkage","Bias, variance and regularization"),twins=("twins","Matching and propensity scores"),growth=("growth","Data structures, algorithms and cost"),seventy=("seventy","Is it right, and does it know when it is not?"),search=("search","Reasoning machines"),sharks=("sharks","Differential equations and mathematical models"),nile=("nile","Data in time and space"),pipes=("pipes","Accidents that work like experiments"),street=("street","Support vector machines"),shadows=("shadows","Fewer dimensions"))
KIND=(("mcq","Choose one"),("tf","True or false"),("calc","Calculate"),("open","Explain in your own words"))
def lessons():
    sys.path.insert(0,str(R/"redesign/content")); import course; CH,EP=course.build(); ch={c["n"]:c["name"] for c in CH}; L=[]
    for e in EP: L.append(dict(id=str(e["n"]),slug=str(e["n"]),t=e["t"],k=e["ch"],ch=ch[e["ch"]],no=f'Lesson {e["n"]}',u=f'episodes/{e["n"]}/'))
    for i,(s,t) in ACADEMY.items(): L.append(dict(id=i,slug=s,t=t,k=8,ch="Datawise Academy",no="Academy",u=f"academy/episodes/{s}/"))
    return L
def mix(i,j,opts,a):
    """The options in a fixed but mixed order, so that the right answer has no favourite place."""
    o=list(range(len(opts))); random.Random(hashlib.md5(f"{i}/{j}/dw".encode()).hexdigest()).shuffle(o)
    return [opts[x] for x in o],o.index(a)
def check():
    import itertools as it,numpy as np,scipy.stats as st; bad=[]
    for l in lessons():
        i,n=l["id"],N[l["id"]]
        if not eval(n["chk"],dict(np=np,st=st,it=it)): bad.append(i+": a number is wrong")
        if [len(n[k]) for k,_ in KIND]!=[4,4,2,2]: bad.append(i+": number of questions")
        if not all(0<=q[2]<len(q[1]) and len(set(q[1]))==len(q[1])==4 for q in n["mcq"]): bad.append(i+": options")
    if len(N)!=len(lessons()): bad.append("notes and lessons do not match")
    return bad
