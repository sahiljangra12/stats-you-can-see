"""Makes the data files of the second nine lessons from open sources. Run once:  python3 academy-src/prepare_data.py FOLDER
FOLDER holds the downloads named below. The results lie in data/academy/ and are what the lessons read."""
import sys,re,zipfile,pathlib,collections,numpy as np,pandas as pd
F=pathlib.Path(sys.argv[1]); O=pathlib.Path(__file__).resolve().parents[1]/"data/academy"
# https://vincentarelbundock.github.io/Rdatasets  causaldata/organ_donations, DAAG/spam7, openintro/census
d=pd.read_csv(F/"organ.csv"); d.rename(columns=dict(State="state",Rate="signed_up",Quarter_Num="n"))[["state","n","signed_up"]].rename(columns=dict(n="quarter")).to_csv(O/"donors.csv",index=False)
s=pd.read_csv(F/"spam.csv"); s=s.rename(columns={"crl.tot":"capitals","bang":"exclamation"}); s["spam"]=(s.yesno=="y").astype(int); s[["capitals","dollar","exclamation","money","n000","make","spam"]].to_csv(O/"mails.csv",index=False)
c=pd.read_csv(F/"census.csv").rename(columns=dict(state_fips_code="state",marital_status="status")); c["status"]=c.status.str.lower().str.replace("/"," or "); c[["state","age","sex","status"]].to_csv(O/"census.csv",index=False)
# https://github.com/datasets/global-temp (GISTEMP, HadCRUT5) and https://github.com/chrisroadmap/ar6 (forcing of the IPCC report of 2021)
t=pd.read_csv(F/"temp.csv").query("Source=='GISTEMP'").set_index("Year").Mean; e=pd.read_csv(F/"erf.csv").set_index("year"); t=t-t.loc[1880:1909].mean()
k=pd.DataFrame(dict(temperature=t.round(3),co2=e.co2.round(3),other_gases=(e.nonco2_wmghg+e.o3+e.h2o_stratospheric).round(3),particles=e.aerosol.round(3),human=e.total_anthropogenic.round(3),volcanoes=e.volcanic.round(3),sun=e.solar.round(3))).loc[1880:2019]; k.index.name="year"; k.to_csv(O/"climate.csv")
# https://github.com/nltk/nltk_data gutenberg.zip: 18 books in the public domain
W=[]
with zipfile.ZipFile(F/"gut.zip") as z:
    for i in sorted(z.namelist()):
        if i.endswith(".txt"): W+=re.findall(r"[a-z]+",z.read(i).decode("latin1").lower().replace("'s",""))+["#"]*6
G=dict(family="mother father sister brother son daughter wife husband uncle aunt",ruler="king queen prince lord duke emperor",sea="whale ship boat captain sailor harpoon deck sea",time="morning evening night day noon hour week month year",food="bread wine meat water milk corn oil fruit butter",colour="red white black blue green yellow golden grey",animal="horse dog cat sheep ox lion goat bird fish cow",feeling="happy angry glad sad sorry pleased afraid miserable",building="house room door window kitchen church garden street",land="river hill mountain valley shore",money="money gold silver pounds shillings",body="hand head eyes foot arm heart face ear",other="bank walk run went came stood sat")
c=collections.Counter(W); V=[w for w,_ in c.most_common(602) if w!="#"][:600]; T=[(w,g) for g,l in G.items() for w in l.split()]; iv={w:i for i,w in enumerate(V)}; it={w:i for i,(w,_) in enumerate(T)}
M=np.zeros((len(T),600),int)
for i,w in enumerate(W):
    if w in it:
        for j in list(range(max(0,i-4),i))+list(range(i+1,min(len(W),i+5))):
            q=iv.get(W[j]); 
            if q is not None: M[it[w],q]+=1
b=pd.DataFrame(M,columns=V); b.insert(0,"group_",[g for _,g in T]); b.insert(0,"word_",[w for w,_ in T]); total=pd.DataFrame([["ALL","all",*[c[v]*8 for v in V]]],columns=b.columns); pd.concat([b,total]).to_csv(O/"words.csv",index=False)
print(len(W)-6*18,"words"); [print(p.name,p.stat().st_size) for p in O.glob("*.csv")]
