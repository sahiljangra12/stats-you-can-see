"""Compares the 49 books with Open Library: title, author, publisher and year of the edition. Writes data/books_checked.json.
'confirmed' needs all four. ISBNs are only copied from a matching catalogue record, never typed."""
import json,re,sys,pathlib,datetime,unicodedata,difflib
S=pathlib.Path(__file__).resolve().parents[1]; sys.path[:0]=[str(S/"content"),str(S/"automation")]
import books as BK,net
N=lambda s:re.sub(r"[^a-z0-9 ]"," ",unicodedata.normalize("NFD",s.lower().replace("ł","l")).encode("ascii","ignore").decode()).split()
def near(a,b): a,b=" ".join(N(a))," ".join(N(b)); return a.startswith(b) or b.startswith(a) or difflib.SequenceMatcher(None,a,b).ratio()>.82
PUB={"duxbury":["duxbury","thomson","brooks"],"springer":["springer"],"viking":["viking","allen lane","penguin"],"chapman":["chapman","crc","taylor","routledge"],"routledge":["routledge","taylor"],"o":["o reilly","reilly"],"wiley":["wiley"],"pearson":["pearson","prentice"],"mit":["mit press","m i t"],"w":["norton"],"university":["chicago"]}
def pub_ok(p,L):
    w=N(p); K=PUB.get(w[0]) or [" ".join(w)]; return any(any(k in " ".join(N(x)) for k in K) or near(p,x) for x in L)
def year(s): m=re.search(r"(18|19|20)\d\d",s or ""); return int(m[0]) if m else 0
def one(b):
    main=b["t"].split(":")[0].strip("“”"); last=N(b["a"][0])[-1]; r=net.get("https://openlibrary.org/search.json",dict(title=main,author=b["a"][0].split()[-1],fields="key,title,author_name",limit=5))
    if r is None: return dict(status="no answer")
    W=[d for d in r.get("docs",[]) if near(main,d["title"]) and any(last in N(a) for a in d.get("author_name",[]))]
    if not W: return dict(status="not found")
    best=None
    for d in W[:3]:
        ed=net.get(f'https://openlibrary.org{d["key"]}/editions.json',dict(limit=200))
        for x in (ed or {}).get("entries",[]):
            y=year(x.get("publish_date")); p=pub_ok(b["pub"],x.get("publishers",[])); g=abs(y-b["y"])
            if p and y and g<=1 and near(main,x.get("title","")):
                isb=x.get("isbn_13",[])+x.get("isbn_10",[]); s=(g,not isb)
                if best is None or s<best[0]: best=(s,dict(status="confirmed",source="Open Library",record="https://openlibrary.org"+x["key"],year=y,publisher=x["publishers"][0],isbn=[re.sub(r"\D","",i) if len(i)>10 else i for i in x.get("isbn_13",[])][:2],date=datetime.date.today().isoformat()))
    return best[1] if best else dict(status="title and author found, edition not")
def run(only=None):
    f=S/"data/books_checked.json"; C=json.loads(f.read_text()) if f.exists() else {}
    for b in BK.BOOKS:
        if C.get(str(b["n"]),{}).get("status")=="confirmed" and not only=="all": continue
        try: r=one(b)
        except net.Stop: print("limit reached"); break
        if r["status"]=="no answer" and str(b["n"]) in C: continue
        C[str(b["n"])]=r; print(b["n"],b["t"][:50],"|",r["status"],r.get("year",""),r.get("isbn",""))
    f.write_text(json.dumps(dict(sorted(C.items(),key=lambda x:int(x[0]))),ensure_ascii=False,indent=1)+"\n"); return C
if __name__=="__main__": C=run(sys.argv[1] if len(sys.argv)>1 else None); print(sum(v["status"]=="confirmed" for v in C.values()),"of",len(BK.BOOKS),"confirmed")
