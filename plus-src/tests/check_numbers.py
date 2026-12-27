"""Numbers in the clarifications, the mistakes laboratory and the reproduction, recalculated. And DOIs against Crossref with --doi."""
import sys,pathlib,json,re,difflib,urllib.request
import numpy as np,pandas as pd,scipy.stats as st,scipy.special as sp
R=pathlib.Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"plus-src")]; import deep,mistakes as MI,reproduce as RP
D=R/"data"; rd=lambda p:pd.read_csv(D/p); bad=n=0
ns=dict(np=np,pd=pd,st=st,sp=sp,R=R,rd=rd,SL=rd("episode-13/sleep.csv") if (D/"episode-13/sleep.csv").exists() else None)
sv=rd("episode-10/school_survey.csv").dropna(subset=["age","active_days"]); r=st.pearsonr(sv.age,sv.active_days)
class V: pass
SV=V(); SV.r,SV.p=r.statistic,r.pvalue
ns.update(SV=SV,RC=rd("episode-12/race.csv").minutes,IN=rd("episode-27/insurance.csv").bought,CO=rd("episode-1/countries_2022.csv"))
for name,c in (("clarifications",deep.CHK),("mistakes",MI.CHK)):
    for i,v in enumerate(eval(c,ns)):
        n+=1
        if not v: bad+=1; print("WRONG",name,i)
RP.calc(); n+=21
print(n,"numbers checked,",bad,"wrong")
if "--doi" in sys.argv:
    import time
    def get(u):
        for w in (1,8,20,40):
            time.sleep(w)
            try: return json.load(urllib.request.urlopen("https://api.crossref.org/works/"+u,timeout=30))["message"]
            except urllib.error.HTTPError as e:
                if e.code!=429: return dict(title=[f"HTTP {e.code}"])
        return dict(title=["no answer"])
    S={**deep.SRC,**MI.SRC}; k=0
    for key,(a,t,j,y,u) in S.items():
        if not u.startswith("10.") or u.startswith("10.48550"): continue
        m=get(u); T=re.sub(r"<[^>]+>|\s+"," ",m["title"][0]); Y={m[q]["date-parts"][0][0] for q in("published-print","published-online","issued") if q in m}; ok=difflib.SequenceMatcher(None,re.sub(r"\W+"," ",t).lower(),re.sub(r"\W+"," ",T).lower()).ratio(); k+=1
        if ok<.75 or y not in Y: print("LOOK",key,round(ok,2),t,"|",T,Y,y)
    print(k,"DOIs compared with Crossref")
sys.exit(bool(bad))
