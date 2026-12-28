#!/usr/bin/env python3
"""Builds exercises/ from tools/exercises.json (exported from the Forge app) and the films in exercises/media."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://alexmackenzievancouver.github.io/forge-support/"
STORE = "https://apps.apple.com/app/apple-store/id6791003743?pt=128543160&amp;ct=%s&amp;mt=8"
DATE = "2026-12-28"
E = html.escape
data = json.load(open(os.path.join(ROOT, "tools/exercises.json")))
slug = lambda n: re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
by = {e["name"]: e for e in data}
person = lambda e: "female" if sum(map(ord, e["name"])) % 2 else "male"   # both take turns
media = lambda e, p, k: f"media/{e['clip']}-{p}{k}"
low = lambda n: re.sub(r"\b([A-Z])([a-z]+)", lambda m: m.group(0).lower() if m.group(0) not in ("Romanian", "Bench") else m.group(0), n)
STYLE = """:root{--bg:#0d1014;--surface:#161b22;--ink:#f0f4f8;--muted:#9aa6b2;--accent:#b9ff38;--cyan:#38bdf8;--line:#27303b;--red:#ff6257}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--bg);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55;font-size:17px}
a{color:var(--cyan)}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}
.nav{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px clamp(18px,4vw,56px);border-bottom:1px solid var(--line)}
.brand{font-weight:800;font-size:18px;letter-spacing:.06em;color:var(--ink);text-decoration:none}.navlinks{display:flex;gap:18px}.navlinks a{color:var(--muted);font-weight:700;text-decoration:none}
main{width:min(1040px,100%);margin:0 auto;padding:36px clamp(18px,4vw,56px) 64px}h1{margin:0;font-size:clamp(30px,5vw,46px);line-height:1.1;text-wrap:balance}h2{margin:36px 0 8px;font-size:24px;line-height:1.2}
.lede{color:#d2dce6;font-size:19px;margin:12px 0 0;max-width:680px}.muted{color:var(--muted)}p{max-width:680px}
.crumbs{margin:0 0 14px;font-size:15px}.crumbs a{color:var(--muted)}
.film{margin:26px 0 0}.film video{display:block;width:100%;max-width:820px;aspect-ratio:720/556;height:auto;border-radius:14px;background:#2d2e31}
.switch{display:flex;gap:8px;margin-top:12px}.switch button{min-height:44px;padding:0 18px;border-radius:22px;border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;font-weight:700;cursor:pointer}.switch button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.facts{display:flex;flex-wrap:wrap;gap:6px 28px;margin:20px 0 0;padding:0;list-style:none}.facts b{color:var(--muted);font-weight:600;margin-right:6px}.red{color:var(--red);font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:18px;margin-top:16px;padding:0;list-style:none}.card{display:block;color:var(--ink);text-decoration:none}.card img{display:block;width:100%;height:auto;aspect-ratio:440/340;border-radius:12px;background:#2d2e31}.card b{display:block;margin-top:8px;line-height:1.3}.card span{color:var(--muted);font-size:15px}
.cta{display:inline-flex;align-items:center;min-height:50px;padding:0 22px;border-radius:8px;background:var(--accent);color:#0d1014;font-weight:800;text-decoration:none}
.filters{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0 0}.filters input,.filters select{min-height:48px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font:inherit;font-size:16px}.filters input{flex:1 1 240px}
li{margin:6px 0}.grid li{margin:0}h3{margin:24px 0 0;font-size:18px}.panel{background:var(--surface);border-radius:14px;padding:clamp(18px,3vw,26px);margin:22px 0 0}.fields{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}.fields .wide{grid-column:span 2}.fields label{display:block;font-weight:600;font-size:16px}.fields input,.fields select{display:block;width:100%;min-height:50px;margin-top:6px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:18px}.answer{font-size:clamp(28px,5vw,42px);font-weight:800;line-height:1.15;margin:0;letter-spacing:-.01em;font-variant-numeric:tabular-nums}.panel p:last-child{margin-bottom:0}table{border-collapse:collapse;width:100%;max-width:680px;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:12px 12px 12px 0;border-bottom:1px solid var(--line)}th{color:var(--muted);font-weight:600;font-size:15px}.src{font-size:15px;color:var(--muted)}footer{padding:24px clamp(18px,4vw,56px);color:var(--muted);border-top:1px solid var(--line);font-size:14px}footer a{color:var(--muted)}
@media(max-width:560px){.navlinks{gap:12px;font-size:14px}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}"""

def page(path, title, desc, body, ld, depth, image=None):
    up = "../" * depth
    url = BASE + path
    img = f'<meta property="og:image" content="{BASE}{image}">\n<meta name="twitter:card" content="summary_large_image">\n' if image else ""
    s = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6791003743">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
{img}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{STYLE}</style>
</head>
<body>
<nav class="nav" aria-label="Primary"><a class="brand" href="{up}">FORGE</a><div class="navlinks"><a href="{up}exercises/">Exercises</a><a href="{up}progressive-overload-calculator.html">Overload</a><a href="{up}deload-calculator.html">Deload</a></div></nav>
{body}
<footer>General fitness information, not medical advice. Stop if something hurts. <a href="{up}">Forge</a> · <a href="{up}support.html">Support</a> · <a href="{up}privacy.html">Privacy</a></footer>
</body>
</html>
"""
    f = os.path.join(ROOT, path) if path.endswith(".html") else os.path.join(ROOT, path, "index.html"); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "w").write(s)

HUB_M = {"Quads": "Quad", "Chest": "Chest", "Shoulders": "Shoulder", "Upper back": "Upper back", "Hamstrings": "Hamstring", "Glutes": "Glute", "Core": "Core", "Triceps": "Triceps", "Lats": "Lat", "Biceps": "Biceps"}
HUB_E = ["Bodyweight", "Dumbbell", "Barbell", "Cable", "Machine", "Kettlebell", "Band"]
hub_m = lambda m: slug(HUB_M[m] + " exercises") if m in HUB_M else None
hub_e = lambda q: slug(q + " exercises")

def card(e, up):
    return f'<li data-find="{E((e["name"] + " " + e["primary"] + " " + e["equipment"] + " " + " ".join(e["secondary"])).lower())}" data-muscle="{E(e["primary"])}"><a class="card" href="{up}{slug(e["name"])}/"><img src="{up}{media(e, person(e), "-key.jpg")}" width="440" height="340" loading="lazy" alt="{E(e["name"])}, working position"><b>{E(e["name"])}</b><span>{E(e["primary"])} · {E(e["equipment"])}</span></a></li>'

for e in data:
    n, s, p = e["name"], slug(e["name"]), person(e)
    muscles = E(", ".join(e["secondary"]).lower())
    iso = f"PT{round(e['duration'], 1)}S"
    film = f"{BASE}exercises/{media(e, p, '.mp4')}"
    helpers = f'<li><b>Also working</b> {muscles}</li>' if muscles else ""
    body = f"""<main>
<p class="crumbs"><a href="../">All exercises</a></p>
<h1>{E(n)}: how to do it</h1>
<p class="lede">{E(e["summary"])}</p>
<figure class="film"><video id="film" src="../{media(e, p, '.mp4')}" poster="../{media(e, p, '-start.jpg')}" width="720" height="556" muted loop playsinline preload="metadata" aria-label="{E(n)} shown from start to finish. {E(e["movement"])}"></video>
<div class="switch" role="group" aria-label="Shown by"><button type="button" data-p="female" aria-pressed="{str(p == 'female').lower()}">Woman</button><button type="button" data-p="male" aria-pressed="{str(p == 'male').lower()}">Man</button><button type="button" id="play">Pause</button></div></figure>
<ul class="facts"><li><b>Main muscle</b> {f'<a class="red" href="../{hub_m(e["primary"])}/">{E(e["primary"].lower())}</a>' if hub_m(e["primary"]) else f'<span class="red">{E(e["primary"].lower())}</span>'}</li>{helpers}<li><b>Equipment</b> <a href="../{hub_e(e["equipment"])}/">{E(e["equipment"].lower())}</a></li></ul>
<h2>Set up</h2><p>{E(e["setup"])}</p>
<h2>{"The hold" if e["hold"] else "The movement"}</h2><p>{E(e["execution"])}</p>
<h2>The mistake to avoid</h2><p>{E(e["mistake"])}</p>
<h2>While you move</h2><ul>{"".join(f"<li>{E(c)}</li>" for c in e["cues"])}</ul>
<p>{E(e["tempo"])} {E(e["breathing"])}</p>
<h2>Swap it for</h2><ul class="grid">{"".join(card(by[a], "../") for a in e["alternatives"])}</ul>
<h2>Put it in a workout</h2>
<p>Forge plans your strength sessions around your sleep, recovery and how you feel, and logs each set on iPhone or Apple Watch. The first three workouts are included.</p>
<p><a class="cta" href="{STORE % 'web_exercises'}">Get Forge on the App Store</a></p>
</main>
<script>(function(){{var v=document.getElementById('film'),b=document.getElementById('play'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function label(){{b.textContent=v.paused?'Play':'Pause'}}v.addEventListener('play',label);v.addEventListener('pause',label);
function go(){{var r=v.play();if(r)r.catch(label)}}if(still)label();else go();b.onclick=function(){{v.paused?go():v.pause()}};
document.querySelectorAll('.switch [data-p]').forEach(function(x){{x.onclick=function(){{var run=!v.paused,base='../media/{e["clip"]}-'+x.dataset.p;v.poster=base+'-start.jpg';v.src=base+'.mp4';if(run)go();
document.querySelectorAll('.switch [data-p]').forEach(function(y){{y.setAttribute('aria-pressed',y===x)}})}}}})}})();</script>"""
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": f"How to do a {n}", "description": f"{e['summary']} {e['movement']}", "thumbnailUrl": [f"{BASE}exercises/{media(e, p, '-key.jpg')}"], "uploadDate": f"{DATE}T00:00:00-08:00", "duration": iso, "contentUrl": film}
    page(f"exercises/{s}/", f"{n}: How to Do It, With Video", f"{e['summary']} See it done, how to set up, and the mistake to avoid.", body, ld, 2, f"exercises/{media(e, p, '-key.jpg')}")

# ---- pages for each muscle and each kind of equipment ----
PLAN_NOTE = "Do 2 or 3 sets of 8 to 12 reps, or 20 to 40 seconds for a hold. Stop each set when you could still do about 2 more good reps, and rest a minute or two. When every set reaches 12, <a href=\"../../progressive-overload-calculator.html\">work out your next weight</a>."
LEG, HINGE, PULL = {"Quads"}, {"Hamstrings", "Glutes"}, {"Upper back", "Lats"}
def starter(pool, wanted):
    """One exercise for each slot: (muscles, words to prefer in the name)."""
    out = []
    for want, words in wanted:
        fits = [e for e in pool if e["primary"] in want and e not in out]
        pick = next((e for e in fits if re.search(words, e["name"], re.I)), fits[0] if fits else None)
        if pick: out.append(pick)
    return out
def hub(path, name, title, desc, lede, first_h, first, rest_h, rest_groups, others):
    n = sum(len(g[1]) for g in rest_groups)
    steps = "".join(f'<li><a href="../{slug(e["name"])}/">{E(e["name"])}</a>: {E(e["movement"][0].lower() + e["movement"][1:])}</li>' for e in first)
    secs = "".join((f"<h3>{E(g)}</h3>" if len(rest_groups) > 1 else "") + f'<ul class="grid">{"".join(card(e, "../") for e in es)}</ul>' for g, es in rest_groups)
    links = " · ".join(f'<a href="../{u}/">{E(t)}</a>' for u, t in others)
    body = f"""<main>
<p class="crumbs"><a href="../">All exercises</a></p>
<h1>{E(name)}</h1>
<p class="lede">{E(lede)}</p>
<h2>{E(first_h)}</h2>
<ol>{steps}</ol>
<p>{PLAN_NOTE}</p>
<h2>{E(rest_h)}</h2>
{secs}
<h2>Let Forge plan it</h2>
<p>Forge is a strength app for iPhone and Apple Watch. It picks from these exercises for the equipment you have, remembers what you lifted, and tells you when to add weight. The first three workouts are included.</p>
<p><a class="cta" href="{STORE % 'web_exercise_hub'}">Get Forge on the App Store</a></p>
<h2>More exercises</h2><p>{links}</p>
</main>"""
    page(f"exercises/{path}/", title, desc, body, {"@context": "https://schema.org", "@type": "ItemList", "name": name, "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}exercises/{slug(e['name'])}/"} for i, e in enumerate(x for g in rest_groups for x in g[1])]}, 2, f"exercises/{media(first[0], person(first[0]), '-key.jpg')}")
all_hubs = [(hub_m(m), f"{HUB_M[m]} exercises") for m in HUB_M] + [(hub_e(q), f"{q} exercises") for q in HUB_E]
hub_paths = []
for m, one in HUB_M.items():
    es = [e for e in data if e["primary"] == m]
    first = []
    for q in ("Bodyweight", "Dumbbell", "Barbell", "Cable", "Machine", "Band", "Kettlebell"):   # one of each kind, so there is something for any gym
        pick = next((e for e in es if e["equipment"] == q), None)
        if pick and len(first) < 4: first.append(pick)
    also = [e for e in data if m in e["secondary"]][:8]
    groups_ = [(q, [e for e in es if e["equipment"] == q]) for q in HUB_E if any(e["equipment"] == q for e in es)]
    if also: groups_.append((f"Also work your {m.lower()}", also))
    hub(hub_m(m), f"{len(es)} {one.lower()} exercises, with video", f"{len(es)} {one} Exercises With Video, at Home or the Gym", f"{len(es)} {one.lower()} exercises with looping video, sorted by equipment: how to set up, the mistake to avoid and what to swap in.", f"Every one has a short film with the working muscles in red. They’re sorted by what you have to train with.", "Where to start", first, f"All {len(es)}, by equipment", groups_, [h for h in all_hubs if h[0] != hub_m(m)])
    hub_paths.append(hub_m(m))
for q in HUB_E:
    es = [e for e in data if e["equipment"] == q]
    first = starter(es, [(LEG, "squat|press"), (HINGE, "deadlift|bridge|curl"), ({"Chest"}, "press|push-up"), (PULL, "row|pulldown|pull-up"), ({"Shoulders"}, "press"), ({"Core", "Biceps"}, "plank|curl")])
    low_q = q.lower()
    where = {"Bodyweight": "No equipment needed for most of them.", "Machine": "Easy to set up and to stop safely, so good for a first month in the gym.", "Band": "Light enough to travel with."}.get(q, "")
    groups_ = [(m, [e for e in es if e["primary"] == m]) for m in groups_all if any(e["primary"] == m for e in es)] if (groups_all := list(dict.fromkeys(e["primary"] for e in data))) else []
    hub(hub_e(q), f"{len(es)} {low_q} exercises, with video", f"{len(es)} {q} Exercises With Video, by Muscle", f"{len(es)} {low_q} exercises with looping video, sorted by muscle, plus a short {low_q} workout to start with.", f"Each has a short film with the working muscles in red, how to set up, and the mistake to avoid. {where}".strip(), f"A short {low_q} workout" if len(first) >= 3 else "Where to start", first, f"All {len(es)}, by muscle", groups_, [h for h in all_hubs if h[0] != hub_e(q)])
    hub_paths.append(hub_e(q))

groups = []
for e in data:
    if e["primary"] not in groups: groups.append(e["primary"])
sections = "".join(f'<section data-group><h2 id="{slug(g)}">{E(g)}</h2><ul class="grid">{"".join(card(e, "") for e in data if e["primary"] == g)}</ul></section>' for g in groups)
body = f"""<main>
<h1>{len(data)} strength exercises, shown by a man or a woman</h1>
<p class="lede">Each page has a looping film with the working muscles marked in red, how to set up, the mistake to avoid and what to swap it for.</p>
<div class="filters"><input id="q" type="search" placeholder="Search by name, muscle or equipment" aria-label="Search exercises"><select id="m" aria-label="Main muscle"><option value="">Every muscle</option>{"".join(f"<option>{E(g)}</option>" for g in groups)}</select></div>
<p class="muted" id="n" role="status"></p>
<p>By equipment: {" · ".join(f'<a href="{hub_e(q)}/">{q}</a>' for q in HUB_E)}<br>By muscle: {" · ".join(f'<a href="{hub_m(m)}/">{E(m)}</a>' for m in HUB_M)}</p>
{sections}
<h2>Train with a plan</h2><p>Forge picks from these exercises to build today’s workout around your recovery, time and equipment.</p>
<p><a class="cta" href="{STORE % 'web_exercise_list'}">Get Forge on the App Store</a></p>
</main>
<script>(function(){{var q=document.getElementById('q'),m=document.getElementById('m'),n=document.getElementById('n');function run(){{var w=q.value.toLowerCase().split(/\\s+/).filter(Boolean),c=0;
document.querySelectorAll('[data-group]').forEach(function(g){{var k=0;g.querySelectorAll('li').forEach(function(l){{var ok=(!m.value||l.dataset.muscle===m.value)&&w.every(function(x){{return l.dataset.find.indexOf(x)>=0}});l.hidden=!ok;if(ok)k++}});g.hidden=!k;c+=k}});
n.textContent=(q.value||m.value)?(c?c+(c===1?' exercise':' exercises'):'No exercises match. Try a muscle or a piece of equipment.'):''}}q.oninput=run;m.onchange=run}})();</script>"""
page("exercises/", f"Exercise Library: {len(data)} Strength Exercises With Video", "How to do each exercise, shown by a man or a woman with the working muscles marked. Search by muscle or equipment.", body,
     {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}exercises/{slug(e['name'])}/"} for i, e in enumerate(data)]}, 1)

# ---- the two calculators that share this look ----
exec(open(os.path.join(ROOT, "tools/build_calculators.py")).read())

# sitemap: keep what is there, replace the exercise part
p = os.path.join(ROOT, "sitemap.xml"); s = open(p).read()
s = re.sub(r"\s*<url><loc>[^<]*?/exercises/.*?</url>", "", s, flags=re.S).replace('xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">')
s = re.sub(r"\s*<url><loc>[^<]*?/(?:progressive-overload|deload)-calculator\.html</loc>.*?</url>", "", s, flags=re.S)
rows = "".join(f"  <url><loc>{BASE}{c}</loc><lastmod>{DATE}</lastmod></url>\n" for c in ("progressive-overload-calculator.html", "deload-calculator.html")) + f"  <url><loc>{BASE}exercises/</loc><lastmod>{DATE}</lastmod></url>\n"
for h in hub_paths: rows += f"  <url><loc>{BASE}exercises/{h}/</loc><lastmod>{DATE}</lastmod></url>\n"
for e in data:
    q = person(e)
    rows += f"  <url><loc>{BASE}exercises/{slug(e['name'])}/</loc><lastmod>{DATE}</lastmod><video:video><video:thumbnail_loc>{BASE}exercises/{media(e, q, '-key.jpg')}</video:thumbnail_loc><video:title>{E('How to do a ' + e['name'])}</video:title><video:description>{E(e['summary'] + ' ' + e['movement'])}</video:description><video:content_loc>{BASE}exercises/{media(e, q, '.mp4')}</video:content_loc></video:video></url>\n"
open(p, "w").write(s.replace("</urlset>", rows + "</urlset>"))
missing = [m for e in data for q in ("male", "female") for k in (".mp4", "-start.jpg", "-key.jpg") if not os.path.exists(os.path.join(ROOT, "exercises", m := media(e, q, k)))]
print(len(data), "pages;", len(set(missing)), "media files missing")
