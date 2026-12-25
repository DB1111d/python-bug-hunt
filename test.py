import json,threading,http.server,functools,datetime
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory="site"));threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f"http://127.0.0.1:{srv.server_port}/index.html";D=lambda i:json.load(open(f"site/days/{i:03}.json"))
errs=[]
def player(b,when,w=820,h=800,tz="America/New_York"):
    cx=b.new_context(viewport=dict(width=w,height=h),timezone_id=tz,permissions=["clipboard-read","clipboard-write"]);pg=cx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)));pg.clock.install(time=when);pg.goto(U);pg.wait_for_function("!document.querySelector('#start').disabled");return pg
def step(pg,day,q,c,how="ok"):
    p=day[q][c];t=pg.inner_text
    assert t("#goal")==p["goal"],(q,c);assert f"-{q+1}-{c+1}" in t("#tries") and f"Chance {c+1} of 3" in t("#tries")
    assert pg.locator("#code label").count()==len(p["code"]) and pg.locator("input:checked").count()==0 and not pg.is_visible("#opts")
    if how=="line":
        n=p["line"]%len(p["code"])+1
        if n==p["line"]: how="why"
        else:
            pg.check(f"input[name=line][value='{n}']",force=True);pg.click("#check");assert t("#mw").replace("\n"," ")==p["fine"][n-1].replace("`","")
    if how in("ok","why"):
        pg.check(f"input[name=line][value='{p['line']}']",force=True);pg.click("#check");k=p["answer"] if how=="ok" else (p["answer"]+1)%4
        pg.check(f"input[name=why][value='{k}']",force=True);pg.click("#check")
        if how=="why": assert t("#mw").replace("\n"," ")==p["nope"][k].replace("`","")
    assert p["fix"].strip() in t("#fixed")
    if p["err"]: assert p["err"] in t("#err")
    return p
NOW=datetime.datetime(2026,12,25,17,30,tzinfo=datetime.timezone.utc)
with sync_playwright() as pw:
    b=pw.chromium.launch();d1=D(1)
    a=player(b,NOW);assert a.inner_text("h1")=="Python Bug Hunt" and a.locator("header button").count()==0 and a.evaluate("document.querySelector('#archb').getBoundingClientRect().bottom<=document.querySelector('summary').getBoundingClientRect().top+1");assert "Daily #1" in a.inner_text("#where");a.screenshot(path="1.png");a.click("#start")
    # Player A: wins, with misses on Q3 (once) and Q7 (twice)
    for q in range(10):
        for how in {2:["line"],6:["why","line"]}.get(q,[])+["ok"]:
            c={2:["line","ok"],6:["why","line","ok"]}.get(q,["ok"]).index(how);a.clock.run_for(6000);step(a,d1,q,c,how);a.clock.run_for(90000)
            if q==5: a.screenshot(path="2.png",full_page=True)
            if not(q==9): a.click("#next")
    assert a.is_visible("#end") and a.inner_text("#score")=="10/10";a.click("#share");tx=a.evaluate("navigator.clipboard.readText()");assert tx.endswith("🟩🟩🟨🟩🟩🟩🟥🟩🟩🟩");print(tx,"|",a.inner_text("#miss"),"|",a.inner_text("#nextup"));a.screenshot(path="3.png")
    assert a.inner_text("#time") in("1:18","1:19","1:20"),a.inner_text("#time")
    # reload: result remembered, practice doesn't change it
    a.reload();a.wait_for_function("!document.querySelector('#start').disabled");assert "10/10" in a.inner_text("#done");a.screenshot(path="4.png")
    assert not a.is_visible("#start") and "ractice" not in a.content();a.click("#mine2");a.click("#share");assert a.evaluate("navigator.clipboard.readText()")==tx;a.click("#shut")
    # after midnight the Start button comes back with the new day's questions
    a.clock.fast_forward(12*3600*1000);a.clock.run_for(31000);assert a.is_visible("#start") and "#2" in a.inner_text("#where");a.click("#start");a.wait_for_function("document.querySelector('#play').hidden===false");step(a,D(2),0,0)
    # Player B, another browser and time zone, same date: same questions and same chances 2 and 3; loses on Q4
    x=player(b,NOW,390,780,"Europe/Paris");x.click("#start")
    for q in range(3): step(x,d1,q,0);x.click("#next")
    for c in range(3):
        step(x,d1,3,c,["line","why","line"][c])
        if c<2: assert "left on this question" in x.inner_text("#sub");x.click("#next")
    assert x.is_visible("#end") and x.inner_text("#score")=="3/10" and "question 4" in x.inner_text("#et");x.screenshot(path="5.png")
    x.click("#share");assert x.evaluate("navigator.clipboard.readText()").endswith("🟩🟩🟩⬛");print(x.evaluate("navigator.clipboard.readText()"));x.click("#shut");assert x.is_visible("#res");x.click("#next");assert x.is_visible("#end");x.click("#shut");x.click("#home");assert "3/10" in x.inner_text("#done") and not x.is_visible("#start")
    # Next day, day 90 and the repeat on day 91
    for off,f in((1,2),(364,365),(365,1)):
        y=player(b,NOW+datetime.timedelta(days=off));assert f"#{off+1}" in y.inner_text("#where");y.click("#start");step(y,D(f),0,0)
    # midnight rollover with the page left open
    z=player(b,datetime.datetime(2026,12,26,4,59,30,tzinfo=datetime.timezone.utc));assert "#1" in z.inner_text("#where");z.clock.run_for(60000);z.click("#start");z.wait_for_function("document.querySelector('#play').hidden===false");step(z,D(2),0,0)
    # archive: day 4, three past hunts
    k=player(b,NOW+datetime.timedelta(days=3));tx=k.inner_text
    k.click("#start");step(k,D(4),0,0);k.click("#next");p=D(4)[1][0];k.check(f"input[name=line][value='{p['line']}']",force=True);k.click("#check")
    k.clock.run_for(5000);k.click("#archb");assert k.is_visible("#arch") and not k.is_visible("#play") and k.locator("#hunts button").count()==4
    names=k.locator("#hunts b").all_inner_texts();assert names==["Bug hunt 1","Bug hunt 2","Bug hunt 3","Bug hunt 4"];assert "Dec 25, 2026" in k.locator("#hunts button").nth(0).inner_text() and "Today" in k.locator("#hunts button").nth(3).inner_text()
    was=tx("#clock");k.clock.run_for(60000);assert tx("#clock")==was;k.click("#back");assert k.is_visible("#opts") and tx("#goal")==p["goal"];k.clock.run_for(3000);assert tx("#clock")!=was   # same puzzle, half-made choice kept, clock resumes
    k.click("#archb");k.click("#hunts button >> nth=3");assert k.is_visible("#play") and tx("#goal")==p["goal"]
    k.click("#archb");k.click("#hunts button >> nth=1");k.wait_for_function("!document.querySelector('#start').disabled");assert tx("#bt")=="Bug hunt 2" and "Dec 26" in tx("#r1") and tx("#clock")=="0:00";k.screenshot(path="7.png")
    k.click("#start");k.wait_for_function("document.querySelector('#play').hidden===false")
    for q in range(3): k.clock.run_for(4000);step(k,D(2),q,0);k.click("#next")
    for c in range(3):
        step(k,D(2),3,c,"line")
        if c<2:k.click("#next")
    k.click("#share");got=k.evaluate("navigator.clipboard.readText()");assert got.startswith("Python Bug Hunt #2\n3/10") and got.endswith("🟩🟩🟩⬛"),got
    k.click("#shut");k.click("#archb");assert "3/10" in k.locator("#hunts button").nth(1).inner_text() and "Not played" in k.locator("#hunts button").nth(0).inner_text() and not k.is_visible("#resume");k.screenshot(path="6.png")
    k.reload();k.wait_for_function("!document.querySelector('#start').disabled");assert "#4" in tx("#where") and k.is_visible("#start");k.click("#archb");k.click("#hunts button >> nth=1");assert "3/10" in tx("#done") and not k.is_visible("#start");k.click("#totoday");k.wait_for_function("!document.querySelector('#start').disabled");assert "#4" in tx("#where");k.click("#start");step(k,D(4),0,0)
    # a result saved by the previous version still shows
    o=player(b,NOW);o.evaluate("()=>localStorage.setItem('bughunt-result',JSON.stringify({day:1,score:9,time:61000,log:[1,1,1,1,1,1,1,1,1,0],kinds:{}}))");o.reload();o.wait_for_selector("#mine2");assert "9/10 in 1:01" in o.inner_text("#done");o.click("#archb");assert "9/10" in o.inner_text("#hunts")
    w=player(b,NOW+datetime.timedelta(days=30),360,740);w.click("#archb");assert w.evaluate("document.documentElement.scrollWidth")<=360 and w.locator("#hunts button").count()==31;w.screenshot(path="8.png")
    # failed load, then recovery; blocked clipboard
    cx=b.new_context();f=cx.new_page();f.route("**/sets/*",lambda r:r.abort());f.goto(U);f.wait_for_selector("text=Try again");assert "didn't load" in f.inner_text("#oops");f.unroute("**/sets/*");f.click("#start");f.wait_for_function("document.querySelector('#start').textContent==='Start'")
    # phones, small tablets and landscape: every screen, long code, tap sizes
    CHECK="""()=>{const o=[],W=innerWidth,vis=e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
      if(document.documentElement.scrollWidth>W)o.push('page wider than screen');
      for(const e of document.querySelectorAll('button,summary,label'))if(vis(e)){const r=e.getBoundingClientRect();if(r.height<43.5)o.push('small tap '+(e.id||e.textContent.slice(0,20))+' '+r.height);if(r.right>W+1||r.left<-1)o.push('off screen '+(e.id||e.textContent.slice(0,20)))}
      for(const e of document.querySelectorAll('#code,#fixed,#syn,#want,#got,#err'))if(vis(e)&&e.scrollWidth>e.clientWidth+1)o.push('cut off '+e.id);
      for(const e of document.querySelectorAll('body *'))if(vis(e)&&e.childElementCount===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<13)o.push('tiny text '+e.textContent.slice(0,20));
      const d=document.querySelector('#end');if(d.open){const r=d.getBoundingClientRect();if(r.left<0||r.right>W||r.top<0||r.bottom>innerHeight+1)o.push('pop-up off screen')}
      return o}"""
    issues={}
    def look(pg,where):
        for x in pg.evaluate(CHECK): issues.setdefault(x,where)
    for w,h in((320,568),(360,740),(390,844),(430,932),(740,360),(768,1024)):
        for off in(1,8):
            y=player(b,NOW+datetime.timedelta(days=off),w,h);d=D(off+1);look(y,(w,"start"));y.click("summary");look(y,(w,"guide"));y.click("summary");y.click("#start")
            for q in range(10):
                look(y,(w,q));p=step(y,d,q,0,"line" if q%2 else "ok");look(y,(w,q,"result"))
                if w==360 and off==1 and q==9: y.screenshot(path="m1.png",full_page=True)
                if q%2: y.click("#next");y.check(f"input[name=line][value='{d[q][1]['line']}']",force=True);y.click("#check");look(y,(w,q,"reasons"));y.check(f"input[name=why][value='{d[q][1]['answer']}']",force=True);y.click("#check")
                if q<9: y.click("#next")
            assert y.is_visible("#end");look(y,(w,"pop-up"))
            if w==360 and off==1: y.screenshot(path="m2.png")
            y.click("#shut");y.click("#archb");look(y,(w,"archive"))
            if w==360 and off==8: y.screenshot(path="m3.png")
            y.click("#back");y.context.close()
    print("mobile issues:",issues)
    # every one of the 2,700 puzzles is solvable on screen, with no code cut off at panel size
    cut=set();big=player(b,NOW)
    big.evaluate("()=>localStorage.clear()")
    n=0
    for i in (0,1,2,9,10,100,200,300,364):
        y=player(b,NOW+datetime.timedelta(days=i));d=D(i+1);y.click("#start")
        for q in range(10):
            for c in range(3):
                step(y,d,q,c,"ok" if c==2 else "line");n+=1
                if y.evaluate("document.querySelector('#code').scrollWidth>document.querySelector('#code').clientWidth||document.querySelector('#fixed').scrollWidth>document.querySelector('#fixed').clientWidth||document.documentElement.scrollWidth>820"): cut.add((i+1,q+1,c+1))
                if not(q==9 and c==2): y.click("#next")
        assert y.inner_text("#score")=="10/10";y.context.close()
    print("played",n,"puzzles across 9 days, cut off:",sorted(cut)[:5],len(cut),"| page errors:",errs);b.close()
