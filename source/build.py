from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[1]
dist=root/'docs'
portfolio='https://flyingq-inc.github.io/SIP_Project/'
site_trac='https://flyingq-inc.github.io/SiteTrac/'
ghost=portfolio+'skythread/index.html'
sitetrac_beta_web='https://play.google.com/apps/testing/com.flyingq.sitetrac.app'
sitetrac_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.sitetrac.app'
ghost_beta_web='https://play.google.com/apps/testing/com.flyingq.ghostroute'
ghost_beta_play='https://play.google.com/store/apps/details?id=com.flyingq.ghostroute'
tabs=[('index.html','Home'),('sitetrac.html','SiteTrac'),('ghost-route.html','Ghost Route'),('index.html#closed-beta','Closed Beta'),('about.html','About')]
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
def card(which):
    s=(which=='SiteTrac')
    ident='sitetrac' if s else 'ghost-route'
    pic='field.svg' if s else 'ghost-route.webp'
    imgalt='Illustration of a field-work checklist with connected route points' if s else '3D isometric Ghost Route battlefield with illuminated floating platforms and neon data links'
    caption='Field workflow illustration' if s else 'Live 3D browser & Android build (v0.3.2)'
    category='Field software' if s else 'Sci-fi strategy'
    copy=('SiteTrac is an Android app for field crews and project leads. Track trip bookings, receipts, and costs by job, then export an expense report with the records to back it up.' if s else 'Ghost Route is a 3D real-time strategy game you can play right in your browser or on Android. Bridge floating islands, claim compute nodes for bandwidth, and defend the links that keep your network running.')
    more=f'<a class="btn secondary" href="{ident}.html">About {which}</a>'
    return f'''<article class="project-card" id="{ident}">
<figure><img alt="{imgalt}" src="assets/{pic}" width="840" height="450" loading="lazy"><figcaption>{caption}</figcaption></figure>
<div class="card-body"><p class="chip">{category}</p><h3>{which}</h3><p>{copy}</p>
<div class="actions">{external(site_trac if s else ghost,'Open SiteTrac' if s else 'Play Ghost Route','btn')}{more}</div></div></article>'''
def write(name,title,description,body):
    (dist/name).write_text(shell(name,title,description,body),encoding='utf-8')
write('index.html','Flying Q Forge | Field software and sci-fi strategy','Flying Q Forge is Caleb Quisenberry’s home for field software and strategy games, including SiteTrac and Ghost Route.',f'''
<section class="hero damascus-hero"><div class="wrap hero-grid">
<div class="hero-copy"><p class="kicker">Field software and sci-fi strategy</p>
<h1>Flying Q <span class="accent">Forge</span></h1><p class="tagline">From job sites to game worlds.</p>
<p class="lead"><strong>SiteTrac</strong> keeps travel bookings, receipts, and costs together by job. Compare expenses against a card statement and export a report when the work is done.</p>
<p class="lead"><strong>Ghost Route</strong> is a strategy game about a district cut off after a storm. Bridge floating islands, claim compute nodes for bandwidth, and defend the links that bring it back online.</p>
<div class="actions"><a class="btn" href="#apps">Explore the apps</a><a class="btn secondary" href="#closed-beta">Join Closed Beta</a></div></div>
<figure class="hero-art"><img src="assets/damascus-anvil.webp" width="1046" height="870" fetchpriority="high" alt="The winged Q maker’s mark stamped into a Damascus steel bolster resting on an anvil"></figure>
</div></section>
<section class="section wrap" id="apps" aria-labelledby="current"><div class="section-head"><div><p class="kicker">On the workbench</p><h2 id="current">Current projects.</h2></div><p class="lead">I’m Caleb Quisenberry. I lead telecom infrastructure projects and build software on the side. SiteTrac grew out of my field work, and Ghost Route draws on what I’ve learned about keeping networks running.</p></div>
<div class="project-grid">{card('SiteTrac')}{card('Ghost Route')}</div></section>
<section class="section accent-section" id="closed-beta" aria-labelledby="closed-beta-title"><div class="wrap">
<div class="section-head"><div><p class="kicker">Google Play testing</p><h2 id="closed-beta-title">Closed Beta.</h2></div><p class="lead">Both apps are in invite-only Android closed testing on Google Play. Sign in with your invited Google account to opt in on the web, then install or update on Android. Need an invite? Email <a href="mailto:q@flyingqforge.com">q@flyingqforge.com</a> with your Google Play email.</p></div>
<div class="split">
<article class="panel"><p class="chip">Android · Closed Beta</p><h3 class="subhead">SiteTrac</h3><p class="body-copy">Test field job tracking, receipt capture, card statement matching, and expense report exports on Android.</p>
<div class="actions">{external(sitetrac_beta_web,'Join SiteTrac Beta (Web)','btn')}{external(sitetrac_beta_play,'Open on Google Play','btn secondary')}</div></article>
<article class="panel"><p class="chip">Android · Closed Beta</p><h3 class="subhead">Ghost Route</h3><p class="body-copy">Test the latest 3D Android build (v0.3.2) with 10 campaign missions, switchable Top 3D &amp; Behind-Base POV views, floating touch combat controls, and live 1v1 PvP.</p>
<div class="actions">{external(ghost_beta_web,'Join Ghost Route Beta (Web)','btn')}{external(ghost_beta_play,'Open on Google Play','btn secondary')}</div></article>
</div></div></section>
''')
# Keep bookmarks and links to the former Projects page working.
(dist/'projects.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=./#apps">
<title>Apps have moved | Flying Q Forge</title><link rel="stylesheet" href="assets/styles.css"></head>
<body><main class="wrap section"><h1>Find the apps on Home.</h1><a class="btn" href="./#apps">Go to the apps</a></main></body></html>""",encoding='utf-8')
def app_actions(url, primary, beta_url=''):
    beta = external(beta_url, 'Join Android Closed Beta', 'btn secondary') if beta_url else ''
    return f'<div class="actions">{external(url,primary,"btn")}{beta}<a class="btn secondary" href="index.html#apps">All apps</a></div>'
write('sitetrac.html','SiteTrac | Flying Q Forge','An Android app for tracking field project travel, receipts, and job expenses.',heading('Field software','SiteTrac.','Track travel, receipts, and expenses by job, from the first booking to the final expense report.',app_actions(site_trac,'Open SiteTrac',sitetrac_beta_web))+f'''
<section class="section wrap" aria-labelledby="workflow"><div class="split">
<article class="panel"><p class="kicker">Why I built it</p><h2 class="subhead" id="workflow">Close out a job without hunting for receipts.</h2><p class="body-copy">On field projects, the itinerary changes, credits roll in later, and receipts end up in different places. I built SiteTrac to keep those records with the site or job they belong to.</p></article>
<article class="panel"><p class="kicker">How it works</p><h2 class="subhead">From booking to closeout.</h2><ul class="rule-list">
<li><strong>Set up a job</strong>Group travel bookings, notes, receipts, and expenses by site name or job code.</li>
<li><strong>Check what you actually paid</strong>Track booking changes and credits, then compare recorded expenses against a card statement CSV.</li>
<li><strong>Send in the report</strong>Export an Excel expense report or a PDF packet with receipts attached.</li></ul></article></div></section>''')
write('ghost-route.html','Ghost Route | Flying Q Forge','Play the 3D Ghost Route browser build, a real-time strategy game about building and defending a network.',heading('Sci-fi strategy','Ghost Route.','Build bridges across floating islands, claim compute nodes for bandwidth, and keep your routes alive under fog of war.',app_actions(ghost,'Play in browser (3D)',ghost_beta_web))+f'''
<section class="section wrap" aria-labelledby="uplink"><div class="split">
<article class="panel"><p class="kicker">The Last Uplink</p><h2 class="subhead" id="uplink">One wireless link left.</h2><p class="body-copy">A storm cuts the district’s fiber. The last wireless link gets diverted to an AI data center, leaving the community cut off. Your job is to build a route back online.</p>
<ul class="rule-list"><li><strong>Build the route</strong>Rotate bridge pieces to cross gaps and link islands.</li><li><strong>Power the network</strong>Claim compute nodes for bandwidth and protect the routes that keep your defenses online.</li><li><strong>Win the mission</strong>Reach and disable the rival security core before your own connection goes down.</li></ul></article>
<article class="project-card"><figure><img src="assets/ghost-route.webp" width="840" height="450" loading="lazy" alt="3D isometric Ghost Route battlefield with illuminated floating platforms and neon data links"><figcaption>In-game view from the 3D v0.3.2 build</figcaption></figure><div class="card-body"><p class="chip">Live · v0.3.2</p><h2 class="subhead">Play the 3D build in your browser today.</h2><p>The browser link runs the full 3D game with 10 campaign missions, 1v1 procedural skirmish, desktop mouse controls, and full-screen phone controls with switchable Top 3D and Behind-Base POV viewpoints.</p></div></article>
</div></section>''')
# Keep old Design System bookmarks from landing on a missing page.
(dist/'design-system.html').write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=./">
<title>Flying Q Forge</title><link rel="stylesheet" href="assets/styles.css"></head>
<body><main class="wrap section"><h1>Flying Q Forge</h1><a class="btn" href="./">Go to Home</a></main></body></html>""",encoding='utf-8')
write('about.html','About | Flying Q Forge','About Caleb Quisenberry and the independent projects behind Flying Q Forge.',heading('About Flying Q Forge','The work behind it.','I’m Caleb Quisenberry. I lead telecom infrastructure projects and build software for problems I’ve run into in the field.')+f'''
<section class="section wrap"><div class="split">
<article class="panel"><p class="kicker">The projects</p><h2 class="subhead">Work that starts in the field.</h2><p class="body-copy">I’ve led fixed-wireless site turn-ups and worked on fiber and central-office builds. These days I coordinate crews, equipment, and schedules through installation and handoff.</p><p class="body-copy">I started SiteTrac because closing out a field job meant pulling bookings, receipts, and credits together from different places. Ghost Route takes another familiar problem into a fictional setting: what do you do when a community is down to one working link?</p><div class="actions"><a class="btn" href="index.html#apps">Explore the apps</a></div></article>
<article class="panel dark"><p class="kicker">The identity</p><h2 class="subhead">The mark behind Flying Q Forge.</h2><p class="body-copy">The winged Q started as a Western cattle brand. The Damascus Edition keeps that same shape, now shown as a maker’s stamp in pattern-welded steel.</p></article>
</div></section><section class="section accent-section"><div class="wrap"><div class="feature"><div><p class="kicker">More background</p><h2 class="subhead">Telecom and field projects.</h2><p>The existing portfolio holds my professional work, academic projects and contact information.</p></div><div class="actions portfolio-links">{external(portfolio+'projects.html','Field work','btn secondary')}{external(portfolio+'academic.html','Academic portfolio','btn secondary')}{external(portfolio+'contact.html','Contact','btn secondary')}</div></div></div></section>''')
