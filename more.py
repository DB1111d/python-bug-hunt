"""New templates. Each returns one puzzle; T(slot) registers it. W(text, why it is wrong, the line it would make)."""
from gen import *
import gen
NEW={i:[] for i in range(1,11)}
def T(q): return lambda f:(NEW[q].append(f),f)[1]
W=lambda *a:a
def two(d): return ch(list(d.items())) if isinstance(d,dict) else ch(d)
def pick(cat,k): return R.sample(WORDS[cat],k)
LC=["pet","color","fruit","drink","sport","season","day","month"]
def lst(name,items): return f"{name} = [{', '.join(chr(34)+i+chr(34) if isinstance(i,str) else str(i) for i in items)}]"
def pr(s): return f'print("{s}")'
up=lambda l:W("The line should be pushed in","Only lines that belong under a line ending in a colon are pushed in. This one doesn't.",S+l)
# ================= 1 wrong numbers
def val(goal,vs,rest,kind="Wrong numbers",which=None,bad=None,why=None):
    i=which if which is not None else n(0,len(vs)-1);nm,x=vs[i];s=str(x)
    b=bad or (x+ch([10,-10,100]) if len(s)==4 else int(s[::-1]) if len(s)>1 and s!=s[::-1] and s[-1]!="0" else x+ch([1,2,3,10]));o=[v for j,(_,v) in enumerate(vs) if j!=i and v not in(x,b)] or [x+1]
    code=[f"{a} = {c}" for a,c in vs];code[i]=f"{nm} = {b}";a=o[0]
    return P(goal,code+rest,i+1,f"{nm} = {x}",why or f"The goal says {x}, but the code stores {b}. The rest works. It was just given the wrong number.",f"`{nm}` should be {x}, not {b}",[W(f"`{nm}` should be {a}, not {b}",f"`{nm}` does hold the wrong number, but it should be {x}, not {a}. Check the goal again.",f"{nm} = {a}"),qnum(b,f'{nm} = "{b}"'),eq2(f"{nm} == {b}")],["name = number","To store a number: a name, one equals sign, then the number."],kind)
@T(1)
def a():
    u,v,w=R.sample(range(3,60),3);t=ch(["points","miles","pages","laps","steps"]);d=ch([("monday","tuesday","wednesday"),("round_one","round_two","round_three"),("morning","noon","night"),("spring","summer","autumn")]);return val(f"Add up the {t}: {u} for {d[0].replace('_',' ')}, {v} for {d[1].replace('_',' ')} and {w} for {d[2].replace('_',' ')}. Show the total.",list(zip(d,(u,v,w))),[f"print({' + '.join(d)})"])
@T(1)
def b():
    nm,x,big,small=ch([("minutes_in_hour",60,"hours","minutes"),("days_in_week",7,"weeks","days"),("months_in_year",12,"years","months"),("hours_in_day",24,"days","hours"),("eggs_in_dozen",12,"dozens","eggs"),("cents_in_dollar",100,"dollars","cents")]);k=n(2,30,x);bad={60:ch([50,100]),7:ch([5,8]),12:ch([10,21]),24:ch([12,42]),100:ch([10,60])}[x];one=nm.split("_in_")[1]
    return val(f"There are {x} {small} in {'an' if one=='hour' else 'a'} {one}. Show how many {small} are in {k} {big}.",[(nm,x),(big,k)],[f"print({nm} * {big})"],which=0,bad=bad)
@T(1)
def c():
    y,k=n(1950,2025),n(3,60);w=ch(["house was built","song came out","school opened","tree was planted","bridge opened"]);return val(f"The {w} in {y}. Show the year {k} years later.",[("start_year",y),("years",k)],["print(start_year + years)"])
@T(1)
def d():
    u,v,w=n(20,60),n(3,15),n(3,15);x=ch(["bus","train","boat","elevator","museum"]);return val(f"There are {u} people on the {x}. {v} get on and {w} get off. Show how many are there now.".replace("on the museum","in the museum").replace("on the elevator","in the elevator"),[("people",u),("on",v),("off",w)],["people = people + on - off","print(people)"])
@T(1)
def e():
    u,v=n(6,11),n(13,22);x=ch(["shop","library","pool","cafe","gym","market"]);return val(f"The {x} opens at hour {u} and closes at hour {v}. Show both hours.",[("opens",u),("closes",v)],["print(opens)","print(closes)"])
@T(1)
def f():
    born=n(1940,2015);now=n(2020,2040);p=ch(PEOPLE);return val(f"{p} was born in {born}. Show how old {p} turns in {now}.",[("born",born),("year",now)],["print(year - born)"])
# ================= 2 quotes and small typing slips
SAY=["It's sunny","Don't forget","That's all","Let's go","You're early","I'm ready","We're open","It's a tie","Can't stop now","Here's your change"]
PHR=["Good morning","Well done","See you soon","Please wait","Thank you","Come back later","Nice to meet you","Take a seat","Dinner is ready","Game on","Have fun","Mind the step"]
def around(bad_i,line,extra=True):
    """put a line among harmless neighbours"""
    c1=ch(LC);w=ch(WORDS[c1]);h=ch(GREET);code=[f'{c1} = "{w}"',f"print({c1})"];m=n(0,2)
    if m==0: return [line]+code,1,lambda g:f"{g} Then show the {c1}, which is {w}."
    if m==1: return code+[line],3,lambda g:f"Show the {c1}, which is {w}. Then "+g[0].lower()+g[1:]
    return code[:1]+[line]+code[1:],2,lambda g:f"{g} Then show the {c1}, which is {w}."
PT=['print("text")',"To show text: put it in quotes, inside the parentheses."]
@T(2)
def a():
    s=ch(SAY);l=f"print('{s}')";code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),"The apostrophe in the text is the same mark as the quotes. So Python thinks the text ends early. Double quotes on the outside fix it.","The outside quotes should be double quotes",[W("The apostrophe should be removed","That would misspell the word. Double quotes on the outside let you keep it.",None),W("The text should have no quotes at all","This is text, so it needs a quote mark on both sides.",f"print({s})"),up(l)],['print("It\'s here")',"If the text has an apostrophe, put double quotes around it."],"Missing quotes")
@T(2)
def b():
    s=ch(PHR+GREET);l=ch([f"print(\"{s}')",f"print('{s}\")"]);code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),"The text opens with one kind of quote mark and closes with the other. Python needs the same kind at both ends.","The two quote marks don't match",[W("The text should have no quotes at all","This is text, so it needs a matching quote mark on both sides.",f"print({s})"),W("The parentheses should be removed","`print` always needs parentheses around the thing it shows.",l.replace("(","").replace(")","")),up(l)],['"text"  or  \'text\'',"Use the same kind of quote mark at both ends."],"Missing quotes")
@T(2)
def c():
    s=ch(PHR);l=f"print({s})";code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),f"{s} is text, so it needs quotes. Without them, Python tries to read each word as code.",f"The words {s} need quotes around them",[W("`print` needs quotes around it","`print` is a Python command, and commands never have quotes.",f'"print"({s})'),W("There should be no spaces between the words","Spaces are fine inside quoted text. The missing quotes are the problem.",f"print({s.replace(' ','')})"),up(l)],PT,"Missing quotes")
@T(2)
def d():
    s=ch(PHR+GREET);l=f'print("{s})"';code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),"The closing quote comes after the parenthesis, so the parenthesis became part of the text. The quote must close first.","The closing quote should come before the `)`",[W("The opening quote should be removed","Text needs a quote mark on both sides. The closing one is just in the wrong place.",f'print({s})"'),W("`print` needs quotes around it","`print` is a Python command, and commands never have quotes.",f'"print"("{s})"'),up(l)],PT,"Missing quotes")
@T(2)
def e():
    s=ch(PHR+GREET);l=f'print("{s}"';code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),"Parentheses come in pairs. This line opens one and never closes it.","A closing `)` is missing at the end",[W("A quote mark is missing at the end of the text","Both quote marks are there. Count them.",None),W("The opening `(` should be removed","`print` needs parentheses on both sides of what it shows.",f'print"{s}"'),up(l)],PT,"Missing marks")
@T(2)
def f():
    s=ch(PHR+GREET);l=ch(["Print","PRINT"])+f'("{s}")';w=l.split("(")[0];code,ln,g=around(0,l);return P(g(f'Show "{s}".'),code,ln,pr(s),f"Capital letters matter in Python. It knows `print`, but not `{w}`.",f"`{w}` should be `print`, in small letters",[W("The quotes should be removed","The message is text, so it needs its quotes.",l.replace('"',"")),W(f"`{w}` needs quotes around it","Commands never have quotes.",f'"{w}"("{s}")'),up(l)],PT,"Spelling and capitals")
@T(2)
def g():
    s=ch(PHR+GREET);w=ch(["pirnt","prnt","pint","prin","printt","pritn"]);l=f'{w}("{s}")';code,ln,gg=around(0,l);return P(gg(f'Show "{s}".'),code,ln,pr(s),f"The command is spelled `print`. Python can't guess what `{w}` means.",f"`{w}` should be spelled `print`",[W("The quotes should be removed","The message is text, so it needs its quotes.",f"{w}({s})"),W("The parentheses should be removed","`print` always needs parentheses around the thing it shows.",f'{w}"{s}"'),up(l)],PT,"Spelling and capitals")
# ================= 3 writing a question
def ask():
    """a stored value, a true question about it, and a message"""
    if n(0,1): v=ch(LC);w=ch(WORDS[v]);m=ch(["Good choice","It's a match","That's my favorite","Yes please"]);return v,f'{v} = "{w}"',f'"{w}"',m,f"the {v} is {w}"
    v,x,m=ch([("age",n(18,70),"Happy birthday"),("score",n(50,100),"Perfect score"),("floor",n(2,40),"Your floor"),("room",n(100,900),"This is your room"),("level",n(5,30),"Final level"),("page",n(10,300),"You found it"),("seat",n(1,90),"This is your seat")]);return v,f"{v} = {x}",str(x),m,f"the {v} is {x}"
def q(badf,fixf,why,true,wrong,syn,kind="Writing an if",other=None):
    v,st,val_,m,g=ask();code=[st];goal=f'Show "{m}" when {g}.'
    if n(0,1): h=ch(["Checking","One moment","Let's see"]);code.append(pr(h));goal=f'Show "{h}". Then show "{m}" when {g}.'
    b,fx=badf(v,val_),fixf(v,val_);ln=len(code)+1;code+=[b,S+pr(m)]
    return P(goal,code,ln,fx,why(v,val_),true(v,val_),wrong(v,val_,b),syn,kind)
IFS=["if name == value:","An if line: the word if, a question, and a colon at the end."]
good=lambda v,x:f"if {v} == {x}:"
Qv=lambda v,l:qname(v,l.replace(v,f'"{v}"',1))
@T(3)
def a(): return q(lambda v,x:f"if {v} == {x}",good,lambda v,x:"An `if` line must end with a colon. It tells Python that the lines under it belong to it.",lambda v,x:"It needs a colon at the end",lambda v,x,b:[W("It needs `=`, not `==`","This line asks a question, so `==` is right. One `=` is only for storing.",b.replace("==","=")),Qv(v,b),up(b)],IFS)
@T(3)
def b(): return q(lambda v,x:f"If {v} == {x}:",good,lambda v,x:"Capital letters matter in Python. It knows `if`, but not `If`.",lambda v,x:"`If` should be `if`, in small letters",lambda v,x,b:[W("It needs `=`, not `==`","This line asks a question, so `==` is right. One `=` is only for storing.",b.replace("==","=")),W("The colon should be removed","Every `if` line needs its colon.",b[:-1]),up(b)],IFS,"Spelling and capitals")
@T(3)
def c(): return q(lambda v,x:f"if {v} === {x}:",good,lambda v,x:"Two equals signs ask \"are these the same?\" Python doesn't have a version with three.",lambda v,x:"It has one equals sign too many",lambda v,x,b:[W("It should have only one equals sign","One `=` is only for storing. A question needs two.",b.replace("===","=")),W("The colon should be removed","Every `if` line needs its colon.",b[:-1]),Qv(v,b)],IFS,"= and == mixed up")
@T(3)
def d(): return q(lambda v,x:f"if {v} == {x} then:",good,lambda v,x:"Some languages use the word \"then\". Python doesn't. The colon does that job.",lambda v,x:"The word `then` should be removed",lambda v,x,b:[W("The colon should be removed","Every `if` line needs its colon.",b[:-1]),W("It needs `=`, not `==`","This line asks a question, so `==` is right.",b.replace("==","=")),up(b)],IFS)
@T(3)
def e(): return q(lambda v,x:f"if {v} = = {x}:",good,lambda v,x:"The two equals signs must touch. With a space between them, Python sees two separate marks.",lambda v,x:"There should be no space inside `==`",lambda v,x,b:[W("It should have only one equals sign","One `=` is only for storing. A question needs two.",b.replace("= =","=")),W("The colon should be removed","Every `if` line needs its colon.",b[:-1]),Qv(v,b)],IFS,"= and == mixed up")
@T(3)
def f():
    v,op,lim,m,z,w=ch([c for c in NUMC if "=" in c[1]]+[("age",">=",18,"You can vote","Not yet","at least"),("points",">=",100,"You win a prize","Keep playing","at least"),("bag","<=",20,"Bag is fine","Too heavy","up to"),("speed","<=",30,"Good speed","Slow down","up to")]);lim+=ch([0,1,2,5]);x=lim+n(1,9)*(1 if op==">=" else -1);b=f"if {v} {op[::-1]} {lim}:";code=[f"{v} = {x}",b,S+pr(m)]
    return P(f'Show "{m}" when the {v} is {w} {lim}.',code,2,f"if {v} {op} {lim}:",f"The equals sign always comes second: `{op}`. Python doesn't understand `{op[::-1]}`.",f"`{op[::-1]}` should be `{op}`",[W(f"`{op[::-1]}` should be `=`","One `=` is only for storing. It can't ask a question.",f"if {v} = {lim}:"),W("The colon should be removed","Every `if` line needs its colon.",b[:-1]),up(b)],[f"if name {op} number:",f"{op} means \"{w}\". The equals sign comes second."],"Writing an if")
@T(3)
def g():
    v,st,x,m,gg=ask();z=ch(["Something else","Not this time","Try again","No match"]);b=ch([f"else {v} != {x}:","else if:"]);code=[st,f"if {v} == {x}:",S+pr(m),b,S+pr(z)]
    return P(f'Show "{m}" when {gg}. Otherwise show "{z}".',code,4,"else:","`else` means \"in every other case\". It never asks a question of its own.","It should just say `else:`",[W("`else` should be `if`","A second `if` needs its own question. `else` covers every other case.","if:"),W("The colon should be removed","Every `else` line needs its colon.",b[:-1]),W("The line should be pushed in","`else` lines up with its `if`, at the left edge.",S+b)],["if question:\n    ...\nelse:","else stands alone, with just a colon."],"Writing an if")
@T(3)
def h():
    v=ch(LC);w,o=pick(v,2);m=ch(["That's different","Something new","Not the usual one"]);b=f'if {v} =! "{w}":';return P(f'Show "{m}" when the {v} is not {w}.',[f'{v} = "{o}"',b,S+pr(m)],2,f'if {v} != "{w}":',"\"Not the same as\" is written `!=`, with the exclamation mark first.","`=!` should be `!=`",[W("`=!` should be `==`","`==` asks if they are the same. The goal asks if they are different.",f'if {v} == "{w}":'),W(f"{w} should have no quotes",f"{w} is text, so its quotes are right.",b.replace('"',"")),up(b)],['if name != "text":',"!= means \"is not the same as\"."],"Writing an if")
# ================= 4 spacing, with an error
IND=["if question:\n    print(\"message\")","Lines under a line ending in a colon start with 4 spaces."]
LEFT=['name = "text"\nprint(name)',"Ordinary lines start at the left edge, with no spaces."]
@T(4)
def a():
    v=ch(LC);w=ch(WORDS[v]);h=ch(PHR);code=[pr(h),f'{v} = "{w}"',f"print({v})"];i=n(1,2);fx=code[i];code[i]=S+fx
    return P(f'Show "{h}". Then store the {v} {w} and show it.',code,i+1,fx,"This line is pushed in for no reason. Only lines under a line ending in a colon should be pushed in.","It should not be pushed in",[W("It should be pushed in further","Any spaces here confuse Python. It should start at the left edge.",S*2+fx),W("The line above should end in a colon","The line above is an ordinary line, so it has no colon.",None),qname(v,S+fx.replace(v,f'"{v}"',1))],LEFT,"Spacing")
@T(4)
def b():
    k=n(2,6);h=ch(PHR+GREET+["Knock knock","Clap your hands","Hip hip hooray","Jump"]);b_=pr(h);end=ch([None,"All done","Finished","The end"]);code=[f"for turn in range({k}):",b_]+([pr(end)] if end else [])
    return P(f'Show "{h}" {k} times.'+(f' Then show "{end}" once.' if end else ""),code,2,S+b_,"The line under a `for` must be pushed in. That's how Python knows what to repeat.","It should be pushed in, under the `for`",[noquotes(b_),W("It should say `for`, not `print`","This line shows a message, so `print` is right.",b_.replace("print","for")),noparen(b_)],["for turn in range(3):\n    print(\"again\")","The pushed-in line repeats. range(3) means 3 times."],"Spacing")
def block():
    v,m,_=ch(COND);m2={"raining":"Wear boots","is_open":"Grab a basket","dark":"Close the curtains","hungry":"Wash your hands","alarm":"Get dressed","winner":"Collect your prize","late":"Take the bus","cold":"Bring gloves"}[v];p=ch(PEOPLE);return v,m,m2,p
@T(4)
def c():
    v,m,m2,p=block();k=ch([2,3,1]);fx=S+pr(m2);b_=" "*k+pr(m2);return P(f'Show the name {p}. Then show "{m}" and "{m2}" when `{v}` is True.',[pr(p),f"{v} = True",f"if {v}:",S+pr(m),b_],5,fx,f"Lines in the same group must start at exactly the same place. This one has {k} space{'s' if k>1 else ''}, but the line above has 4.","It needs 4 spaces, like the line above",[W("It should have 8 spaces","It should line up with the line above, which has 4.",S*2+pr(m2)),noquotes(b_),W("It should say `if`, not `print`","This line shows a message, so `print` is right.",b_.replace("print","if"))],["if question:\n    first line\n    second line","Lines in the same group line up exactly."],"Spacing")
@T(4)
def d():
    v,m,m2,p=block();b_=S*2+pr(m2);return P(f'Show the name {p}. Then show "{m}" and "{m2}" when `{v}` is True.',[pr(p),f"{v} = True",f"if {v}:",S+pr(m),b_],5,S+pr(m2),"This line is pushed in further than the one above it. They belong to the same group, so they must line up.","It is pushed in too far",[W("It should be pushed in even further","It must line up with the line above, not move further away.",S*3+pr(m2)),noquotes(b_),W("The line above should end in a colon","The line above shows a message. Only lines like `if` and `else` end in a colon.",None)],["if question:\n    first line\n    second line","Lines in the same group line up exactly."],"Spacing")
@T(4)
def e():
    v,m,z=ch(COND);t=ch([True,False]);p=ch(PEOPLE);return P(f'Show the name {p}. Then show "{m}" when `{v}` is True. Otherwise show "{z}". Right now it is {t}.',[pr(p),f"{v} = {t}",f"if {v}:",S+pr(m),S+"else:",S+pr(z)],5,"else:","`else` must line up with its `if`. Here it's pushed in, so Python can't tell which `if` it belongs to.","It should line up with the `if`",[W("It should be pushed in further","It needs to move the other way, to line up with the `if`.",S*2+"else:"),W("The colon should be removed","Every `else` line needs its colon.",S+"else"),W("`else` should be `if`","A second `if` would need its own question.",S+"if:")],["if question:\n    ...\nelse:\n    ...","if and else start at the same place."],"Spacing")
@T(4)
def f():
    p=ch(PEOPLE);nm,msg=ch([("greet","Hello there"),("say_goodbye","See you soon"),("cheer","Go team"),("warn","Watch out"),("thank","Thank you")]);b_=pr(msg);code=[f"def {nm}():",b_,pr(p),f"{nm}()"];return P(f'Make a function called `{nm}` that shows "{msg}". Show the name {p}, then use the function.',code,2,S+b_,"The lines inside a function must be pushed in. That's how Python knows what the function does.","It should be pushed in, under the `def`",[noquotes(b_),noparen(b_),W("It should say `def`, not `print`","`def` starts a function. This line shows a message, so `print` is right.",b_.replace("print","def"))],["def name():\n    print(\"message\")","def makes a function. Its lines are pushed in."],"Spacing")
@T(4)
def g():
    s,mid,A,B,C=ch([(n(1,99),40,"Hot","Warm","Cold")]+[(n(1,99),50,"Gold","Silver","Bronze"),(n(1,99),45,"Large","Medium","Small"),(n(1,99),55,"Expert","Good","Beginner")]);hi=mid+30;v={"Hot":"temperature","Gold":"rating","Large":"size","Expert":"score"}[A];L=[f"{v} = {s}",f"if {v} > {hi}:",S+pr(A),f"elif {v} > {mid}:",S+pr(B),"else:",S+pr(C)];i=ch([2,4,6]);fx=L[i];L[i]=fx.strip();u=["if","elif","else"][(i-2)//2]
    return P(f'Show "{A}" when the {v} is over {hi}. If not, show "{B}" when it\'s over {mid}. Otherwise show "{C}". Test it with {s}.',L,i+1,fx,f"This message belongs to the `{u}` above it, so it must be pushed in.",f"It should be pushed in, under the `{u}`",[noquotes(L[i]),noparen(L[i]),W("It should say `if`, not `print`","This line shows a message, so `print` is right.",L[i].replace("print","if"))],["if first:\n    ...\nelif second:\n    ...\nelse:\n    ...","elif means \"if not, then check this\"."],"Spacing")
@T(4)
def h():
    v=ch(LC);w=ch(WORDS[v]);num=n(2,90);x=ch(["score","price","age","seat"]);code=[S+f'{v} = "{w}"',f"{x} = {num}",f"print({v})",f"print({x})"];return P(f"Store the {v} {w} and the {x} {num}, then show both.",code,1,code[0].strip(),"The first line is pushed in, but there's nothing above it to belong to. It should start at the left edge.","It should not be pushed in",[W(f"{w} should have no quotes",f"{w} is text, so its quotes are right.",S+f"{v} = {w}"),W("It should be pushed in further","Any spaces here confuse Python. It should start at the left edge.",S+code[0]),W("It needs `==`, not `=`","This line stores something, so one `=` is right.",code[0].replace("=","=="))],LEFT,"Spacing")
# ================= 5 silent mistakes
@T(5)
def a():
    A,B,res,op,o,g,x,y=ch([("money","spent","left","-","+","You have ${x} and spend ${y}. Show how much is left.",n(30,90),n(3,29)),("cookies","eaten","left","-","+","There are {x} cookies and {y} get eaten. Show how many are left.",n(12,40),n(2,11)),("price","count","total","*","+","Show the total cost of {y} tickets at ${x} each.",n(3,30),n(3,12)),("rows","chairs","total","*","+","Show how many chairs there are in {x} rows of {y}.",n(3,12),n(4,15)),("boys","girls","children","+","*","There are {x} boys and {y} girls. Show how many children there are.",n(3,20),n(3,20)),("age","years","future_age","+","-","Someone is {x}. Show how old they will be in {y} years.",n(20,60),n(2,19)),("sweets","friends","each","//","*","Share {x} sweets equally between {y} friends. Show how many each one gets.",0,n(2,8))])
    if x==0: x=y*n(3,9)
    third="*" if op!="*" and o!="*" else ("-" if "-" not in(op,o) else "//");b_=f"{res} = {A} {o} {B}";say={"+":"adds","-":"takes away","*":"multiplies","//":"divides"}
    return P(g.format(x=x,y=y),[f"{A} = {x}",f"{B} = {y}",b_,f"print({res})"],3,f"{res} = {A} {op} {B}",f"`{o}` {say[o]}, but this goal needs `{op}`, which {say[op]}. Python doesn't complain. It just gives the wrong answer.",f"`{o}` should be `{op}`",[W(f"`{o}` should be `{third}`",f"`{third}` {say[third]}. That isn't what the goal needs either.",f"{res} = {A} {third} {B}"),eq2(f"{res} == {A} {o} {B}"),up(b_)],[f"answer = first {op} second",f"{op} {say[op]}."],"Wrong signs")
@T(5)
def b():
    A,B=R.sample(["points","lives","coins","keys","gems","stars"],2);x,y=n(2,30),n(31,60);k=n(2,20,x);b_=f"{B} = {B} + {k}";return P(f"Start with {x} {A} and {y} {B}. Add {k} to the {A} only. Then show both.",[f"{A} = {x}",f"{B} = {y}",b_,f"print({A})",f"print({B})"],3,f"{A} = {A} + {k}",f"The goal says to change the {A}, but this line changes the {B}.",f"It should change `{A}`, not `{B}`",[W("`+` should be `-`","The goal says to add, so `+` is right.",f"{B} = {B} - {k}"),eq2(f"{B} == {B} + {k}"),W(f"{k} should be {x}",f"The goal says to add {k}. The number is right.",f"{B} = {B} + {x}")],["name = name + 5","To add to what's stored: use the same name on both sides."],"Wrong names")
@T(5)
def c():
    v,A,B,hi,lo=ch([("score","Top marks","Pass",n(85,95),50),("speed","Way too fast","Too fast",n(75,90),n(50,60)),("temperature","Very hot","Warm",n(33,38),n(20,25)),("order","Free gift","Free delivery",n(90,120),n(30,60)),("points","Gold badge","Silver badge",n(80,99),n(40,60))]);x=hi+n(1,9);b_=f"if {v} > {lo}:";return P(f'Show "{A}" when the {v} is over {hi}. If not, show "{B}" when it\'s over {lo}. Show only one message. Test it with {x}.',[f"{v} = {x}",f"if {v} > {hi}:",S+pr(A),b_,S+pr(B)],4,f"elif {v} > {lo}:",f"Two separate `if` lines are two separate questions, and {x} passes both. `elif` means \"if not, then check this\", so only one message shows.","`if` should be `elif`",[W(f"{lo} should be {hi}",f"The goal says over {lo} for this message. The number is right.",f"if {v} > {hi}:"),W("The line should be pushed in","Then it would only run when the first question is true, which is the opposite of the goal.",None),W("`if` should be `else`","`else` can't ask a question. This message has its own rule.",f"else {v} > {lo}:")],["if first:\n    ...\nelif second:\n    ...","elif is only checked when the lines above it were false."],"Writing an if")
@T(5)
def d():
    x,y=n(2,40)*2,n(2,40)*2
    if x==y: return None
    A,B=ch([("monday","tuesday"),("test_one","test_two"),("first","second"),("home","away"),("left_side","right_side")]);b_=f"average = {A} + {B} / 2";return P(f"Show the average of {x} and {y}. Add them, then divide by 2.",[f"{A} = {x}",f"{B} = {y}",b_,"print(average)"],3,f"average = ({A} + {B}) / 2",f"Python divides before it adds. So only `{B}` gets divided by 2. Parentheses make it add first.",f"`{A} + {B}` needs parentheses around it",[W("2 should be 1","Dividing by 1 changes nothing. There are 2 numbers, so 2 is right.",f"average = {A} + {B} / 1"),W("`/` should be `*`","`*` multiplies. An average needs dividing.",f"average = {A} + {B} * 2"),eq2(f"average == {A} + {B} / 2")],["(a + b) / 2","Python multiplies and divides first. Parentheses change the order."],"Wrong signs")
@T(5)
def e():
    it=ch(ITEMS);k=n(3,9);x=k*n(3,9)+n(1,k-1)
    if x//k==x%k: return None
    b_=f"extra = {it} // friends";return P(f"Share {x} {it} equally between {k} friends. Show how many are left over.",[f"{it} = {x}",f"friends = {k}",b_,"print(extra)"],3,f"extra = {it} % friends",f"`//` tells you how many each friend gets. `%` tells you what's left over, which is what the goal asks for.","`//` should be `%`",[W("`//` should be `-`",f"That takes the friends away from the {it}. It doesn't share anything.",f"extra = {it} - friends"),W("`//` should be `*`","`*` multiplies. Sharing needs dividing.",f"extra = {it} * friends"),eq2(f"extra == {it} // friends")],["extra = total % size","// gives the whole share. % gives what's left over."],"Wrong signs")
@T(5)
def f():
    A,B=R.sample([c for c in COND if c[0]!="winner"],2);v,m=A[0],A[1];w=B[0];t=ch([True,False]);b_=f"if {w}:";return P(f'Show "{m}" when `{v}` is True. Always show "Done". Right now `{v}` is {t}.',[f"{v} = {t}",f"{w} = {not t}",b_,S+pr(m),pr("Done")],3,f"if {v}:",f"This line asks about `{w}`, but the goal is about `{v}`.",f"It should ask about `{v}`, not `{w}`",[W("`if` should be `else`","This line asks a question, so `if` is right.",f"else {w}:"),W("The colon should be removed","Every `if` line needs its colon.",f"if {w}"),qname(w,None)],["if name:","This asks: is the thing stored under name True?"],"Wrong names")
@T(5)
def g():
    x,p=n(3,20)*10,n(1,9);A=ch(["price","bill","ticket","meal"]);k=n(2,6);b_=f"total = {A} + fee * people";y=p
    return P(f"Each of {k} people pays ${x} plus a ${y} fee. Show what they pay altogether.",[f"{A} = {x}",f"fee = {y}",f"people = {k}",b_,"print(total)"],4,f"total = ({A} + fee) * people",f"Python multiplies before it adds, so only the fee is multiplied by {k}. Parentheses make it add first.",f"`{A} + fee` needs parentheses around it",[W("`*` should be `+`","Each person pays the full amount, so multiplying is right.",f"total = {A} + fee + people"),W("`+` should be `-`","The fee is extra, so adding is right.",f"total = {A} - fee * people"),eq2(f"total == {A} + fee * people")],["(a + b) * c","Python multiplies and divides first. Parentheses change the order."],"Wrong signs")
# ================= 6 text and numbers
FS=['print(f"Hi {name}")',"The f before the quotes tells Python to fill in anything inside { }."]
@T(6)
def a():
    p=ch(PEOPLE);h=ch(["Hello,","Welcome,","Goodbye,","Well done,","Good luck,","Thank you,","Player:","Winner:"]);b_=f'print("{h}" + name)';return P(f"Show the greeting and the name with a space between them, like this: {h} {p}",[f'name = "{p}"',b_],2,f'print("{h} " + name)',"`+` joins text exactly as it is and never adds a space. The space has to go inside the quotes.",f'There should be a space inside "{h}"',[W("`+` should be `-`","`-` only works on numbers. `+` is right for joining text.",b_.replace("+","-")),qname("name",f'print("{h}" + "name")'),W("There should be more spaces around the `+`","Spaces outside the quotes make no difference.",f'print("{h}"  +  name)')],['"Hello, " + name',"Put the space inside the quotes."],"Text and numbers")
def fcase():
    v,s,x=ch([("age","is {} years old",n(5,90)),("score","scored {} points",n(10,900)),("floor","lives on floor {}",n(2,40)),("seat","is in seat {}",n(1,90)),("coins","has {} coins",n(3,500)),("steps","walked {} steps",n(900,9000))]);p=ch(PEOPLE);return v,s,x,p
@T(6)
def b():
    v,s,x,p=fcase();t=f"{p} "+s.format("{"+v+"}");b_=f'print("{t}")';return P(f"Show this, using what's stored under `{v}`: {p} {s.format(x)}",[f"{v} = {x}",b_],2,f'print(f"{t}")',f"Without an `f` before the quotes, Python shows {{{v}}} exactly as written. The `f` tells it to fill in the number.","It needs an `f` before the quotes",[W("The curly brackets should be removed",f"Then Python would show the word {v}, not the number.",f'print("{p} {s.format(v)}")'),W("The quotes should be removed","The message is text, so it needs its quotes.",b_.replace('"',"")),up(b_)],FS,"Text and numbers")
@T(6)
def c():
    v,s,x,p=fcase();b_=f'print(f"{p} {s.format(v)}")';return P(f"Show this, using what's stored under `{v}`: {p} {s.format(x)}",[f"{v} = {x}",b_],2,'print(f"'+p+" "+s.format("{"+v+"}")+'")',f"Python only fills in names inside curly brackets. Here it just shows the word {v}.",f"The second-to-last word needs work: `{v}` needs curly brackets around it".split(": ")[1],[W("The `f` should be removed","The `f` is needed. It tells Python to fill things in.",b_.replace("(f","(")),W(f"`{v}` needs quotes around it","It's already inside the quotes. It needs { } so Python fills it in.",None),up(b_)],FS,"Text and numbers")
@T(6)
def d():
    c_=ch(LC);w=ch(WORDS[c_])
    if len(w)==len(c_): return None
    b_=f'print(len("{c_}"))';h=ch([None,"Letters:"]);return P((f'Show "{h}" and then show' if h else "Show")+f" how many letters are in the {c_} {w}.",[f'{c_} = "{w}"']+([pr(h)] if h else [])+[b_],2+bool(h),f"print(len({c_}))",f"The quotes make Python count the letters in the word {c_} itself. Without them, it counts the letters in {w}.",f"`{c_}` should have no quotes",[W("`len` should be `print`","`len` counts the letters, which is what the goal asks for.",f'print(print("{c_}"))'),W("`len` should be removed",f"Then Python would just show the word {c_}.",f'print("{c_}")'),up(b_)],["len(name)","len counts the letters in stored text. No quotes around the name."],"Text and numbers")
@T(6)
def e():
    x,k=n(5,80),n(2,15);v=ch(["typed","answer","entry","reply"]);r=ch(["total","result","next_year"]);b_=f"{r} = {v} + {k}";return P(f"Someone typed {x}, so it was saved as text. Turn it into a number, add {k}, then show the answer.",[f'{v} = "{x}"',b_,f"print({r})"],2,f"{r} = int({v}) + {k}",f"Python can't add a number to text. `int({v})` turns the text \"{x}\" into the number {x} first.",f"`{v}` must be turned into a number with `int()`",[W(f"{k} needs quotes around it",f"Then Python would join the two texts and show {x}{k}.",f'{r} = {v} + "{k}"'),W("`+` should be `-`","The goal says to add, so `+` is right.",f"{r} = {v} - {k}"),eq2(f"{r} == {v} + {k}")],['int("5") + 2',"int() turns text into a number you can do math with."],"Text and numbers")
@T(6)
def f():
    A,B=ch([("price","tax"),("adults","children"),("wins","draws"),("day_one","day_two"),("shirts","hats")]);x,y=n(5,60),n(2,30);b_=f"total = str({A}) + str({B})";return P(f"Add {x} and {y} as numbers, then show the total.",[f"{A} = {x}",f"{B} = {y}",b_,"print(total)"],3,f"total = {A} + {B}",f"`str()` turns each number into text, and `+` joins text end to end. So Python shows {x}{y} and not {x+y}.","`str()` should be removed from both",[W("`str` should be `len`","`len` counts letters. It doesn't work on numbers.",f"total = len({A}) + len({B})"),W("`+` should be `-`","`-` doesn't work on text. The goal says to add.",f"total = str({A}) - str({B})"),eq2(f"total == str({A}) + str({B})")],["total = a + b","Only use str() when you want text, not math."],"Text and numbers")
@T(6)
def g():
    s=ch(["-","*","=","~","#","ha","la","o"]);k=n(3,20);w=ch(PHR+GREET);b_=f'print("{s}" * "{k}")';return P(f'Show "{w}". Under it, show {s} repeated {k} times.',[pr(w),b_],2,f'print("{s}" * {k})',f"To repeat text, Python needs a real number. In quotes, \"{k}\" is text, so Python stops.",f"{k} should have no quotes",[W("`*` should be `+`",f"Then Python would join them and show {s}{k}.",b_.replace("*","+",1) if s!="*" else f'print("{s}" + "{k}")'),W(f"{s} should have no quotes",f"{s} is text, so its quotes are right.",f'print({s} * "{k}")'),up(b_)],['"ha" * 3',"Text times a number repeats the text."],"Text and numbers")
@T(6)
def h():
    c_=ch(LC);w=ch(WORDS[c_]).lower();how,what=ch([("upper","is all capital letters"),("title","starts with a capital letter")]);b_=f"{c_}.{how}()";return P(f"Store the {c_} {w}. Change it so it {what}, then show it.",[f'{c_} = "{w}"',b_,f"print({c_})"],2,f"{c_} = {c_}.{how}()",f"`{how}()` makes a new, changed copy. This line never stores it, so `{c_}` stays as {w}.","The changed text is never stored",[W("The parentheses should be removed",f"`{how}` needs its parentheses to do anything.",f"{c_}.{how}"),qname(c_,f'"{c_}".{how}()'),up(b_)],[f"name = name.{how}()",f"{how}() makes a new copy, so store it again."],"Text and numbers")
# ================= 7 edges
@T(7)
def a():
    v,m,z,lo,hi=ch([("age","Teen ticket","Other ticket",13,19),("temperature","Just right","Not right",18,24),("month_number","Summer","Not summer",6,8),("hour","Quiet time","Normal time",13,15),("score","Middle group","Other group",40,60),("size","It fits","Wrong size",36,42)]);lo+=n(0,2);hi+=n(0,3);end=ch(["lo","hi"]);x=lo if end=="lo" else hi
    bad=f"if {v} > {lo} and {v} <= {hi}:" if end=="lo" else f"if {v} >= {lo} and {v} < {hi}:";o,g_=(">",">=") if end=="lo" else ("<","<=")
    return P(f'Show "{m}" when the {v.replace("_"," ")} is from {lo} to {hi}, counting both {lo} and {hi}. Otherwise show "{z}". Test it with {x}.',[f"{v} = {x}",bad,S+pr(m),"else:",S+pr(z)],2,f"if {v} >= {lo} and {v} <= {hi}:",f"`{o}` leaves out {x} itself, but the goal counts it. The bug only shows at that exact number.",f"`{o}` should be `{g_}`",[W("`and` should be `or`","Then almost any number would pass. The goal needs both sides to be true.",None),W(f"{lo} and {hi} should be swapped","The lower number goes with \"at least\". They're in the right places.",bad.replace(str(lo),"#").replace(str(hi),str(lo)).replace("#",str(hi))),up(bad)],["if low <= name and name <= high:","Counting both ends? Use >= and <=."],"Edges of a rule")
@T(7)
def b():
    A,B,m,z,la,lb=ch([("age","height","You can ride","Not today",10,120),("score","games","Join the team","Keep training",50,5),("points","level","Boss fight","Not ready",200,8),("speed","fuel","Take off","Stay put",100,40),("hours","sales","Bonus","No bonus",20,30)]);la+=n(0,5);lb+=n(0,5);w=n(0,1);x=la+n(1,9) if w else la-n(1,4);y=lb-n(1,4) if w else lb+n(1,9);b_=f"if {A} >= {la} or {B} >= {lb}:";return P(f'Show "{m}" only when the {A} is at least {la} and the {B} is at least {lb}. Otherwise show "{z}". Test it with {x} and {y}.',[f"{A} = {x}",f"{B} = {y}",b_,S+pr(m),"else:",S+pr(z)],3,b_.replace(" or "," and "),"`or` needs only one side to be true. The goal needs both, so it should be `and`.","`or` should be `and`",[W(f"`>=` should be `<=`","`<=` means up to. The goal says at least.",b_.replace(">=","<=")),W(f"{la} should be {x}",f"{x} is the value being tested, not the rule.",f"if {A} >= {x} or {B} >= {lb}:"),up(b_)],["if first and second:","and: both must be true. or: one is enough."],"Edges of a rule")
@T(7)
def c():
    v=ch(LC);w,o=pick(v,2);m,z=ch([("Something new","The usual"),("Let's try it","Same again"),("That's a change","No change")]);x=ch([w,o]);b_=f'if {v} == "{w}":';return P(f'Show "{m}" when the {v} is anything except {w}. For {w}, show "{z}". Test it with {x}.',[f'{v} = "{x}"',b_,S+pr(m),"else:",S+pr(z)],2,f'if {v} != "{w}":',f"`==` asks if the {v} is {w}. The goal wants everything except {w}, so it needs `!=`, which means \"is not\".","`==` should be `!=`",[W("`==` should be `=`","One `=` is only for storing.",f'if {v} = "{w}":'),W(f"{w} should have no quotes",f"{w} is text, so its quotes are right.",b_.replace('"',"")),up(b_)],['if name != "text":',"!= means \"is not the same as\"."],"Edges of a rule")
@T(7)
def d():
    v,A,B,C,lo,hi=ch([("score","Great","Good","Try again",60,85),("rating","Gold","Silver","Bronze",50,90),("temperature","Hot","Mild","Cold",15,28),("speed","Fast","Medium","Slow",30,70),("order","Big order","Normal order","Small order",20,100)]);lo+=n(-3,6);hi+=n(-3,6);b_=f"elif {v} > {lo}:";return P(f'Show "{A}" for a {v} of {hi} or more, "{B}" for {lo} or more, and "{C}" for anything lower. Test it with {lo}.'.replace("a order","an order"),[f"{v} = {lo}",f"if {v} >= {hi}:",S+pr(A),b_,S+pr(B),"else:",S+pr(C)],4,f"elif {v} >= {lo}:",f"`>` means over, so {lo} itself is left out. \"{lo} or more\" needs `>=`.","`>` should be `>=`",[W("`elif` should be `else`","`else` can't ask a question.",f"else {v} > {lo}:"),W("`>` should be `<`","`<` means under. The goal says or more.",None),W(f"{lo} should be {hi}",f"{hi} is the rule for \"{A}\". This line is about \"{B}\".",f"elif {v} > {hi}:")],["elif name >= number:","\"Or more\" counts the number itself."],"Edges of a rule")
@T(7)
def e():
    v,m,z=ch([("is_member","Please sign up","Welcome back"),("logged_in","Please log in","Here is your page"),("has_ticket","Buy a ticket first","Come on in"),("door_locked","Walk right in","Find the key"),("finished","Keep going","All done"),("paid","Payment needed","Thank you"),("fed_the_cat","Feed the cat","The cat is happy"),("homework_done","Do your homework","Go and play")]);t=ch([True,False]);b_=f"if {v}:";p=ch(PEOPLE);return P(f'Show the name {p}. Then show "{m}" when `{v}` is False. Otherwise show "{z}". Right now it is {t}.',[pr(p),f"{v} = {t}",b_,S+pr(m),"else:",S+pr(z)],3,f"if not {v}:",f"This line asks if `{v}` is True. The goal is about when it's False, so it needs `not`.",f"It should ask `if not {v}`",[W("`if` should be `else`","This line asks a question, so `if` is right.",f"else {v}:"),W("The colon should be removed","Every `if` line needs its colon.",f"if {v}"),up(b_)],["if not name:","not turns a question around: is it False?"],"Edges of a rule")
@T(7)
def f():
    x=n(5,90);A,B=ch([("money","price"),("coins","cost"),("budget","bill"),("points","prize_cost")]);thing=ch(["Buy it","You can afford it","Sold","It's yours"]);no=ch(["Save up","Not enough","Maybe next time"]);b_=f"if {A} > {B}:";return P(f'Show "{thing}" when you have enough {A} for the {B.replace("_"," ")}. Otherwise show "{no}". Test it with {x} and {x}.',[f"{A} = {x}",f"{B} = {x}",b_,S+pr(thing),"else:",S+pr(no)],3,f"if {A} >= {B}:","Having exactly the right amount is enough. `>` asks for more than that, so it needs `>=`.","`>` should be `>=`",[W("`>` should be `<`","That asks if you have less than you need.",f"if {A} < {B}:"),W("`>` should be `=`","One `=` is only for storing.",f"if {A} = {B}:"),W(f"`{A}` and `{B}` should be swapped","That asks if it costs more than you have.",f"if {B} > {A}:")],["if have >= need:","\"Enough\" counts the exact amount too."],"Edges of a rule")
@T(7)
def g():
    x=n(3,99);want=ch(["even","odd"]);A,B=("Even","Odd") if want=="even" else ("Odd","Even");r=1 if want=="even" else 0;b_=f"if number % 2 == {r}:";h=ch([None,"Checking"]);return P((f'Show "{h}". Then show' if h else "Show")+f' "{A}" when the number is {want}. Otherwise show "{B}". Test it with {x}.',[f"number = {x}"]+([pr(h)] if h else [])+[b_,S+pr(A),"else:",S+pr(B)],2+bool(h),f"if number % 2 == {1-r}:",f"`number % 2` is what's left after dividing by 2. {'Even' if want=='even' else 'Odd'} numbers leave {1-r}, not {r}.",f"The {r} at the end should be {1-r}",[W("`%` should be `//`","`//` gives the whole share. `%` gives what's left over, which is what we need.",f"if number // 2 == {r}:"),W("`==` should be `=`","One `=` is only for storing.",f"if number % 2 = {r}:"),W("2 should be 10","Dividing by 2 is how you tell odd from even.",f"if number % 10 == {r}:")],["number % 2 == 0","% gives what's left over. Even numbers leave 0."],"Edges of a rule")
@T(7)
def h():
    v,m,z=ch([("tickets","Sold out","Still available"),("lives","Game over","Keep playing"),("cookies","The jar is empty","Have a cookie"),("messages","All caught up","You have mail"),("seats","Full","Come in"),("tasks","Nothing to do","Back to work")]);b_=f"if {v} < 0:";p=ch(PEOPLE);nm=n(0,1);return P((f"Show the name {p}. Then show" if nm else "Show")+f' "{m}" when there are no {v} left. Otherwise show "{z}". Test it with 0.',([pr(p)] if nm else [])+[f"{v} = 0",b_,S+pr(m),"else:",S+pr(z)],2+nm,f"if {v} == 0:","\"None left\" means exactly 0. `< 0` means less than zero, which never happens here.","`< 0` should be `== 0`",[W("`< 0` should be `> 0`",f"That asks if there are some {v} left.",f"if {v} > 0:"),W("`< 0` should be `= 0`","One `=` is only for storing.",f"if {v} = 0:"),up(b_)],["if name == 0:","\"None left\" is exactly 0."],"Edges of a rule")
@T(7)
def i():
    o,c_=n(6,11),n(15,22);x=ch(["shop","cafe","pool","library","gym","bank","museum","park"]);b_=f"if hour >= {o} and hour <= {c_}:";return P(f'The {x} opens at hour {o} and closes at hour {c_}. From {c_} on, it\'s closed. Show "Open" or "Closed" for hour {c_}.',[f"hour = {c_}",b_,S+pr("Open"),"else:",S+pr("Closed")],2,f"if hour >= {o} and hour < {c_}:",f"At hour {c_} the {x} is already closed, but `<=` still counts {c_} as open.","`<=` should be `<`",[W("`>=` should be `>`",f"It opens at {o}, so {o} should count. That part is right.",f"if hour > {o} and hour <= {c_}:"),W("`and` should be `or`","Then it would be open all day.",f"if hour >= {o} or hour <= {c_}:"),up(b_)],["if hour >= opens and hour < closes:","Closing time itself is not open, so use <."],"Edges of a rule")
# ================= 8 lists and look-ups
def L(k=4):
    c=ch([x for x in LC if len(WORDS[x])>=max(k,5)]);it=pick(c,k);return c,c+"s",it
@T(8)
def a():
    c,p,it=L(n(3,5));b_=f"print({p}[len({p})])";h=n(0,1);return P((f"Show how many {p} there are. Then show" if h else "Show")+f" the last {c} in the list.",[lst(p,it)]+([f"print(len({p}))"] if h else [])+[b_],2+h,f"print({p}[len({p}) - 1])",f"There are {len(it)} {p}, but counting starts at 0, so the last one is number {len(it)-1}. There is no number {len(it)}.",f"`len({p})` needs `- 1` after it",[W(f"`len({p})` needs `+ 1` after it","That goes even further past the end.",f"print({p}[len({p}) + 1])"),W(f"`len({p})` should be 0","That shows the first one, not the last.",f"print({p}[0])"),W("The square brackets should be parentheses","Square brackets are how you pick one item from a list.",f"print({p}(len({p})))")],["names[len(names) - 1]","Counting starts at 0, so the last item is one less than the count."],"Lists")
@T(8)
def b():
    c,p,it=L(n(3,5));i=n(0,len(it)-2);g_=lst(p,it);b_=g_.replace(f'"{it[i]}", "',f'"{it[i]}" "');how=ch([0,1]);return P(f"Store {len(it)} {p} in a list. Then show "+("how many there are." if how else "the whole list."),[b_,f"print(len({p}))" if how else f"print({p})"],1,g_,f"Without a comma, Python joins the two words into one: {it[i]}{it[i+1]}. So the list has {len(it)-1} items instead of {len(it)}.",f"A comma is missing after {it[i]}",[W("The square brackets should be parentheses","A list goes in square brackets.",None),W("The quotes should be removed","Each item is text, so it needs its quotes.",b_.replace('"',"")),eq2(b_.replace("=","=="))],['["a", "b", "c"]',"Put a comma between items."],"Lists")
@T(8)
def c():
    c_,p,it=L(5);k=n(2,4);b_=f"print({p}[0:{k-1}])";w={2:"two",3:"three",4:"four"}[k];return P(f"Show the first {w} {p} in the list.",[lst(p,it),b_],2,f"print({p}[0:{k}])",f"A slice stops just before its second number. So [0:{k-1}] gives only {k-1}. To get {k}, it needs [0:{k}].",f"{k-1} should be {k}",[W("0 should be 1","That skips the first item. Counting starts at 0.",f"print({p}[1:{k-1}])"),W(f"{k-1} should be {k+1}",f"That gives {k+1} items, which is one too many.",f"print({p}[0:{k+1}])"),W("The colon should be a comma","A colon is how you ask for a run of items.",f"print({p}[0, {k-1}])")],["names[0:2]","Gives items 0 and 1. The last number is left out."],"Lists")
@T(8)
def d():
    c,p,it=L(n(3,5));w=ch(it);b_=f'{p}.append("{w}")';return P(f"Take {w} out of the list. Then show the {p} that are left.",[lst(p,it),b_,f"print({p})"],2,f'{p}.remove("{w}")',f"`append` adds {w} again at the end. `remove` takes it out.","`append` should be `remove`",[W(f"{w} should have no quotes",f"{w} is text, so its quotes are right.",b_.replace('"',"")),W(f"{w} should be in square brackets","That would add a small list inside the list.",f'{p}.append(["{w}"])'),up(b_)],['names.remove("text")',"append adds an item. remove takes one out."],"Lists")
@T(8)
def e():
    c,p,it=L(n(3,5));w=ch(it);m=ch(["Found it","It's on the list","Yes, we have it"]);b_=f'if {p} == "{w}":';return P(f'Show "{m}" when {w} is one of the {p} in the list.',[lst(p,it),b_,S+pr(m)],2,f'if "{w}" in {p}:',f"This asks if the whole list is the same as {w}. It never is. `in` asks if {w} is one of the items.","It should use `in` to look inside the list",[W("It needs `=`, not `==`","One `=` is only for storing.",b_.replace("==","=")),W("`==` should be `!=`",f"That asks if the list is not {w}. It would be true even if {w} was missing.",None),up(b_)],['if "text" in names:',"in asks: is it one of the items?"],"Lists")
NL=[("scores","score"),("prices","price"),("ages","age"),("times","time"),("distances","distance"),("temperatures","temperature")]
@T(8)
def f():
    p,o=ch(NL);it=R.sample(range(2,99),n(4,5));hi=n(0,1);w,g_,b0=("highest","max","min") if hi else ("lowest","min","max");b_=f"print({b0}({p}))";return P(f"Show the {w} {o} in the list.",[lst(p,it),b_],2,f"print({g_}({p}))",f"`{b0}` finds the {'lowest' if hi else 'highest'}. The goal asks for the {w}, which is `{g_}`.",f"`{b0}` should be `{g_}`",[W(f"`{b0}` should be `len`","`len` counts how many there are.",f"print(len({p}))"),W(f"`{b0}` should be `sum`","`sum` adds them all up.",f"print(sum({p}))"),qname(p,f'print({b0}("{p}"))')],["max(numbers)  min(numbers)","max finds the biggest. min finds the smallest."],"Lists")
@T(8)
def g():
    p,o=ch(NL);it=R.sample(range(2,60),n(3,6));h=n(0,1);g_,b0=("len","sum") if h else ("sum","len");b_=f"print({b0}({p}))";return P(f"Show how many {p} are in the list." if h else f"Add up all the {p} and show the total.",[lst(p,it),b_],2,f"print({g_}({p}))","`len` counts the items and `sum` adds them up. This line uses the wrong one.",f"`{b0}` should be `{g_}`",[W(f"`{b0}` should be `max`","`max` finds the biggest one.",f"print(max({p}))"),W(f"`{b0}` should be removed","Then Python would show the whole list.",f"print({p})"),up(b_)],["len(items)  sum(numbers)","len counts how many. sum adds them up."],"Lists")
def D_():
    c=ch(["fruit","drink","food","pet"]);k=pick(c,3);v=R.sample(range(2,40),3);nm=ch(["prices","stock","votes","ages"]);return c,k,v,nm,f"{nm} = {{"+", ".join(f'"{a}": {b}' for a,b in zip(k,v))+"}"
DS=['prices["tea"]',"A dictionary finds a value by its label. Text labels need quotes."]
@T(8)
def h():
    c,k,v,nm,l=D_();w=ch(k);b_=f"print({nm}[{w}])";return P(f"Look up {w} in `{nm}` and show its number.",[l,b_],2,f'print({nm}["{w}"])',f"{w} is a text label, so it needs quotes. Without them, Python looks for something stored under the name {w}.",f"`{w}` needs quotes around it",[W("The square brackets should be parentheses","Square brackets are how you look something up.",f"print({nm}({w}))"),qname(nm,f'print("{nm}"[{w}])'),up(b_)],DS,"Look-ups")
@T(8)
def i():
    c,k,v,nm,l=D_();w=ch(k);b_=f'print({nm}["{w.capitalize()}"])';return P(f"Look up {w} in `{nm}` and show its number.",[l,b_],2,f'print({nm}["{w}"])',f"Capital letters matter. The label is {w}, not {w.capitalize()}, so Python can't find it.",f"{w.capitalize()} should be {w}, with a small letter",[W(f"{w.capitalize()} should have no quotes","Text labels need quotes.",b_.replace('"',"")),W(f"{w.capitalize()} should be 0","This isn't a list. Things are found by label, not by position.",f"print({nm}[0])"),up(b_)],DS,"Look-ups")
@T(8)
def j():
    c,k,v,nm,l=D_();a,b2=R.sample(range(3),2);x=n(41,90);b_=f'{nm}["{k[b2]}"] = {x}';return P(f"In `{nm}`, change the number for {k[a]} to {x}. Then show it all.",[l,b_,f"print({nm})"],2,f'{nm}["{k[a]}"] = {x}',f"This line changes the number for {k[b2]}. The goal says {k[a]}.",f"{k[b2]} should be {k[a]}",[eq2(b_.replace("] =","] ==")),W(f"{x} needs quotes around it","The other numbers have no quotes. This one is a number too.",None),W(f"{k[b2]} should have no quotes","Text labels need quotes.",b_.replace('"',""))],['prices["tea"] = 5',"This changes the value stored under one label."],"Look-ups")
# ================= 9 loops
@T(9)
def a():
    k=n(3,9);e_=ch(["Liftoff!","Go!","Happy New Year!","Surprise!"]);b_="while count > 1:";return P(f'Count down from {k} to 1. Then show "{e_}".',[f"count = {k}",b_,S+"print(count)",S+"count = count - 1",pr(e_)],2,"while count > 0:","The loop runs only while the count is over 1. So it stops before it shows 1.","1 should be 0",[W("1 should be 2","That would stop even sooner.","while count > 2:"),W("`while` should be `if`","`if` runs only once. `while` keeps repeating.","if count > 1:"),W("`>` should be `==`","The count doesn't start at 1, so the loop would never run.","while count == 1:")],["while count > 0:","while repeats as long as the question is true."],"Loops")
@T(9)
def b():
    p,o=ch(NL);it=R.sample(range(2,60),5);lim=n(12,40);b_=S*2+f"count = count + {o}";return P(f"Count how many {p} are over {lim}. Show the count.",[lst(p,it),"count = 0",f"for {o} in {p}:",S+f"if {o} > {lim}:",b_,"print(count)"],5,S*2+"count = count + 1",f"This adds the {o} itself. To count how many there are, add 1 each time.",f"`{o}` should be 1",[W(f"`{o}` should be {lim}",f"{lim} is the limit. Adding it doesn't count anything.",S*2+f"count = count + {lim}"),W("`+` should be `-`","Counting goes up, so `+` is right.",S*2+f"count = count - {o}"),W("It should line up with the `if`",f"Then it would run for every {o}, not just those over {lim}.",S+f"count = count + {o}")],["count = count + 1","To count: add 1 each time. To total: add the item."],"Loops")
@T(9)
def c():
    k=n(3,9);x=ch(["number","step","lap","page"]);b_=f"for {x} in range({k}):";e_=ch([None,"Done"]);return P(f"Count from 1 to {k}, one number on each line."+(' Then show "Done".' if e_ else ""),[b_,S+f"print({x})"]+([pr(e_)] if e_ else []),1,f"for {x} in range(1, {k+1}):",f"With one number, `range({k})` starts at 0 and stops at {k-1}. To count from 1 to {k}, give it a start and an end.",f"`range({k})` should be `range(1, {k+1})`",[W(f"`range({k})` should be `range({k+1})`",f"That reaches {k}, but it still starts at 0.",f"for {x} in range({k+1}):"),W(f"`range({k})` should be `range(1, {k})`",f"That starts at 1, but it stops at {k-1}.",f"for {x} in range(1, {k}):"),W("`for` should be `while`","`while` needs a question. `for` is right here.",b_.replace("for","while"))],["range(1, 4)","Counts 1, 2, 3. range(4) counts 0, 1, 2, 3."],"Loops")
@T(9)
def d():
    k,m=n(2,12),n(3,5);b_=S+f"print({k} + number)";return P(f"Show the {k} times table, from {k} x 1 to {k} x {m}. Show just the answers.",[f"for number in range(1, {m+1}):",b_],2,S+f"print({k} * number)",f"A times table multiplies. This line adds {k} instead.","`+` should be `*`",[W(f"{k} should be `number`","That multiplies nothing. It adds each number to itself.",S+"print(number + number)"),W("It should not be pushed in","It must be pushed in, so that it runs once for each number.",b_.strip()),W("`+` should be `-`","`-` takes away. A times table multiplies.",S+f"print({k} - number)")],["for n in range(1, 4):\n    print(5 * n)","This shows 5, 10, 15."],"Loops")
@T(9)
def e():
    A,B=R.sample(LC,2);ia,ib=pick(A,3),pick(B,3);b_=f"for item in {B}s:";return P(f"Show each {A} on its own line.",[lst(A+"s",ia),lst(B+"s",ib),b_,S+"print(item)"],3,f"for item in {A}s:",f"This loop goes through the {B}s. The goal asks for the {A}s.",f"`{B}s` should be `{A}s`",[W(f"`item` should be `{A}`","That name is only a label for each thing. The next line uses `item`.",f"for {A} in {B}s:"),qname(B+"s",f'for item in "{B}s":'),W("`for` should be `if`","`if` asks one question. It can't repeat.",b_.replace("for","if"))],["for item in names:","The list after in is the one it goes through."],"Loops")
@T(9)
def f():
    c,p,it=L(4);i=n(1,2);w=it[i];b_=S*2+"continue";return P(f"Show the {p} in order, but stop completely when you reach {w}.",[lst(p,it),f"for {c} in {p}:",S+f'if {c} == "{w}":',b_,S+f"print({c})"],4,S*2+"break",f"`continue` skips just {w} and carries on with the rest. `break` stops the loop for good.","`continue` should be `break`",[W("`continue` should be `print`",f"That only shows an empty line. The loop would carry on.",S*2+"print()"),W("It should line up with the `if`","Then it would run for every item, and nothing would be shown.",S+"continue"),W("It should be at the left edge","It belongs to the `if`, so it must be pushed in.","continue")],["break  continue","break stops the loop. continue skips to the next item."],"Loops")
@T(9)
def g():
    c=ch(LC);w=ch([x for x in WORDS[c] if x!=x[::-1]]).lower();b_=S+"word = letter + word";return P(f"Build the word {w} one letter at a time, in order. Then show it.",[lst("letters",list(w)) if len(w)<6 else f'letters = "{w}"','word = ""',"for letter in letters:",b_,"print(word)"],4,S+"word = word + letter","This puts each new letter at the front, so the word comes out backwards. New letters must go at the end.","`letter` and `word` are the wrong way round",[W("`+` should be `-`","`-` only works on numbers. `+` joins text.",S+"word = letter - word"),W("It should not be pushed in","It must be pushed in, so that it runs once for each letter.",b_.strip()),eq2(S+"word == letter + word")],["word = word + letter","Old text first, then the new part."],"Loops")
@T(9)
def h():
    c,p,it=L(4);w=ch(it);b_=S+f'if {c} == "{w}":';return P(f"Show every {c} in the list except {w}.",[lst(p,it),f"for {c} in {p}:",b_,S*2+f"print({c})"],3,S+f'if {c} != "{w}":',f"`==` keeps only {w}. The goal wants everything except {w}, so it needs `!=`.","`==` should be `!=`",[W("`==` should be `=`","One `=` is only for storing.",b_.replace("==","=")),W(f"{w} should have no quotes",f"{w} is text, so its quotes are right.",b_.replace('"',"")),W(f"`{c}` should be `{p}`",f"`{p}` is the whole list. This line checks one item at a time.",S+f'if {p} == "{w}":')],['if item != "text":',"!= means \"is not the same as\"."],"Loops")
# ================= 10 functions
RET=["def name(input):\n    return answer","return hands back the answer."]
@T(10)
def a():
    p=ch(PEOPLE);h=ch(["Hello","Welcome","Good luck","Thank you","Well done","Goodbye"]);p2=ch([x for x in PEOPLE if x!=p]);b_=S+f'return "{h}, " + "name"';return P(f"`greet` should say {h} to whoever it's given. Try it with {p} and {p2}.",["def greet(name):",b_,f'print(greet("{p}"))',f'print(greet("{p2}"))'],2,S+f'return "{h}, " + name',"In quotes, \"name\" is just the word name, so everyone gets the same greeting. Without quotes, it's whatever the function was given.","The last `name` should have no quotes",[W("`return` should be `print`","Then the function would hand nothing back.",b_.replace("return","print(").strip() and S+f'print("{h}, " + "name")'),W("`+` should be `-`","`-` only works on numbers. `+` joins text.",b_.replace("+","-")),W("It should not be pushed in","It must be pushed in, because it belongs to the function.",b_.strip())],["def greet(name):\n    return \"Hi \" + name","name stands for whatever the function is given."],"Functions")
@T(10)
def b():
    k=ch([3,4,5]);it=[x for x in R.sample(range(2,40),k)];m=sum(it)%k
    it[0]+=k-m if m else 0
    b_=S+"return total / 2";return P(f"`average` should add up the numbers, then divide by how many there are. Show the answer for {it}.",["def average(numbers):",S+"total = sum(numbers)",b_,f"print(average({it}))"],3,S+"return total / len(numbers)",f"Dividing by 2 only works for 2 numbers, and this list has {k}. `len(numbers)` is always the right count.","2 should be `len(numbers)`",[W("2 should be `numbers`","`numbers` is the whole list. You can't divide by a list.",S+"return total / numbers"),W("`/` should be `*`","An average needs dividing, so `/` is right.",S+"return total * 2"),W("`total` should be `numbers`","`numbers` is the whole list. You can't divide a list.",S+"return numbers / 2")],["total / len(numbers)","len counts the items, however many there are."],"Functions")
@T(10)
def c():
    x,y=n(2,49)*2,n(1,49)*2+1;w=ch(["even","odd"]);r=1 if w=="even" else 0;b_=S+f"return number % 2 == {r}";return P(f"`is_{w}` should say True for {w} numbers and False for others. Try it with {x} and {y}.",[f"def is_{w}(number):",b_,f"print(is_{w}({x}))",f"print(is_{w}({y}))"],2,S+f"return number % 2 == {1-r}",f"`number % 2` is what's left after dividing by 2. {w.capitalize()} numbers leave {1-r}, not {r}.",f"The {r} at the end should be {1-r}",[W("`%` should be `//`","`//` gives the whole share. `%` gives what's left over, which is what we need.",S+f"return number // 2 == {r}"),W("`==` should be `=`","One `=` is only for storing.",S+f"return number % 2 = {r}"),W("`return` should be `print`","Then the function would hand nothing back.",S+f"print(number % 2 == {r})")],["number % 2 == 0","% gives what's left over. Even numbers leave 0."],"Functions")
@T(10)
def d():
    c_,p,it=L(4);w=ch(it[1:]);miss=ch([x for x in WORDS[c_] if x not in it]);b_=S*2+"return False";return P(f"`has_item` should say True if the item is anywhere in the list. Look for {w}, then for {miss}.",["def has_item(items, target):",S+"for item in items:",S*2+"if item == target:",S*3+"return True",b_,lst("things",it),f'print(has_item(things, "{w}"))',f'print(has_item(things, "{miss}"))'],5,S+"return False",f"This line is inside the loop, so the function gives up after checking only the first item. It should wait until the loop has finished.","It should line up with `for`, after the loop",[W("`False` should be `True`","Then it would say True for anything at all. The spacing is the real problem.",S*2+"return True"),W("It should be at the left edge","At the left edge it would be outside the function, and Python would stop with an error.","return False"),W("It should line up with `return True`","Then it would never run, so a missing item would get no answer.",S*3+"return False")],["for item in items:\n    if found:\n        return True\nreturn False","Only say False after checking everything."],"Functions")
@T(10)
def e():
    x,k=n(2,20),n(2,9);A,B,da,db,t1=ch([("double","add_bonus",f"number * 2",f"number + {k}",("double it","add the bonus")),("triple","take_fee","number * 3",f"number - {k}",("triple it","take away the fee"))]);b_=f"print({A}({B}({x})))";return P(f"Start with {x}. First {t1[0]}, then {t1[1]}. Show the answer.",[f"def {A}(number):",S+f"return {da}",f"def {B}(number):",S+f"return {db}",b_],5,f"print({B}({A}({x})))",f"The inside function runs first. Here that's `{B}`, but the goal says to {t1[0]} first.",f"`{A}` and `{B}` are the wrong way round",[W(f"`{B}` should be removed",f"Then the second step would never happen.",f"print({A}({x}))"),W(f"`{B}` should be `{A}`","That would do the first step twice.",f"print({A}({A}({x})))"),W("The inner parentheses should be removed","Every function needs its parentheses.",f"print({A}({B} {x}))")],["second(first(5))","The inside one runs first."],"Functions")
@T(10)
def f():
    c_=ch(LC);it=pick(c_,4)
    if sorted(map(len,it))[-1]==sorted(map(len,it))[-2]: return None
    b_=S*2+"if word > longest:";return P("`find_longest` should find the word with the most letters. Try it on the list.",["def find_longest(words):",S+"longest = words[0]",S+"for word in words:",b_,S*3+"longest = word",S+"return longest",f"print(find_longest({lst('x',it)[4:]}))"],4,S*2+"if len(word) > len(longest):","Comparing words with `>` checks the alphabet, not the length. `len` counts the letters.","It should compare lengths with `len()`",[W("`>` should be `<`","That still checks the alphabet, not the length.",S*2+"if word < longest:"),W("`>` should be `==`","That only checks if the words are the same.",S*2+"if word == longest:"),W("It should line up with `for`","It must be inside the loop, so that every word is checked.",S+"if word > longest:")],["len(word) > len(other)","len counts letters. > on words checks the alphabet."],"Functions")
@T(10)
def g():
    x,k=n(2,30)*10,ch([10,20,30,40,50]);b_=S+"return price - percent"
    if x*k//100==k: return None
    return P(f"`sale_price` should take {k} percent off a price of {x}. Show the new price.",["def sale_price(price, percent):",b_,f"print(sale_price({x}, {k}))"],2,S+"return price - price * percent / 100",f"This takes away {k} itself, not {k} percent of the price. {k} percent of {x} is {x*k//100}.","It should take away a percent of the price",[W("`-` should be `+`","A sale lowers the price, so `-` is right.",S+"return price + percent"),W("`price` and `percent` should be swapped","That takes the price away from the percent.",S+"return percent - price"),W("`-` should be `/`","Dividing by the percent doesn't give a sale price.",S+"return price / percent")],["price * percent / 100","This works out a percent of a price."],"Functions")
@T(10)
def h():
    a_,b2,A,B=ch([(3,5,"Fizz","Buzz"),(2,7,"Clap","Stomp"),(3,4,"Tick","Tock"),(2,5,"Ping","Pong"),(3,7,"Boom","Bang")]);x=ch([a_,b2])*n(1,30)
    if x%(a_*b2)==0: return None
    y=a_*b2*n(1,3);b_=S+f"if number % {a_} == 0 or number % {b2} == 0:";return P(f'`play` should say "{A}{B}" only for numbers that divide evenly by both {a_} and {b2}. For any other number, it says "{A}". Try it with {x} and {y}.',["def play(number):",b_,S*2+f'return "{A}{B}"',S+f'return "{A}"',f"print(play({x}))",f"print(play({y}))"],2,b_.replace(" or "," and "),f"`or` needs only one side to be true, so {x} passes. The goal says both, so it needs `and`.","`or` should be `and`",[W("`%` should be `//`","`%` gives what's left over. 0 left over means it divides evenly.",b_.replace("%","//")),W("0 should be 1","0 left over means it divides evenly, so 0 is right.",b_.replace("== 0","== 1")),W("It should not be pushed in","It must be pushed in, because it belongs to the function.",b_.strip())],["if a and b:","and: both must be true. or: one is enough."],"Functions")
@T(10)
def i():
    it=R.sample(range(2,40),4);op,w,k=ch([("*","double",2),("*","triple",3),("+","raise",n(4,9))]);say={"double":"double every number","triple":"triple every number","raise":f"add {k} to every number"}[w];b_=S*2+f"result = item {op} {k}";return P(f"`{w}_all` should {say} and hand back a new list. Try it with {it}.",[f"def {w}_all(items):",S+"result = []",S+"for item in items:",b_,S+"return result",f"print({w}_all({it}))"],4,S*2+f"result.append(item {op} {k})","This line throws away the list and stores just one number each time. `append` adds each answer to the list.","It should use `append` to add to the list",[eq2(S*2+f"result == item {op} {k}"),W("`item` should be `items`","`items` is the whole list. This line handles one item at a time.",S*2+f"result = items {op} {k}" if op=="*" else S*2+f"result = items + [{k}]"),W("It should line up with `for`","Then it would run only once, after the loop.",S+f"result = item {op} {k}")],["result.append(item * 2)","Start with an empty list, then append each answer."],"Functions")
