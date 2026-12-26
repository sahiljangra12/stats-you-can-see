"""Editorial plan: 145 short pieces, five for each episode, written from checked material only (recipes, clarifications, lesson facts). Output: docs/editorial/pieces.csv. Nothing is published by this script."""
import csv,json,pathlib,re,sys
R=pathlib.Path(__file__).resolve().parents[1]; sys.path[:0]=[str(R/"plus-src")]; import deep,mistakes as MI
M=json.loads((R/"integration/datawise-v1.json").read_text()); C={e["n"]:e for e in json.loads((R/"sl/json/course.json").read_text())["eps"]}; U="https://sahiljangra12.github.io/stats-you-can-see/"
T=lambda s:re.sub(r"\*\*|\$","",s).replace("\\",""); O=[]
for e in M["episodes"]:
    n=e["n"]; c=C[n]; k=deep.D[n]; fix=next((x for x in k if x[0]!="more"),k[0]); x=e["expected"]; mi=[m for m in MI.M if n in m["ep"]]
    def add(kind,fmt,title,hook,body,link,check): O.append(dict(id=f"E{n:02d}-{len([o for o in O if o['episode']==n])+1}",episode=n,lesson=c["t"],kind=kind,format=fmt,title=title,hook=hook,body=body,link=U+link,source=e["dataset"]["source"] if kind in("Data story","Guess first") else "; ".join(f"{deep.SRC[s][0]} ({deep.SRC[s][3]})" for s in fix[5]) if kind=="Look closer" else "Episode",check=check,status="draft, not published"))
    val="; ".join(f'{q["label"]}: {q["value"]:.{q["digits"]}f}' for q in x[:3])
    add("Film",  "vertical clip, 20 to 40 s",f'“{c["film"]}”',c["d"],f'Opening of the film of episode {n}, cut at a full sentence of the transcript. End with the question of the lesson.',f"episodes/{n}/","Clip shows complete sentences. Captions match the film.")
    add("Guess first","poll or carousel",e["question"],e["predict"]["q"]+" "+" / ".join(e["predict"]["options"]),f'Answer on the last picture: {e["predict"]["options"][e["predict"]["answer"]]}.',f"episodes/{n}/","Answer is the one in integration/datawise-v1.json.")
    add("Data story","chart with three lines of text",f'{e["dataset"]["name"]}: {e["dataset"]["rows"]:,} rows',e["question"],f'{val}. {e["method"]["limits"][0]}'+(" The data are simulated. Say so in the picture." if e["dataset"]["kind"]=="simulated" else ""),f"research/datasets/#episode-{n}-{e['dataset']['id']}","Numbers are the published results. Source and licence stand in the picture.")
    add("Look closer","text post",T(fix[1]),T(fix[2]) if fix[2] else e["concept"],T(fix[3])[:420],f"about/corrections/#episode-{n}","Text says the same as the correction register.")
    if mi: m=mi[0]; add("Mistake","screen recording of the experiment",f'“{m["c"]}”',T(m["q"]),T(m["why"])[:300],f'mistakes/#{m["s"]}',"The recording shows the real experiment.")
    else: f=e["formulas"][0]; add("Formula","one picture, one sentence",e["concept"],"One formula in plain words",f'{f["words"][0].upper()+f["words"][1:]}.  Formula: {f["tex"]}',f"episodes/{n}/#formula","Formula is set in LaTeX and equals the lesson.")
assert len(O)==145 and len({o["id"] for o in O})==145
with open(R/"docs/editorial/pieces.csv","w",newline="",encoding="utf-8") as f: w=csv.DictWriter(f,O[0].keys()); w.writeheader(); w.writerows(O)
print(len(O),"pieces,",{k:sum(o["kind"]==k for o in O) for k in dict.fromkeys(o["kind"] for o in O)})
