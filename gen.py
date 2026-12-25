"""Builds 90 days x 10 questions x 3 chances. Every puzzle is run in real Python before it is kept.
Question 1 is easiest, question 10 hardest. A distractor may carry the edited line it suggests, so we can prove it does NOT fix the bug."""
import random,re,subprocess,sys,json,os,io,contextlib,shutil
from concurrent.futures import ThreadPoolExecutor
import warnings; warnings.simplefilter("ignore")
DAYS=90; R=random.Random(20261225); ch=R.choice; S="    "
PEOPLE="Maya Leo Priya Omar Zoe Sam Ivy Kai Ana Ben Nora Theo Lena Raj Mia Jack Aisha Hugo Ruby Finn Elsa Dev Cora Noah".split()
WORDS=dict(pet="cat dog rabbit hamster parrot turtle goldfish".split(),color="blue red green purple orange silver pink".split(),fruit="mango apple banana cherry peach melon plum".split(),city="Paris Oslo Tokyo Cairo Lima Dublin Madrid Rome".split(),drink="tea coffee juice water milk cocoa lemonade".split(),day="Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(),month="January March April June July August October".split(),sport="tennis soccer hockey golf rugby chess surfing".split(),season="winter spring summer autumn".split(),food="pizza pasta soup salad tacos noodles curry".split(),weather="snow rain fog wind hail sunshine".split())
ITEMS="cookies tickets pens books apples stickers mugs candles plants postcards donuts notebooks".split()
GREET="Hello Welcome Ready Done Goodbye Finished Thanks Hooray".split()
def n(a,b,*no):
    while (x:=R.randint(a,b)) in no: pass
    return x
FORCE=None
def K(m): return FORCE if FORCE is not None else n(0,m-1)
# ---- wrong choices: (what it says, why it's wrong, the line it would produce)
def qnum(x,alt): return (f"{x} needs quotes around it",f"{x} is a number, and numbers don't need quotes. Quotes would turn it into text.",alt)
def qname(v,alt): return (f"`{v}` needs quotes around it",f"`{v}` is a stored name. In quotes, it would become the plain word {v}.",alt)
def eq2(alt): return ("It needs `==`, not `=`","This line stores something, so one `=` is right. `==` only asks whether two things are the same.",alt)
def pushin(l): return ("The line should be pushed in","Only lines that belong under a line ending in a colon are pushed in. This one doesn't.",S+l)
def noparen(l): return ("The parentheses should be removed","`print` always needs parentheses around the thing it shows.",l.replace("(","",1)[::-1].replace(")","",1)[::-1])
def noquotes(l): return ("The quotes should be removed","The message is text, so it needs its quotes.",l.replace('"',""))
def P(goal,code,bad,fix,why,true,wrong,syn,kind):
    goal=re.sub(r"the (points|tickets|lives|guests|items|coins) is\b",r"the \1 are",goal)
    return dict(goal=goal.replace(". Then: show",". Then show").replace(". Then: when",". Then, when"),code=code,line=bad,fix=fix,why=why,reasons=[true]+[w[0] for w in wrong],nope=[""]+[w[1] for w in wrong],alts=[w[2] for w in wrong],syn=syn,kind=kind)
# ---- Q1 wrong number
def q1():
    k=K(6)
    if k==0: a,b=n(2,9),n(2,12);it=ch(ITEMS);g=f"Show the total cost of {a} {it} at ${b} each.";v=[(it,a),("price",b)];op="*";res="total"
    elif k==1: a=n(20,90);b=n(3,a-5);g=f"You have ${a} and spend ${b}. Show how much is left.";v=[("money",a),("spent",b)];op="-";res="left"
    elif k==2: a,b=n(2,19),n(2,19);it=ch(ITEMS);box=ch("bag box drawer basket".split());g=f"Show how many {it} you have: {a} in one {box} and {b} in another.";v=[("first_"+box,a),("second_"+box,b)];op="+";res="total"
    elif k==3: a,b=n(3,12),n(4,15);g=f"Show how many seats there are in {a} rows of {b}.";v=[("rows",a),("seats_per_row",b)];op="*";res="seats"
    elif k==4: a,b=n(40,130),n(5,25);x,y=ch([("movie","ads"),("class_time","break_time"),("hike","rest"),("concert","encore")]);g=f"The {x.replace('_time','')} lasts {a} minutes and the {y.replace('_time','')} {'last' if y=='ads' else 'lasts'} {b}. Show the total minutes.";v=[(x,a),(y,b)];op="+";res="total"
    else: b=n(2,6);a=b*n(3,9);it=ch(ITEMS);g=f"Share {a} {it} equally between {b} friends. Show how many each one gets.";v=[(it,a),("friends",b)];op="//";res="each"
    if a==b: return None
    i=n(0,1);nm,x=v[i];other=v[1-i][1];s=str(x)
    bad=int(s[::-1]) if len(s)==2 and s[0]!=s[1] and s[1]!="0" else x+ch([-1,1,2,3])
    if bad<1 or bad in(a,b): return None
    vals=[f"{p} = {q}" for p,q in v];vals[i]=f"{nm} = {bad}"
    code=vals+([f"{res} = {v[0][0]} {op} {v[1][0]}",f"print({res})"] if n(0,2) else [f"print({v[0][0]} {op} {v[1][0]})"])
    return P(g,code,i+1,f"{nm} = {x}",f"The goal says {x}, but the code stores {bad}. The math is right. It was just given the wrong number.",f"`{nm}` should be {x}, not {bad}",[(f"`{nm}` should be {other}, not {bad}",f"`{nm}` does hold the wrong number, but it should be {x}, not {other}. Check the goal again.",f"{nm} = {other}"),qnum(bad,f'{nm} = "{bad}"'),eq2(f"{nm} == {bad}")],["name = number","To store a number: a name, one equals sign, then the number."],"Wrong numbers")
# ---- Q2 quotes
def q2():
    a,b=R.sample(list(WORDS),2);x,y=ch(WORDS[a]),ch(WORDS[b]);k=K(4);num=n(2,60);w=ch(GREET)
    sy1=['name = "text"',"To store text: a name, one equals sign, then the text with a quote mark on each side."];sy2=['print("text")',"To show text: put it in quotes, inside the parentheses."]
    half=lambda t:ch([(f'"{t}',"end"),(f'{t}"',"start")])
    if k in(0,2):
        i=n(0,1);t=(x,y)[i];v=(a,b)[i]
        code=[f'{a} = "{x}"',f'{b} = "{y}"',f"print({a})",f"print({b})"];g=f"Store the {a} {x} and the {b} {y}, then show both."
        if k==0:
            code[i]=f"{v} = {t}"
            return P(g,code,i+1,f'{v} = "{t}"',f"{t} is text, so it needs quotes. Without them, Python looks for something called {t} and can't find it.",f"`{t}` needs quotes around it",[(f"`{v}` needs quotes around it",f"`{v}` is the name we store something under. Stored names never have quotes.",f'"{v}" = {t}'),eq2(f"{v} == {t}"),pushin(f"{v} = {t}")],sy1,"Missing quotes")
        h,e=half(t);code[i]=f"{v} = {h}";fix=f'{v} = "{t}"';ln=i+1;sy=sy1;bad=code[i]
    else:
        code=[f"{a}_count = {num}" if a in("pet","fruit","color") else f'{a} = "{x}"'];nm=code[0].split(" = ")[0];code+=[f"print({nm})"];g=f"Show the {nm.replace('_',' ')}, then the word {w}."
        if n(0,1): code.append(f"print({w})");
        else: code.insert(1,f"print({w})");g=f"Show the word {w}, then the {nm.replace('_',' ')}."
        ln=code.index(f"print({w})")+1
        if k==1: return P(g,code,ln,f'print("{w}")',f"{w} is text, so it needs quotes. `{nm}` has none because it's the name of something we stored.",f"`{w}` needs quotes around it",[("`print` needs quotes around it","`print` is a Python command, and commands never have quotes.",f'"print"({w})'),noparen(f"print({w})"),pushin(f"print({w})")],sy2,"Missing quotes")
        h,e=half(w);code[ln-1]=f"print({h})";fix=f'print("{w}")';sy=sy2;bad=code[ln-1]
    o="start" if e=="end" else "end"
    return P(g,code,ln,fix,f"Quotes come in pairs: one to open the text and one to close it. This line is missing the one at the {e}.",f"A quote mark is missing at the {e} of the text",[(f"A quote mark is missing at the {o} of the text",f"The quote mark at the {o} is already there. The missing one is at the {e}.",None),("The text should have no quotes at all","This is text, so it needs a quote mark on both sides.",bad.replace('"',"")),pushin(bad)],sy,"Missing quotes")
# ---- Q3 = used to compare
def q3():
    k=K(4);pre=[]
    if k==0: v,m,x=ch([("lives","Game over",0),("tickets","Sold out",0),("age","Happy birthday!",n(18,60)),("score","Perfect score!",100),("hour","Time for lunch",12),("guests","Table for two",2),("level","Final level",n(5,20)),("floor","Top floor",n(8,40))]);code=[f"{v} = {x}"];val=str(x);g=f'Show "{m}" when '+(f"there are {x} {v}." if v in("lives","tickets","guests") else f"the {v} is {x}.")
    elif k==1: v=ch(list(WORDS));w=ch(WORDS[v]);m=ch(["That's my favorite!","Good choice","It's a match","Yes please"]);code=[f'{v} = "{w}"'];val=f'"{w}"';g=f'Show "{m}" when the {v} is {w}.'
    elif k==2: x=n(2,99);v,o,m=ch([("guess","secret","You win!"),("ball","my_number","Bingo!"),("ticket","winning_ticket","You won a prize"),("answer","solution","Correct!")]);code=[f"{o} = {x}",f"{v} = {x}"];val=o;g=f'Show "{m}" when the {v} matches the {o.replace("_"," ")}.'
    else: x=n(1000,9999);v,m,z=ch([("code","Open","Locked"),("pin","Welcome in","Try again"),("room","This is your room","Wrong room")]);code=[f"{v} = {x}"];val=str(x);g=f'Show "{m}" when the {v} is {x}. Otherwise show "{z}".'
    if n(0,1): h=ch(["Checking...","One moment","Let's see"]);code.append(f'print("{h}")');g=f'Show "{h}". Then: '+g[0].lower()+g[1:]
    bad=f"if {v} = {val}:";ln=len(code)+1;code+=[bad,f'{S}print("{m}")']
    if k==3: code+=["else:",f'{S}print("{z}")']
    return P(g,code,ln,f"if {v} == {val}:",f"One equals sign means \"store this\". Two mean \"are these the same?\" This line asks a question about `{v}`, so it needs two.","It needs `==` to compare, not `=`",[qname(v,f'if "{v}" = {val}:'),("It should say `else`, not `if`","This line asks a question, so `if` is right. `else` never asks one.",f"else {v} = {val}:"),pushin(bad)],["if name == value:","To ask if two things are the same: two equals signs, and a colon at the end."],"= and == mixed up")
# ---- Q4 not pushed in (Python complains)
COND=[("raining","Take an umbrella","No umbrella needed"),("is_open","Come on in","Sorry, we're closed"),("dark","Lights on","Lights off"),("hungry","Time for a snack","Maybe later"),("alarm","Wake up!","Keep sleeping"),("winner","You won","Better luck next time"),("late","Hurry up","Plenty of time"),("cold","Wear a coat","A T-shirt is fine")]
NUMC=[("score",">=",50,"Pass","Try again","at least"),("temperature",">",30,"Too hot","Nice day","over"),("battery","<",20,"Low battery","Battery OK","under"),("order",">",50,"Free delivery","Delivery costs $5","over"),("speed",">",60,"Slow down","Good speed","over"),("items","<",3,"Add more items","Ready to pay","under"),("height",">=",120,"You can ride","Too short","at least")]
def q4():
    kk=K(4)
    if kk&1: v,m,z=ch(COND);t=ch([True,False]);first=f"{v} = {t}";cond=f"if {v}:";say=v.replace("is_","").replace("_"," ");g1=f'Show "{m}" when `{v}` is True.';
    else: v,op,lim,m,z,w=ch(NUMC);x=n(max(1,lim-15),lim+30,lim);first=f"{v} = {x}";cond=f"if {v} {op} {lim}:";t=eval(f"{x}{op}{lim}");g1=f'Show "{m}" when '+(f"there are fewer than {lim} items." if v=="items" else f"the {v} is {w} {lim}.")
    pl=lambda s:f'print("{s}")';who="";code=[first]
    if n(0,1): p=ch(PEOPLE);code=[f'name = "{p}"',first,"print(name)"];who=f"Show {p}'s name. Then: "
    if kk&2: code+=[cond,S+pl(m),"else:",S+pl(z)];i=ch([2,0]);g=f'{g1} Otherwise show "{z}".';under="if" if i==2 else "else";ln=len(code)-i
    else: code+=[cond,S+pl(m)];ln=len(code);under="if";g=g1
    if who: g=who+g[0].lower()+g[1:]
    fix=code[ln-1];bad=fix.strip();code[ln-1]=bad
    return P(g,code,ln,fix,f"Lines that belong to an `if` or `else` must be pushed in with spaces. That's how Python knows they go together. This message belongs to the `{under}` above it.",f"It should be pushed in, under the `{under}`",[noquotes(bad),("It should say `if`, not `print`","This line shows a message, so `print` is right. `if` is for asking a question.",bad.replace("print","if")),noparen(bad)],["if question:\n    print(\"message\")","Lines under an if or else start with 4 spaces."],"Spacing")
# ---- Q5 silent: no error, wrong result
def q5():
    kk=K(5);k=min(kk,2)
    if k==0:
        v,x,y=ch([("score",n(1,50),n(51,99)),("price",n(30,60),n(5,29)),("level",n(1,5),n(6,12)),("volume",n(6,10),n(1,5)),("points",n(10,40),n(41,90)),("light",'"red"','"green"'),("status",'"busy"','"free"'),("today",'"Monday"','"Tuesday"'),("mood",'"sleepy"','"happy"')])
        c=lambda s:str(s).strip('"');code=[f"{v} = {x}",f"{v} == {y}",f"print({v})"];g=f"The {v} starts as {c(x)}. Change it to {c(y)}, then show it."
        if v=="today": g=f"Today starts as {c(x)}. Change it to {c(y)}, then show it."
        if n(0,1): code.insert(1,f"print({v})");g=g.replace("then show it","then show it again").replace(". Change",". Show it. Then change")
        ln=len(code)-1
        w=qnum(y,f'{v} == "{y}"') if isinstance(y,int) else (f"{c(y)} should have no quotes",f"{c(y)} is text, so its quotes are right.",f"{v} == {c(y)}")
        return P(g,code,ln,f"{v} = {y}",f"Two equals signs ask \"are these the same?\" They don't store anything, so `{v}` stayed as {c(x)}. One equals sign stores the new value.","It needs `=` to store the new value, not `==`",[w,qname(v,f'"{v}" == {y}'),pushin(f"{v} == {y}")],["name = new_value","To change what's stored: the name, one equals sign, then the new value."],"= and == mixed up")
    if k==1:
        a,b,res,op,g=ch([("price","tax","total","+","Add the price and the tax, then show the total."),("length","width","area","*","Work out the area of a room, which is length times width. Then show it."),("adults","children","people","+","Add the adults and the children, then show how many people there are."),("money","spent","left","-","Take what you spent away from your money, then show what's left."),("old_price","discount","new_price","-","Take the discount off the old price, then show the new price."),("home_goals","away_goals","all_goals","+","Add the home goals and the away goals, then show all the goals.")])
        x,y=n(20,60),n(2,19);code=[f"{a} = {x}",f"{b} = {y}"]
        ways=[(f"The second `{a}` should be `{b}`",f"{res} = {a} {op} {a}",f"{res} = {a} {op} {b}",3),(f"It should show `{res}`, not `{a}`",f"print({a})",f"print({res})",4)];true,bad,fix,ln=ways[n(0,1)]
        code+=[f"{res} = {a} {op} {b}",f"print({res})"];code[ln-1]=bad
        if ln==3:
            o={"+":"-","-":"+","*":"+"}[op];why=f"This line uses `{a}` twice. `{b}` is stored but never used."
            wr=[(f"`{op}` should be `{o}`",f"`{op}` is the right sign for this goal. One of the names is wrong.",f"{res} = {a} {o} {a}"),eq2(f"{res} == {a} {op} {a}"),pushin(bad)];sy=[f"answer = first {op} second",f"Use both names, with {op} between them."]
        else: why=f"`{res}` is worked out correctly, but this line shows `{a}` instead.";wr=[qname(a,f'print("{a}")'),noparen(bad),pushin(bad)];sy=["print(name)","To show something you stored: put its name in the parentheses, with no quotes."]
        return P(g,code,ln,fix,why,true,wr,sy,"Wrong names")
    v,m,_=ch(COND);end=ch(["Have a good day","See you soon","All done","Thanks for visiting"]);start=ch(["Hello","Good morning","Checking now"]);x2={"raining":"Wear boots","is_open":"Grab a basket","dark":"Close the curtains","hungry":"Wash your hands","alarm":"Get dressed","winner":"Collect your prize","late":"Take the bus","cold":"Bring gloves"}[v]
    if kk==3 or (kk==2 and n(0,1)):
        code=[f'print("{start}")',f"{v} = False",f"if {v}:",f'{S}print("{m}")',f'{S}print("{end}")'];b=code[-1]
        return P(f'Always show "{start}" and "{end}". Show "{m}" only when `{v}` is True. Right now it\'s False.',code,5,b.strip(),"This line is pushed in, so Python only runs it when the `if` is true. It should always run, so it belongs at the left edge.","It should not be pushed in",[("It should be pushed in further","Pushing it in further would make Python stop with an error. It needs to move the other way.",S+b),noquotes(b),("It should come under an `else`","An `else` runs only some of the time. This line should always run.",None)],["if question:\n    print(\"only sometimes\")\nprint(\"always\")","Pushed-in lines depend on the if. Lines at the left edge always run."],"Spacing")
    code=[f"{v} = False",f"if {v}:",f'{S}print("{m}")',f'print("{x2}")',f'print("{end}")'];b=code[3]
    if n(0,1): code.insert(0,f'print("{start}")');al=f'Always show "{start}" and "{end}".'
    else: al=f'Always show "{end}".'
    return P(f'Only when `{v}` is True, show "{m}" and "{x2}". {al} Right now it\'s False.',code,len(code)-1,S+b,"This line sits at the left edge, so Python always runs it. It should only run when the `if` is true, so it needs to be pushed in.","It should be pushed in, under the `if`",[noquotes(b),("It should say `if`, not `print`","This line shows a message, so `print` is right. `if` is for asking a question.",b.replace("print","if")),noparen(b)],["if question:\n    print(\"only sometimes\")\nprint(\"always\")","Pushed-in lines depend on the if. Lines at the left edge always run."],"Spacing")
# ---- Q6 text and numbers
def q6():
    k=K(4)
    if k==0:
        v,lab,x=ch([("age","Age: ",n(5,90)),("score","Score: ",n(10,999)),("price","Price: $",n(2,99)),("lives","Lives left: ",n(1,9)),("floor","Floor ",n(2,30)),("seat","Seat ",n(1,80)),("points","Points: ",n(5,500)),("steps","Steps today: ",n(900,9900))]);code=[f"{v} = {x}",f'print("{lab}" + {v})'];bad=code[1];g=f'Show the {v} on one line, like this: {lab}{x}'
        if n(0,1): p=ch(PEOPLE);code.insert(0,f'name = "{p}"');code.insert(2,"print(name)");g=f"Show the name {p}. On the next line, show: {lab}{x}"
        return P(g,code,len(code),f'print("{lab}" + str({v}))',f"Python can't join text and a number with `+`. `str({v})` turns the number into text first, so the two can be joined.",f"`{v}` must be turned into text with `str()`",[qname(v,f'print("{lab}" + "{v}")'),("`+` should be `-`","`-` only works on numbers. `+` is right for joining text.",bad.replace("+","-")),(f'"{lab}" should have no quotes',"That part is text, so its quotes are right.",bad.replace('"',""))],['print("text" + str(number))',"To join text and a number: turn the number into text with str()."],"Text and numbers")
    if k==1:
        x,t=n(2,30),n(2,4);v=ch(ITEMS);res="total";code=[f'{v} = "{x}"',f"{res} = {v} * {t}",f"print({res})"];g=f"One box holds {x} {v}. Show how many are in {t} boxes."
        if n(0,1): code=[f"boxes = {t}",code[0],f"{res} = {v} * boxes",code[2]]
        ln=code.index(f'{v} = "{x}"')+1
        return P(g,code,ln,f"{v} = {x}",f"The quotes turn {x} into text. Multiplying text just repeats it, so Python shows {str(x)*t} and not {x*t}.",f"{x} should have no quotes",[(f"{x} should be {x*t}",f"The goal says one box holds {x}. The next step does the multiplying.",f'{v} = "{x*t}"'),eq2(f'{v} == "{x}"'),qname(v,f'"{v}" = "{x}"')],["name = 5","A number you want to do math with has no quotes. \"5\" is text, 5 is a number."],"Text and numbers")
    if k==2:
        v=ch("score points total age price level".split());x=n(5,95);y=n(2,9);code=[f"{v} = {x}",f"{v} = {v} + {y}",f'print("{v}")'];g=f"The {v} starts at {x}. Add {y}, then show the new number."
        if n(0,1): code.insert(0,'print("Result")');g=f'Show "Result". '+g
        bad=code[-1];return P(g,code,len(code),f"print({v})",f"The quotes make Python show the word {v} itself. Without quotes, it shows the number stored under that name.",f"`{v}` should have no quotes",[noparen(bad),pushin(bad),(f"It should show {x}, not `{v}`",f"{x} is the old number. The goal asks for the new one.",f"print({x})")],["print(name)","No quotes: show what's stored. Quotes: show the word itself."],"Text and numbers")
    v,lim,m,z=ch([("age",12,"You can join","Too young"),("score",50,"Pass","Try again"),("height",120,"You can ride","Too short"),("points",100,"Next level","Keep going"),("tickets",10,"Group discount","Full price")]);x=n(max(1,lim-9),lim+40,lim);code=[f'{v} = "{x}"',f"if {v} >= {lim}:",f'{S}print("{m}")',"else:",f'{S}print("{z}")'];h=n(0,1);g=f'Show "{m}" when the {v} {"are" if v[-1]=="s" else "is"} at least {lim}. Otherwise show "{z}". Test it with {x}.'
    if h: p=ch(PEOPLE);code=[f'name = "{p}"',"print(name)"]+code;g=f"Show the name {p}. Then: "+g[0].lower()+g[1:]
    return P(g,code,1+2*h,f"{v} = {x}",f"The quotes turn {x} into text. Python can't check whether text is at least {lim}, so it stops at the `if`.",f"{x} should have no quotes",[(f"{x} should be {lim}",f"{lim} is the rule. {x} is the value the goal asks you to test.",f'{v} = "{lim}"'),eq2(f'{v} == "{x}"'),pushin(f'{v} = "{x}"')],["name = 5","A number you want to compare has no quotes. \"5\" is text, 5 is a number."],"Text and numbers")
# ---- Q7 the edge of a rule
def q7():
    if K(2)==0:
        v,lo,hi,m,z=ch([("age",n(4,12),n(60,70),"Free entry","Full price"),("hour",n(6,9),n(18,22),"Closed","Open"),("temperature",n(1,5),n(32,40),"Stay inside","Go outside")]);lt=ch([True,False]);x=n(0,lo-1) if lt else n(hi+1,hi+4)
        if v=="hour" and x>23: return None
        bad=f"if {v} < {lo} and {v} > {hi}:";code=[f"{v} = {x}",bad,f'{S}print("{m}")',"else:",f'{S}print("{z}")']
        return P(f'Show "{m}" when the {v} is under {lo} or over {hi}. Otherwise show "{z}". Test it with {x}.',code,2,bad.replace("and","or"),f"`and` needs both sides to be true. No number is under {lo} and over {hi} at once, so \"{m}\" could never appear. `or` needs only one side.","`and` should be `or`",[("`<` and `>` should be swapped",f"The signs are right: `<` means under and `>` means over.",f"if {v} > {lo} and {v} < {hi}:"),(f"{lo} should be {x}",f"{x} is the value being tested, not the rule.",f"if {v} < {x} and {v} > {hi}:"),pushin(bad)],["if name < low or name > high:","or: at least one side is true. and: both sides are true."],"Edges of a rule")
    T=[("height",120,"You can ride","Too short"),("score",60,"Pass","Try again"),("age",18,"You can vote","Not yet"),("points",100,"You win a prize","Keep playing"),("bag",20,"Too heavy","Bag is fine"),("order",50,"Free delivery","Delivery costs $5"),("speed",30,"Slow down","Good speed"),("guests",12,"Big table","Small table"),("temperature",25,"Fan on","Fan off"),("players",6,"Two teams","One team")]
    v,l0,m,z=ch(T);lim=l0+ch([0,0,5,10,-2]);good,bado,w,neg=ch([(">=",">","at least",0),("<=","<","up to",1),(">",">=","over",0),("<","<=","under",1)])
    if neg: m,z=z,m
    bad=f"if {v} {bado} {lim}:";MEAN={">=":"at least","<=":"up to",">":"over","<":"under"};flip={">":"<","<":">",">=":"<=","<=":">="}[bado]
    code=[f"{v} = {lim}",bad,f'{S}print("{m}")',"else:",f'{S}print("{z}")'];g=f'Show "{m}" when `{v}` is {w} {lim}. Otherwise show "{z}". Test it with exactly {lim}.';ln=2
    if n(0,1): h=ch(["Checking...","Here we go","Result:"]);code.insert(1,f'print("{h}")');ln=3;g=f'Show "{h}". Then: '+g[0].lower()+g[1:]
    ex=f"counts {lim} itself" if "=" in good else f"leaves {lim} out"
    return P(g,code,ln,f"if {v} {good} {lim}:",f"`{bado}` means \"{MEAN[bado]}\". The goal says \"{w}\", which {ex}, so it needs `{good}`. The bug only shows when the number is exactly {lim}.",f"`{bado}` should be `{good}`",[(f"`{bado}` should be `{flip}`",f"`{flip}` means \"{MEAN[flip]}\". The goal says \"{w}\".",f"if {v} {flip} {lim}:" ),(f"`{bado}` should be `=`","One `=` only stores. It can't ask a question.",f"if {v} = {lim}:"),pushin(bad)],[f"if name {good} number:",f"{good} means \"{w}\". Test the exact number to be sure."],"Edges of a rule")
# ---- Q8 lists
def q8():
    cat=ch(list(WORDS));N=n(3,5);it=R.sample(WORDS[cat],min(N,len(WORDS[cat])));N=len(it);pl={"city":"cities","food":"foods","weather":"forecast"}.get(cat,cat+"s");L=f'{pl} = [{", ".join(chr(34)+i+chr(34) for i in it)}]';ORD=["first","second","third","fourth","fifth"];k=K(4)
    sy=["names[0]","Lists count from 0: the first item is [0], the second is [1]."];show=n(0,1)
    if k in(0,1):
        i=n(0,N-1);last=i==N-1 and n(0,1);word="last" if last else ORD[i];bad=f"print({pl}[{i+1}])";fix=f"print({pl}[{i}])";code=[L,bad];g=f"Show only the {word} item in the list."
        if show: code.insert(1,f"print(len({pl}))");g=f"Show how many items are in the list. Then show the {word} one."
        why=f"Python counts list items from 0, not 1. So the {word} item is number {i}."+(f" There is no item number {N}, so Python stops." if i==N-1 else f" Number {i+1} is the {ORD[i+1]} item.")
        return P(g,code,len(code),fix,why,f"{i+1} should be {i}",[(f"{i+1} should be {i+2}",f"That moves further down the list. The {word} item is number {i}, because lists count from 0.",f"print({pl}[{i+2}])"),qnum(i+1,f'print({pl}["{i+1}"])'),("The square brackets should be parentheses","Square brackets are how you pick one item from a list.",f"print({pl}({i+1}))")],sy,"Lists")
    if k==2:
        i=n(0,N-2);new=ch([w for w in WORDS[cat] if w not in it] or [None])
        if not new: return None
        bad=f'{pl}[{i+1}] = "{new}"';code=[L,bad,f"print({pl})"];g=f"Change the {ORD[i]} item in the list to {new}. Then show the whole list."
        return P(g,code,2,f'{pl}[{i}] = "{new}"',f"Python counts list items from 0, so the {ORD[i]} item is number {i}. Number {i+1} is the {ORD[i+1]} item, so the wrong one was changed.",f"{i+1} should be {i}",[eq2(f'{pl}[{i+1}] == "{new}"'),(f"{new} should have no quotes",f"{new} is text, so its quotes are right.",bad.replace('"',"")),(f"{i+1} should be {i+2}",f"That moves further down the list. The {ORD[i]} item is number {i}.",f'{pl}[{i+2}] = "{new}"')],["names[0] = \"text\"","Lists count from 0. This changes the first item."],"Lists")
    new=ch([w for w in WORDS[cat] if w not in it] or [None])
    if not new: return None
    bad=f'{pl} = "{new}"';code=[L,bad,f"print({pl})"];g=f"Add {new} to the end of the list. Then show the whole list."
    if show: code.insert(1,f"print(len({pl}))");g=f"Show how many items are in the list. Then add {new} to the end and show the whole list."
    return P(g,code,len(code)-1,f'{pl}.append("{new}")',f"This line throws the whole list away and stores just {new} in its place. `append` adds one item to the end and keeps the rest.","It should use `append` to add to the list",[eq2(f'{pl} == "{new}"'),(f"{new} should have no quotes",f"{new} is text, so its quotes are right.",bad.replace('"',"")),pushin(bad)],['names.append("text")',"append adds one item to the end of a list."],"Lists")
# ---- Q9 loops
def q9():
    k=K(5);nums=R.sample(range(2,30),n(3,4));v,one=ch([("prices","price"),("scores","score"),("steps","step"),("tips","tip"),("miles","mile"),("goals","goal")]);L=f"{v} = {nums}".replace("'","")
    tot=[L,"total = 0",f"for {one} in {v}:",f"{S}total = total + {one}","print(total)"];g=f"Add up all the {v}, then show the total once."
    if k==0:
        m=n(3,9);x=ch(["count","number","step","day"]);end=ch([None,"Liftoff!","Done","Finished"]);bad=f"for {x} in range(1, {m}):";code=[bad,f"{S}print({x})"]+([f'print("{end}")'] if end else []);g=f"Count from 1 to {m}."+(f' Then show "{end}".' if end else "")
        return P(g,code,1,f"for {x} in range(1, {m+1}):",f"`range` stops just before its second number. So `range(1, {m})` ends at {m-1}, and {m} is never shown.",f"{m} should be {m+1}",[(f"{m} should be {m-1}",f"That would stop even sooner. `range` leaves out its last number.",f"for {x} in range(1, {m-1}):"),("1 should be 0","That would start the count at 0. The goal starts at 1.",f"for {x} in range(0, {m}):"),(f"`for` should be `if`","`for` repeats lines. `if` asks one question and can't repeat.",bad.replace("for","if"))],["for n in range(1, 4):","This counts 1, 2, 3. The last number is left out."],"Loops")
    if k==1: tot[3]=bad=f"{S}total = {one}";return P(g,tot,4,f"{S}total = total + {one}",f"Each time round, this line throws away the old total and stores just one `{one}`. So only the last one is left. It needs to add to the total.",f"It should add to `total`, not replace it",[eq2(f"{S}total == {one}"),("It should not be pushed in","It must be pushed in, so that it runs once for each item.",bad.strip()),(f"`{one}` should be `{v}`",f"`{v}` is the whole list. This line needs one item at a time.",f"{S}total = {v}")],["total = total + item","To add to a running total: old total plus the new item."],"Loops")
    if k==2: tot[4]=bad=S+"print(total)";return P(g,tot,5,"print(total)","This line is pushed in, so it runs every time round the loop. The goal wants the total shown once, after the loop ends.","It should not be pushed in",[("It should be pushed in further","Pushing it in further would make Python stop with an error.",S+bad),(f"`total` should be `{one}`",f"That would show each item, not the total.",f"{S}print({one})"),qname("total",f'{S}print("total")')],["for item in items:\n    total = total + item\nprint(total)","Pushed-in lines repeat. Lines at the left edge after the loop run once."],"Loops")
    if k==3: x=ch([1,1,10,2]);tot[1]=bad=f"total = {x}";return P(g,tot,2,"total = 0",f"The total should start empty, at 0. Starting at {x} makes the answer {x} too high.",f"{x} should be 0",[(f"{x} should be {nums[0]}",f"Then {nums[0]} would be counted twice: once here and once in the loop.",f"total = {nums[0]}"),qnum(x,f'total = "{x}"'),eq2(f"total == {x}")],["total = 0","Start a running total at 0, before the loop."],"Loops")
    c=ch([x for x in WORDS if x not in("weather","food","city")]);it=R.sample(WORDS[c],3);pl=c+"s";L=f'{pl} = [{", ".join(chr(34)+i+chr(34) for i in it)}]';bad=f"{S}print({pl})";code=[L,f"for {c} in {pl}:",bad];end=ch([None,"Done"]);g=f"Show each {c} on its own line."
    if end: code.append('print("Done")');g+=' Then show "Done".'
    return P(g,code,3,f"{S}print({c})",f"`{pl}` is the whole list, so the whole list appears every time. `{c}` holds one item at a time.",f"`{pl}` should be `{c}`",[("It should not be pushed in","It must be pushed in, so that it runs once for each item.",bad.strip()),qname(pl,f'{S}print("{pl}")'),(f"`{pl}` should be `{pl}[0]`","That would show the first item every time.",f"{S}print({pl}[0])")],["for item in items:\n    print(item)","item is one thing from the list. items is the whole list."],"Loops")
# ---- Q10 functions, often with a loop inside
def q10():
    k=K(5);nums=R.sample(range(2,40),n(4,5));it=ch(["numbers","scores","prices","ages","points"])
    ret=["def name(input):\n    return answer","return hands back the answer. It must hand back the right name."]
    if k==0:
        f,a,b,r,op,g=ch([("total_cost","price","count","cost","*","the price times the count"),("change_due","paid","price","change","-","what was paid minus the price"),("room_area","length","width","area","*","the length times the width"),("final_score","points","bonus","score","+","the points plus the bonus"),("time_left","limit","used","left","-","the limit minus the time used")]);x=n(20,60);y=n(2,18);code=[f"def {f}({a}, {b}):",f"{S}{r} = {a} {op} {b}",f"{S}return {a}",f"answer = {f}({x}, {y})","print(answer)"]
        return P(f"`{f}` should work out {g}. Use it with {x} and {y}, then show the answer.",code,3,f"{S}return {r}",f"The line above works out `{r}` correctly, but this line hands back `{a}` instead. So the answer is lost.",f"It should return `{r}`, not `{a}`",[(f"It should return `{b}`, not `{a}`",f"`{b}` is just one of the inputs. The answer is in `{r}`.",f"{S}return {b}"),("It should not be pushed in","It must be pushed in, because it belongs to the function.",f"return {a}"),("`return` should be `print`","`print` only shows something. `return` hands the answer back, so it can be stored.",f"{S}print({a})")],ret,"Functions")
    if k==1:
        f,a,b,op,g=ch([("change_due","paid","price","-","what was paid minus the price"),("time_left","limit","used","-","the limit minus the time used"),("share","sweets","children","//","the sweets split between the children"),("money_left","money","spent","-","the money minus what was spent")]);y=n(2,9);x=y*n(3,9);A,B=f"{a}",f"{b}";code=[f"def {f}({a}, {b}):",f"{S}return {a} {op} {b}",f"my_{a} = {x}",f"my_{b} = {y}",f"answer = {f}(my_{b}, my_{a})","print(answer)"]
        return P(f"`{f}` should work out {g}. Use it with {x} {a} and {y} {b}, then show the answer.".replace(f"with {x} {a} and {y} {b}",f"with `my_{a}` ({x}) and `my_{b}` ({y})"),code,5,f"answer = {f}(my_{a}, my_{b})",f"The order matters. `{f}` expects `{a}` first and `{b}` second, but this line gives them the other way round.",f"`my_{b}` and `my_{a}` are the wrong way round",[(f"`my_{b}` should be left out",f"The function needs both values. With one missing, Python stops with an error.",f"answer = {f}(my_{a})"),eq2(f"answer == {f}(my_{b}, my_{a})"),pushin(f"answer = {f}(my_{b}, my_{a})")],["def name(first, second):\nname(1, 2)","Values go in the same order as the names in the def line."],"Functions")
    if k==2:
        code=[f"def add_up({it}):",f"{S}total = 0",f"{S}for item in {it}:",f"{S*2}total = total + item",f"{S*2}return total",f"print(add_up({nums}))"];return P(f"`add_up` should add every number in the list. Show the answer for {nums}.",code,5,f"{S}return total",f"This `return` is inside the loop, so the function ends after the first number. It should line up with `for`, so it runs after the loop is finished.","It should line up with `for`, after the loop",[("`total` should be `item`","`item` is one number. The running answer is in `total`.",f"{S*2}return item"),("`return` should be `print`","`print` would show a number every time round, and hand nothing back.",f"{S*2}print(total)"),("It should be at the left edge","At the left edge it would be outside the function, and Python would stop with an error.","return total")],["for item in items:\n    ...\nreturn total","return ends the function at once. Put it after the loop, not inside."],"Functions")
    if k==3:
        big=ch([True,False]);w,sg,bs=("biggest",">","<") if big else ("smallest","<",">");code=[f"def find_{w}({it}):",f"{S}{w} = {it}[0]",f"{S}for item in {it}:",f"{S*2}if item {bs} {w}:",f"{S*3}{w} = item",f"{S}return {w}",f"print(find_{w}({nums}))"];return P(f"`find_{w}` should find the {w} number in the list. Show the answer for {nums}.",code,4,f"{S*2}if item {sg} {w}:",f"To find the {w}, keep an item when it is {'bigger' if big else 'smaller'} than the best so far. `{bs}` does the opposite.",f"`{bs}` should be `{sg}`",[(f"`{bs}` should be `==`","That keeps an item only when nothing changes, so the first number always wins.",f"{S*2}if item == {w}:"),(f"`item` should be `{it}`",f"`{it}` is the whole list. This line checks one item at a time.",f"{S*2}if {it} {bs} {w}:"),("It should line up with `for`","It must be inside the loop, so that every item is checked.",f"{S}if item {bs} {w}:")],[f"if item {sg} {w}:\n    {w} = item",f"{'Bigger' if big else 'Smaller'} than the best so far? Then it's the new best."],"Functions")
    lim=n(10,25);cnt=sum(x>lim for x in nums)
    if cnt in(0,len(nums)): return None
    code=[f"def count_over({it}, limit):",f"{S}count = 0",f"{S}for item in {it}:",f"{S*2}if item > limit:",f"{S*3}count = 1",f"{S}return count",f"print(count_over({nums}, {lim}))"];return P(f"`count_over` should count how many numbers are over the limit. Show the answer for {nums} with a limit of {lim}.",code,5,f"{S*3}count = count + 1",f"This line sets the count to 1 every time, so it can never pass 1. It should add 1 to the old count.","It should add 1 to `count`, not reset it",[("1 should be `item`","That would store the number itself, not how many there are.",f"{S*3}count = item"),eq2(f"{S*3}count == 1"),("It should line up with `if`","Then it would run for every item, not just those over the limit.",f"{S*2}count = 1")],["count = count + 1","To count things: old count plus one."],"Functions")
OLD=[(q1,6),(q2,4),(q3,4),(q4,4),(q5,4),(q6,4),(q7,2),(q8,4),(q9,5),(q10,5)]
OPS={">=":"at least","<=":"up to",">":"over","<":"under","==":"the same as"}
def fine(p,i):
    l=p["code"][i];b=l.strip();M=lambda r:re.fullmatch(r,b);dep=l[:1]==" ";o=None
    q=lambda s:s.strip('"')
    if b=="continue": o="This line skips to the next item. That's right here."
    elif b=="return True" or b=="return False": o=f"This line hands back {b.split()[1]}. It's in the right place."
    elif m:=M(r"elif (\w+) (\S+) (\S+):"): o=f"`elif` checks this only when the lines above were false. It asks whether `{m[1]}` is {OPS[m[2]]} {q(m[3])}, which is right."
    elif m:=M(r"while (.+):"): o=f"This loop repeats while `{m[1]}` is true. That's right."
    elif m:=M(r"for (\w+) in range\((\d+)\):"): o=f"This loop repeats {m[2]} times, which is what the goal asks for."
    elif m:=M(r"print\((\d+ \* \w+)\)"): o=f"This line works out `{m[1]}` and shows it. That's right."
    elif m:=M(r"def (\w+)\(\):"): o=f"This line starts a function called `{m[1]}`. The empty parentheses mean it needs nothing to work with."
    elif m:=M(r"(\w+)\(\)"): o=f"This line runs the function `{m[1]}`. That's right."
    elif m:=M(r'(\w+) = ""'): o=f"This line starts `{m[1]}` as empty text, ready to be added to. That's right."
    elif m:=M(r"(\w+) = \[\]"): o=f"This line starts `{m[1]}` as an empty list, ready to be added to. That's right."
    elif m:=M(r"(\w+) = \{.*\}"): o=f"This line stores a dictionary under the name `{m[1]}`. Each label has its own number. That's right."
    elif m:=M(r"(\w+) = sum\((\w+)\)"): o=f"This line adds up everything in `{m[2]}` and stores it as `{m[1]}`. That's right."
    elif m:=M(r"(\w+) = (word|item)"): o=f"This line remembers the new best {m[2]}. That's right."
    elif m:=M(r"(\w+) = \1 - (\w+)"): o=f"This line takes {m[2] if m[2].isdigit() else '`'+m[2]+'`'} away from `{m[1]}`. That's right."
    elif m:=M(r'return "(.*)"'): o=f"This line hands back the text \"{m[1]}\". That's right."
    elif b=="else:": o="`else:` runs the lines pushed in under it when the `if` isn't true. It doesn't need a question."
    elif m:=M(r"if (\w+):"): o=f"This line asks whether `{m[1]}` is True. That's a correct way to ask."
    elif m:=M(r"if (\w+) (\S+) (\S+):"): o=f"This line asks whether `{m[1]}` is {OPS[m[2]]} {q(m[3])}. That's the right question to ask."
    elif m:=M(r"for (\w+) in range\((\d+), (\d+)\):"): o="This loop repeats the right number of times."
    elif m:=M(r"for (\w+) in (\w+):"): o=f"This loop goes through `{m[2]}` one item at a time and calls each one `{m[1]}`."
    elif m:=M(r"def (\w+)\((.*)\):"): o=f"This line starts a function called `{m[1]}`. It takes the right inputs."
    elif m:=M(r"return (.+)"): o=f"This line hands back `{m[1]}`, which is the right answer to give."
    elif m:=M(r'print\("([^"]*)"\)'): o=f"This line shows the message \"{m[1]}\". It has both quote marks and is in the right place."
    elif m:=M(r"print\(len\((\w+)\)\)"): o=f"This line counts the items in `{m[1]}` and shows how many there are."
    elif m:=M(r"print\((\w+)\)"): o=f"This line shows what's stored under `{m[1]}`. That's what the goal asks for here."
    elif m:=M(r"print\((\w+)\((.*)\)\)"): o=f"This line uses `{m[1]}` with the right values and shows the answer."
    elif m:=M(r"print\((.+)\)"): o=f"This line works out `{m[1]}` and shows the answer. The math is right."
    elif m:=M(r"(\w+) = \[.*\]"): o=f"This line stores a list under the name `{m[1]}`. The brackets, commas and values are right."
    elif m:=M(r'(\w+) = "([^"]*)"'): o=f"This line stores the text \"{m[2]}\" under the name `{m[1]}`. The quotes are right."
    elif m:=M(r"(\w+) = (\d+|True|False)"): o=f"This line stores {m[2]} under the name `{m[1]}`. There's nothing wrong with it."
    elif m:=M(r"(\w+) = \1 \+ (\w+)"): o=f"This line adds {m[2] if m[2].isdigit() else '`'+m[2]+'`'} to `{m[1]}`. That's the right way to add on."
    elif m:=M(r"(\w+) = (\w+)\((.*)\)"): o=f"This line uses `{m[2]}` with the right values and stores the answer as `{m[1]}`."
    elif m:=M(r"(\w+) = (\w+)\[0\]"): o=f"This line starts with the first item in the list. That's a sensible place to start."
    elif m:=M(r"(\w+) = item"): o=f"This line remembers the new best item. That's right."
    elif m:=M(r"(\w+) = (.+)"): o=f"This line works out `{m[2]}` and stores the answer as `{m[1]}`. The math is right."
    else: raise Exception(b)
    bad=p["code"][p["line"]-1].strip();m=re.match(r"(\w+) ==? ",bad)
    if m and i>=p["line"] and re.search(rf"\b{m[1]}\b",re.sub(r'"[^"]*"',"",b)): o+=f" It goes wrong only because it uses `{m[1]}`, which line {p['line']} gets wrong."
    return o
def quick(lines):
    f=io.StringIO()
    try:
        with contextlib.redirect_stdout(f): exec(compile("\n".join(lines),"p","exec"),{})
    except BaseException: return f.getvalue(),True
    return f.getvalue(),False
def real(lines):
    r=subprocess.run([sys.executable,"-I","-S","-c","\n".join(lines)+"\n"],capture_output=True,text=True,timeout=10);e=r.stderr.strip().splitlines()
    ln=re.findall(r"line (\d+)",r.stderr);return r.stdout.rstrip("\n"),e[-1] if e else "",int(ln[-1 if e and not e[-1].startswith(("Syntax","Indent")) else 0]) if ln else 0
def plain(e,ln):
    if not e: return ""
    if e.startswith("NameError"): return f"Python stopped at line {ln}. It found a word it didn't recognize."
    if e.startswith("IndentationError"): return f"Python stopped before running anything. It expected line {ln} to be pushed in."
    if "unterminated string" in e: return f"Python stopped before running anything. On line {ln}, some text starts or ends without its matching quote."
    if e.startswith("SyntaxError"): return f"Python stopped before running anything. It couldn't make sense of line {ln}."
    if e.startswith("IndexError"): return f"Python stopped at line {ln}. It asked for a list item that doesn't exist."
    if e.startswith("TypeError"): return f"Python stopped at line {ln}. It can't mix text and numbers this way."
    raise Exception(e)
