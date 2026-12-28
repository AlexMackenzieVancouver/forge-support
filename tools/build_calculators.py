# Run by build_exercises.py, which supplies page(), STORE, BASE and E.
def app_ld(name, path): return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "applicationCategory": "HealthApplication", "operatingSystem": "Web", "url": BASE + path, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
STEP_JS = """var $=function(i){return document.getElementById(i)},num=function(i){return parseFloat($(i).value)};
// Same steps as the Forge app: 5 lb jumps (2.5 under 40 lb), or 2.5 kg (1 under 20 kg).
function step(w,u){return u==='lb'?(w<40?2.5:5):(w<20?1:2.5)}
function show(n){return String(Math.round(n*100)/100)}"""

OVER = "progressive-overload-calculator.html"
page(OVER, "Progressive Overload Calculator: What to Lift Next Time",
"Enter the weight and reps from your last workout. See whether to add weight, add reps or repeat it next time, in lb or kg. Free, no sign-up.",
f"""<main>
<h1>Progressive overload calculator</h1>
<p class="lede">Put in what you lifted last time. It tells you whether to add weight, add a rep or stay where you are.</p>
<div class="panel"><div class="fields">
<label>Weight last time<input id="w" type="number" inputmode="decimal" min="1" step="any" value="135"></label>
<label>Unit<select id="u"><option value="lb">lb</option><option value="kg">kg</option></select></label>
<label>Rep range<select id="r"><option value="4-6">4 to 6</option><option value="6-8">6 to 8</option><option value="6-10">6 to 10</option><option value="8-12" selected>8 to 12</option><option value="10-15">10 to 15</option></select></label>
<label>Set 1 reps<input id="a" type="number" inputmode="numeric" min="0" max="50" value="12"></label>
<label>Set 2 reps<input id="b" type="number" inputmode="numeric" min="0" max="50" value="12"></label>
<label>Set 3 reps<input id="c" type="number" inputmode="numeric" min="0" max="50" value="11" placeholder="Skipped"></label>
<label class="wide">Reps left in you at the end<select id="l"><option value="0">None, I failed or nearly did</option><option value="1">About 1</option><option value="2" selected>About 2</option><option value="3">3 or more</option></select></label>
</div></div>
<div class="panel" aria-live="polite"><p class="answer" id="out"></p><p id="why"></p></div>
<h2>Your next few steps</h2>
<p>If each workout goes to plan, this is the path up. Real life is slower, so repeat a row whenever you need to.</p>
<table><thead><tr><th scope="col">Workout</th><th scope="col">Weight</th><th scope="col">Reps each set</th></tr></thead><tbody id="path"></tbody></table>
<h2>How it decides</h2>
<p>It uses double progression: build up your reps first, then add weight and start again at the bottom of the range.</p>
<ul>
<li><b>Every set reached the top of the range, with a rep to spare:</b> add the smallest jump your plates allow.</li>
<li><b>You’re inside the range:</b> keep the weight and add a rep where you can.</li>
<li><b>A set fell a rep or two short:</b> repeat the same weight.</li>
<li><b>A set fell well short:</b> take about 5 per cent off and build back up.</li>
</ul>
<p>The smallest jump here is 5 lb or 2.5 kg, and less for light weights. If that’s a big step for a small lift, it gives you extra reps first.</p>
<p class="src">The American College of Sports Medicine suggests adding 2 to 10 per cent once you can do one or two reps more than your target. <a href="https://pubmed.ncbi.nlm.nih.gov/19204579/">Read the position stand</a>.</p>
<h2>Have it done for you</h2>
<p>Forge remembers every set, works out your next weight and eases off when you’ve slept badly. It runs on iPhone and Apple Watch, and the first three workouts are included.</p>
<p><a class="cta" href="{STORE % 'web_overload_calc'}">Get Forge on the App Store</a></p>
<h2>More tools</h2>
<p><a href="deload-calculator.html">Deload week calculator</a> · <a href="plate-calculator.html">Plate calculator</a> · <a href="calculator.html">One-rep max calculator</a> · <a href="exercises/">117 exercises on film</a></p>
</main>
<script>(function(){{{STEP_JS}
function run(){{var w=num('w'),u=$('u').value,lo=+$('r').value.split('-')[0],hi=+$('r').value.split('-')[1],left=+$('l').value;
var sets=['a','b','c'].map(num).filter(function(n){{return n>0}}),out=$('out'),why=$('why'),path=$('path');path.innerHTML='';
if(!(w>0)||!sets.length){{out.textContent='Add your weight and reps';why.textContent='Fill in the weight and at least one set.';return}}
var s=step(w,u),min=Math.min.apply(0,sets),all=min>=hi,big=s/w>.1,next=w,reps=lo,extra=big?hi+3:hi;
if(all&&left>=1&&(!big||min>=extra)){{next=w+s;reps=lo;out.textContent='Go up to '+show(next)+' '+u;why.textContent='Every set reached '+(big?extra:hi)+' reps. Add '+show(s)+' '+u+' and aim for '+lo+' to '+(lo+1)+' reps a set. Then build back up.'}}
else if(all&&left>=1){{reps=Math.min(min+1,extra);out.textContent='Stay at '+show(w)+' '+u+', aim for '+reps+' reps';why.textContent='You’ve topped the range, but the next jump is '+Math.round(s/w*100)+' per cent, which is a lot for this lift. Get every set to '+extra+' reps first.'}}
else if(all){{reps=hi;out.textContent='Repeat '+show(w)+' '+u+' for '+hi+' reps';why.textContent='You reached the top, but with nothing left. Do it once more with a rep to spare, then add weight.'}}
else if(min<lo-2){{next=Math.min(w-s,Math.round(w*.95/s)*s);if(next<=0)next=w;reps=lo+1;out.textContent='Ease back to '+show(next)+' '+u;why.textContent='Your lowest set was '+(lo-min)+' reps short. Take a little off, aim for '+(lo+1)+' to '+(lo+2)+' reps and build back up.'}}
else if(min<lo){{reps=lo;out.textContent='Repeat '+show(w)+' '+u;why.textContent='One set fell just short of '+lo+'. Keep the weight and get every set to '+lo+' before you add anything.'}}
else{{reps=min+1;out.textContent='Stay at '+show(w)+' '+u+', add a rep';why.textContent='You’re inside the range. Aim for '+reps+' reps in the sets that had '+min+', and add weight once every set reaches '+hi+'.'}}
var W=next,R=reps;for(var i=1;i<=6;i++){{var t=document.createElement('tr'),st=step(W,u),top=st/W>.1?hi+3:hi;[i===1?'Next':String(i),show(W)+' '+u,String(R)].forEach(function(x){{var d=document.createElement('td');d.textContent=x;t.appendChild(d)}});path.appendChild(t);
if(R>=top){{W+=st;R=lo}}else R=Math.min(top,R+(hi-lo>4?2:1))}}}}
document.querySelectorAll('.fields input,.fields select').forEach(function(x){{x.oninput=run}});run()}})();</script>""", app_ld("Progressive Overload Calculator", OVER), 0, "exercises/media/demo-backSquat-barbellBack-female-key.jpg")

DEL = "deload-calculator.html"
page(DEL, "Deload Week Calculator: Sets, Reps and Weight for an Easy Week",
"Enter your normal sets, reps and weight to get a deload week, and see when your next one is due. Free, lb or kg, no sign-up.",
f"""<main>
<h1>Deload week calculator</h1>
<p class="lede">Put in a normal working lift. You’ll get the easy-week version, and roughly when to take it.</p>
<div class="panel"><div class="fields">
<label>Usual weight<input id="w" type="number" inputmode="decimal" min="1" step="any" value="185"></label>
<label>Unit<select id="u"><option value="lb">lb</option><option value="kg">kg</option></select></label>
<label>Usual sets<input id="s" type="number" inputmode="numeric" min="1" max="20" value="4"></label>
<label>Usual reps<input id="p" type="number" inputmode="numeric" min="1" max="30" value="8"></label>
<label class="wide">How easy<select id="k"><option value="v">Fewer sets, same weight</option><option value="b" selected>Fewer sets, a bit lighter</option><option value="l">Much lighter, for sore joints</option></select></label>
<label>Hard weeks in a row<input id="h" type="number" inputmode="numeric" min="0" max="52" value="4"></label>
</div></div>
<div class="panel" aria-live="polite"><p class="answer" id="out"></p><p id="why"></p><p id="when"></p></div>
<h2>What a deload week looks like</h2>
<ul>
<li>Train on the same days, with the same exercises.</li>
<li>Do about half your usual sets.</li>
<li>Stop every set with 4 or more reps left in you.</li>
<li>Go back to your normal weights the week after. You don’t need to work back up.</li>
</ul>
<h2>When to take one</h2>
<p>Most lifters who deload do it for about a week, every four to six weeks. Take it early if your lifts have stalled for two workouts in a row, you’re sore for days, or you’re sleeping badly. If you train twice a week or have just started, you may not need one that often.</p>
<p class="src">These habits come from surveys of coaches and competitive lifters. In one, deloads lasted 6.4 days on average and came every 5.6 weeks. There’s little research testing the best way to do it. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10948666">Survey of lifters</a> · <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10511399/">Coaches’ consensus</a>.</p>
<h2>Let your recovery decide</h2>
<p>Forge reads your sleep, heart rate and soreness on iPhone and Apple Watch. It cuts the day’s sets when you need it and tells you why. The first three workouts are included.</p>
<p><a class="cta" href="{STORE % 'web_deload_calc'}">Get Forge on the App Store</a></p>
<h2>More tools</h2>
<p><a href="progressive-overload-calculator.html">Progressive overload calculator</a> · <a href="plate-calculator.html">Plate calculator</a> · <a href="calculator.html">One-rep max calculator</a> · <a href="exercises/">117 exercises on film</a></p>
</main>
<script>(function(){{{STEP_JS}
function run(){{var w=num('w'),u=$('u').value,s=num('s'),p=num('p'),k=$('k').value,h=num('h'),out=$('out'),why=$('why'),when=$('when');when.textContent='';
if(!(w>0)||!(s>0)||!(p>0)){{out.textContent='Add your weight, sets and reps';why.textContent='';return}}
var st=step(w,u),cut=k==='v'?1:k==='b'?.9:.65,nw=cut===1?w:Math.max(st,Math.floor(w*cut/st)*st),ns=Math.max(1,Math.round(s/2)),np=k==='l'?p:Math.max(1,p-2);
out.textContent=ns+(ns===1?' set of ':' sets of ')+np+(np===1?' rep':' reps')+' at '+show(nw)+' '+u;
var a=s*p*w,b=ns*np*nw;why.textContent='Total weight moved drops from '+Math.round(a).toLocaleString()+' to '+Math.round(b).toLocaleString()+' '+u+', about '+Math.round((1-b/a)*100)+' per cent less.';
if(h>=0)when.textContent=h>=6?'You’re past the usual four to six weeks, so this week is a good time.':h>=4?'You’re in the usual window. Take it this week or next.':'Most people would wait another '+(4-h)+' to '+(6-h)+' weeks, unless you feel run down.'}}
document.querySelectorAll('.fields input,.fields select').forEach(function(x){{x.oninput=run}});run()}})();</script>""", app_ld("Deload Week Calculator", DEL), 0, "exercises/media/demo-deadlift-barbell-female-key.jpg")
