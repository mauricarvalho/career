"""Renders the portfolio (landing, one architecture page per project, timeline styling) from projects_data.py.
Dark, bento-grid design; diagrams are Mermaid pre-rendered to SVG with mmdc so the pages need no script to show them."""
import html, json, os, subprocess
from projects_data import PROJECTS, CREDIT

OUT = os.path.dirname(os.path.abspath(__file__))
MMD = '/tmp/mmd'  # holds node_modules/@mermaid-js/mermaid-cli and p.json (puppeteer config)
FEATURED = {'candeia', 'quanzo'}
HOST = {'candeia': 'candeia · studio', 'tui-e-farinha': 'youtube.com/@tuiefarinha', 'quanzo': 'quanzo · app',
        'adsradar': 'adsradar · app', 'pneu-pro-meu-carro': 'pneupromeucarro.com.br', 'rotulo-real': 'rotulo real · app'}
e = html.escape

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">')

def head(title, prefix, desc):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://mauricarvalho.github.io/career/img/og.png"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{prefix}img/favicon.svg" type="image/svg+xml">
{FONTS}<script>(function(){{var t;try{{t=localStorage.getItem('theme')}}catch(e){{}}if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.dataset.theme=t}})()</script><link rel="stylesheet" href="{prefix}style.css?v=ed2554d0"></head><body>'''

def nav(prefix, active):
    items = [('Projects', f'{prefix}index.html#projects'), ('Timeline', f'{prefix}timeline.html'), ('Contact', 'https://www.linkedin.com/in/mauricarvalho')]
    links = ''.join(f'<a href="{u}"{" class=on" if n == active else ""}>{n}</a>' for n, u in items)
    return f'<nav class="bar"><div class="wrap bar-in"><a class="logo" href="{prefix}index.html"><span class="mark"><b>MC</b><svg viewBox="0 0 40 40" width="14" height="14" aria-hidden="true"><g fill="#4C86F0"><polygon transform="translate(20 6) scale(3.2)" points="0,-1 0.225,-0.309 0.951,-0.309 0.363,0.118 0.588,0.809 0,0.382 -0.588,0.809 -0.363,0.118 -0.951,-0.309 -0.225,-0.309"/><polygon transform="translate(21 34) scale(4)" points="0,-1 0.225,-0.309 0.951,-0.309 0.363,0.118 0.588,0.809 0,0.382 -0.588,0.809 -0.363,0.118 -0.951,-0.309 -0.225,-0.309"/><polygon transform="translate(8 19) scale(3.6)" points="0,-1 0.225,-0.309 0.951,-0.309 0.363,0.118 0.588,0.809 0,0.382 -0.588,0.809 -0.363,0.118 -0.951,-0.309 -0.225,-0.309"/><polygon transform="translate(31 16) scale(2.8)" points="0,-1 0.225,-0.309 0.951,-0.309 0.363,0.118 0.588,0.809 0,0.382 -0.588,0.809 -0.363,0.118 -0.951,-0.309 -0.225,-0.309"/><polygon transform="translate(26 25) scale(1.8)" points="0,-1 0.225,-0.309 0.951,-0.309 0.363,0.118 0.588,0.809 0,0.382 -0.588,0.809 -0.363,0.118 -0.951,-0.309 -0.225,-0.309"/></g></svg></span>Mauri Carvalho</a><div class="links">{links}<button class="theme" id="theme" type="button" aria-label="Switch light or dark mode"><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button></div></div></nav>'

FOOT = '''<footer class="wrap foot"><span>© 2026 Mauri Carvalho · Senior Backend Engineer</span>
<span><a href="https://www.linkedin.com/in/mauricarvalho">LinkedIn</a> · <a href="https://github.com/mauricarvalho">GitHub</a></span></footer>
<div id="lb" class="lb" hidden><img alt=""></div>
<script>
document.documentElement.classList.add('js');
// Lightbox for screenshots and diagrams; fade-in of cards as they scroll into view.
document.addEventListener('click',ev=>{const t=ev.target.closest('[data-zoom]');const lb=document.getElementById('lb');
 if(t){ev.preventDefault();lb.querySelector('img').src=t.dataset.zoom;lb.hidden=false;}else if(ev.target.closest('#lb')){lb.hidden=true;}});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape')document.getElementById('lb').hidden=true;});
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}}),{threshold:.08});
document.querySelectorAll('.reveal').forEach(n=>io.observe(n));
</script><script>(function(){var b=document.getElementById('theme');if(!b)return;var r=document.documentElement;function sync(){b.title=r.dataset.theme==='dark'?'Switch to light mode':'Switch to dark mode'}b.onclick=function(){r.dataset.theme=r.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('theme',r.dataset.theme)}catch(e){}sync()};sync()})();</script></body></html>'''

def frame(p, f, cap, prefix, cls=''):
    src = f'{prefix}img/{f}'
    return (f'<figure class="frame {cls}"><div class="chrome"><i></i><i></i><i></i><span>{e(HOST[p["slug"]])}</span></div>'
            f'<a href="{src}" data-zoom="{src}"><img src="{src}" alt="{e(p["name"])}: {e(cap)}" loading="lazy"></a><figcaption>{e(cap)}</figcaption></figure>')

def stack_shots(p, prefix):
    s = p['shots']
    if len(s) == 1:
        return f'<div class="shots single">{frame(p, *s[0], prefix)}</div>'
    return f'<div class="shots duo">{frame(p, *s[0], prefix, "back")}{frame(p, *s[1], prefix, "front")}</div>'

chips = lambda p: '<div class="chips">' + ''.join(f'<span>{e(x)}</span>' for x in p['stack']) + '</div>'

def card(p):
    feat = p['slug'] in FEATURED
    live = f'<a class="btn ghost" href="{p["link"][0]}">{e(p["link"][1])} ↗</a>' if p['link'] else ''
    text = (f'<div class="ctext"><div class="status">{e(p["status"])}</div><h3><a href="projects/{p["slug"]}.html">{e(p["name"])}</a></h3>'
            f'<p class="tagline">{e(p["tagline"])}</p>{chips(p)}<div class="actions"><a class="btn" href="projects/{p["slug"]}.html">Architecture →</a>{live}</div></div>')
    return f'<article class="card reveal{" feat" if feat else ""}">{text}{stack_shots(p, "")}</article>'

ORDER = ['candeia', 'tui-e-farinha', 'adsradar', 'quanzo', 'pneu-pro-meu-carro', 'rotulo-real']  # featured cards span a full row, the rest pair up
ordered = lambda: sorted(PROJECTS, key=lambda p: ORDER.index(p['slug']))

def landing():
    stats = [('16', 'years in software'), ('1', 'US patent'), ('2', 'Linux kernel commits credited to me'), (str(len(PROJECTS)), 'learning projects built recently')]
    hero = f'''<header class="hero wrap"><div class="eyebrow">Senior Backend Engineer · Java / Spring · Full-stack</div>
<h1>I design and build<br><span class="grad">production systems.</span></h1>
<p class="lead">16 years from Samsung and Lenovo R&amp;D to US clients: Spring Boot microservices, Kafka, Postgres and AWS, down to UEFI and Linux drivers when a problem needs it. Below are products I designed recently; each one opens its architecture.</p>
<div class="actions"><a class="btn" href="#projects">See projects</a><a class="btn ghost" href="timeline.html">Career timeline</a><a class="btn ghost" href="https://patents.google.com/patent/US11461108">US Patent 11,461,108 ↗</a></div>
<div class="stats">{"".join(f'<div><b>{n}</b><span>{e(t)}</span></div>' for n, t in stats)}</div></header>'''
    body = (head('Mauri Carvalho · Projects', '', 'Senior backend engineer. Products I designed and built, with their architecture.') + nav('', 'Projects') + hero +
            f'<main class="wrap" id="projects"><div class="sec-head"><h2>Learning projects</h2><p class="credit">Built on my own time to learn new stacks and AI tooling. None of them is a company or a side business.</p><p class="credit">{e(CREDIT)}</p></div>'
            f'<div class="bento">{"".join(card(p) for p in ordered())}</div></main>' + FOOT)
    open(f'{OUT}/index.html', 'w').write(body)

def project_page(p):
    live = f'<a class="btn ghost" href="{p["link"][0]}">{e(p["link"][1])} ↗</a>' if p['link'] else ''
    vid = (f'<section class="reveal"><h2>Episode 1</h2><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{p["video"]}" title="{e(p["name"])} episode 1" allowfullscreen></iframe></div></section>'
           if p.get('video') else '')
    extras = ''.join(f'<section class="reveal"><h2>{e(x["title"])}</h2><a class="diagram" href="{p["slug"]}-{i}.svg" data-zoom="{p["slug"]}-{i}.svg"><img src="{p["slug"]}-{i}.svg" alt="{e(x["title"])} diagram"></a><div class="prose">{"".join(f"<p>{e(t)}</p>" for t in x["text"])}</div></section>' for i, x in enumerate(p.get('extras', []), 1))
    decs = ''.join(f'<div class="dec reveal"><span class="num">{i:02d}</span><div><b>{e(k)}</b><p>{e(v)}</p></div></div>' for i, (k, v) in enumerate(p['decisions'], 1))
    shots = ''.join(frame(p, f, c, '../') for f, c in p['shots'])
    body = (head(f'{p["name"]} · architecture · Mauri Carvalho', '../', p['tagline']) + nav('../', 'Projects') +
            f'''<header class="hero small wrap"><a class="back" href="../index.html#projects">← All projects</a><div class="status">{e(p["status"])}</div>
<h1>{e(p["name"])}</h1><p class="lead">{e(p["tagline"])}</p>{chips(p)}<div class="actions">{live}</div></header>
<main class="wrap"><p class="credit">{e(CREDIT)}</p>
<section class="reveal"><h2>Architecture</h2><a class="diagram" href="{p["slug"]}.svg" data-zoom="{p["slug"]}.svg"><img src="{p["slug"]}.svg" alt="{e(p["name"])} architecture diagram"></a></section>
<section class="reveal"><h2>What it does</h2><ul class="does">{"".join(f"<li>{e(x)}</li>" for x in p["summary"])}</ul></section>
<section><h2>Key decisions</h2><div class="decs">{decs}</div></section>{extras}{vid}
<section class="reveal"><h2>Screens</h2><div class="gallery">{shots}</div></section></main>''' + FOOT)
    open(f'{OUT}/projects/{p["slug"]}.html', 'w').write(body)

def diagrams():
    cfg = {"theme": "base", "themeVariables": {"background": "#0E0F13", "primaryColor": "#16181F", "primaryBorderColor": "#3B82F6",
           "primaryTextColor": "#E6E8EE", "secondaryColor": "#16181F", "tertiaryColor": "#16181F", "lineColor": "#7C8CF8",
           "textColor": "#E6E8EE", "fontFamily": "Geist, Arial, sans-serif", "fontSize": "15px", "clusterBkg": "#12141A",
           "clusterBorder": "#2A2E3A", "edgeLabelBackground": "#0E0F13", "titleColor": "#E6E8EE"}}
    open(f'{MMD}/cfg-dark.json', 'w').write(json.dumps(cfg))
    for p in PROJECTS:
        open(f'{MMD}/{p["slug"]}.mmd', 'w').write(p['diagram'])
        r = subprocess.run(['npx', 'mmdc', '-p', f'{MMD}/p.json', '-c', f'{MMD}/cfg-dark.json', '-b', '#0E0F13',
                            '-i', f'{MMD}/{p["slug"]}.mmd', '-o', f'{OUT}/projects/{p["slug"]}.svg'], cwd=MMD, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f'diagram {p["slug"]} failed: {r.stderr[-300:]}')
        for i, x in enumerate(p.get('extras', []), 1):
            n = f'{p["slug"]}-{i}'
            open(f'{MMD}/{n}.mmd', 'w').write(x['diagram'])
            r = subprocess.run(['npx', 'mmdc', '-p', f'{MMD}/p.json', '-c', f'{MMD}/cfg-dark.json', '-b', '#0E0F13',
                                '-i', f'{MMD}/{n}.mmd', '-o', f'{OUT}/projects/{n}.svg'], cwd=MMD, capture_output=True, text=True)
            if r.returncode:
                raise SystemExit(f'diagram {n} failed: {r.stderr[-300:]}')

def timeline():
    # The timeline keeps its own markup; only its <head> styling and top bar are swapped for the shared design.
    t = open(f'{OUT}/timeline.html').read()
    if 'data-restyled' in t:
        return
    a, b = t.index('<style>'), t.index('</style>') + len('</style>')
    t = t[:a] + FONTS + '<link rel="stylesheet" href="style.css?v=ed2554d0"><link rel="icon" href="img/favicon.svg" type="image/svg+xml">' + t[b:]
    t = t.replace('<body>', '<body class="tl-page" data-restyled>' + nav('', 'Timeline'), 1)
    open(f'{OUT}/timeline.html', 'w').write(t)

os.makedirs(f'{OUT}/projects', exist_ok=True)
diagrams(); landing(); [project_page(p) for p in PROJECTS]; timeline()
print('ok', len(PROJECTS))
