import re
s=open("template.html").read()
def r(a,b,c=1):
    global s; assert s.count(a)==c,(s.count(a),a); s=s.replace(a,b)
def cut(p,rep=""):
    global s; s,k=re.subn(p,lambda m:rep,s,flags=re.S); assert k==1,(k,p)
cut(r'(?<=claude:search" content=")[^"]*',"A daily timed game that teaches beginners to read Python by spotting bugs instead of typing code. Everyone gets the same 10 questions each day, each harder than the last, with 3 chances per question. Players click the broken line and pick what is wrong with it, then share their time and score as a row of squares, like Wordle. Light code-editor look in white, green and black. Also a debugging quiz.")
r('<span id="where">Level 1 <span','<span id="where"><span id="dn"></span> <span')
r('content:"Level 1"','content:"Questions"')
r('<h1>Python bug hunt</h1>','<h1>Python Bug Hunt</h1>');r('<title>Python bug hunt</title>','<title>Python Bug Hunt</title>')
r('<div id="below">','''<style>
@media(max-width:760px){
/* phones: long code wraps under itself, so nothing is ever cut off */
.code{overflow-x:visible}.code label,#fixed div{white-space:pre-wrap;width:auto;min-width:0}
.code label>span:nth-of-type(2),#fixed span:nth-child(2){flex:1;overflow-wrap:anywhere;padding:9px 0 9px 2ch;text-indent:-2ch}
.code label em,#fixed em{padding-left:8px}
.acts button.go{flex:1 1 auto}#need,#said{flex-basis:100%}
dl{grid-template-columns:minmax(0,1fr);gap:2px}dd{margin-bottom:12px}
}
#syn{white-space:pre-wrap;overflow-wrap:anywhere}
</style>
<div id="below">
<button id="archb">Archive</button>''')
# start screen
cut(r'<h2 id="bt".*?</section>','''<h2 id="bt" tabindex="-1">10 bugs a day. Beat the clock.</h2>
<ul id="rules"><li id="r1">Everyone gets the same 10 questions today, and each is harder than the last.</li><li>Find the wrong line, then say what's wrong with it.</li><li>You get 3 chances per question. Miss all 3 and the game is over.</li><li>The clock pauses while you read an explanation.</li></ul>
<p id="done" hidden></p>
<div class="acts"><button class="go" id="mine2" hidden>See and share my result</button><button class="go" id="start" disabled>Loading the bugs</button><button id="totoday" hidden>Go to today's hunt</button></div><p id="oops" role="alert"></p>
</section>''')
r("#start{font-size:19px;min-height:56px;padding:12px 44px}","#start,#mine2{font-size:18px;min-height:56px;padding:12px 32px}#done{font-size:19px;margin-top:14px;max-width:50ch}#oops{margin-top:12px}#rh{margin-top:16px}")
r('<section id="play" aria-label="Puzzle" hidden>','''<section id="arch" hidden><h2 id="at" tabindex="-1">Archive</h2><p>Pick any bug hunt. Your first finished game of each one counts.</p><div class="acts"><button id="back">Back</button><span id="resume" hidden>Your clock is paused. Opening another hunt ends this game.</span></div><ol id="hunts"></ol></section>
<section id="play" aria-label="Puzzle" hidden>''')
r('<style>\n#begin{','''<style>
#archb{display:flex;align-items:center;min-height:44px;padding:0;margin-top:8px;background:none;border:0;color:var(--green);font-size:16px;text-decoration:underline;text-underline-offset:4px}#archb:hover{background:none;color:var(--ink)}#below details{margin-top:0}
#arch{grid-column:2;grid-row:1;padding:clamp(22px,4vw,44px) clamp(16px,4vw,44px)}#arch h2{font-size:34px;margin-bottom:6px}
#hunts{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:10px}
#hunts button{width:100%;height:100%;text-align:left;padding:12px 16px;border-color:var(--line);font-weight:400;display:flex;flex-direction:column;gap:3px}#hunts button:hover{border-color:var(--ink)}
#hunts b{font-size:17px}#hunts small{font-size:14px;color:var(--dim)}.mini{display:flex;gap:3px;margin-top:5px}.mini i{width:14px;height:14px;border-radius:2px;border:1px dashed var(--line)}.mini .g{background:var(--green);border:0}.mini .y{background:#f7c600;border:0}.mini .r{background:#d92b2b;border:0}.mini .b{background:#111;border:0}
@media(max-width:1080px){#arch{grid-column:1;grid-row:auto}}
#begin{''')
# result becomes a pop-up
cut(r'<section id="end" hidden>.*?</section>','''<dialog id="end" aria-labelledby="et">
<h2 id="et"></h2><p id="ep"></p>
<div class="nums"><div><p class="big" id="score"></p><p>Score</p></div><div><p class="big" id="time"></p><p>Time</p></div></div>
<div id="row" role="img"></div><p id="key">Green: first chance. Yellow: second. Red: third. Black: missed all three.</p>
<p id="miss"></p>
<div class="acts"><button class="go" id="share">Share</button><button id="shut">Close</button><span id="said" role="status"></span></div>
<textarea id="stext" rows="3" readonly hidden aria-label="Your result, ready to copy"></textarea>
<p id="nextup"></p></dialog>''')
a=s.index("<style>\n#end{");b=s.index("</style>",a)
s=s[:a]+'''<style>
#end{border:1px solid var(--ink);border-radius:10px;padding:clamp(20px,4vw,32px);width:min(480px,calc(100vw - 28px));max-height:calc(100dvh - 28px);overflow:auto;color:var(--ink);background:#fff;box-shadow:0 16px 50px #0005}
#end::backdrop{background:#000a}
#end h2{font-size:27px}#ep{margin-top:6px}
.nums{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px}.big{font:700 clamp(40px,11vw,54px)/1.05 "JetBrains Mono",Menlo,monospace;color:var(--green);font-variant-ligatures:none}
#row{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:5px;margin-top:18px}#row i{aspect-ratio:1;border-radius:3px;border:1px dashed var(--line)}#row .g{background:var(--green);border:0}#row .y{background:#f7c600;border:0}#row .r{background:#d92b2b;border:0}#row .b{background:#111;border:0}
#key,#nextup{font-size:14px;color:var(--dim);margin-top:8px}#miss{margin-top:14px}#nextup{margin-top:16px}
#share{min-width:130px;font-size:17px}
#stext{width:100%;margin-top:12px;font:16px/1.5 system-ui,sans-serif;border:1px solid var(--ink);border-radius:5px;padding:10px;color:inherit;background:#fff;resize:none}
'''+s[b:]
s=s.replace("#play,#end,#begin{","#play,#begin{")
cut(r"#levels\{.*?\n(?=footer)");cut(r"footer\{[^\n]*\n");cut(r"<footer>.*?</footer>\n")
r("<dt><code>+ - * //</code></dt>",'''<dt><code>and</code>, <code>or</code></dt><dd>and: both must be true. or: at least one must be true.</dd>
<dt><code>!=</code>, <code>not</code>, <code>in</code></dt><dd>!= means "is not the same as". not turns a question around. in asks "is it one of these?"</dd>
<dt><code>elif</code></dt><dd>"If not, then check this." It's only checked when the questions above it were false.</dd>
<dt><code>/</code> and <code>%</code></dt><dd>/ divides and can give decimals. % gives what's left over after sharing equally.</dd>
<dt><code>+ - * //</code></dt>''')
r("at least, and at most.</dd></dl>",'''at least, and at most.</dd>
<dt><code>str(5)</code></dt><dd>Turns the number 5 into the text "5", so it can be joined to other text. <code>int("5")</code> does the opposite.</dd>
<dt><code>f"Hi {name}"</code></dt><dd>The f tells Python to fill in whatever is inside the curly brackets.</dd>
<dt><code>["a", "b"]</code></dt><dd>A list: several things stored under one name. <code>pets[0]</code> is the first one, because lists count from 0. <code>len(pets)</code> says how many there are.</dd>
<dt><code>for pet in pets:</code></dt><dd>Repeats the pushed-in lines once for each thing in the list.</dd>
<dt><code>range(1, 4)</code></dt><dd>Counts 1, 2, 3. It stops before the last number. <code>range(4)</code> counts 0, 1, 2, 3.</dd>
<dt><code>while</code></dt><dd>Repeats the pushed-in lines as long as something is true.</dd>
<dt><code>break</code>, <code>continue</code></dt><dd>break stops a loop for good. continue skips to the next item.</dd>
<dt><code>pets.append("cat")</code></dt><dd>Adds one item to the end of a list. <code>remove</code> takes one out.</dd>
<dt><code>max</code>, <code>min</code>, <code>sum</code>, <code>len</code></dt><dd>The biggest, the smallest, all added up, and how many (or how many letters in a word).</dd>
<dt><code>{"tea": 3}</code></dt><dd>A dictionary: values you look up by a label, like <code>prices["tea"]</code>.</dd>
<dt><code>def</code> and <code>return</code></dt><dd>def makes a function: a named set of steps you can reuse. return hands back its answer.</dd></dl>''')
r("Read","Read",s.count("Read"))
# long lines get the full width
r("@media(max-width:480px){",".cols.wide,.write.wide{grid-template-columns:minmax(0,1fr)!important}\n@media(max-width:480px){")
r('<div class="write">','<div class="write" id="write">')
r('<div class="cols">','<div class="cols" id="cols">')
# script
a=s.index('<script type="application/json" id="data">'); js=s[a:]; s=s[:a]
art=js[js.index("const legs="):js.index("const bug=")]
esc=js[js.index("const esc="):js.index("// Names in")]
s+='''<script>
{
const $=i=>document.getElementById(i);
'''+esc.replace("(print|if|else)","(print|if|elif|else|for|while|def|return|break|continue)").replace("print, if and else are coloured","command words are coloured")+js[js.index("// Names in"):js.index("const legs=")]+art+'''const bug=k=>`<svg viewBox="0 0 100 100" aria-hidden="true">${ART[k]}</svg>`;
const SHAPES=['value','quotes','equals','indent','value','quotes','equals','indent','value','quotes'];

// ---- Which day is it? Bug hunt 1 is 25 December 2026. Everyone on the same date gets the same file.
const SETS=365,NAME='Python Bug Hunt';
const today=()=>{const d=new Date();return Math.max(1,Math.round((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())-Date.UTC(2026,11,25))/864e5)+1)};
const wait=()=>{const d=new Date(),m=Math.ceil((new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)-d)/6e4);return m>=60?`${Math.floor(m/60)}h ${m%60}m`:`${m}m`};
let P=null,loaded=0,ask=0;
async function load(day){if(loaded===day)return;loaded=0;const me=++ask,i=(day-1)%SETS,f=String(Math.floor(i/10)+1).padStart(2,'0');const q=await fetch(`sets/${f}.json`);if(!q.ok)throw Error(q.status);const set=(await q.json())[i%10]; // 10 days per file
  if(me===ask){P=set;loaded=day}} // ignore a slow answer for a hunt the player has left

// ---- The first finished game of each hunt is the official one. Results stay in this browser only.
let memory={},chosen=0,arch=false; // chosen: a hunt picked from the archive, or 0 for today's
const day=()=>chosen||today();
function all(){let v={};try{v=JSON.parse(localStorage.getItem('bughunt-results'))||{};const old=JSON.parse(localStorage.getItem('bughunt-result'));if(old&&old.day&&!v[old.day])v[old.day]=old}catch{}return {...memory,...v}}
const saved=(d=day())=>{const v=all()[d];return v&&Array.isArray(v.log)?v:null};
const save=v=>{memory[v.day]=v;try{localStorage.setItem('bughunt-results',JSON.stringify({...all(),[v.day]:v}))}catch{}};
const when=d=>new Date(Date.UTC(2026,11,24+d)).toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',year:'numeric',timeZone:'UTC'});
const label=d=>d===today()?`Daily #${d}`:`Bug hunt #${d}`;

// ---- The clock: `spent` is banked time in ms; `since` is when it last started, or 0 while paused.
let spent=0,since=0;
const total=()=>spent+(since?performance.now()-since:0);
const mmss=ms=>{const t=Math.floor(ms/1000),h=Math.floor(t/3600),m=Math.floor(t/60)%60,s=String(t%60).padStart(2,'0');return h?`${h}:${String(m).padStart(2,'0')}:${s}`:`${m}:${s}`};
const face=()=>{$('clock').textContent=mmss(total());$('clock').className=since?'':'off'};
const run=()=>{if(!since)since=performance.now();face()},pause=()=>{spent=total();since=0;face()};
setInterval(()=>since&&face(),200);setInterval(()=>{if(S.screen==='start'&&!arch){const d=S.day;intro();if(S.day!==d)prepare()}nextup()},30000);

// ---- Game state. p: question 0-9. c: chance 0-2. log: chances used per finished question, 0 if all 3 were missed.
let S;
const fresh=()=>({screen:'start',day:day(),p:0,c:0,log:[],kinds:{},ans:null,line:0,final:null});
const cur=()=>P[S.p][S.c],val=n=>document.querySelector(`input[name=${n}]:checked`)?.value;
function drawer(){$('drawer').innerHTML=Array.from({length:10},(_,i)=>{const used=S.log[i],now=S.screen==='play'&&i===S.p&&used===undefined;
  return `<li class="${used?'got':now?'now':''}" aria-label="Question ${i+1}: ${used?'solved':used===0?'missed':now?'you are here':'to come'}"><span class="fn">puzzle_${i+1}.py</span>${used?bug(SHAPES[i]):used===0?'<b>✕</b>':`<span class="sn">${i+1}</span>`}</li>`}).join('')}
function intro(){S.day=day();const v=saved(),past=S.day!==today();$('start').hidden=!!v;$('dn').textContent=label(S.day);
  $('bt').textContent=past?`Bug hunt ${S.day}`:v?"You've done today's bug hunt":'10 bugs a day. Beat the clock.';$('rules').hidden=!!v;$('done').hidden=!v;$('mine2').hidden=!v;
  if(v)$('done').textContent=`You got ${v.score}/10 in ${mmss(v.time)}. ${past?`This hunt is from ${when(S.day)}.`:`New bugs in ${wait()}.`}`;
  $('totoday').hidden=!past;$('r1').textContent=past?`This hunt is from ${when(S.day)}. Each question is harder than the last.`:'Everyone gets the same 10 questions today, and each is harder than the last.'
  if(loaded)$('start').textContent='Start'}
function list(focus){
  $('dn').textContent=label(S.day);const mid=S.screen==='play'&&!S.final;$('resume').hidden=!mid;$('back').textContent=mid?'Back to my game':'Back';
  const v=all();$('hunts').innerHTML=Array.from({length:today()},(_,i)=>{const d=i+1,g=v[d]&&Array.isArray(v[d].log)?v[d]:null;
    return `<li><button data-d="${d}"><b>Bug hunt ${d}</b><small>${d===today()?'Today':when(d)}</small><small>${g?`${+g.score}/10 in ${mmss(+g.time)}`:'Not played yet'}</small><span class="mini" aria-hidden="true">${Array.from({length:10},(_,k)=>`<i class="${g?['b','g','y','r'][g.log[k]]||'':''}"></i>`).join('')}</span></button></li>`}).join('');
  if(focus){$('at').focus({preventScroll:true});scrollTo(0,0)}}
function draw(focus){
  const play=S.screen==='play';$('arch').hidden=!arch;$('archb').hidden=arch;$('play').hidden=!play||arch;$('begin').hidden=play||arch;drawer();
  if(arch)return list(focus);
  if(!play){intro();if(focus){$('bt').focus({preventScroll:true});scrollTo(0,0)}return}
  const x=cur();$('dn').textContent=label(S.day);
  $('tab').textContent=`puzzle_${S.p+1}.py`;$('count').textContent=`Question ${S.p+1} of 10`;$('tries').textContent=`Chance ${S.c+1} of 3 · ID ${S.day}-${S.p+1}-${S.c+1}`;
  $('goal').textContent=x.goal;for(const id of ['cols','write'])$(id).classList.toggle('wide',[...x.code,x.fix].some(l=>l.length>31));
  $('code').innerHTML=x.code.map((l,i)=>`<label><input type="radio" name="line" value="${i+1}" aria-label="Line ${i+1}: ${/^ /.test(l)?'pushed in, ':''}${esc(l.trim())}"><span class="n">${i+1}</span><span>${show(l)}</span></label>`).join('');
  $('opts').innerHTML=x.reasons.map((t,i)=>`<label><input type="radio" name="why" value="${i}"><span class="q">${i+1}</span><span>${tick(t)}</span></label>`).join('');
  $('f').className='';$('ask').hidden=false;$('res').hidden=true;$('opts').hidden=true;$('wait').hidden=false;$('reasons').hidden=false;$('wl').textContent="What's wrong with it?";
  ready();if(focus)$('goal').focus({preventScroll:true})}
function mark(name,right,mine){document.querySelectorAll(`#f input[name=${name}]`).forEach(e=>{
  const v=+e.value,L=e.closest('label');e.checked=false;e.disabled=true;L.querySelector('em')?.remove();
  if(v===right||v===mine){L.classList.add(v===right?'right':'wrong');L.insertAdjacentHTML('beforeend',`<em>${v===right?(mine===right?'Correct':'The answer'):'Your pick'}</em>`)}})}
function ready(){const two=S.line>0;$('check').textContent=two?'Check this reason':'Check this line';$('check').disabled=!val(two?'why':'line');$('need').textContent=$('check').disabled?(two?'Pick 1 to 4.':'Pick a line.'):''}
// Step 2: the line is right, so ask what is wrong with that exact line.
function found(){mark('line',cur().line,S.line);$('wait').hidden=true;$('opts').hidden=false;$('wl').textContent=`Line ${S.line} is wrong. Pick 1 to 4: what's wrong with it?`;
  document.querySelector('#opts input').focus({preventScroll:true});$('reasons').scrollIntoView({block:'nearest'})}
function result(){
  const x=cur(),a=S.ans,left=2-S.c,lineOk=a.line===x.line;
  mark('line',x.line,a.line);if(lineOk)mark('why',x.answer,a.why);
  $('wait').hidden=true;$('opts').hidden=!lineOk;$('reasons').hidden=!lineOk;$('wl').textContent=`What's wrong with line ${x.line}?`;
  $('f').className='done';$('ask').hidden=true;$('res').hidden=false;
  $('verdict').textContent=a.ok?'You found it!':lineOk?'Right line, but not that reason':`Line ${a.line} is fine. The bug is on line ${x.line}.`;
  $('sub').textContent=a.ok?`Solved on chance ${S.c+1} of 3. The clock is paused.`:left?`${left} ${left===1?'chance':'chances'} left on this question. You'll get a new puzzle, about as hard. The clock is paused.`:'That was your last chance, so the game is over.';
  $('want').textContent=x.want;$('got').textContent=x.got||(x.err?'':'(nothing)');$('got').hidden=!x.got&&!!x.err;
  $('err').textContent=x.err;$('err').hidden=!x.err;$('plain').textContent=x.plain;$('why').textContent='';$('why').innerHTML=tick(x.why);
  // Explain the player's own wrong pick first, then the real bug.
  $('mine').hidden=a.ok;
  if(!a.ok){$('mh').innerHTML=lineOk?`Why ${a.why+1} is wrong: ${tick(x.reasons[a.why])}`:`Why line ${a.line} isn't the bug`;$('mw').innerHTML=tick(lineOk?x.nope[a.why]:x.fine[a.line-1])}
  $('rh').innerHTML=(a.ok?"Why you're right: ":`The real bug, on line ${x.line}: `)+tick(x.reasons[x.answer]);
  $('fixed').innerHTML=x.code.map((l,i)=>{const on=i+1===x.line;return `<div class="${on?'on':''}"><span class="n">${i+1}</span><span>${show(on?x.fix:l)}</span>${on?'<em>Fixed</em>':''}</div>`}).join('');
  $('syn').textContent=x.syn[0];$('sn').textContent=x.syn[1];
  $('next').textContent=S.final?'See my result':a.ok?'Next question':`Use chance ${S.c+2}`;
  $('verdict').focus({preventScroll:true});$('res').scrollIntoView({block:'nearest'})}

// ---- The result pop-up. No answers in the shared text, just score, time and squares.
let shown=null;
const nextup=()=>$('nextup').textContent=`New bugs in ${wait()}.`;
const text=v=>`${NAME} #${v.day}\\n${v.score}/10 in ${mmss(v.time)}\\n${v.log.map(c=>['⬛','🟩','🟨','🟥'][c]).join('')}`;
function pop(v){
  shown=v;const won=v.score===10;
  $('et').textContent=won?'All 10 bugs found!':`Out of chances on question ${v.log.length}`;
  $('ep').textContent=won?(v.day===today()?"That's today's bug hunt done.":`That's bug hunt ${v.day} done.`):'Close this to see what the bug was.';
  $('score').textContent=`${v.score}/10`;$('time').textContent=mmss(v.time);
  $('row').innerHTML=Array.from({length:10},(_,i)=>`<i class="${['b','g','y','r'][v.log[i]]||''}"></i>`).join('');
  $('row').setAttribute('aria-label',v.log.map((c,i)=>`Question ${i+1}: ${['missed','first chance','second chance','third chance'][c]}`).join(', '));
  const k=Object.entries(v.kinds||{}).sort((a,b)=>b[1]-a[1]);$('miss').textContent=k.length?'Bugs that got you: '+k.map(([n,c])=>`${n.toLowerCase()} (${c})`).join(', ')+'.':'No misses at all.';
  $('stext').hidden=true;$('said').textContent='';nextup();if(!$('end').open)$('end').showModal();$('share').focus()}
$('share').onclick=async()=>{const t=text(shown);try{await navigator.clipboard.writeText(t);$('said').textContent='Copied. Paste it anywhere.'}catch{$('stext').value=t;$('stext').hidden=false;$('stext').focus();$('stext').select();$('said').textContent='Copy the text below.'}};
$('shut').onclick=()=>$('end').close();
$('mine2').onclick=()=>pop(saved());

$('f').addEventListener('change',ready);
$('f').addEventListener('submit',e=>{e.preventDefault();if(S.ans)return;const x=cur();
  if(!S.line){const line=+val('line');if(!line)return;if(line===x.line){S.line=line;found();return ready()}S.ans={line,why:null,ok:false}}
  else{const w=val('why');if(w===undefined)return;S.ans={line:S.line,why:+w,ok:+w===x.answer}}
  pause();const ok=S.ans.ok;if(!ok)S.kinds[x.kind]=(S.kinds[x.kind]||0)+1;
  if(ok)S.log.push(S.c+1);else if(S.c===2)S.log.push(0);
  if((ok&&S.p===9)||(!ok&&S.c===2)){S.final={day:S.day,score:S.log.filter(Boolean).length,time:spent,log:S.log,kinds:S.kinds};const first=saved(S.day);if(first)S.final=first;else save(S.final)} // one result a day, even with two tabs open
 
  drawer();result();if(S.final)pop(S.final)});
$('next').onclick=()=>{if(S.final)return pop(S.final);
  if(S.ans.ok){S.p++;S.c=0}else S.c++;S.ans=null;S.line=0;draw(true);run();scrollTo(0,0)};
$('home').onclick=()=>{S=fresh();spent=0;since=0;face();draw(true)};
function open_(d){arch=false;chosen=d===today()?0:d;S=fresh();spent=0;since=0;face();draw(true);prepare()}
let ran=false;
function leave(){arch=true;ran=!!since;pause();$('play').hidden=$('begin').hidden=true;$('arch').hidden=false;$('archb').hidden=true;list(true)}
// Coming back must not redraw the puzzle, so a half-made choice or an open explanation is still there.
function back(){arch=false;$('arch').hidden=true;$('archb').hidden=false;if(S.screen==='play'){$('play').hidden=false;if(ran)run();scrollTo(0,0)}else draw(true)}
$('archb').onclick=leave;$('back').onclick=back;$('totoday').onclick=()=>open_(today());
$('hunts').onclick=e=>{const b=e.target.closest('button');if(!b)return;const d=+b.dataset.d;if(d===S.day&&S.screen==='play'&&!S.final)back();else open_(d)};
async function prepare(){$('oops').textContent='';$('start').disabled=true;if(loaded!==S.day)$('start').textContent='Loading the bugs';
  const want=S.day;try{await load(want);if(want!==S.day)return false;$('start').disabled=false;intro();return true}
  catch{$('start').disabled=false;$('start').textContent='Try again';$('oops').textContent="The bugs didn't load. Check your connection, then try again.";return false}}
$('start').onclick=async()=>{if(saved())return draw(true);const was=loaded;S=fresh();if(!await prepare()||!was)return;S.screen='play';spent=0;since=0;draw(true);run();scrollTo(0,0)};

$('bugs').innerHTML=['value','equals','quotes','indent'].map(bug).join('');
S=fresh();face();draw();prepare();
}
</script></body></html>
'''
r('<button class="go" id="next"></button></div>','<button class="go" id="next"></button><button id="home" hidden>Back to start</button></div>')
r("$('next').textContent=S.final?","$('home').hidden=!S.final;$('next').textContent=S.final?")
open("site/index.html","w").write(s)

import json,os,shutil,math
shutil.rmtree("site/packs",ignore_errors=True);shutil.rmtree("site/sets",ignore_errors=True);os.makedirs("site/sets")
for k in range(37): open(f"site/sets/{k+1:02}.json","w").write("[\n"+",\n".join(json.dumps([[{a:b for a,b in p.items() if a not in("t","errline")} for p in t] for t in json.load(open(f"site/days/{d:03}.json"))],ensure_ascii=False,separators=(",",":")) for d in range(k*10+1,min(k*10+11,366)))+"\n]\n")
