"""The daily job. It finds, checks and reports. It does not write lessons and publishes nothing.
  1 health: the original site is untouched, the Academy is valid
  2 discovery: new papers for the topics of the curriculum, as a reading list for people (data/reading_list.json)
  3 references: registered papers still exist, carry the right title and are not retracted
  4 coverage: what is missing, and which lesson would help most learners next
  5 report: reports/latest.md. The exit code is 1 if the health check fails
Options: --no-net   --links (also visits every outside address)"""
import json,re,sys,pathlib,datetime,subprocess,difflib,xml.etree.ElementTree as ET
S=pathlib.Path(__file__).resolve().parents[1]; R=S.parent; sys.path[:0]=[str(S),str(S/"content"),str(S/"automation")]
import curriculum as CU,papers as PA,net
LIM=json.loads((S/"automation/limits.json").read_text()); net.LIMIT.update(LIM["network"]); D=datetime.date.today(); NET="--no-net" not in sys.argv; out=[]; say=out.append
def run(*a): r=subprocess.run([sys.executable,*a],cwd=R,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
def health():
    p=run("academy-src/preserve.py"); v=run("academy-src/validate.py"); say("## Health\n"); say(f"- Original Datawise: {'untouched' if p[0]==0 else 'PROBLEM'}. {p[1].splitlines()[0]}"); say(f"- Academy content: {'valid' if v[0]==0 else 'PROBLEM'}. {v[1].splitlines()[-1]}"); 
    if p[0] or v[0]: say("\n```\n"+"\n".join((p[1]+"\n"+v[1]).splitlines()[:40])+"\n```")
    return p[0]==0 and v[0]==0
clean=lambda s:re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",s or "")).strip()[:300]
def discover():
    """Rotates through the episodes, so that every topic comes up again. Titles and addresses only."""
    f=S/"data/reading_list.json"; L=json.loads(f.read_text()) if f.exists() else []; seen={x["id"] for x in L}|{p.get("doi") or p.get("arxiv") for p in PA.P.values()}; new=[]; E=CU.EPISODES; since=(D-datetime.timedelta(days=45)).isoformat()
    for j in range(LIM["discovery"]["topics_a_day"]):
        e=E[(D.toordinal()*LIM["discovery"]["topics_a_day"]+j)%len(E)]; t=e["topics"][D.toordinal()%len(e["topics"])]; q=re.sub(r"[^\w\s-]"," ",t)
        r=net.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",dict(query=f'TITLE:"{q}" AND TITLE:(tutorial OR introduction OR guide OR primer OR methods OR methodological OR pitfalls OR reporting OR reproducibility OR tips) AND OPEN_ACCESS:y AND SRC:MED AND FIRST_PDATE:[{since} TO {D}]',format="json",pageSize=4,sort="P_PDATE_D desc")) or {}
        for x in r.get("resultList",{}).get("result",[]):
            if x.get("doi"): new.append(dict(id=x["doi"],t=clean(x.get("title")),a=clean(x.get("authorString"))[:120],v=clean(x.get("journalTitle")),d=x.get("firstPublicationDate"),src="Europe PMC",kind="journal",topic=t,ep=e["id"]))
        a=net.get("https://export.arxiv.org/api/query",dict(search_query=f'ti:"{q}"',sortBy="submittedDate",sortOrder="descending",max_results=3),as_json=False,pause=3)
        if a:
            try:
                for x in ET.fromstring(a).iter("{http://www.w3.org/2005/Atom}entry"):
                    g=lambda k:x.findtext("{http://www.w3.org/2005/Atom}"+k) or ""; i=g("id").rsplit("/",1)[-1].split("v")[0]
                    if g("published")[:10]>=since: new.append(dict(id=i,t=clean(g("title")),a=", ".join(clean(n.text) for n in x.iter("{http://www.w3.org/2005/Atom}name"))[:120],v="arXiv",d=g("published")[:10],src="arXiv",kind="preprint, not peer reviewed",topic=t,ep=e["id"]))
            except ET.ParseError: pass
    add=[]
    for x in new:
        if x["id"] in seen or not x["t"] or re.match(r"(retract|correction|erratum)",x["t"],re.I): continue
        seen.add(x["id"]); x["found"]=D.isoformat(); x["state"]="unread"; add.append(x)
    add=add[:LIM["discovery"]["papers_a_day"]]; keep=[x for x in L if x["state"]!="unread"]+[x for x in L if x["state"]=="unread"][-(LIM["discovery"]["list_length"]-len(add)):]
    if add: f.write_text(json.dumps(keep+add,ensure_ascii=False,indent=1)+"\n")
    say("\n## Reading list\n"); say(f"{len(add)} new, {len(keep)+len(add)} altogether. Nobody has read or judged them. They are not shown on the site."); [say(f"- {x['t']} ({x['v']}, {x['d']}, {x['kind']}). Topic: {x['topic']}. `{x['id']}`") for x in add]; return add
def references():
    say("\n## Registered papers\n"); bad=[]; no=0
    for k,p in PA.P.items():
        if not p.get("doi"): continue
        r=net.get("https://api.crossref.org/works/"+p["doi"],pause=1)
        if not r: no+=1; continue
        m=r["message"]; t=clean((m.get("title") or [""])[0]); u=[x.get("type") for x in m.get("updated-by",[])]
        if difflib.SequenceMatcher(None,t.lower(),p["t"].lower()).ratio()<.8: bad.append(f"{k}: Crossref has the title “{t}”")
        if any("retract" in (x or "") or "concern" in (x or "") for x in u): bad.append(f"{k}: notice of type {u}")
    n=sum(bool(p.get("doi")) for p in PA.P.values()); say(f"{n-no-len(bad)} of {n} confirmed with Crossref"+(f", {no} without an answer today" if no else "")+"."); [say("- LOOK AT "+b) for b in bad]; return bad
def links():
    L=json.loads((S/"reports/external_links.json").read_text()); L=[u for u in L if "github.com/sahiljangra12" not in u and "sahiljangra12.github.io" not in u]; dead=[]; hid=0
    for u in L:
        s=net.status(u)
        if s in (404,410): dead.append((s,u))
        elif s==0 or s>=400: hid+=1
    say("\n## Outside addresses\n"); say(f"{len(L)-len(dead)-hid} of {len(L)} answered, {hid} refused robots or were slow, {len(dead)} are gone."); [say(f"- {s}: {u}") for s,u in dead]; return dead
def coverage():
    E={e["id"]:e for e in CU.EPISODES}; done={i for i,e in E.items() if e["status"]=="lesson"}; use=lambda i:sum(i in w["eps"] for w in CU.PATHWAYS); lead=lambda i:sum(i in e["pre"] for e in E.values())
    P=sorted((i for i in E if i not in done),key=lambda i:-(2*use(i)+lead(i)+3*any(i in E[d]["pre"] for d in done))); say("\n## Coverage\n"); say(f"{len(done)} of {len(E)} lessons are ready. {sum(len(E[i]['topics']) for i in done)} of {sum(len(e['topics']) for e in E.values())} topics are taught."); say("\nThe next lessons that would help most learners:\n"); [say(f"{k+1}. {E[i]['t']} (`{i}`): in {use(i)} pathways, needed by {lead(i)} episodes") for k,i in enumerate(P[:5])]
def main():
    if LIM["paused"]: print("Paused by the owner in limits.json. Nothing was done."); (S/"reports/changed").write_text("no"); return 0
    say(f"# Daily report, {D}\n"); good=health(); act=False
    if NET:
        try:
            act=bool(discover()); act|=bool(references())
            if "--links" in sys.argv: act|=bool(links())
        except net.Stop: say("\nStopped early: the limit for requests was reached.")
    coverage(); say("\n## Use and cost\n"); say(f"{net.used['requests']} requests of {net.LIMIT['requests']} allowed, {net.used['failed']} without success. Cost: 0. No paid service and no AI model is used."); say("\n## Waiting for a person\n"); say("- Every finished lesson still needs a review by a second person.\n- Papers in the reading list need somebody who reads them.")
    t="\n".join(out)+"\n"; (S/"reports/latest.md").write_text(t); print(t); (S/"reports/changed").write_text("yes" if act else "no"); return 0 if good else 1
if __name__=="__main__": sys.exit(main())
