from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[1]
dist=root/'docs'
portfolio='https://flyingq-inc.github.io/SIP_Project/'
site_trac='https://flyingq-inc.github.io/SiteTrac/'
m211_app='apps/m211-labels/'
m211_repo='https://github.com/FlyingQ-Inc/m211-labels'
ghost=portfolio+'skythread/index.html'
line_one_repo='https://github.com/FlyingQ-Inc/line-one'
sitetrac_beta_web='https://play.google.com/apps/testing/com.flyingq.sitetrac.app'
sitetrac_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.sitetrac.app'
ghost_beta_web='https://play.google.com/apps/testing/com.flyingq.ghostroute'
ghost_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.ghostroute'
tabs=[
    ('index.html','Home'),
    ('sitetrac.html','SiteTrac'),
    ('m211-labels.html','M211 Labels'),
    ('ghost-route.html','Ghost Route'),
    ('line-one.html','Line One'),
    ('about.html','About'),
]
def external(url,label,klass=''):
    return f'<a class="{klass}" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{escape(label)} (opens in a new tab)">{label}</a>'
def brand():
    return '<a class="brand" href="index.html" aria-label="Flying Q Forge home"><img src="assets/mark.svg" alt="" width="52" height="19" aria-hidden="true"><span>Flying Q Forge</span></a>'
def shell(active,title,description,body):
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if url==active else '')+f'>{label}</a>' for url,label in tabs)
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(description)}"><meta name="theme-color" content="#261c19">
<title>{escape(title)}</title><link rel="icon" href="assets/avatar.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css"><meta property="og:site_name" content="Flying Q Forge"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"></head>
<body><a class="skip" href="#content">Skip to content</a>
<header class="mast"><div class="wrap">{brand()}<nav class="nav" aria-label="Main navigation">{nav}</nav></div></header>
<main id="content" tabindex="-1">{body}</main>
<footer class="foot"><div class="wrap">{brand()}<p class="meta">Independent projects by Caleb Quisenberry</p>{external(portfolio,'Caleb’s portfolio')}</div></footer></body></html>'''
def heading(kicker,title,lead,extra=''):
    return f'<section class="page-head"><div class="wrap"><p class="kicker">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div></section>'
PROJECTS={
    'SiteTrac':dict(
        ident='sitetrac',
        pic='field.svg',
        imgalt='Illustration of a field-work checklist with connected route points',
        caption='Field workflow illustration',
        category='Field software',
        copy='SiteTrac is an Android app for field crews and project leads. Track trip bookings, receipts, and costs by job, then export an expense report with the records to back it up.',
        primary_url=site_trac,
        primary_label='Open SiteTrac',
        primary_external=True,
    ),
    'Brady M211 Labels':dict(
        ident='m211-labels',
        pic='m211-labels.webp',
        imgalt='Brady M211 Labels studio showing a 203 dpi label preview, cartridge offset calibration, and batch print controls',
        caption='Zero-install Web Bluetooth label studio (Chrome & Edge)',
        category='Field software · Web App',
        copy='A browser-based Bluetooth label studio for the Brady M211. Import Excel cutsheets directly, reverse A-end and B-end cable pairs, selectively reprint any subset of labels, and print straight from Chrome or Edge with zero install.',
        primary_url=m211_app,
        primary_label='Launch M211 Labels',
        primary_external=False,
        show_about=True,
    ),
    'Ghost Route':dict(
        ident='ghost-route',
        pic='ghost-route.webp',
        imgalt='3D isometric Ghost Route battlefield with illuminated floating platforms and neon data links',
        caption='Live 3D browser & Android build (v0.3.3)',
        category='Sci-fi strategy',
        copy='Ghost Route is a 3D real-time strategy game you can play right in your browser or on Android. Bridge floating islands, claim compute nodes for bandwidth, and defend the links that keep your network running.',
        primary_url=ghost,
        primary_label='Play Ghost Route',
        primary_external=True,
    ),
    'Line One':dict(
        ident='line-one',
        pic='line-one.webp',
        imgalt='Line One 2042 election-day war room showing the five-county District 7 map, broadcast console, and hourly decision cards',
        caption='Playable browser prototype (Iteration 2)',
        category='Political strategy',
        copy='Line One is a 2042 election-day campaign manager strategy game across five counties and ten hours. Balance cash, political capital, locked-in programmatic ad flights, an independent newsroom, and a hidden audit clock.',
        primary_url=line_one_repo,
        primary_label='View on GitHub',
        primary_external=True,
    ),
}
def card(which):
    p=PROJECTS[which]
    ident=p['ident']
    if p['primary_external']:
        primary=external(p['primary_url'],p['primary_label'],'btn')
        more=f'<a class="btn secondary" href="{ident}.html">About {which}</a>'
    else:
        primary=f'<a class="btn" href="{p["primary_url"]}">{p["primary_label"]}</a>'
        more=f'<a class="btn secondary" href="{ident}.html">About {which}</a>' if p.get('show_about') else ''
    return f'''<article class="project-card" id="{ident}">
<figure><img alt="{escape(p['imgalt'])}" src="assets/{p['pic']}" width="840" height="450" loading="lazy"><figcaption>{escape(p['caption'])}</figcaption></figure>
<div class="card-body"><p class="chip">{escape(p['category'])}</p><h3>{escape(which)}</h3><p>{escape(p['copy'])}</p>
<div class="actions">{primary}{more}</div></div></article>'''
def write(name,title,description,body):
    (dist/name).write_text(shell(name,title,description,body),encoding='utf-8')
write('index.html','Flying Q Forge | Field software and strategy games','Flying Q Forge is Caleb Quisenberry’s home for field software and strategy games, including SiteTrac, Brady M211 Labels, Ghost Route, and Line One.',f'''
<section class="hero damascus-hero"><div class="wrap hero-grid">
<div class="hero-copy"><p class="kicker">Field software and strategy games</p>
<h1>Flying Q <span class="accent">Forge</span></h1><p class="tagline">From job sites to game worlds.</p>
<p class="lead"><strong>Field tools:</strong> <strong>SiteTrac</strong> tracks job travel, receipts, and closeout expenses on Android, and <strong>Brady M211 Labels</strong> brings Excel-driven Bluetooth cable labeling to Linux and Windows desktops.</p>
<p class="lead"><strong>Strategy games:</strong> <strong>Ghost Route</strong> is a 3D network-defense RTS, and <strong>Line One</strong> puts you in a 2042 election-day war room where your own sensible orders collide live on air.</p>
<div class="actions"><a class="btn" href="#apps">Explore the projects</a><a class="btn secondary" href="#closed-beta">Join Closed Beta</a></div></div>
<figure class="hero-art"><img src="assets/damascus-anvil.webp" width="1046" height="870" fetchpriority="high" alt="The winged Q maker’s mark stamped into a Damascus steel bolster resting on an anvil"></figure>
</div></section>
<section class="section wrap" id="apps" aria-labelledby="current"><div class="section-head"><div><p class="kicker">On the workbench</p><h2 id="current">Current projects.</h2></div><p class="lead">I’m Caleb Quisenberry. I lead telecom infrastructure projects and build software on the side. SiteTrac and Brady M211 Labels grew straight out of field turn-ups and rack builds; Ghost Route and Line One turn real-world network and operational headaches into strategy games.</p></div>
<div class="project-grid">{card('SiteTrac')}{card('Brady M211 Labels')}{card('Ghost Route')}{card('Line One')}</div></section>
<section class="section accent-section" id="closed-beta" aria-labelledby="closed-beta-title"><div class="wrap">
<div class="section-head"><div><p class="kicker">Google Play testing</p><h2 id="closed-beta-title">Closed Beta.</h2></div><p class="lead">SiteTrac and Ghost Route are in invite-only Android closed testing on Google Play. Sign in with your invited Google account to opt in on the web, then install or update on Android. Need an invite? Email <a href="mailto:q@flyingqforge.com">q@flyingqforge.com</a> with your Google Play email.</p></div>
<div class="split">
<article class="panel"><p class="chip">Android · Closed Beta</p><h3 class="subhead">SiteTrac</h3><p class="body-copy">Test field job tracking, receipt capture, card statement matching, and expense report exports on Android.</p>
<div class="actions">{external(sitetrac_beta_web,'Join SiteTrac Beta (Web)','btn')}{external(sitetrac_beta_play,'Open on Google Play','btn secondary')}</div></article>
<article class="panel"><p class="chip">Android · Closed Beta</p><h3 class="subhead">Ghost Route</h3><p class="body-copy">Test the latest 3D Android build (v0.3.3) with 10 campaign missions, switchable Top 3D &amp; Behind-Base POV views, floating touch combat controls, and live 1v1 PvP.</p>
<div class="actions">{external(ghost_beta_web,'Join Ghost Route Beta (Web)','btn')}{external(ghost_beta_play,'Open on Google Play','btn secondary')}</div></article>
</div></div></section>
''')
# Keep bookmarks and links to the former Projects page working.
(dist/'projects.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=./#apps">
<title>Apps have moved | Flying Q Forge</title><link rel="stylesheet" href="assets/styles.css"></head>
<body><main class="wrap section"><h1>Find the apps on Home.</h1><a class="btn" href="./#apps">Go to the apps</a></main></body></html>""",encoding='utf-8')
def app_actions(url, primary, beta_url='', is_external=True, secondary_url='', secondary_label=''):
    if url:
        first = external(url,primary,"btn") if is_external else f'<a class="btn" href="{url}">{primary}</a>'
    else:
        first = ''
    second = external(secondary_url, secondary_label, 'btn secondary') if secondary_url else ''
    beta = external(beta_url, 'Join Android Closed Beta', 'btn secondary') if beta_url else ''
    return f'<div class="actions">{first}{second}{beta}<a class="btn secondary" href="index.html#apps">All projects</a></div>'
write('sitetrac.html','SiteTrac | Flying Q Forge','An Android app for tracking field project travel, receipts, and job expenses.',heading('Field software','SiteTrac.','Track travel, receipts, and expenses by job, from the first booking to the final expense report.',app_actions(site_trac,'Open SiteTrac',sitetrac_beta_web))+f'''
<section class="section wrap" aria-labelledby="workflow"><div class="split">
<article class="panel"><p class="kicker">Why I built it</p><h2 class="subhead" id="workflow">Close out a job without hunting for receipts.</h2><p class="body-copy">On field projects, the itinerary changes, credits roll in later, and receipts end up in different places. I built SiteTrac to keep those records with the site or job they belong to.</p></article>
<article class="panel"><p class="kicker">How it works</p><h2 class="subhead">From booking to closeout.</h2><ul class="rule-list">
<li><strong>Set up a job</strong>Group travel bookings, notes, receipts, and expenses by site name or job code.</li>
<li><strong>Check what you actually paid</strong>Track booking changes and credits, then compare recorded expenses against a card statement CSV.</li>
<li><strong>Send in the report</strong>Export an Excel expense report or a PDF packet with receipts attached.</li></ul></article></div></section>''')
write('m211-labels.html','Brady M211 Labels | Flying Q Forge','Zero-install browser and desktop Bluetooth label studio for the Brady M211 with direct Excel import, cable-end reversal, selective batch printing, and tape-saving controls.',heading('Field software · Web Bluetooth App','Brady M211 Labels.','Design and print telecom, wire-wrap, flag, patch-panel, and terminal-block labels straight to a Brady M211 from Chrome or Edge—no phone or install required.',app_actions(m211_app,'Launch Web App in Browser','',is_external=False,secondary_url=m211_repo,secondary_label='View on GitHub'))+f'''
<section class="section wrap" aria-labelledby="m211-story"><div class="split">
<article class="panel"><p class="kicker">Why I built it</p><h2 class="subhead" id="m211-story">Desktop speed for a mobile-only labeler.</h2><p class="body-copy">The Brady M211 is a great pocket printer for central offices and racks, but Brady only ships a phone app for it. When you are staring at an 80-cable Excel cutsheet on a laptop and need to print both ends of a circuit—or reprint just 8 damaged labels—typing on a phone slows everything down.</p>
<p class="body-copy">Built on Brady’s official Web Bluetooth SDK (<code>@bradycorporation/brady-web-sdk</code>, with analytics disabled), Brady M211 Labels runs right in your browser over HTTPS—or as a local desktop studio on Linux and Windows—with client-side <code>.xlsx</code> workbook parsing and hardware-calibrated output.</p>
<ul class="rule-list">
<li><strong>Direct Excel &amp; CSV mapping</strong>Open multi-sheet <code>.xlsx</code> files directly in your browser, pick Line 1 and Line 2 columns with live Row 1 previews, and clear or swap columns in one click.</li>
<li><strong>Reverse for other end of cable</strong>Automatically generate paired <code>A→B</code> and <code>B→A</code> cable ends (paired back-to-back or grouped all-A then all-B) linked so selecting a cable picks both ends together.</li>
<li><strong>Selective batch reprinting</strong>Filter 80+ label sites by text, enter print ranges like <code>1-4, 8, 12-15</code>, or open the expandable checklist to reprint just the labels you need.</li></ul></article>
<article class="project-card"><figure><img src="assets/m211-labels.webp" width="840" height="450" loading="lazy" alt="Brady M211 Labels studio showing a 203 dpi label preview, cartridge offset calibration, and batch print controls"><figcaption>Brady M211 Labels Web Bluetooth studio (203 dpi live preview)</figcaption></figure><div class="card-body"><p class="chip">Live Web App · Windows, macOS &amp; Linux</p><h2 class="subhead">Built and calibrated on real M211 hardware.</h2><p>Includes five label guides (Text, Wire Wrap, Cable Flag, Patch Panel, and Terminal Block), balanced no-wrap line scaling, ink-tight horizontal trimming to cut blank tape waste, hardware-verified <code>M21-750-427</code> self-lam alignment (<code>X = -0.12"</code>), a live tape-remaining gauge with a 4-label low-tape stop guard, Stop Print (<code>Esc</code>), and a Bluetooth connection-lost watchdog.</p><div class="actions"><a class="btn" href="{m211_app}">Open M211 Labels</a></div></div></article>
</div></section>
<section class="section accent-section" aria-labelledby="m211-platforms"><div class="wrap"><div class="split">
<article class="panel"><p class="kicker">Zero-install &amp; cross-platform</p><h2 class="subhead" id="m211-platforms">Open in Chrome or Edge on any laptop.</h2><p class="body-copy"><strong>Windows 10 / 11 &amp; macOS (Zero Install):</strong> Open <a href="{m211_app}">M211 Labels</a> in Google Chrome or Microsoft Edge, turn on Bluetooth, and click <strong>Connect M211</strong>. Web Bluetooth works out of the box on Windows and macOS with no Node.js or drivers required.</p><p class="body-copy"><strong>Linux (Omarchy / Arch / Ubuntu):</strong> Works in Chromium or Chrome with BlueZ Web Bluetooth enabled, or run locally via <code>bin/m211-labels</code> for live Omarchy theme syncing and disk-backed template storage.</p></article>
<article class="panel"><p class="kicker">Privacy &amp; reliability</p><h2 class="subhead">100% client-side, hardened for field batches.</h2><ul class="rule-list">
<li><strong>Nothing uploaded</strong>Your <code>.xlsx</code> cutsheets are parsed locally in the browser, saved templates stay in <code>localStorage</code>, and SDK telemetry is turned off.</li>
<li><strong>Low-tape protection</strong>Estimates remaining labels using the M211’s actual <code>0.87"</code> continuous feed allowance and pauses before running dry.</li>
<li><strong>Stop Print &amp; clean resume</strong>Press <code>Esc</code> or Stop Print mid-batch; already-printed labels uncheck automatically so you can swap cartridges and finish the rest.</li></ul></article>
</div></div></section>''')
write('ghost-route.html','Ghost Route | Flying Q Forge','Play the 3D Ghost Route browser build, a real-time strategy game about building and defending a network.',heading('Sci-fi strategy','Ghost Route.','Build bridges across floating islands, claim compute nodes for bandwidth, and keep your routes alive under fog of war.',app_actions(ghost,'Play in browser (3D)',ghost_beta_web))+f'''
<section class="section wrap" aria-labelledby="uplink"><div class="split">
<article class="panel"><p class="kicker">The Last Uplink</p><h2 class="subhead" id="uplink">One wireless link left.</h2><p class="body-copy">A storm cuts the district’s fiber. The last wireless link gets diverted to an AI data center, leaving the community cut off. Your job is to build a route back online.</p>
<ul class="rule-list"><li><strong>Build the route</strong>Rotate bridge pieces to cross gaps and link islands.</li><li><strong>Power the network</strong>Claim compute nodes for bandwidth and protect the routes that keep your defenses online.</li><li><strong>Win the mission</strong>Reach and disable the rival security core before your own connection goes down.</li></ul></article>
<article class="project-card"><figure><img src="assets/ghost-route.webp" width="840" height="450" loading="lazy" alt="3D isometric Ghost Route battlefield with illuminated floating platforms and neon data links"><figcaption>In-game view from the 3D build (v0.3.3)</figcaption></figure><div class="card-body"><p class="chip">Live · v0.3.3</p><h2 class="subhead">Play the 3D build in your browser today.</h2><p>The browser link runs the full 3D game with 10 campaign missions, 1v1 procedural skirmish, desktop mouse controls, and full-screen phone controls with switchable Top 3D and Behind-Base POV viewpoints.</p></div></article>
</div></section>''')
write('line-one.html','Line One | Flying Q Forge','Line One is a 2042 near-future political campaign-manager strategy game across five counties and ten hours of Election Day.',heading('Political strategy · 2042','Line One.','Run a 2042 election-day war room across five counties and ten hours where cash, political capital, locked-in programmatic ads, an independent press, and a hidden audit clock turn two sensible orders into a live TV collision.',app_actions(line_one_repo,'View repository on GitHub'))+f'''
<section class="section wrap" aria-labelledby="lineone-premise"><div class="split">
<article class="panel"><p class="kicker">The Premise</p><h2 class="subhead" id="lineone-premise">Humor from decisions that made sense an hour ago.</h2><p class="body-copy">You play the campaign manager—not the candidate. Spend two political capital to book Bell County’s mayor for a live 8:00 PM endorsement, while letting your strongest St. Jude attack ad stay locked in across the shared Bell–Harlan broadcast zone because you need Harlan’s votes. At 8:00, both orders execute as requested and collide live on air—and now the mayor is flashing on Line One while you still need his precinct callers until nine.</p>
<ul class="rule-list">
<li><strong>Cash vs. Political Capital</strong>A county chair takes cash for a quick TV endorsement while volunteers stay home; political capital with the deputy chair moves the real precinct network.</li>
<li><strong>10-hour reactive war room</strong>Five counties (Bell, Harlan, Mercer, Alder, Wren) with dry briefing memos, progressive county operation decks that retire and deal replacements, and hourly Cost/Gain/Risk decisions from Noon to 9:00 PM.</li>
<li><strong>Independent clocks &amp; symmetric rival</strong>Rival Diane Holloway spends her own cash and capital under the same deadline newsroom (Rachel Cho), hidden REO evidence clock (Linda Park), and 2042 civic-tech disruptions.</li></ul></article>
<article class="project-card"><figure><img src="assets/line-one.webp" width="840" height="450" loading="lazy" alt="Line One 2042 election-day war room showing the five-county District 7 map, broadcast console, and hourly decision cards"><figcaption>Iteration 2 playable browser prototype (10-hour Election Day)</figcaption></figure><div class="card-body"><p class="chip">Prototype · Iteration 2</p><h2 class="subhead">Archival desk clarity, built for Android next.</h2><p>Designed around a warm archival editorial dossier desk and dark broadcast keybar with mobile-first layout, custom vector iconography, Web Audio cues, and decoupled Google Play Billing &amp; Games Services adapters—planned as a free vertical slice with a fair one-time unlock and zero ads.</p></div></article>
</div></section>''')
# Keep old Design System bookmarks from landing on a missing page.
(dist/'design-system.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=./">
<title>Flying Q Forge</title><link rel="stylesheet" href="assets/styles.css"></head>
<body><main class="wrap section"><h1>Flying Q Forge</h1><a class="btn" href="./">Go to Home</a></main></body></html>""",encoding='utf-8')
write('about.html','About | Flying Q Forge','About Caleb Quisenberry and the independent projects behind Flying Q Forge.',heading('About Flying Q Forge','The work behind it.','I’m Caleb Quisenberry. I lead telecom infrastructure projects and build software for problems I’ve run into in the field.')+f'''
<section class="section wrap"><div class="split">
<article class="panel"><p class="kicker">The projects</p><h2 class="subhead">Work that starts in the field.</h2><p class="body-copy">I’ve led fixed-wireless site turn-ups and worked on fiber and central-office builds. These days I coordinate crews, equipment, and schedules through installation and handoff.</p><p class="body-copy">I started SiteTrac because closing out a field job meant pulling bookings, receipts, and credits together from different places, and built Brady M211 Labels so rack and cable cutsheets could go straight from Excel to a Bluetooth labeler on a laptop. Ghost Route and Line One take familiar network and operational bottlenecks into strategy games.</p><div class="actions"><a class="btn" href="index.html#apps">Explore the projects</a></div></article>
<article class="panel dark"><p class="kicker">The identity</p><h2 class="subhead">The mark behind Flying Q Forge.</h2><p class="body-copy">The winged Q started as a Western cattle brand. The Damascus Edition keeps that same shape, now shown as a maker’s stamp in pattern-welded steel.</p></article>
</div></section><section class="section accent-section"><div class="wrap"><div class="feature"><div><p class="kicker">More background</p><h2 class="subhead">Telecom and field projects.</h2><p>The existing portfolio holds my professional work, academic projects and contact information.</p></div><div class="actions portfolio-links">{external(portfolio+'projects.html','Field work','btn secondary')}{external(portfolio+'academic.html','Academic portfolio','btn secondary')}{external(portfolio+'contact.html','Contact','btn secondary')}</div></div></div></section>''')
