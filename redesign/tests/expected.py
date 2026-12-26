"""Known answers from SciPy, statsmodels and scikit-learn. Writes expected.json for stats.test.mjs"""
import json,numpy as np,pathlib
from scipy import stats as s
from sklearn.metrics import roc_auc_score
r=np.random.default_rng(3); a=r.normal(10,2,17).round(3); b=r.normal(11.2,3.4,23).round(3); c=r.normal(9,2.5,12).round(3); x=np.arange(1,21.); y=(3+.7*x+r.normal(0,2,20)).round(3); tie=[1,2,2,3,3,3,7,1]; tie2=[4,4,1,2,9,9,3,3]
E={"in":dict(a=a.tolist(),b=b.tolist(),c=c.tolist(),x=x.tolist(),y=y.tolist(),tie=tie,tie2=tie2)}; T={}
T["mean"]=a.mean(); T["median"]=np.median(a); T["sd"]=a.std(ddof=1); T["sd0"]=a.std(); T["q1"]=np.quantile(a,.25); T["iqr"]=s.iqr(a)
T["normCdf"]=[float(s.norm.cdf(z)) for z in(-6,-3,-1.96,0,.5,1,2.5758,5)]; T["normInv"]=[float(s.norm.ppf(p)) for p in(.001,.025,.5,.8,.975,.9999)]
T["tCdf"]=[float(s.t.cdf(t,v)) for t,v in((2,3),(-1.3,10),(4.4,200),(0,5),(12,2))]; T["tInv"]=[float(s.t.ppf(p,v)) for p,v in((.975,1),(.975,9),(.995,30),(.6,4))]
T["chi2Sf"]=[float(s.chi2.sf(q,k)) for q,k in((3.84,1),(10,4),(.5,2),(60,30))]; T["fSf"]=[float(s.f.sf(f,p,q)) for f,p,q in((3.1,2,20),(1,5,100),(9.5,1,8))]
T["binom"]=[float(s.binom.pmf(k,n,p)) for k,n,p in((3,10,.5),(0,20,.1),(60,100,.55),(5,5,1.))]; T["pois"]=[float(s.poisson.pmf(k,l)) for k,l in((0,.7),(3,2.2),(40,35))]
L=s.linregress(x,y); T["lin"]=[L.slope,L.intercept,L.rvalue,L.stderr,L.pvalue]; T["spear"]=s.spearmanr(tie,tie2)[0]
w=s.ttest_ind(a,b,equal_var=False); ci=w.confidence_interval(); T["welch"]=[w.statistic,w.df,w.pvalue,ci.low,ci.high]; p=s.ttest_ind(a,b); T["pooled"]=[p.statistic,p.pvalue]
o=s.ttest_1samp(a,9.5); ci=o.confidence_interval(); T["one"]=[o.statistic,o.pvalue,ci.low,ci.high]; A=s.f_oneway(a,b,c); T["anova"]=[A.statistic,A.pvalue]
C=s.chi2_contingency([[20,30,14],[35,15,22]],correction=False); T["chi2"]=[C.statistic,C.dof,C.pvalue]
from statsmodels.stats.power import NormalIndPower; T["power"]=[float(NormalIndPower().power(d,n,al)) for d,n,al in((.5,64,.05),(.2,100,.01),(0.,30,.05),(1,10,.05))]
T["poly"]=[float(np.polyval(np.polyfit(x,y,d),7.5)) for d in(1,3,7,11)]; T["auc"]=roc_auc_score([1,1,1,0,0,0,0],[.9,.4,.4,.4,.3,.8,.1])
from statsmodels.stats.proportion import proportion_confint; T["wilson"]=[float(v) for v in proportion_confint(7,20,method="wilson")]
from statsmodels.stats.proportion import proportions_ztest; z=proportions_ztest([235,157],[2435,2435]); T["prop"]=[float(z[0]),float(z[1])]
E["out"]=T; pathlib.Path(__file__).with_name("expected.json").write_text(json.dumps(E,default=float))
