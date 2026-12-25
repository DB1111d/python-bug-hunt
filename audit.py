import json,collections,re
D=[json.load(open(f"site/days/{i:03}.json")) for i in range(1,366)];A=[p for d in D for q in d for p in q]
print("puzzles",len(A),"unique code",len({"\n".join(p["code"]) for p in A}),"day 1 unchanged",D[0]==json.load(open("days_v1/001.json")))
bad=[p for p in A if len(p["reasons"])!=4 or len(set(p["reasons"]))!=4 or p["nope"][p["answer"]] or not all(p["nope"][i] for i in range(4) if i!=p["answer"]) or (p["want"]==p["got"] and not p["err"]) or any(bool(f)==(i==p["line"]-1) for i,f in enumerate(p["fine"]))]
print("malformed",len(bad),"| error lines that differ from the bad line:",collections.Counter(p["t"] for p in A if p.get("err") and p.get("errline") not in(None,p["line"])))
rep=same=0
for q in range(10):
    use=[[p.get("t") for p in d[q]] for d in D[1:]];same+=sum(len(set(u))<3 for u in use);rep+=sum(bool(set(use[i])&(set(use[i-1])|(set(use[i-2]) if i>1 else set()))) for i in range(1,len(use)))
    c=collections.Counter(t for u in use for t in u);print("Q",q+1,"templates",len(c),"used",min(c.values()),"to",max(c.values()),"times")
print("same template twice in one question:",same,"| template back within 2 days:",rep)
print("longest line",max(len(l) for p in A for l in p["code"]),"goal",max(len(p["goal"]) for p in A),"| odd wording:",[p["goal"] for p in A if re.search(r"\b(points|lives|coins|items|tickets) is\b|  |a order|a [aeiou]",p["goal"]) ][:6])
print({p["plain"].split(".")[0][:60] for p in A if "ouldn't make sense" not in p["plain"] and p["plain"]} and "ok")
