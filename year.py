"""Builds the calendar. Rules:
 - each question's 3 chances come from 3 different templates, none of which that question used in the last 2 days
 - used.json lists every puzzle ever scheduled; a puzzle on it is never made again
 - the same puzzle with only its numbers changed waits 30 days where it can, else 14, else 7
Run `python year.py 365` to have 365 days in total. Days already in site/days are never touched."""
import sys,os,json,re,random,hashlib,signal,functools
import gen,more
from gen import R,fine,quick,real,plain as plain0
from concurrent.futures import ThreadPoolExecutor
TPL={}
for q,(f,k) in enumerate(gen.OLD,1):
    TPL[q]=[(f"{q}.{i+1}",f,i) for i in range(k)]+[(f"{q}.{k+j+1}",g,None) for j,g in enumerate(more.NEW[q])]
def plain(e,ln):
    if "unexpected indent" in e: return f"Python stopped before running anything. Line {ln} is pushed in when it shouldn't be."
    if "unindent does not match" in e: return f"Python stopped before running anything. Line {ln} doesn't line up with the lines around it."
    if "was never closed" in e: return f"Python stopped before running anything. A parenthesis on line {ln} is opened but never closed."
    if e.startswith("KeyError"): return f"Python stopped at line {ln}. It looked for a label that isn't in the dictionary."
    return plain0(e,ln)
class Slow(Exception): pass
def _t(*a): raise Slow()
signal.signal(signal.SIGALRM,_t)
def run(lines):
    signal.setitimer(signal.ITIMER_REAL,.5)
    try: return quick(lines)
    except Slow: return "",True
    finally: signal.setitimer(signal.ITIMER_REAL,0)
key=lambda p:hashlib.sha1("\n".join(p["code"]).encode()).hexdigest()[:14]
shape=lambda p:hashlib.sha1(re.sub(r"\d+","#","\n".join(p["code"])).encode()).hexdigest()[:14]
def build(t):
    """one checked puzzle from a template, or the reason it was refused"""
    tid,f,k=t;gen.FORCE=k
    try: p=f()
    finally: gen.FORCE=None
    if not p: return None,"skipped"
    L=p["code"];F=L[:];F[p["line"]-1]=p["fix"];g,ge=run(F);b,be=run(L)
    if ge or not g.strip(): return None,"fix fails"
    if not be and b==g: return None,"bug invisible"
    if len(set(p["reasons"]))<4: return None,"repeated choice"
    if any(re.fullmatch(r"(.+) should be (.+)",x) and re.fullmatch(r"(.+) should be (.+)",x)[1]==re.fullmatch(r"(.+) should be (.+)",x)[2] for x in p["reasons"]): return None,"a choice that changes nothing"
    if any(a==L[p["line"]-1] for a in p["alts"]): return None,"a choice that changes nothing"
    for r,a in zip(p["reasons"][1:],p["alts"]):
        if a is None: continue
        A=L[:];A[p["line"]-1]=a;o,x=run(A)
        if not x and o==g: return None,"a wrong choice also fixes it: "+r
    p["F"]=F;p["t"]=tid;return p,None
def finish(p):
    (bo,be,bl),(go,ge,_)=real(p["code"]),real(p["F"])
    assert not ge and go.strip() and (bo,be)!=(go,""),p
    o=[0,1,2,3];random.Random(key(p)).shuffle(o)
    p.update(want=go,got=bo,err=be,plain=plain(be,bl) if be else "",errline=bl,fine=["" if i==p["line"]-1 else fine(p,i) for i in range(len(p["code"]))],answer=o.index(0),reasons=[p["reasons"][i] for i in o],nope=[p["nope"][i] for i in o])
    del p["alts"],p["F"];return p
def main(total):
    os.makedirs("site/days",exist_ok=True)
    led=json.load(open("used.json")) if os.path.exists("used.json") else {"puzzles":{},"shapes":{},"templates":{}}
    if not led["puzzles"]: # days published before the used list existed
        for i,f in enumerate(sorted(os.listdir("site/days")),1):
            for q,t in enumerate(json.load(open("site/days/"+f)),1):
                for c,p in enumerate(t,1): led["puzzles"][key(p)]=f"{i}-{q}-{c}";led["shapes"][shape(p)]=i
    done=len(os.listdir("site/days"));new=[];gaps={}
    for d in range(done+1,total+1):
        R.seed(f"bughunt-{d}");day=[]
        for q in range(1,11):
            rest={t for e in(d-1,d-2) for t in led["templates"].get(f"{e}-{q}",[])}
            pool=[t for t in TPL[q] if t[0] not in rest];R.shuffle(pool);trio=[]
            for gap in(30,14,7,0):
                for t in pool:
                    if len(trio)==3: break
                    if any(t[0]==x["t"] for x in trio): continue
                    for attempt in range(60):
                        p,why=build(t)
                        if not p or key(p) in led["puzzles"]: continue
                        if d-led["shapes"].get(shape(p),-99)<gap: continue
                        if any(p["goal"]==x["goal"] for x in trio): continue
                        trio.append(p);led["puzzles"][key(p)]=f"{d}-{q}-{len(trio)}";led["shapes"][shape(p)]=d;gaps[gap]=gaps.get(gap,0)+1;break
            assert len(trio)==3,(d,q,len(trio),len(pool))
            led["templates"][f"{d}-{q}"]=[p["t"] for p in trio];day.append(trio)
        new.append((d,day))
    allp=[p for _,D in new for t in D for p in t]
    with ThreadPoolExecutor(4) as ex: list(ex.map(finish,allp))
    for d,D in new: open(f"site/days/{d:03}.json","w").write("[\n"+",\n".join(json.dumps(t,ensure_ascii=False) for t in D)+"\n]\n")
    json.dump(led,open("used.json","w"));print("added",len(new),"days,",len(allp),"puzzles; same-story gap",gaps,"; used list holds",len(led["puzzles"]))
if __name__=="__main__": main(int(sys.argv[1]))
