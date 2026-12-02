"""Content of the portfolio: one entry per project. build.py renders it."""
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
       ],
       extras=[dict(
         title='Live prayers: timed scripts, generated scenes and 3D light',
         text=[
           'Every day at 4 am (Brasília) a rosary goes live on the channel. It is a pre-produced film streamed as a real broadcast: a Fly machine creates the broadcast and its stream through the YouTube Live API, binds them, and ffmpeg pushes the film to YouTube ingest in real time. The broadcast starts when the picture arrives, ends with the film, and YouTube keeps the recording.',
           'The prayer is a script, not free AI text. The app assembles it from fixed prayer blocks, assigns each line to a leader or a responder voice, and picks the mysteries by the air date, not the writing date, because the film is produced the night before. Each distinct line is recorded once with ElevenLabs and reused, so a whole prayer costs about 4k characters of voice.',
           'The bead ring on screen is driven by the same timeline that places each recorded line in the audio: every Hail Mary in the script is a bead, so if a voice runs longer, the bead waits with it. Tests check 10 Hail Marys per mystery, the 3 of the opening and 4 full rounds in a complete rosary.',
           'Scenes mix lipsync and generated stills: about 10 minutes of faces with lipsync, then the two people kneeling toward the altar, with the angle changing at each mystery. Only two base images are generated (front and back) and every shot is a crop of one of them with parallax, so pews, light and clothes cannot drift between shots.',
           'Where light has to be physically right, 3D comes in. For the Our Lady vigil, the statue on the windowsill was turned into a 3D model (Meshy, image to 3D) and placed in Blender at its exact spot. Blender renders only light and shadow (the window rim light, the candle from below, the shadow that flickers with the flame), composited over the approved generated image, so the colors stay and the lighting is real.',
         ],
         diagram='''flowchart LR
  air([Air date]) --> script[Prayer script builder<br/>fixed blocks · mysteries by air date<br/>leader / responder lines]
  script --> voice[ElevenLabs<br/>each line recorded once]
  voice --> tl[Audio timeline<br/>start time of every line]
  script --> tl
  tl --> beads[Bead ring overlay<br/>lights with the audio]
  base[2 generated base images<br/>front · back] --> crops[Shots = crops + parallax]
  crops --> lips[Lipsync<br/>first 10 min]
  statue[Statue photo] --> meshy[Meshy<br/>image to 3D] --> blender[Blender<br/>light and shadow only]
  blender --> comp[Composite over<br/>approved image]
  beads --> cut[ffmpeg assembly<br/>Fly render machine]
  lips --> cut
  crops --> cut
  comp --> cut
  cut --> live[Fly at 4 am<br/>YouTube Live API + ffmpeg ingest]
  live --> yt[(YouTube live<br/>recording kept)]''')]),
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

