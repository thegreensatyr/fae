#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generates the static site into the repo root. Run:  python3 tools/build.py
The deployed site is plain HTML/CSS/JS. This script is only an authoring helper."""
import html, os, re, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from data_us import GUIDES, CHECKED
from data_intl import GUIDES_INTL

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = os.environ.get("RR_BASE_URL", "https://rainbow-route.netlify.app")
ALL = GUIDES + GUIDES_INTL
LASTMOD = "2026-12-14"
E = html.escape

def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(s)

def cite(text):
    t = E(text, quote=False)
    return re.sub(r"\[(\d+)\]", lambda m: '<sup class="c"><a href="#src-%s" aria-label="Source %s">[%s]</a></sup>' % (m.group(1), m.group(1), m.group(1)), t)

def stars(v):
    return '<span class="stars" style="--p:%s" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>' % v
def num(v):
    return ("%g" % v) if v != int(v) else "%d" % v
def fmt(v):
    return ("%.1f" % v)

MARK = '<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#e4574f"/><stop offset=".25" stop-color="#f0a04b"/><stop offset=".5" stop-color="#f2d45c"/><stop offset=".75" stop-color="#6cc08b"/><stop offset="1" stop-color="#4e9fd6"/></linearGradient></defs><path d="M3 24a13 13 0 0 1 26 0" fill="none" stroke="url(#g)" stroke-width="4" stroke-linecap="round"/><path d="M9 24a7 7 0 0 1 14 0" fill="none" stroke="#9b6fd0" stroke-width="4" stroke-linecap="round"/></svg>'

def head(title, desc, path, extra="", og_type="website"):
    url = BASE + path
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(t)s</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(u)s">
<meta name="theme-color" content="#fffaf4">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="%(ot)s">
<meta property="og:site_name" content="Rainbow Route">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(u)s">
<meta property="og:image" content="%(b)s/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(t)s">
<meta name="twitter:description" content="%(d)s">
<meta name="twitter:image" content="%(b)s/assets/og.png">
<link rel="stylesheet" href="/assets/style.css">
%(x)s</head>
<body>
<a class="skip" href="#main">Skip to content</a>
""" % dict(t=E(title), d=E(desc), u=E(url), b=BASE, ot=og_type, x=extra)

HEADER = """<header class="site-header"><div class="wrap bar">
<a class="brand" href="/">%s<span>Rainbow Route</span></a>
<button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">
<a href="/#destinations">Destinations</a><a href="/compare/">Compare ways to travel</a><a href="/#how-we-rate">How we rate safety</a><a href="/about/">About</a>
</nav></div></header>
<main id="main">
""" % MARK

FOOTER = """</main>
<footer class="site-footer"><div class="wrap fcols">
<div><h4>Rainbow Route</h4><p class="fine">LGBTQ-safe travel, compared. Independent guides with sources cited on every page. Safety ratings are our own editorial opinion based on public sources, not a guarantee. Laws and advisories change, so check current information before you travel.</p></div>
<div><h4>Explore</h4><ul><li><a href="/#destinations">All destinations</a></li><li><a href="/compare/">Compare ways to travel</a></li><li><a href="/#how-we-rate">How we rate safety</a></li></ul></div>
<div><h4>About</h4><ul><li><a href="/about/">About</a></li><li><a href="/affiliate-disclosure/">Affiliate disclosure</a></li><li><a href="/privacy/">Privacy</a></li></ul></div>
</div><div class="wrap"><p class="fine" style="margin-top:1.5rem">&copy; <span id="yr">2026</span> Rainbow Route. Some links on this site may be affiliate links. <a href="/affiliate-disclosure/">Details</a>.</p></div></footer>
<script src="/assets/affiliates.js"></script>
<script src="/assets/site.js"></script>
</body></html>
"""

# ---------- provider plain links ----------
def plain(key, g):
    q = g["q"]
    return {
     "booking": "https://www.booking.com/searchresults.html?ss=" + quote(q),
     "expedia": "https://www.expedia.com/Hotel-Search?destination=" + quote(q),
     "flights": "https://www.google.com/travel/flights?q=" + quote("Flights to " + q),
     "busbud": "https://www.busbud.com/en/",
     "omio": "https://www.omio.com/",
     "amtrak": "https://www.amtrak.com/home.html",
     "cruise": "https://www.cruisedirect.com/",
     "viator": "https://www.viator.com/searchResults/all?text=" + quote(q),
     "ferry": "https://baystatecruisecompany.com/schedule-fares/",
    }[key]

PLABEL = {
 "booking": "Search stays on Booking.com", "expedia": "Search stays on Expedia",
 "flights": "Search flights",
 "busbud": "Compare buses and trains on Busbud", "omio": "Compare trains, buses, and flights on Omio",
 "amtrak": "Check Amtrak routes", "cruise": "Browse cruises", "viator": "Find tours and activities",
 "ferry": "Provincetown ferry schedules",
}

def aff(key, g, cls="aff"):
    return '<a class="%s" data-aff="%s" href="%s" target="_blank" rel="sponsored nofollow noopener">%s</a>' % (cls, key, E(plain(key, g)), E(PLABEL[key]))

VERD = {"best":("Best bet","v-best"),"works":("Works well","v-works"),"limited":("Limited","v-limited"),"no":("Not realistic","v-no")}

def card(g):
    return """<a class="card" href="/guides/%(slug)s/" data-region="%(region)s" style="--g1:%(g1)s;--g2:%(g2)s">
<div class="art"><span>%(rg)s</span></div>
<div class="body"><h3>%(name)s</h3><p class="fine" style="margin:0 0 .3rem">%(place)s</p><p>%(blurb)s</p>
<div class="rate">%(stars)s <span>%(ov)s / 5</span> <small>editorial rating</small></div></div></a>""" % dict(
        slug=g["slug"], region=g["region"], g1=g["g1"], g2=g["g2"], rg=("United States" if g["region"]=="US" else "From the USA"),
        name=E(g["name"]), place=E(g["place"]), blurb=E(g["blurb"]), stars=stars(g["ratings"]["overall"]), ov=fmt(g["ratings"]["overall"]))

def jsonld_breadcrumb(items):
    import json
    return '<script type="application/ld+json">%s</script>\n' % json.dumps({
      "@context":"https://schema.org","@type":"BreadcrumbList",
      "itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+p} for i,(n,p) in enumerate(items)]})

# ---------- home ----------
def home():
    import json
    ld = '<script type="application/ld+json">%s</script>\n' % json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Rainbow Route","url":BASE+"/","description":"LGBTQ-safe travel guides and ways-to-travel comparisons for US and international destinations."})
    s = head("Rainbow Route: LGBTQ-safe travel, compared", "LGBTQ-safe travel guides for 10 popular US and international destinations, with sourced legal facts, honest safety ratings, and a comparison of flights, buses, trains, and cruises.", "/", ld)
    s += HEADER
    us = [g for g in ALL if g["region"]=="US"]; intl = [g for g in ALL if g["region"]!="US"]
    s += """<section class="hero"><div class="wrap">
<div class="eyebrow">Rainbow Route</div>
<h1>LGBTQ-safe travel, compared.</h1>
<div class="rule"></div>
<p class="lede">Sourced guides to ten popular destinations, with an honest editorial safety rating on each and a plain-English look at how to get there by plane, bus, train, or ship.</p>
<div class="btn-row"><a class="btn" href="#destinations">Browse destinations</a><a class="btn ghost" href="/compare/">Compare ways to travel</a></div>
</div></section>
<section class="block" id="destinations"><div class="wrap">
<div class="eyebrow">Destinations</div>
<h2>Where do you want to go?</h2>
<p class="sub">Five US getaways and five international trips from the USA. Every legal and safety fact links to its source, and every rating shows the reasoning.</p>
<div class="filters" role="group" aria-label="Filter destinations">
<button class="chip" data-filter="all" aria-pressed="true">All 10</button>
<button class="chip" data-filter="US" aria-pressed="false">United States (5)</button>
<button class="chip" data-filter="International" aria-pressed="false">International (5)</button>
</div>
<div class="grid">
"""
    for g in us + intl: s += card(g) + "\n"
    s += """</div></div></section>
<section class="block alt" id="how-we-rate"><div class="wrap">
<div class="eyebrow">Method</div>
<h2>How we rate safety</h2>
<p class="sub">Each destination gets three scores from 1 to 5 and an overall editorial rating. The overall rating is our judgment, not an average, and the reasoning is on every guide page.</p>
<div class="criteria">
<div class="crit"><b>Legal protection</b>Marriage rights, and whether laws protect LGBTQ people from discrimination in places travelers use, such as hotels and restaurants. In the US that means state and local law. Abroad it means national law, plus independent rankings where we have them, like ILGA-Europe's Rainbow Map.</div>
<div class="crit"><b>Community and visibility</b>Whether there is an established LGBTQ district, events, and local institutions, according to tourism boards, city governments, and news coverage we cite.</div>
<div class="crit"><b>Practical context</b>Government travel advisories, whether protections depend on local ordinances, and how easy the place is to reach and move around.</div>
</div>
<p style="margin-top:1.2rem" class="note"><b>What a rating is not.</b> It is not a promise that you will not face discrimination or danger. It reflects laws and public sources we cite, not personal reviews, and things change. Trans and nonbinary travelers often face different rules than the overall score shows, so each guide includes a separate note. Check current laws and advisories before you go.</p>
</div></section>
<section class="block"><div class="wrap">
<div class="eyebrow">Getting there</div>
<h2>Compare ways to travel</h2>
<p class="sub">Flight, bus, train, or ship? Our comparison page explains when each one makes sense for these trips, in general terms with no made-up prices.</p>
<p><a class="btn" href="/compare/">Read the comparison</a></p>
</div></section>
<section class="block alt"><div class="wrap narrow">
<div class="signup">
<span class="badge">Not wired up yet</span>
<h2 style="margin-top:.6rem">Email updates (coming soon)</h2>
<p class="sub">We plan to send occasional guide updates. This form is a placeholder and does not collect or send anything yet.</p>
<form onsubmit="return false" aria-describedby="signup-note">
<label class="skip" for="em">Email address</label>
<input id="em" type="email" placeholder="you@example.com" disabled>
<button class="btn" type="button" disabled>Notify me</button>
</form>
<p class="fine" id="signup-note">Placeholder only. Nothing you type here is stored or sent.</p>
</div></div></section>
"""
    s += FOOTER
    write("index.html", s)

# ---------- guide ----------
def modes_html(g):
    labels = [("flights","Flights"),("bus","Bus"),("train","Train"),("cruise","Ferry" if g["slug"]=="provincetown" else "Cruise or ferry")]
    out = '<div class="modes">'
    for k, lab in labels:
        v, txt = g["transport"][k]
        vt, vc = VERD[v]
        out += '<div class="mode"><h3>%s <span class="verdict %s">%s</span></h3><p>%s</p></div>' % (lab, vc, vt, cite(txt))
    return out + "</div>"

def slots_html(g):
    sl = g["slots"]
    def box(title, keys):
        keys = [k for k in keys if k]
        if not keys: return ""
        return '<div class="slot"><h3>%s</h3>%s</div>' % (E(title), "".join(aff(k, g) for k in keys))
    ground = sl["ground"]
    extra = sl["extra"]
    h = '<div class="slots">'
    h += box("Stays", sl["stays"])
    h += box("Flights", sl["flights"])
    h += box("Bus and train", ground)
    h += box("Cruises, ferries, and tours", extra)
    h += "</div>"
    return h

def guide(g):
    r = g["ratings"]
    desc = "%s LGBTQ travel guide: legal facts, a sourced safety rating, best time to go, neighborhoods, and how to get there by flight, bus, train, or cruise." % g["name"]
    s = head("%s LGBTQ travel guide: safety, laws, and how to get there | Rainbow Route" % g["name"], desc, "/guides/%s/" % g["slug"],
             jsonld_breadcrumb([("Home","/"),("Destinations","/#destinations"),(g["name"],"/guides/%s/" % g["slug"])]))
    s += HEADER
    s += """<div class="g-hero" style="--g1:%s;--g2:%s"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/#destinations">Destinations</a> / %s</div>
<h1>%s, %s</h1>
<p>%s</p>
<nav class="jump" aria-label="On this page"><a href="#why">Why go</a><a href="#safety">Safety</a><a href="#when">When and where</a><a href="#getting-there">Getting there</a><a href="#plan">Plan your trip</a><a href="#sources">Sources</a></nav>
</div></div>
<div class="g-body"><div class="wrap narrow">
""" % (g["g1"], g["g2"], E(g["name"]), E(g["name"]), E(g["place"]), E(g["tagline"]))
    s += '<section id="why"><h2>Why %s works for LGBTQ travelers</h2>%s</section>\n' % (E(g["name"]), "".join("<p>%s</p>" % cite(p) for p in g["why"]))
    s += '<section id="safety"><h2>Safety</h2><div class="panel">'
    s += '<div class="ratings"><div class="rbox main"><div class="lbl">Overall (editorial)</div><div class="val">%s / 5</div>%s</div>' % (fmt(r["overall"]), stars(r["overall"]))
    s += '<div class="rbox"><div class="lbl">Legal protection</div><div class="val">%s</div></div>' % fmt(r["legal"])
    s += '<div class="rbox"><div class="lbl">Community</div><div class="val">%s</div></div>' % fmt(r["community"])
    s += '<div class="rbox"><div class="lbl">Practical context</div><div class="val">%s</div></div></div>' % fmt(r["practical"])
    s += '<p style="margin-top:1rem"><b>Why this rating.</b> %s <a href="/#how-we-rate">How we rate safety</a>.</p>' % E(g["why_rating"])
    s += '<h3>Local legal status</h3><ul class="clean">%s</ul>' % "".join("<li>%s</li>" % cite(x) for x in g["legal"])
    s += '<h3>Practical tips</h3><ul class="clean">%s</ul>' % "".join("<li>%s</li>" % cite(x) for x in g["tips"])
    s += '<h3>Trans and nonbinary travelers</h3><p>%s</p>' % cite(g["trans"])
    s += '<p class="fine">Facts last checked %s. This rating is our own editorial opinion based on the sources listed below, not a guarantee of safety or legal advice.</p>' % CHECKED
    s += '</div></section>\n'
    s += '<section id="when"><h2>Best time to go and neighborhoods</h2><div class="two"><div class="panel"><h3>Best time</h3><p>%s</p></div><div class="panel"><h3>Neighborhoods</h3>%s</div></div></section>\n' % (
        cite(g["best_time"]), "".join('<p class="hood"><b>%s.</b> %s</p>' % (E(n), cite(d)) for n, d in g["hoods"]))
    s += '<section id="getting-there"><h2>How to get there</h2><p class="sub">An honest look at each way to travel, including when one does not realistically apply. No prices, because fares change constantly.</p>%s <p class="fine" style="margin-top:.8rem"><a href="/compare/">Compare ways to travel in general</a></p></section>\n' % modes_html(g)
    s += '<section id="plan"><h2>Plan your trip</h2><p class="sub">Search links for stays, transport, and activities. Some links may be affiliate links, which means we may earn a commission at no extra cost to you. <a href="/affiliate-disclosure/">Read the disclosure</a>.</p>%s</section>\n' % slots_html(g)
    s += '<section id="sources" class="sources"><h2>Sources</h2><ol>%s</ol><p class="fine">Links open third-party sites. We do not control their content, and pages can change after we checked them on %s.</p></section>\n' % (
        "".join('<li id="src-%d"><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (i+1, E(u), E(t)) for i,(t,u) in enumerate(g["sources"])), CHECKED)
    s += "</div></div>\n" + FOOTER
    write("guides/%s/index.html" % g["slug"], s)

# ---------- compare ----------
def compare():
    s = head("Compare ways to travel: flight vs bus vs train vs cruise | Rainbow Route", "When a flight, bus, train, or cruise makes sense for LGBTQ-friendly US and international trips, in plain English with no made-up prices.", "/compare/",
             jsonld_breadcrumb([("Home","/"),("Compare ways to travel","/compare/")]))
    s += HEADER
    g0 = dict(q="your destination")
    s += """<div class="wrap narrow prose">
<div class="eyebrow">Getting there</div>
<h1>Compare ways to travel</h1>
<p class="sub">Flight, bus, train, or ship? Here is how they stack up for the trips on this site. We keep it general on purpose: fares and schedules change all the time, so we do not quote prices.</p>
<div class="tablewrap"><table class="cmp"><thead><tr><th></th><th>Flights</th><th>Bus</th><th>Train</th><th>Cruise or ferry</th></tr></thead><tbody>
<tr><th scope="row">Speed</th><td>Fastest for long distances</td><td>Usually the slowest</td><td>Competitive on short, busy corridors, slow elsewhere</td><td>Slow by design. A cruise is a trip in itself</td></tr>
<tr><th scope="row">Where it reaches</th><td>Nearly every destination here</td><td>A dense US network. Limited between the US and other countries</td><td>A limited US network, strongest in a few regions</td><td>Only port cities and fixed itineraries</td></tr>
<tr><th scope="row">Cost pattern</th><td>Varies a lot by date and how early you book</td><td>Often the lowest fares</td><td>Often between bus and flight</td><td>Priced as a package, and extras add up</td></tr>
<tr><th scope="row">Good for</th><td>Time-short trips and international travel</td><td>Short and mid-distance budget trips</td><td>Scenic trips and city-center to city-center travel</td><td>Seeing several ports without repacking</td></tr>
<tr><th scope="row">Watch out for</th><td>Baggage fees and airport transfers</td><td>Long journeys and stops that are not in the city center</td><td>Limited schedules and fewer daily departures</td><td>Ports in other countries can have different laws</td></tr>
</tbody></table></div>

<h2>Flights</h2>
<p>For most of these trips a flight is the practical answer. It is the practical choice for Mexico City, Lisbon, and Berlin from the United States, the usual choice for Puerto Vallarta, and often the fastest way to reach Palm Springs, Austin, and New Orleans. Compare nearby airports too, because a short drive can change your options.</p>
<h2>Bus</h2>
<p>Buses work best for US trips within a region, and they are usually the lowest-fare choice. Check the exact pick-up point on your ticket, since it is not always in the city center. Between the US and other countries, bus travel is limited, and for the Mexico and Europe trips on this site it is not realistic. Between the US and Canada it can work, for example in the Northeast toward Montreal.</p>
<h2>Train</h2>
<p>The US passenger rail network is limited, so trains make sense on specific routes. On this site that includes Brightline and Amtrak in Florida, the City of New Orleans from Chicago, the Texas Eagle toward Austin, and the Adirondack from New York to Montreal. Provincetown and Palm Springs have no train station of their own. Passenger rail does not connect the US to Mexico City or Puerto Vallarta, and in Europe it matters only after you land.</p>
<h2>Cruise or ferry</h2>
<p>A cruise is a vacation, not a fast way to get somewhere. It makes sense when the ship is the trip: Fort Lauderdale and New Orleans are major cruise home ports, and Puerto Vallarta is a stop on many Mexican Riviera cruises from California. A ferry is the scenic water route to Provincetown in season. A transatlantic crossing to Lisbon is possible on certain voyages, but it takes much longer than flying.</p>
<p class="note"><b>LGBTQ travel note for cruises.</b> A ship visits ports in different countries, and local laws can differ from the ones that apply where the ship is registered. Check the laws and State Department advisory for each port on the itinerary before you book.</p>

<h2>General booking tips for LGBTQ travelers</h2>
<ul class="clean">
<li>Make sure the name on your ticket matches your ID exactly.</li>
<li>Check the laws at your destination and at any connection point, not just the final stop.</li>
<li>Prefer flexible or refundable bookings when your plans depend on weather or a specific event like Pride.</li>
<li>Share your itinerary with someone you trust and keep copies of your documents.</li>
<li>Read the official <a href="https://travel.state.gov/" rel="noopener" target="_blank">U.S. State Department travel site</a> for advisories before international trips.</li>
</ul>

<h2>Search and compare</h2>
<p class="sub">Some links here may be affiliate links, which means we may earn a commission at no extra cost to you. <a href="/affiliate-disclosure/">Read the disclosure</a>.</p>
<div class="slots">
<div class="slot"><h3>Flights</h3>%s</div>
<div class="slot"><h3>Bus and train</h3>%s%s%s</div>
<div class="slot"><h3>Stays</h3>%s%s</div>
<div class="slot"><h3>Cruises</h3>%s</div>
</div>
<p class="fine" style="margin-top:1.2rem">Guides: %s.</p>
</div>
""" % (aff("flights", g0), aff("busbud", g0), aff("omio", g0), aff("amtrak", g0), aff("booking", dict(q="")), aff("expedia", dict(q="")), aff("cruise", g0),
       ", ".join('<a href="/guides/%s/">%s</a>' % (g["slug"], E(g["name"])) for g in ALL))
    s += FOOTER
    write("compare/index.html", s)

# ---------- simple pages ----------
def simple(path, title, desc, body):
    s = head(title + " | Rainbow Route", desc, path, jsonld_breadcrumb([("Home","/"),(title,path)]))
    s += HEADER + '<div class="wrap narrow prose">%s</div>' % body + FOOTER
    write(path.strip("/") + "/index.html", s)

def pages():
    simple("/about/", "About Rainbow Route", "Rainbow Route is an independent LGBTQ-safe travel guide written by a Phoenix-based LGBTQ traveler and DJ.", """
<div class="eyebrow">About</div><h1>About Rainbow Route</h1>
<p>Hi, I'm a Phoenix-based LGBTQ traveler and DJ. I started Rainbow Route because planning a trip as an LGBTQ person means asking questions most travel sites do not answer: Are we legally protected at the hotel? What is the scene actually like? How do we get there without a headache?</p>
<h2>What this site is</h2>
<p>Independent guides to popular destinations, with legal facts and safety context pulled from sources we cite on every page, plus plain-English comparisons of flights, buses, trains, and ships. Our safety ratings are editorial opinions based on that research, and we show our reasoning so you can disagree with us.</p>
<h2>How it is funded</h2>
<p>Some links on the site may be affiliate links, which means we may earn a commission if you book through them, at no extra cost to you. That never changes what we say about a destination. See the <a href="/affiliate-disclosure/">affiliate disclosure</a>.</p>
<h2>Corrections</h2>
<p>Laws and advisories change. If you spot something out of date, please tell us so we can fix it. A contact address is not set up yet, so for now this is a placeholder.</p>
<p class="fine">We do not publish fake reviews or testimonials, and we do not run down other travel sites.</p>""")
    simple("/affiliate-disclosure/", "Affiliate disclosure", "How Rainbow Route may earn money from affiliate links and what that means for you.", """
<div class="eyebrow">Transparency</div><h1>Affiliate disclosure</h1>
<p>Some links on Rainbow Route are, or may become, affiliate links. If you click one and book or buy something, we may earn a commission from the company at no extra cost to you.</p>
<h2>Where we stand today</h2>
<p>At launch we have not joined any affiliate program yet, so links currently go to the providers' normal public search pages and earn us nothing. When we join programs, those links will begin to carry tracking, and this page will say which programs we use.</p>
<h2>How this affects our content</h2>
<ul class="clean"><li>Commissions do not change our safety ratings, our legal summaries, or which destinations we cover.</li>
<li>We cite sources for legal and safety facts, and we mark the ratings as our own editorial opinion.</li>
<li>We link to providers that fit the trip, and we say so when a way of traveling does not realistically apply.</li></ul>
<h2>What this means for you</h2>
<p>You pay the same price whether or not you use our links. Links are marked as possible affiliate links with the <code>rel="sponsored"</code> attribute.</p>
<p class="fine">This disclosure is provided to follow U.S. Federal Trade Commission guidance on endorsements. It is not legal advice.</p>""")
    simple("/privacy/", "Privacy policy", "What data Rainbow Route collects: currently none of its own, plus what third-party links and hosting may do.", """
<div class="eyebrow">Privacy</div><h1>Privacy policy</h1>
<p class="fine">Last updated December 14, 2026.</p>
<h2>What we collect</h2>
<p>Rainbow Route does not run accounts, analytics, advertising scripts, or tracking cookies of its own. The email sign-up box on the home page is a disabled placeholder, so it does not collect or send anything. If we turn on email updates later, we will update this page first and explain what we collect and why.</p>
<h2>Hosting</h2>
<p>The site is hosted on Netlify. Like most web hosts, Netlify may keep standard server logs such as IP addresses and browser details. See Netlify's own privacy policy for how it handles that data.</p>
<h2>Third-party links</h2>
<p>Guide pages link to other sites, including booking and travel providers. Once you leave Rainbow Route, those sites' own privacy policies apply. When we join affiliate programs, clicking an affiliate link may cause the provider or its network to set a cookie to credit us for a booking.</p>
<h2>Your choices</h2>
<p>You can block cookies in your browser settings. The site works without cookies and without JavaScript, apart from the destination filter on the home page.</p>
<h2>Questions</h2>
<p>A contact address is not set up yet, so for now this is a placeholder.</p>""")
    s404 = head("Page not found | Rainbow Route", "That page does not exist on Rainbow Route.", "/404.html")
    s404 = s404.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
    s404 += HEADER + '<div class="wrap narrow prose"><h1>Page not found</h1><p>That page does not exist. Try the <a href="/">home page</a> or <a href="/#destinations">browse destinations</a>.</p></div>' + FOOTER
    write("404.html", s404)

def seo():
    urls = ["/", "/compare/", "/about/", "/affiliate-disclosure/", "/privacy/"] + ["/guides/%s/" % g["slug"] for g in ALL]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        x += "  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (BASE, u, LASTMOD)
    x += "</urlset>\n"
    write("sitemap.xml", x)
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

if __name__ == "__main__":
    home()
    for g in ALL: guide(g)
    compare(); pages(); seo()
    print("built", len(ALL), "guides")
