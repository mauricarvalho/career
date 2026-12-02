"""Builds the landing page and one architecture page per project into the career repo.
Diagrams are Mermaid, rendered in the browser; content lives in PROJECTS so pages never drift."""
import html, os

OUT = '/home/claude/career'
CREDIT = ('Architecture, product design and technical decisions by Mauri Carvalho. '
          'Implemented with AI coding assistants (Claude Code, Codex) under my direction, review and testing.')

PROJECTS = [
  dict(slug='candeia', name='Candeia', tagline='AI studio that turns Bible stories and prayers into animated YouTube videos',
       status='Private beta · runs a live YouTube channel daily', link=None,
       shots=[('candeia-landing.webp', 'Landing page (English)'), ('candeia-app.webp', 'Main screen: films by series')],
       stack=['Node.js', 'Python', 'Vercel', 'Fly.io', 'Neon Postgres', 'Cloudflare R2', 'GitHub Actions', 'ffmpeg', 'YouTube Data API', 'Claude', 'ElevenLabs', 'fal.ai'],
       summary=[
         'From an idea to a video on air: AI writes the screenplay shot by shot with a fixed cast, generates images, motion, narration, music, captions and a cover, then assembles and uploads to YouTube as private for the owner to approve.',
         'Runs daily: scheduled films, a 4 am live rosary, SEO titles with A/B tests, shorts, and a channel-analytics page.',
         'Moved the production loop off GitHub Actions to Fly.io: an always-on bridge, a job worker, and short-lived 4 GB render machines.',
       ],
       diagram='''flowchart LR
  owner([Owner browser]) --> site[Vercel<br/>static site + serverless API]
  site -- OAuth --> yt[(YouTube Data API)]
  site --> db[(Neon Postgres<br/>job queue)]
  subgraph fly[Fly.io]
    bridge[Bridge loop<br/>director · story · review<br/>hourly scheduler]
    worker[Worker<br/>paid generation calls]
    render[Render machine 4 GB<br/>ffmpeg assembly · ephemeral]
  end
  bridge -- enqueue --> db
  db --> worker
  worker --> ai[Claude · fal.ai · ElevenLabs<br/>script · images · video · voice]
  worker --> r2[(Cloudflare R2<br/>media)]
  bridge -- state in git --> gh[(GitHub repo<br/>films as files)]
  bridge -- starts --> render
  render --> r2
  render -- upload as private --> yt''',
       decisions=[
         ('Git as the film state', 'Every screenplay, shot and review is a file in git: auditable history and easy rollback while the product was one user. Rejected: a database-first model, deferred until multi-tenant.'),
         ('Queue + worker for paid calls', 'Generation calls are slow, retried and billed; a Postgres queue makes them idempotent and lets the worker scale on its own.'),
         ('Ephemeral render machines', 'Assembling a 90-shot film peaks at ~2.5 GB of memory; a machine starts per film and is destroyed after, instead of paying for a large always-on box.'),
         ('Owner approval before public', 'Every upload goes up private; publishing is a human decision. Safety over automation.'),
       ]),
  dict(slug='tui-e-farinha', name='Tuí & Farinha', tagline='3D animated kids series, produced end to end with the Candeia pipeline',
       status='Published on YouTube', link=('https://www.youtube.com/@tuiefarinha', 'YouTube channel'),
       shots=[('tui-channel.webp', 'YouTube channel')], video='jDmC_MK0ruk',
       stack=['Candeia pipeline', '3D models + rigs', 'Fly.io render', 'ffmpeg', 'YouTube Data API', 'Claude'],
       summary=[
         'A beach comedy with no dialogue: a greedy mole crab and a bossy ghost crab fight over whatever the sea leaves behind.',
         'The AI drafts the series bible (characters, places, seasons, episodes); I approve it and each episode goes through the same production pipeline.',
         'Characters were built as 3D models with rigs so they stay identical across shots and episodes.',
       ],
       diagram='''flowchart LR
  bible[Series bible<br/>characters · places · seasons] --> ep[Episode screenplay<br/>shot by shot]
  assets[3D characters + rigs<br/>reviewed per version] --> shots
  ep --> shots[Shot rendering<br/>on Fly.io]
  shots --> review{AI + owner review}
  review -- redo --> shots
  review -- ok --> cut[ffmpeg assembly<br/>music · sound effects · titles]
  cut --> yt[(YouTube<br/>Tuí e Farinha channel)]''',
       decisions=[
         ('Rigged 3D over pure image generation', 'Generated images drift between shots; rigged 3D characters keep the same look in every scene and episode.'),
         ('No dialogue', 'Physical comedy travels across languages, so one episode serves every audience.'),
       ]),
  dict(slug='quanzo', name='Quanzo', tagline='Personal finance app: what happened, what is still coming, and how much you save this month',
       status='Private beta · screenshot uses fictitious data', link=None,
       shots=[('quanzo-app.webp', 'Main screen (mock data)')],
       stack=['TypeScript', 'React Native + Expo', 'Next.js', 'Supabase Postgres + RLS', 'Queue workers', 'Claude · GPT · Gemini', 'Stripe', 'Pluggy (Open Finance)', 'Vitest', 'PGlite', 'Playwright'],
       summary=[
         'Imports card statements and bank files (PDF, OFX, CSV), consolidates duplicates, forecasts the end-of-month balance and safe daily spending.',
         'AI analysis and monthly budget proposals per category; one screen codebase for iOS, Android and web.',
         'Security first: each service only knows the secrets it needs, and the database refuses by default with per-user row-level security.',
       ],
       diagram='''flowchart LR
  subgraph clients[Clients]
    app[Quanzo app<br/>Expo: iOS · Android · Web]
    pub[Public site<br/>Next.js]
  end
  app --> api[API /v1<br/>stateless]
  pub --> api
  api --> db[(Postgres + RLS<br/>Supabase)]
  api --> q[[Queue]]
  q --> ing[Ingestion<br/>PDF · OFX · CSV]
  ing --> db
  ing --> ai[AI gateway<br/>Claude · GPT · Gemini]
  api --> ai
  bill[Billing] --> db
  stripe((Stripe)) -- signed webhook --> bill
  of[Open Finance BR] --> q
  pluggy((Pluggy)) -- webhook --> of''',
       decisions=[
         ('Services only where they pay for themselves', 'A separate service exists only if it holds a secret others must not see, works from a queue, or must scale on its own. Everything else is a module in the API.'),
         ('Pure core package', 'Money, forecast and consolidation rules are pure TypeScript with no network or database, so the same tested code runs in the app, the API and the workers.'),
         ('AI behind a gateway', 'The only place with AI keys; it strips personal data before sending and applies quotas.'),
         ('Zero-downtime by construction', 'Stateless services, versioned contracts and migrations compatible with the previous version.'),
       ]),
  dict(slug='adsradar', name='AdsRadar', tagline='Google Ads analyzer that answers "scale, keep or cut" against your own margin',
       status='Private beta · demo uses fictitious data', link=None,
       shots=[('adsradar-landing.webp', 'Landing page'), ('adsradar-app.webp', 'Main screen: demo dashboard')],
       stack=['Next.js 14', 'React', 'NextAuth (Google)', 'Google Ads API', 'Analytics', 'Search Console', 'Vercel Blob', 'Pluggable LLMs', 'WordPress plugin'],
       summary=[
         'Reads Google Ads, Analytics and Search Console (or native CSV exports) and returns a decision per campaign, not a report.',
         'Margin decider: every number is judged against your break-even (1 / margin). Auction-vs-noise radar explains weak days. A Poisson guard blocks decisions based on one bad day.',
         'Each user connects their own Ads account; the authorization stays encrypted on their side.',
       ],
       diagram='''flowchart LR
  user([User]) -- Google sign-in --> app[Next.js app<br/>on Vercel]
  app -- OAuth per user --> ads[(Google Ads API)]
  app --> ga[(Analytics)]
  app --> gsc[(Search Console)]
  csv[CSV / TSV exports] --> app
  app --> eng[Decision engine<br/>margin · auction vs noise · Poisson guard]
  eng --> ai[LLM layer<br/>plain-language advice]
  app --> blob[(Vercel Blob)]
  wp[WordPress plugin] --> app''',
       decisions=[
         ('Decide against margin, not benchmarks', 'Profit = value × margin − cost. A campaign is good or bad for this business, not for an industry average.'),
         ('Statistics before advice', 'A ±2√n band on daily conversions keeps the tool from reacting to noise; the LLM only explains numbers the engine computed.'),
         ('No server-side Ads account', 'Each user authorizes their own account; tokens are encrypted per user instead of one shared credential.'),
       ]),
  dict(slug='pneu-pro-meu-carro', name='Pneu pro Meu Carro', tagline='Find your car’s factory tire size and the lowest price per tire in Brazil',
       status='Live', link=('https://pneupromeucarro.com.br', 'pneupromeucarro.com.br'),
       shots=[('pneu-home.webp', 'Home page'), ('pneu-car.webp', 'Main screen: tires for a car and year')],
       stack=['Next.js 15 (SSG)', 'TypeScript', 'Neon Postgres', 'Drizzle ORM', 'Vercel Cron', 'Mercado Livre API', 'Affiliate feeds'],
       summary=[
         'Vertical tire aggregator monetized by affiliate links: about 860 static pages generated at build time (per car, year and tire size) for long-tail SEO.',
         'Deterministic core: a tolerant tire-size parser, a car-to-size database and a ranking by price per tire with shipping spread.',
         'Daily price history, a "lowest price today" signal, price alerts and embeddable tools.',
       ],
       diagram='''flowchart LR
  csv[(vehicles.csv<br/>car → factory size)] --> build[Next.js build<br/>~860 static pages]
  build --> cdn[Vercel CDN<br/>pneupromeucarro.com.br]
  cron[Vercel Cron<br/>twice a day] --> crawl[Crawlers + adapters<br/>Mercado Livre · affiliate feeds]
  crawl --> filt[Size filter<br/>drops wrong sizes and motorcycle tires]
  filt --> db[(Neon Postgres<br/>offers + daily price history)]
  db --> cdn
  core[Core<br/>size parser · ranking] --> build
  core --> filt''',
       decisions=[
         ('Static first', 'Pages are generated at build time, so the site is fast, cheap and SEO friendly; only prices come from the database.'),
         ('Deterministic core, LLM only for words', 'Sizes and rankings are computed and tested; an LLM would only summarize reviews.'),
         ('Pluggable store adapters', 'Each store or affiliate network is an adapter that normalizes offers and filters mismatched sizes.'),
       ]),
  dict(slug='rotulo-real', name='Rótulo Real', tagline='Supplement price comparator by cost per 100 g of protein, read from the label',
       status='Prototype · data collection starting', link=None,
       shots=[('rotulo-home.webp', 'Home page'), ('rotulo-index.webp', 'Monthly price index')],
       stack=['Next.js 15', 'TypeScript', 'Neon Postgres', 'Vercel Cron', 'Mercado Livre API (OAuth)'],
       summary=[
         'Collects whey, creatine and albumin listings, extracts weight, units, flavor, type and brand, and matches them to a curated label table.',
         'Ranks by R$ per 100 g of protein, per kg and per dose, keeps daily price history and flags fake promotions.',
         'Separate project, database and keys from the tire site.',
       ],
       diagram='''flowchart LR
  cron[Vercel Cron<br/>09:00 and 21:00 UTC] --> crawl[Crawler<br/>catalog → items]
  crawl --> ml[(Mercado Livre API)]
  crawl --> parse[Parser<br/>weight · units · flavor · brand]
  parse --> match[Curated label table]
  match --> norm[Normalize<br/>per 100 g protein · per kg · per dose]
  norm --> db[(Neon Postgres<br/>listings + daily snapshots)]
  db --> promo[Fake-promotion detector]
  db --> pages[Pages<br/>ranking · brand · product · index]
  db --> report[Admin report<br/>go / no-go]''',
       decisions=[
         ('Read the label, not the title', 'Price per pot misleads; protein per dose comes from a curated label table matched to each listing.'),
         ('Re-parse without re-crawl', 'Raw listings are stored, so a new parsing rule runs over history without hitting the API again.'),
       ]),
]

CSS = '''
:root{--navy:#1F3A5F;--acc:#1F5A96;--soft:#EAF0F7;--line:#C9D6E6;--grn:#2E6B38;--grnbg:#E6F3E8;--amb:#7A5B00}
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;color:var(--navy);background:#FAFBFD;font-size:17px;line-height:1.55}
a{color:var(--acc)}.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
header.top{background:#fff;border-bottom:2px solid var(--line);padding:26px 0 20px}
h1{margin:0;font-size:32px}.title{font-size:19px;color:var(--acc);margin:4px 0 10px}
.nav a{margin-right:18px;font-size:16px}
.btn{display:inline-block;padding:7px 14px;border:1px solid var(--acc);border-radius:8px;text-decoration:none;font-size:15px;margin:6px 8px 0 0}
.btn.primary{background:var(--acc);color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(480px,1fr));gap:22px;margin:24px 0 40px}
@media(max-width:560px){.grid{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-left:5px solid var(--acc);padding:16px 18px}
.card h2{margin:0;font-size:21px}.tag{font-size:15px;color:var(--acc);margin:2px 0 8px}
.status{display:inline-block;font-size:13px;background:var(--soft);padding:2px 8px;border-radius:10px;margin-bottom:8px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 0}.shots.one{grid-template-columns:1fr}
.shots figure{margin:0}.shots img{width:100%;border:1px solid var(--line);display:block}
.shots figcaption{font-size:13px;color:var(--acc);margin-top:3px}
.chips span{display:inline-block;font-size:13px;padding:1px 8px;margin:2px 4px 2px 0;border-radius:10px;background:var(--soft);border:1px solid var(--line);color:var(--acc)}
.credit{background:var(--grnbg);color:var(--grn);border-left:4px solid var(--grn);padding:8px 12px;font-size:15px;margin:14px 0}
.dec{background:#fff;border:1px solid var(--line);padding:10px 14px;margin:8px 0}.dec b{color:var(--acc)}
.mermaid{background:#fff;border:1px solid var(--line);padding:16px;margin:12px 0;text-align:center}
.video{position:relative;padding-top:56.25%;margin:12px 0}.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
footer{text-align:center;font-size:14px;color:var(--acc);padding:24px}
'''

def page(title, body, mermaid=False):
    m = ''
    _unused = ('<script type="module">import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
         'mermaid.initialize({startOnLoad:true,theme:"base",themeVariables:{primaryColor:"#EAF0F7",primaryBorderColor:"#1F5A96",'
         'primaryTextColor:"#1F3A5F",lineColor:"#1F5A96",fontFamily:"Arial"}});</script>') if mermaid else ''
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><link rel="stylesheet" href="{'../' if mermaid else ''}style.css"></head><body>{body}
<footer>Mauri Carvalho · Senior Backend Engineer · <a href="https://www.linkedin.com/in/mauricarvalho">LinkedIn</a></footer>{m}</body></html>'''

def shots(p, prefix=''):
    cls = 'shots one' if len(p['shots']) == 1 else 'shots'
    return f'<div class="{cls}">' + ''.join(
        f'<figure><img src="{prefix}img/{f}" alt="{html.escape(p["name"])}: {html.escape(c)}" loading="lazy"><figcaption>{html.escape(c)}</figcaption></figure>'
        for f, c in p['shots']) + '</div>'

chips = lambda p: '<div class="chips">' + ''.join(f'<span>{html.escape(s)}</span>' for s in p['stack']) + '</div>'

# Landing page
cards = []
for p in PROJECTS:
    live = f'<a class="btn" href="{p["link"][0]}">{html.escape(p["link"][1])}</a>' if p['link'] else ''
    cards.append(f'''<div class="card"><h2><a href="projects/{p["slug"]}.html" style="text-decoration:none">{html.escape(p["name"])}</a></h2>
<div class="tag">{html.escape(p["tagline"])}</div><span class="status">{html.escape(p["status"])}</span>
<a href="projects/{p["slug"]}.html">{shots(p)}</a>{chips(p)}
<a class="btn primary" href="projects/{p["slug"]}.html">Architecture</a>{live}</div>''')
landing = f'''<header class="top"><div class="wrap"><h1>Mauri Carvalho</h1>
<div class="title">Senior Backend Engineer · Java / Spring · Full-stack · 16 years</div>
<p style="max-width:820px;margin:0 0 10px">Recent products I designed and built, from architecture to production. Click a project to see its architecture.</p>
<div class="nav"><a class="btn primary" href="timeline.html">Career timeline</a><a class="btn" href="https://www.linkedin.com/in/mauricarvalho">LinkedIn</a><a class="btn" href="https://github.com/mauricarvalho">GitHub</a><a class="btn" href="https://patents.google.com/patent/US11461108">US Patent 11,461,108</a></div>
</div></header><main class="wrap"><div class="credit">{CREDIT}</div><div class="grid">{''.join(cards)}</div></main>'''
open(f'{OUT}/index.html', 'w').write(page('Mauri Carvalho · Projects', landing))
open(f'{OUT}/style.css', 'w').write(CSS)

# Project pages
os.makedirs(f'{OUT}/projects', exist_ok=True)
for p in PROJECTS:
    live = f'<a class="btn" href="{p["link"][0]}">{html.escape(p["link"][1])}</a>' if p['link'] else ''
    vid = (f'<h2>Episode 1</h2><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{p["video"]}" title="{html.escape(p["name"])} episode 1" allowfullscreen></iframe></div>'
           if p.get('video') else '')
    body = f'''<header class="top"><div class="wrap"><div class="nav"><a href="../">← All projects</a><a href="../timeline.html">Career timeline</a></div>
<h1 style="margin-top:10px">{html.escape(p["name"])}</h1><div class="title">{html.escape(p["tagline"])}</div>
<span class="status">{html.escape(p["status"])}</span> {live}</div></header>
<main class="wrap"><div class="credit">{CREDIT}</div>
<h2>Architecture</h2><div class="mermaid"><img src="{p["slug"]}.svg" alt="{html.escape(p["name"])} architecture diagram" style="max-width:100%"></div>
<h2>What it does</h2><ul>{''.join(f'<li>{html.escape(s)}</li>' for s in p["summary"])}</ul>
<h2>Key decisions</h2>{''.join(f'<div class="dec"><b>{html.escape(k)}.</b> {html.escape(v)}</div>' for k, v in p["decisions"])}
<h2>Stack</h2>{chips(p)}{vid}<h2>Screens</h2>{shots(p, '../')}</main>'''
    open(f'{OUT}/projects/{p["slug"]}.html', 'w').write(page(f'{p["name"]} · architecture · Mauri Carvalho', body, mermaid=True))
print('ok', len(PROJECTS))

import json, subprocess
cfg={"theme":"base","themeVariables":{"primaryColor":"#EAF0F7","primaryBorderColor":"#1F5A96","primaryTextColor":"#1F3A5F","lineColor":"#1F5A96","fontFamily":"Arial","clusterBkg":"#F7F9FC","clusterBorder":"#C9D6E6"}}
open('/tmp/mmd/cfg.json','w').write(json.dumps(cfg))
for p in PROJECTS:
    open(f'/tmp/mmd/{p["slug"]}.mmd','w').write(p['diagram'])
    r=subprocess.run(['npx','mmdc','-p','/tmp/mmd/p.json','-c','/tmp/mmd/cfg.json','-b','white','-i',f'/tmp/mmd/{p["slug"]}.mmd','-o',f'{OUT}/projects/{p["slug"]}.svg'],cwd='/tmp/mmd',capture_output=True,text=True)
    print(p['slug'], r.returncode, r.stderr[-200:])
