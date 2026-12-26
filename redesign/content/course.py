"""Facts about the 29 original episodes for the new pages. Titles and descriptions are read from tools/tracks.py, never typed again here."""
import sys,re,pathlib,subprocess,html
R=pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"tools"))
import tracks as T, lesson as LS
import lessons_a,lessons_b,lessons_c,lessons_d,lessons_e,lessons_f,lessons_g,lessons_h
L=sum((m.L for m in(lessons_a,lessons_b,lessons_c,lessons_d,lessons_e,lessons_f,lessons_g,lessons_h)),[]); FILM={1:"Who did you ask?",**{l["n"]:l["film"][0] for l in L}}
LEVEL={1:1,2:1,3:1,4:1,5:1,6:2,7:1,8:2,9:1,10:1,11:2,12:2,13:2,14:2,15:2,16:2,17:2,18:3,19:3,20:1,21:2,22:3,23:2,24:2,25:3,26:3,27:2,28:3,29:3}
KEY={1:"sampling bias random sample survey poll population parameter statistic",2:"average outlier centre center typical value income",3:"spread standard deviation variance range control chart six sigma",4:"skewness outlier boxplot iqr quartile percentile",5:"chance independence gambler's fallacy event birthday",6:"bayes theorem prior posterior conditional probability false positive test",7:"expected value lottery insurance risk payoff average",8:"binomial poisson counts distribution rare events",9:"normal distribution gaussian bell curve z-score standardise",10:"law of large numbers convergence luck coin",11:"central limit theorem clt sampling distribution",12:"standard error confidence interval margin of error uncertainty",13:"sample size t distribution small samples rule of 30",14:"bootstrap resampling",15:"p-value significance null hypothesis permutation test",16:"t-test a/b test experiment randomised controlled trial anova",17:"type i error type ii error power sample size false negative",18:"maximum likelihood mle estimation",19:"bayesian beta posterior credible interval updating",20:"correlation causation confounder confounding",21:"regression line least squares slope intercept r squared",22:"multiple regression control simpson's paradox adjusted",23:"residual plot diagnostics heteroscedasticity influence",24:"overfitting cross-validation train test bias variance",25:"regularisation ridge lasso shrinkage many variables",26:"logistic regression odds ratio binary yes no classification",27:"precision recall roc auc threshold accuracy confusion matrix",28:"poisson regression glm rate offset overdispersion count model",29:"neural network deep learning perceptron backpropagation machine learning ai"}
GOAL={"scratch":"Learn statistics from scratch","analyst":"Become a data analyst","scientist":"Become a data scientist","academic":"Conduct academic research","papers":"Understand published research","reason":"Improve statistical reasoning","code":"Learn programming","exam":"Prepare for university examinations"}
FOR={"scratch":[1,2,3,4,5,9,10,11,12,20,21],"analyst":[1,2,3,4,9,12,15,16,20,21,22,23,24],"scientist":[2,3,9,11,14,16,20,21,22,23,24,25,26,27,28,29],"academic":[1,3,9,11,12,13,14,15,16,17,18,20,21,22,23,26,28],"papers":[1,12,13,15,16,17,20,21,22,26],"reason":[1,2,4,5,6,7,10,15,19,20,24],"code":[1,2,3,8,14,21,24,27,29],"exam":[3,5,6,7,8,9,10,11,12,13,15,16,17,18,21,22]}
TOOLS={1:["sampling"],2:["mean-median"],3:["spread"],4:["outliers"],5:["probability","coins-dice"],6:["bayes"],7:["coins-dice"],8:["coins-dice"],9:["normal"],10:["coins-dice"],11:["central-limit"],12:["confidence"],13:["confidence","central-limit"],14:["bootstrap"],15:["p-value","hypothesis-test"],16:["hypothesis-test"],17:["power"],18:["normal"],19:["bayes"],20:["correlation"],21:["regression"],22:["regression"],23:["residuals"],24:["overfitting"],25:["overfitting"],26:["classification"],27:["classification"],28:["coins-dice"],29:["overfitting"]}
def build():
    O=[];k=0;C=[]
    for i,(ch,eps) in enumerate(T.EPISODES):
        C.append(dict(n=i+1,name=ch,eps=list(range(k+1,k+1+len(eps)))))
        for t,d in eps:
            k+=1; s=re.sub(r"<[^>]+>"," ",(R/f"episodes/{k}/index.html").read_text()); s=s[:s.find("Back to episode")] if "Back to episode" in s else s
            on=sorted({int(x) for x in re.findall(r"Episode (\d+)",s) if int(x)<k})   # episodes this lesson itself refers to
            sec=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(R/f"assets/video/episode-{k}.mp4")]))
            O.append(dict(n=k,t=html.unescape(t),d=html.unescape(d),ch=i+1,lv=LEVEL[k],film=FILM[k],sec=round(sec),on=on,key=KEY[k],goals=[g for g,v in FOR.items() if k in v],tools=TOOLS[k]))
    return C,O
if __name__=="__main__":
    C,O=build(); [print(o["n"],o["t"],o["sec"],o["on"]) for o in O]
