"""Polite requests with a hard limit. What comes back is data. It is never executed."""
import json,time,urllib.request,urllib.parse,urllib.error
LIMIT=dict(requests=140,seconds=900); used=dict(requests=0,failed=0); T0=time.time(); UA="DatawiseAcademy/1.0 (+https://github.com/sahiljangra12/stats-you-can-see)"
class Stop(Exception): pass
def get(url,params=None,as_json=True,tries=3,pause=1.0,timeout=25):
    if params: url+="?"+urllib.parse.urlencode(params)
    for k in range(tries):
        if used["requests"]>=LIMIT["requests"] or time.time()-T0>LIMIT["seconds"]: raise Stop("limit reached")
        used["requests"]+=1
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/json" if as_json else "*/*"}),timeout=timeout) as r: b=r.read(4_000_000); time.sleep(pause); return json.loads(b) if as_json else b.decode("utf-8","replace")
        except (urllib.error.URLError,TimeoutError,ValueError,OSError) as e:
            err=e; code=getattr(e,"code",0)
            if code in (400,401,403,404,410): break
            time.sleep(pause*(3**k))
    used["failed"]+=1; return None
def status(url,timeout=25):
    if used["requests"]>=LIMIT["requests"]: raise Stop("limit reached")
    used["requests"]+=1
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 "+UA}),timeout=timeout) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return 0
