from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[1]
dist=root/'docs'
portfolio='https://flyingq-inc.github.io/SIP_Project/'
site_trac='https://flyingq-inc.github.io/SiteTrac/'
printutilbrady_app='apps/printutilbrady/'
printutilbrady_repo='https://github.com/FlyingQ-Inc/PrintUtilBrady'
ghost=portfolio+'skythread/index.html'
line_one_repo='https://github.com/FlyingQ-Inc/line-one'
sitetrac_beta_web='https://play.google.com/apps/testing/com.flyingq.sitetrac.app'
sitetrac_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.sitetrac.app'
ghost_beta_web='https://play.google.com/apps/testing/com.flyingq.ghostroute'
ghost_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.ghostroute'
tabs=[
    ('index.html#apps','Apps'),
    ('index.html#games','Games'),
    ('about.html','About'),
]
def external(url,label,klass=''):
    return f'<a class="{klass}" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{escape(label)} (opens in a new tab)">{label}</a>'
def brand():
    return '<a class="brand" href="index.html" aria-label="Flying Q Forge home"><span>Flying Q Forge</span></a>'
def shell(active,title,description,body):
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if url==active else '')+f'>{label}</a>' for url,label in tabs)
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(description)}"><meta name="theme-color" content="#0b171b">
<title>{escape(title)}</title><link rel="icon" href="assets/forge-icon.png" type="image/png">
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
    'PrintUtilBrady':dict(
        ident='printutilbrady',
        pic='printutilbrady.webp',
        imgalt='PrintUtilBrady studio showing a 203 dpi label preview, cartridge swap protection, and batch print controls',
        caption='Zero-install Web Bluetooth label studio (Chrome & Edge)',
        category='Field software · Web App',
        copy='A browser and desktop Bluetooth label studio for the Brady M211. Open Brady Express Labels .BWS files from OneDrive, import Excel cutsheets, design barcodes, wire wraps, breaker panels, and safety labels, and print straight from Chrome or Edge with zero install.',
        primary_url=printutilbrady_app,
        primary_label='Launch PrintUtilBrady',
        primary_external=False,
        show_about=True,
    ),
    'Ghost Route':dict(
        ident='ghost-route',
        pic='ghost-route.webp',
        imgalt='Ghost Route 3D battlefield showing the phone-style floating combat controls, illuminated islands, and neon data links',
        caption='Phone & browser 3D build (v0.3.3 · Landscape & Portrait)',
        category='Sci-fi strategy',
        copy='Ghost Route is a 3D real-time strategy game with the same phone interface in your browser and on Android. Bridge floating islands, claim compute nodes for bandwidth, and choose Landscape Overhead or Portrait POV anytime.',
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
write('index.html','Flying Q Forge | Field software and strategy games','Flying Q Forge is Caleb Quisenberry’s home for field software and strategy games, including SiteTrac, PrintUtilBrady, Ghost Route, and Line One.',f'''
<section class="studio-hero">
<img class="studio-dragon" src="assets/storm-dragon.webp" alt="A teal dragon crouches across the base of a weathered stone Q" width="1750" height="1025" fetchpriority="high">
<div class="studio-copy"><p class="studio-eyebrow">Independent studio &nbsp;/&nbsp; Arizona</p>
<h1>Flying Q<br>Forge</h1><p>Field tools and strategy games<br>by Caleb Quisenberry.</p>
<a class="studio-button" href="#work">Explore the work</a></div></section>
<section class="studio-strip" id="work" aria-label="Featured work and contact">
<a href="mailto:q@flyingqforge.com"><img src="assets/maker-card.webp" alt="Email Caleb Quisenberry at q@flyingqforge.com" width="1100" height="644"></a>
<a href="sitetrac.html"><img src="assets/sitetrac-campaign.webp" alt="SiteTrac. From jobsite receipts to one expense report." width="537" height="290"></a>
<a href="ghost-route.html"><img src="assets/ghost-route-campaign.webp" alt="Ghost Route. Build a bridge. Hold the route." width="541" height="290"></a></section>
<section class="section wrap catalog" id="apps"><h2>Apps</h2><div class="project-grid">{card('SiteTrac')}{card('PrintUtilBrady')}</div></section>
<section class="section wrap catalog" id="games"><h2>Games</h2><div class="project-grid">{card('Ghost Route')}{card('Line One')}</div></section>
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
write('printutilbrady.html','PrintUtilBrady | Flying Q Forge','Zero-install browser and desktop Bluetooth label studio for the Brady M211 with native .BWS and OneDrive import, barcodes, cartridge-swap protection, and dark earth-tone UI.',heading('Field software · Web Bluetooth App','PrintUtilBrady.','Design and print telecom, wire-wrap, barcode, flag, patch-panel, terminal-block, breaker-box, sleeve, pipe-marker, and safety labels straight to a Brady M211 from Chrome or Edge with no phone or install required.',app_actions(printutilbrady_app,'Launch Web App in Browser','',is_external=False,secondary_url=printutilbrady_repo,secondary_label='View on GitHub'))+f'''
<section class="section wrap" aria-labelledby="pub-story"><div class="split">
<article class="panel"><p class="kicker">Why I built it</p><h2 class="subhead" id="pub-story">Desktop speed and full Express Labels parity for a mobile-only labeler.</h2><p class="body-copy">The Brady M211 is a great pocket printer for central offices and racks, but Brady only ships a phone app for it. When you are staring at an 80-cable Excel cutsheet or opening saved .BWS files from OneDrive on a laptop, typing on a phone slows everything down.</p>
<p class="body-copy">Built on Brady’s official Web Bluetooth SDK (<code>@bradycorporation/brady-web-sdk</code>, with analytics disabled), PrintUtilBrady runs right in your browser over HTTPS or as a local desktop studio on Linux and Windows, with client-side <code>.BWS</code>, <code>.BWT</code>, and <code>.xlsx</code> parsing and hardware-calibrated output.</p>
<ul class="rule-list">
<li><strong>Native .BWS &amp; OneDrive workflow</strong>Open Brady Express Labels <code>.BWS</code> and <code>.BWT</code> files directly from your synced OneDrive folder or cloud picker, or save portable <code>.pub.json</code> project files.</li>
<li><strong>Cartridge-swap protection &amp; overrides</strong>Detects cartridge changes cleanly with an Adapt or Cancel dialog, stores calibration offsets per cartridge SKU, and always lets you override warnings (including pair-at-a-time override on low tape).</li>
<li><strong>Direct Excel, A/B reversal &amp; selective print</strong>Map Line 1 and Line 2 columns, reverse both ends of cables automatically, filter 80+ label batches, or pick exact ranges like <code>1-4, 8, 12-15</code>.</li></ul></article>
<article class="project-card"><figure><img src="assets/printutilbrady.webp" width="840" height="450" loading="lazy" alt="PrintUtilBrady studio showing a 203 dpi label preview, cartridge offset calibration, and batch print controls"><figcaption>PrintUtilBrady Web Bluetooth studio (203 dpi live preview)</figcaption></figure><div class="card-body"><p class="chip">Live Web App · Windows, macOS &amp; Linux</p><h2 class="subhead">10 label guides calibrated on real M211 hardware.</h2><p>Includes Text, Wire Wrap, Cable Flag, Barcode / QR (12 symbologies), Patch Panel, Terminal / Punch-Down (DIN, 110, 66, BIX), Breaker Box, Heat-Shrink Sleeve, Pipe Marker, and Safety guides, plus a dark earth-tone UI, prominent center-stage editor, independent label-area zoom, hardware-verified <code>M21-750-427</code> alignment (<code>X = -0.12"</code>), and Stop Print (<code>Esc</code>).</p><div class="actions"><a class="btn" href="{printutilbrady_app}">Open PrintUtilBrady</a></div></div></article>
</div></section>
<section class="section accent-section" aria-labelledby="pub-platforms"><div class="wrap"><div class="split">
<article class="panel"><p class="kicker">Zero-install &amp; cross-platform</p><h2 class="subhead" id="pub-platforms">Open in Chrome or Edge on any laptop.</h2><p class="body-copy"><strong>Windows 10 / 11 &amp; macOS (Zero Install):</strong> Open <a href="{printutilbrady_app}">PrintUtilBrady</a> in Google Chrome or Microsoft Edge, turn on Bluetooth, and click <strong>Connect M211</strong>. Web Bluetooth works out of the box on Windows and macOS with no Node.js or drivers required.</p><p class="body-copy"><strong>Linux (Omarchy / Arch / Ubuntu):</strong> Works in Chromium or Chrome with BlueZ Web Bluetooth enabled, or run locally via <code>bin/PrintUtilBrady</code> for disk-backed template storage and optional Omarchy theme syncing.</p></article>
<article class="panel"><p class="kicker">Privacy &amp; reliability</p><h2 class="subhead">100% client-side, built for real field batches.</h2><ul class="rule-list">
<li><strong>Nothing uploaded</strong>Your <code>.BWS</code> files and <code>.xlsx</code> cutsheets are parsed locally in the browser, saved templates stay in <code>localStorage</code>, and SDK telemetry is turned off.</li>
<li><strong>Low-tape protection with pair override</strong>Estimates remaining labels using the M211’s actual <code>0.87"</code> continuous feed allowance and pauses before running dry, with a pair-at-a-time override to finish a roll cleanly.</li>
<li><strong>Stop Print &amp; clean resume</strong>Press <code>Esc</code> or Stop Print mid-batch; already-printed labels uncheck automatically so you can swap cartridges and finish the rest.</li></ul></article>
</div></div></section>''')
# Keep bookmarks to former M211 Labels URL working cleanly.
(dist/'m211-labels.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=./printutilbrady.html">
<title>PrintUtilBrady | Flying Q Forge</title><link rel="stylesheet" href="assets/styles.css"></head>
<body><main class="wrap section"><h1>Brady M211 Labels is now PrintUtilBrady.</h1><a class="btn" href="./printutilbrady.html">Go to PrintUtilBrady</a></main></body></html>""",encoding='utf-8')
write('ghost-route.html','Ghost Route | Flying Q Forge','Play the 3D Ghost Route browser build with the same floating phone interface and selectable Landscape or Portrait modes.',heading('Sci-fi strategy','Ghost Route.','Build bridges across floating islands, claim compute nodes for bandwidth, and keep your routes alive under fog of war.',app_actions(ghost,'Play in browser (3D)',ghost_beta_web))+f'''
<section class="section wrap" aria-labelledby="uplink"><div class="split">
<article class="panel"><p class="kicker">The Last Uplink</p><h2 class="subhead" id="uplink">One wireless link left.</h2><p class="body-copy">A storm cuts the district’s fiber. The last wireless link gets diverted to an AI data center, leaving the community cut off. Your job is to build a route back online.</p>
<ul class="rule-list"><li><strong>Build the route</strong>Rotate bridge pieces to cross gaps and link islands.</li><li><strong>Power the network</strong>Claim compute nodes for bandwidth and protect the routes that keep your defenses online.</li><li><strong>Choose your view</strong>Switch between Landscape (Near-Overhead 3D) and Portrait (Behind-Base POV) on the briefing screen or mid-match.</li></ul></article>
<article class="project-card"><figure><img src="assets/ghost-route.webp" width="840" height="450" loading="lazy" alt="Ghost Route 3D battlefield showing the phone-style floating combat controls, illuminated islands, and neon data links"><figcaption>Phone &amp; browser 3D interface (v0.3.3)</figcaption></figure><div class="card-body"><p class="chip">Live · v0.3.3 · Landscape &amp; Portrait</p><h2 class="subhead">Same phone experience right in your browser.</h2><p>The browser build matches the Android phone layout with 10 campaign missions, 1v1 procedural skirmish, floating combat controls, and instant switching between Landscape Overhead 3D and Portrait Behind-Base POV.</p><div class="actions">{external(ghost+'?orientation=landscape','Play Landscape','btn')}{external(ghost+'?orientation=portrait','Play Portrait','btn secondary')}</div></div></article>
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
<article class="panel"><p class="kicker">The projects</p><h2 class="subhead">Work that starts in the field.</h2><p class="body-copy">I’ve led fixed-wireless site turn-ups and worked on fiber and central-office builds. These days I coordinate crews, equipment, and schedules through installation and handoff.</p><p class="body-copy">I started SiteTrac because closing out a field job meant pulling bookings, receipts, and credits together from different places, and built PrintUtilBrady so Brady Express Labels files and Excel cutsheets could go straight to a Bluetooth labeler on a laptop. Ghost Route and Line One take familiar network and operational bottlenecks into strategy games.</p><div class="actions"><a class="btn" href="index.html#apps">Explore the projects</a></div></article>
<article class="panel dark"><p class="kicker">The identity</p><h2 class="subhead">The mark behind Flying Q Forge.</h2><p class="body-copy">A dragon crouches across the lower arc of the Q. The homepage shows it in storm light and the maker’s card renders it in gunmetal against the grain of Damascus steel.</p></article>
</div></section><section class="section accent-section"><div class="wrap"><div class="feature"><div><p class="kicker">More background</p><h2 class="subhead">Telecom and field projects.</h2><p>The existing portfolio holds my professional work, academic projects and contact information.</p></div><div class="actions portfolio-links">{external(portfolio+'projects.html','Field work','btn secondary')}{external(portfolio+'academic.html','Academic portfolio','btn secondary')}{external(portfolio+'contact.html','Contact','btn secondary')}</div></div></div></section>''')
