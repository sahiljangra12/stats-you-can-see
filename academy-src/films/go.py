import films15 as f,sys,time
mode=sys.argv[1]
for k in sys.argv[2:]:
    x=f.make(k); d=f.D/"out"/k if hasattr(f,"D") else None
    import pathlib; d=pathlib.Path("out").resolve()/k; d.mkdir(parents=True,exist_ok=True)
    for i,c in enumerate(x.SC):
        p=d/f"{i:02d}-{c.n}.mp4"
        if p.exists() or (mode=="charts" and c.pl): continue
        t=time.time(); x.pipe(p,round(c.d*24),lambda j,i=i:x.frame(i,j)); print(k,c.n,round(c.d,1),round(time.time()-t),flush=True)
    if mode=="all": x.render(only=[])
