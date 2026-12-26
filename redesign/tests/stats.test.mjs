import fs from "fs";import * as S from "../../sl/js/stats.js";
const E=JSON.parse(fs.readFileSync(new URL("expected.json",import.meta.url))),I=E.in,T=E.out;let n=0,bad=0;
const eq=(name,got,want,tol=1e-7)=>{got=[got].flat();want=[want].flat();got.forEach((g,i)=>{n++;const w=want[i];if(!(Math.abs(g-w)<=tol*Math.max(1,Math.abs(w)))){bad++;console.log("FAIL",name,i,g,w);}});};
eq("mean",S.mean(I.a),T.mean);eq("median",S.median(I.a),T.median);eq("sd",S.sd(I.a),T.sd);eq("sd0",S.sd(I.a,0),T.sd0);eq("q1",S.quantile(I.a,.25),T.q1);eq("iqr",S.iqr(I.a),T.iqr);
eq("normCdf",[-6,-3,-1.96,0,.5,1,2.5758,5].map(z=>S.normCdf(z)),T.normCdf,1e-12);eq("normInv",[.001,.025,.5,.8,.975,.9999].map(S.normInv),T.normInv);
eq("tCdf",[[2,3],[-1.3,10],[4.4,200],[0,5],[12,2]].map(a=>S.tCdf(...a)),T.tCdf);eq("tInv",[[.975,1],[.975,9],[.995,30],[.6,4]].map(a=>S.tInv(...a)),T.tInv);
eq("chi2Sf",[[3.84,1],[10,4],[.5,2],[60,30]].map(a=>S.chi2Sf(...a)),T.chi2Sf);eq("fSf",[[3.1,2,20],[1,5,100],[9.5,1,8]].map(a=>S.fSf(...a)),T.fSf);
eq("binom",[[3,10,.5],[0,20,.1],[60,100,.55],[5,5,1]].map(a=>S.binomPmf(...a)),T.binom);eq("pois",[[0,.7],[3,2.2],[40,35]].map(a=>S.poisPmf(...a)),T.pois);
const l=S.linreg(I.x,I.y);eq("lin",[l.b,l.a,l.r,l.se,l.p],T.lin);eq("spearman",S.spearman(I.tie,I.tie2),T.spear);
const w=S.welch(I.a,I.b);eq("welch",[w.t,w.df,w.p,w.lo,w.hi],T.welch);const p=S.pooled(I.a,I.b);eq("pooled",[p.t,p.p],T.pooled);const o=S.oneSample(I.a,9.5);eq("one",[o.t,o.p,o.lo,o.hi],T.one);
const A=S.anova([I.a,I.b,I.c]);eq("anova",[A.f,A.p],T.anova);const c=S.chi2([[20,30,14],[35,15,22]]);eq("chi2",[c.x,c.df,c.p],T.chi2);
eq("power",[[.5,64,.05],[.2,100,.01],[0,30,.05],[1,10,.05]].map(a=>S.power2(...a)),T.power,1e-6);eq("poly",[1,3,7,11].map(d=>S.polyfit(I.x,I.y,d)(7.5)),T.poly,1e-6);
eq("auc",S.auc([.9,.4,.4],[.4,.3,.8,.1]),T.auc);eq("wilson",S.wilson(7,20),T.wilson,1e-6);const q=S.propDiff(235,2435,157,2435);eq("prop",[q.z,q.p],T.prop);
eq("bayes",S.bayes(.01,.9,.91).ppv,.009/(.009+.99*.09));eq("choose",[S.choose(5,2),S.choose(52,5)],[10,2598960]);
/* edge cases */
eq("one value median",S.median([4]),4);n++;if(!Number.isNaN(S.mean([]))||!Number.isNaN(S.sd([3]))){bad++;console.log("FAIL edge");}
const r1=S.rng(7),r2=S.rng(7);eq("seed repeats",[r1(),r1.normal()],[r2(),r2.normal()]);const r=S.rng(1),z=Array.from({length:200000},()=>r.normal());eq("normal mean",S.mean(z),0,.01);eq("normal sd",S.sd(z),1,.01);
console.log(`${n-bad} of ${n} calculations correct`);process.exit(bad?1:0);
