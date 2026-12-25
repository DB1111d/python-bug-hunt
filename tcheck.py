import collections,sys
from year import *
R.seed(7);tot=0
for q in TPL:
    for t in TPL[q]:
        c=collections.Counter();ks=set();sh=set();ex=None
        try:
            for _ in range(150):
                p,w=build(t);c[w]+=1
                if p: ks.add(key(p));sh.add(shape(p));ex=ex or p
            if ex: ex=finish(ex);ex["_"]=ex["err"] and ex["errline"]!=ex["line"]
        except Exception as e: print("CRASH",t[0],type(e).__name__,str(e)[:300]);continue
        bad={k:v for k,v in c.items() if k and k!="skipped"}
        note="ERRLINE" if ex and ex["_"] else ""
        if len(ks)<25 or sum(bad.values())>30 or note: print(t[0],"unique",len(ks),"shapes",len(sh),bad,note,ex and ex["err"])
