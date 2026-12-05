"""Shared layout + components for the AG Dental static site."""
import json, os, html

SITE = "https://aghc.co.in"
OUT = os.path.join(os.path.dirname(__file__), "..", "site")
PHONE = "+91 98854 36838"
TEL = "+919885436838"
WA = "919885436838"
EMAIL = "aghealthcare06@gmail.com"
ADDRESS_LINES = ["First Floor, Sriven Grand Mall, C-8", "Above ICICI Bank, Mayuri Nagar", "Miyapur, Hyderabad, Telangana 500049"]
HOURS = "Mon–Sat 10 AM – 8 PM · Sunday by appointment"
GA_ID = ""  # put the real Google Analytics measurement ID here (e.g. G-ABC123XYZ) — left empty so no broken tag ships
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=AG+Dental+Clinic+Sriven+Grand+Mall+Miyapur+Hyderabad"
MAP_EMBED = "https://www.google.com/maps?q=Sriven+Grand+Mall+Mayuri+Nagar+Miyapur+Hyderabad&output=embed"

PAGES = []  # (path, priority)

def wa(msg):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

def esc(s):
    return html.escape(s, quote=True)

# ---------- icons ----------
ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
 "scan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2M7 12h10"/></svg>',
 "smile": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"/></svg>',
 "team": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
 "rupee": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3a5 5 0 0 0 0-10"/></svg>',
 "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17h14M6 17v2M18 17v2M3 13l2-6h14l2 6v4H3z"/><circle cx="7.5" cy="13.5" r=".5"/><circle cx="16.5" cy="13.5" r=".5"/></svg>',
 "tooth": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5.5C10.5 4 9 3.5 7.5 3.5 5 3.5 3.5 5.5 3.5 8c0 2 .8 3.3 1.3 5 .6 2 .6 7.5 2.7 7.5 2 0 1.5-5 3-6.5h3c1.5 1.5 1 6.5 3 6.5 2.1 0 2.1-5.5 2.7-7.5.5-1.7 1.3-3 1.3-5 0-2.5-1.5-4.5-4-4.5-1.5 0-3 .5-4.5 2z"/></svg>',
}

LOGO_SVG = '<svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="lgA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2cc6c0"/><stop offset=".55" stop-color="#0e9f9a"/><stop offset="1" stop-color="#0b5f6e"/></linearGradient><linearGradient id="lgB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dff6f3"/></linearGradient></defs><rect x="4" y="4" width="112" height="112" rx="34" fill="url(#lgA)"/><rect x="4" y="4" width="112" height="56" rx="34" fill="#fff" opacity=".12"/><path d="M60 26c-11 0-19 7-19 17 0 6 2.5 11 2.5 18 0 10 2.5 25 10 25 6 0 5-16 6.5-16s.5 16 6.5 16c7.5 0 10-15 10-25 0-7 2.5-12 2.5-18 0-10-8-17-19-17z" fill="url(#lgB)"/><path d="M47 50q13 9 26 0" fill="none" stroke="#ff6f59" stroke-width="5" stroke-linecap="round"/><path d="M90 22l2.6 6.4L99 31l-6.4 2.6L90 40l-2.6-6.4L81 31l6.4-2.6z" fill="#ffc857"/></svg>'

# ---------- illustrations ----------
def implant_svg(idattr=""):
    threads = "".join(f'<path d="M{171+i*0.6:.1f} {262+i*22} L{229-i*0.6:.1f} {254+i*22}" stroke="#7d8a96" stroke-width="5" stroke-linecap="round"/>' for i in range(7))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e3cfa9"/>' for x, y, r in [(40,300,10),(90,360,14),(60,420,9),(130,330,7),(300,310,12),(340,380,15),(280,430,9),(370,300,7),(120,410,11),(320,440,6),(30,370,6),(250,330,5)])
    return f'''<svg {idattr} viewBox="0 0 400 460" role="img" aria-label="Cross-section of a dental implant: crown, abutment and titanium screw in the jawbone">
<defs><linearGradient id="ti" x1="0" x2="1"><stop offset="0" stop-color="#9aa7b3"/><stop offset=".45" stop-color="#e6ebf0"/><stop offset="1" stop-color="#8794a0"/></linearGradient>
<linearGradient id="cr" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#f4f7fa"/><stop offset="1" stop-color="#dfe7ee"/></linearGradient></defs>
<rect x="0" y="245" width="400" height="215" rx="0" fill="#f3e6cc"/>{dots}
<path d="M0 222 Q95 192 168 222 L232 222 Q305 192 400 222 L400 262 L0 262Z" fill="#f2a7a2"/>
<g class="pc-screw"><path d="M172 246 L228 246 L222 400 Q200 446 178 400 Z" fill="url(#ti)"/>{threads}</g>
<path class="pc-abut" d="M164 196 L236 196 L226 250 L174 250Z" fill="#b9c4ce"/>
<g class="pc-crown"><path d="M112 205 C98 145 104 72 140 52 C170 36 186 56 200 56 C214 56 230 36 260 52 C296 72 302 145 288 205 Q200 222 112 205Z" fill="url(#cr)" stroke="#cdd8e2" stroke-width="3"/>
<path d="M140 80 C150 70 165 70 170 80" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity=".9"/></g>
</svg>'''

def rct_svg():
    return '''<svg id="rct-tooth" data-s="0" viewBox="0 0 300 420" role="img" aria-label="Root canal treatment stages on a molar tooth">
<circle class="stage s-infect" cx="98" cy="360" r="26" fill="rgba(224,87,74,.28)"/><circle class="stage s-infect" cx="190" cy="360" r="16" fill="rgba(224,87,74,.22)"/>
<g class="stage s-infect" stroke="#e0574a" stroke-width="4" stroke-linecap="round"><path d="M260 70 l14 -10 M266 100 h18 M260 130 l14 10"/><path d="M40 70 l-14 -10 M34 100 h-18 M40 130 l-14 10"/></g>
<path d="M60 60 C60 20 120 20 150 40 C180 20 240 20 240 60 L238 170 C236 210 225 260 215 330 C210 380 185 390 180 340 L168 240 C165 225 135 225 132 240 L120 340 C115 390 90 380 85 330 C75 260 64 210 62 170Z" fill="#fff" stroke="#c9d4de" stroke-width="4"/>
<path class="pulp" d="M112 108 C112 88 188 88 188 108 L188 158 C188 172 184 184 180 198 L191 328 C192 342 185 342 183 328 L167 206 L133 206 L117 328 C115 342 108 342 109 328 L120 198 C116 184 112 172 112 158Z" fill="#e0574a"/>
<g class="stage s-numb" fill="#2a8bc4"><circle cx="40" cy="200" r="6"/><circle cx="26" cy="230" r="4"/><circle cx="48" cy="250" r="5"/><circle cx="262" cy="200" r="6"/><circle cx="276" cy="232" r="4"/><circle cx="254" cy="252" r="5"/></g>
<rect class="stage s-access" x="128" y="30" width="44" height="64" rx="10" fill="#0d2b45"/>
<g class="stage s-files" stroke="#7d8a96" stroke-width="4" stroke-linecap="round"><path d="M138 10 L120 320"/><path d="M162 10 L182 320"/></g>
<path class="stage s-crown" d="M52 78 C52 12 120 12 150 32 C180 12 248 12 248 78 L246 128 L54 128Z" fill="#e9f0f6" stroke="#b8c7d6" stroke-width="4"/>
</svg>'''

def aligner_svg():
    widths = [48,54,50,62,62,50,54,48]
    heights = [98,118,104,124,124,104,118,98]
    crooked = [(2,6,-6),(-5,12,9),(8,-2,-14),(-10,8,10),(12,4,-15),(-6,14,13),(5,-3,-9),(-1,9,7)]
    x = 52; parts = []; tray = []
    for i, (w, h) in enumerate(zip(widths, heights)):
        arc = abs(i - 3.5) * 4
        y = 48 + arc
        cx, cy = x + w/2, y + h/2
        dx, dy, r = crooked[i]
        parts.append(f'<g class="tooth-r" data-dx="{dx}" data-dy="{dy}" data-r="{r}" data-cx="{cx:.0f}" data-cy="{cy:.0f}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="#c9d4de" stroke-width="3"/><path d="M{x+12} {y+30} q6 -10 14 -6" stroke="#eef3f7" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
        tray.append(f'<rect x="{x-4}" y="{y-2}" width="{w+8}" height="{h+8}" rx="24" fill="rgba(42,139,196,.06)" stroke="rgba(42,139,196,.45)" stroke-width="2" stroke-dasharray="6 6"/>')
        x += w + 4
    return f'''<svg viewBox="0 0 560 220" role="img" aria-label="Simulation of teeth straightening with clear aligners">
<path d="M20 20 Q280 -10 540 20 L540 70 Q280 40 20 70Z" fill="#f2a7a2"/>
{''.join(parts)}{''.join(tray)}</svg>'''

def avatar_svg(c1, c2):
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="{c2}"/><path d="M50 28c-7 0-12 5-12 11 0 4 1.5 7 1.5 12 0 6 1.5 16 6.5 16 4 0 3-10 4-10s0 10 4 10c5 0 6.5-10 6.5-16 0-5 1.5-8 1.5-12 0-6-5-11-12-11z" fill="{c1}"/></svg>'

# ---------- head / header / footer ----------
def dentist_schema():
    return {
      "@context":"https://schema.org","@type":"Dentist","@id":SITE+"/#clinic","name":"AG Dental","alternateName":"AG Dental Clinic, Miyapur",
      "parentOrganization":{"@type":"Organization","name":"AG Healthcare"},
      "url":SITE+"/","telephone":"+91-98854-36838","email":EMAIL,"image":SITE+"/assets/og.png","logo":SITE+"/favicon.svg",
      "priceRange":"₹999 – ₹2,99,999","currenciesAccepted":"INR","paymentAccepted":"Cash, Credit Card, Debit Card, UPI, EMI",
      "address":{"@type":"PostalAddress","streetAddress":"First Floor, Sriven Grand Mall, C-8, above ICICI Bank, Mayuri Nagar","addressLocality":"Miyapur, Hyderabad","addressRegion":"Telangana","postalCode":"500049","addressCountry":"IN"},
      "geo":{"@type":"GeoCoordinates","latitude":17.5065,"longitude":78.3620},
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"10:00","closes":"20:00"}],
      "areaServed":["Miyapur","Mayuri Nagar","Bachupally","Nizampet","Chandanagar","KPHB","Kondapur","Hyderabad"],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Dental treatments","itemListElement":[
        {"@type":"Offer","name":"Dental implant (per tooth)","priceSpecification":{"@type":"PriceSpecification","minPrice":13500,"priceCurrency":"INR"}},
        {"@type":"Offer","name":"Root canal treatment (per tooth)","priceSpecification":{"@type":"PriceSpecification","minPrice":3999,"priceCurrency":"INR"}},
        {"@type":"Offer","name":"Clear aligners / Invisalign","priceSpecification":{"@type":"PriceSpecification","minPrice":99999,"priceCurrency":"INR"}},
        {"@type":"Offer","name":"Full-mouth dental implants","priceSpecification":{"@type":"PriceSpecification","minPrice":299999,"priceCurrency":"INR"}}]}
    }

NAV = [
  ("/dental-implants/", "Implants", [("/dental-implants/","Dental implants","Single tooth to full mouth"),("/dental-implants/full-mouth/","Full-mouth implants","Fixed teeth for a whole arch"),("/dental-implants/cost/","Implant cost in Hyderabad","What you pay and why"),("/dental-implants/implant-vs-bridge-vs-denture/","Implant vs bridge vs denture","Interactive comparison"),("/dental-implants/aftercare/","Implant aftercare","First 48 hours to 10 years")]),
  ("/clear-aligners/", "Aligners", [("/clear-aligners/","Clear aligners & Invisalign","Straighten without braces"),("/clear-aligners/cost/","Aligner cost","Plans from ₹99,999"),("/clear-aligners/aligners-vs-braces/","Aligners vs braces","Which suits you"),("/clear-aligners/living-with-aligners/","Living with aligners","Eating, cleaning, wear time")]),
  ("/root-canal-treatment/", "Root Canal", [("/root-canal-treatment/","Painless root canal","Save the tooth, stop the pain"),("/root-canal-treatment/do-i-need-a-root-canal/","Do I need a root canal?","2-minute symptom check"),("/root-canal-treatment/cost/","Root canal cost","From ₹3,999 per tooth"),("/root-canal-treatment/aftercare/","After your root canal","Recovery, crown, warning signs")]),
  ("/other-treatments/", "Other care", None),
  ("/pricing/", "Prices", None),
  ("/about/", "About", None),
]

def head(title, desc, path, schema):
    canon = SITE + path
    ga = ""
    if GA_ID:
        ga = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}");</script>'
    blocks = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b3b46">
<meta name="geo.region" content="IN-TG"><meta name="geo.placename" content="Miyapur, Hyderabad"><meta name="geo.position" content="17.5065;78.3620"><meta name="ICBM" content="17.5065, 78.3620">
<meta property="og:type" content="website"><meta property="og:site_name" content="AG Dental, Miyapur"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=4">
{ga}{blocks}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''

def header(active):
    items = []
    for href, label, sub in NAV:
        cur = ' aria-current="page"' if active == href else ""
        if sub:
            drop = "".join(f'<a href="{h}">{l}<span>{s}</span></a>' for h, l, s in sub)
            items.append(f'<li><a href="{href}"{cur}>{label}</a><div class="drop">{drop}</div></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<div class="topbar"><div class="wrap"><span class="promo" data-rotate="Dental implants from <b>₹13,500</b> per tooth|Painless root canal from <b>₹3,999</b>, often in one sitting|Certified <b>Invisalign®</b> provider · aligners from <b>₹99,999</b>|EMI available on implants and aligners">Dental implants from <b>₹13,500</b> · Painless root canal from <b>₹3,999</b></span><span><span class="live-status" data-open></span>{HOURS} · <a href="tel:{TEL}">{PHONE}</a></span></div></div>
<header class="site"><div class="wrap nav">
<a class="logo" href="/" aria-label="AG Dental home">{LOGO_SVG}<span class="lw"><b><i>AG</i> Dental</b><small>A brand of AG Healthcare</small></span></a>
<nav aria-label="Main"><ul class="menu">{''.join(items)}<li><a href="/contact/">Contact</a></li></ul></nav>
<div class="nav-cta"><a class="btn-ico call" href="tel:{TEL}" aria-label="Call AG Dental">{ICON["phone"]}<span>Call</span></a><a class="btn-ico wa" href="{wa("Hi AG Dental, I would like to book an appointment.")}" target="_blank" rel="noopener" aria-label="WhatsApp AG Dental">{ICON["wa"]}<span>WhatsApp</span></a><a class="btn btn-primary btn-sm" href="/contact/">Book a visit</a><button class="burger" aria-label="Open menu" aria-expanded="false"><span></span></button></div>
</div></header>
<main id="main">'''

def footer():
    return f'''</main>
<footer class="site"><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="/" style="color:#fff">{LOGO_SVG}<span class="lw"><b style="color:#fff"><i>AG</i> Dental</b><small>A brand of AG Healthcare</small></span></a>
<p style="margin-top:18px">Dental implants, clear aligners and root canal treatment in Miyapur, with in-house specialists in Endodontics, Orthodontics, Periodontics and Pedodontics. AG Dental is a brand of AG Healthcare.</p></div>
<div><h4>Specialities</h4><ul><li><a href="/dental-implants/">Dental implants</a></li><li><a href="/dental-implants/full-mouth/">Full-mouth implants</a></li><li><a href="/clear-aligners/">Clear aligners & Invisalign</a></li><li><a href="/root-canal-treatment/">Root canal treatment</a></li><li><a href="/other-treatments/">Other treatments</a></li></ul></div>
<div><h4>Guides & tools</h4><ul><li><a href="/dental-implants/implant-vs-bridge-vs-denture/">Implant vs bridge vs denture</a></li><li><a href="/root-canal-treatment/do-i-need-a-root-canal/">Root canal symptom check</a></li><li><a href="/clear-aligners/aligners-vs-braces/">Aligners vs braces</a></li><li><a href="/pricing/">Prices & cost estimator</a></li><li><a href="/about/">About the clinic</a></li></ul></div>
<div><h4>Visit</h4><ul><li>{'<br>'.join(ADDRESS_LINES)}</li><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{HOURS}</li></ul></div>
</div>
<div class="foot-bottom"><span>© <span data-year>2026</span> AG Dental, a brand of AG Healthcare.</span><span>Prices are starting prices; your final quote is confirmed after examination.</span></div>
</div></footer>
<div class="mbar"><a class="c" href="tel:{TEL}">{ICON['phone']}Call</a><a class="w" href="{wa("Hi AG Dental, I'd like to book an appointment.")}" target="_blank" rel="noopener">{ICON['wa']}WhatsApp</a><a class="b" href="/contact/">{ICON['cal']}Book visit</a></div>
<a class="fab" href="{wa("Hi AG Dental, I'd like to book an appointment.")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICON['wa']}</a>
<script src="/assets/site.js?v=4" defer></script>
</body></html>'''

def crumbs(trail):
    parts = ['<a href="/">Home</a>']
    for href, label in trail[:-1]:
        parts.append(f'<a href="{href}">{label}</a>')
    parts.append(f'<span aria-current="page" style="margin:0">{trail[-1][1]}</span>')
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + '<span>›</span>'.join(parts) + '</nav>'

def crumb_schema(trail):
    items = [{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"}]
    for i, (href, label) in enumerate(trail):
        items.append({"@type":"ListItem","position":i+2,"name":label,"item":SITE+href})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

def faq_block(items, fid="faq", search=False):
    srch = f'<input class="faq-search" type="search" placeholder="Search questions (e.g. pain, cost, EMI)…" data-faq-search="#{fid}" aria-label="Search questions">' if search else ""
    body = "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items)
    return f'{srch}<div class="faq" id="{fid}">{body}</div>'

def faq_schema(items):
    import re
    strip = lambda s: re.sub("<[^>]+>", "", s)
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q, a in items]}

def estimator(default="implant", title="What will my treatment cost?"):
    return f'''<div class="est reveal" data-est="{default}">
<div class="est-in"><span class="eyebrow">Cost estimator</span><h3>{title}</h3>
<p class="muted small">Pick a treatment to see the starting price. No sign-up needed.</p>
<div class="seg" role="group" aria-label="Treatment">
<button type="button" data-t="implant">Implants<small>per tooth</small></button>
<button type="button" data-t="fullmouth">Full mouth<small>fixed teeth</small></button>
<button type="button" data-t="aligner">Aligners<small>Invisalign & clear</small></button>
<button type="button" data-t="rct">Root canal<small>per tooth</small></button></div>
<div class="stepper-wrap"><div class="field-l">How many teeth?</div>
<div class="stepper"><button type="button" data-d="-1" aria-label="Fewer teeth">−</button><output aria-live="polite">1</output><button type="button" data-d="1" aria-label="More teeth">+</button></div></div>
<p class="note">Estimates use our published starting prices. Your exact quote depends on your X-ray or scan, and is always given in writing before treatment starts.</p>
</div>
<div class="est-out" aria-live="polite"><span class="lbl">Starting estimate</span><div class="big">₹13,500</div><span class="unit small">starting estimate</span>
<ul></ul><div class="small"><b style="color:#fff">Typical timeline:</b> <span class="time"></span></div>
<div class="small emi" style="margin-top:8px">EMI options are available on larger treatments.</div>
<a class="btn btn-wa est-wa" href="#" target="_blank" rel="noopener" style="margin-top:22px">{ICON['wa']} Send this estimate on WhatsApp</a></div>
</div>'''

def quiz():
    return f'''<div class="quiz panel reveal" data-quiz>
<div class="bar"><i></i></div>
<div class="q"><span class="eyebrow">Question 1 of 4</span><h3>What bothers you most about your smile?</h3><div class="opts">
<button data-s="implant:3"><span class="e">🦷</span>A missing or broken tooth</button>
<button data-s="aligner:3"><span class="e">↔️</span>Crooked, crowded or gapped teeth</button>
<button data-s="rct:3"><span class="e">⚡</span>Tooth pain or sensitivity</button>
<button data-s="implant:2"><span class="e">😬</span>Loose or uncomfortable dentures</button></div></div>
<div class="q"><span class="eyebrow">Question 2 of 4</span><h3>Do you have pain when you bite or drink something hot?</h3><div class="opts">
<button data-s="rct:3"><span class="e">🔥</span>Yes, it lingers after</button>
<button data-s="rct:1"><span class="e">❄️</span>A quick twinge with cold</button>
<button data-s=""><span class="e">🙂</span>No pain at all</button>
<button data-s="implant:1"><span class="e">🤷</span>The tooth is already gone</button></div></div>
<div class="q"><span class="eyebrow">Question 3 of 4</span><h3>How do you feel about your smile in photos?</h3><div class="opts">
<button data-s="aligner:2"><span class="e">🙈</span>I hide my teeth</button>
<button data-s="implant:2"><span class="e">🕳️</span>The gap shows when I smile</button>
<button data-s="aligner:1"><span class="e">😐</span>It's okay, could be straighter</button>
<button data-s=""><span class="e">😁</span>I'm happy with how it looks</button></div></div>
<div class="q"><span class="eyebrow">Question 4 of 4</span><h3>What matters most to you?</h3><div class="opts">
<button data-s="implant:2"><span class="e">🏗️</span>A permanent, fixed solution</button>
<button data-s="aligner:2"><span class="e">👻</span>Treatment nobody notices</button>
<button data-s="rct:2"><span class="e">🩹</span>Getting out of pain quickly</button>
<button data-s="rct:1,implant:1"><span class="e">💰</span>Keeping costs down</button></div></div>
<div class="res" data-r="implant"><span class="eyebrow">Your likely match</span><h3>Dental implants</h3><p>A missing tooth or loose denture is exactly what implants fix: a titanium root in the jawbone with a natural-looking crown on top. It doesn't need the teeth on either side to be cut down. At AG Dental, implants start from ₹13,500 per tooth.</p><div class="btn-row"><a class="btn btn-primary" href="/dental-implants/">Explore implants</a><a class="btn btn-ghost restart" href="#" onclick="return false">Retake quiz</a></div></div>
<div class="res" data-r="aligner"><span class="eyebrow">Your likely match</span><h3>Clear aligners</h3><p>Crowding, gaps and crooked teeth can usually be straightened with near-invisible, removable aligners, planned digitally so you can see the result before you start. Plans start from ₹99,999.</p><div class="btn-row"><a class="btn btn-primary" href="/clear-aligners/">Explore aligners</a><a class="btn btn-ghost restart" href="#" onclick="return false">Retake quiz</a></div></div>
<div class="res" data-r="rct"><span class="eyebrow">Your likely match</span><h3>A root canal check</h3><p>Lingering pain, especially with heat or biting, often means the nerve inside the tooth is inflamed or infected. A root canal removes the problem and saves your natural tooth. It is often done in one sitting, from ₹3,999.</p><div class="btn-row"><a class="btn btn-primary" href="/root-canal-treatment/do-i-need-a-root-canal/">Take the symptom check</a><a class="btn btn-ghost restart" href="#" onclick="return false">Retake quiz</a></div></div>
<div class="res" data-r="general"><span class="eyebrow">Good news</span><h3>Keep it that way</h3><p>Nothing in your answers points to a big problem. A check-up and professional cleaning (from ₹999) every six months keeps it that way.</p><div class="btn-row"><a class="btn btn-primary" href="/contact/?t=General">Book a check-up</a><a class="btn btn-ghost restart" href="#" onclick="return false">Retake quiz</a></div></div>
</div>'''

def reviews_cta():
    return f'''<div class="reviews-cta reveal"><div><div class="stars" aria-hidden="true">★★★★★</div><h3 style="margin:6px 0 4px">Read what our patients say</h3><p class="muted" style="margin:0">See our reviews on Google, or leave one after your visit. It helps your neighbours find good care.</p></div>
<a class="btn btn-ghost" href="{MAPS_URL}" target="_blank" rel="noopener">See Google reviews</a></div>'''

def cta_band(title="Ready to fix the smile you've been putting off?", text="Book a consultation with our specialists. We'll examine you, take an X-ray if needed, and give you a clear written plan and price before anything starts."):
    return f'''<section class="section tight"><div class="wrap"><div class="cta-band reveal"><span class="eyebrow" style="color:#ffc7bb">Book your visit</span><h2>{title}</h2><p style="max-width:620px">{text}</p>
<div class="btn-row"><a class="btn btn-primary" href="/contact/">Book an appointment</a><a class="btn btn-wa" href="{wa("Hi AG Dental, I'd like to book a consultation.")}" target="_blank" rel="noopener">{ICON['wa']} WhatsApp us</a><a class="btn btn-light" href="tel:{TEL}">{ICON['phone'].replace('<svg', '<svg width="18" height="18"')} {PHONE}</a></div></div></div></section>'''

def related(items):
    return '<div class="related">' + "".join(f'<a href="{h}">{t}<span>{s}</span></a>' for h, t, s in items) + '</div>'

TREATMENT_OPTIONS = ["Dental Implants","Full-Mouth Implants","Clear Aligners / Invisalign","Root Canal Treatment","Braces","Crowns & Bridges","Dentures","Scaling & Cleaning","Gum Treatment","Tooth Filling","Tooth Extraction","Kids' Dentistry","General Check-up","Not sure yet"]

def book_form():
    opts = "".join(f'<option>{o}</option>' for o in TREATMENT_OPTIONS)
    return f'''<form class="panel" name="appointment" method="POST" data-book action="https://formsubmit.co/ajax/aghealthcare06@gmail.com">
<input type="hidden" name="_subject" value="New appointment request — aghc.co.in">
<input type="hidden" name="_template" value="table">
<p class="hp" aria-hidden="true"><label>Leave this empty <input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<h3>Request an appointment</h3><p class="muted small">Send your request and we'll call you back within clinic hours. It also opens WhatsApp with your details filled in, for the fastest reply.</p>
<div class="form-grid">
<div><label class="f" for="bf-name">Your name</label><input class="i" id="bf-name" name="name" required autocomplete="name"></div>
<div><label class="f" for="bf-phone">Phone number</label><input class="i" id="bf-phone" name="phone" type="tel" required pattern="[0-9+ ]{{10,15}}" autocomplete="tel" placeholder="10-digit mobile"></div>
<div><label class="f" for="bf-t">Interested in</label><select class="i" id="bf-t" name="treatment">{opts}</select></div>
<div><label class="f" for="bf-w">Preferred time</label><select class="i" id="bf-w" name="when"><option>Morning (10–1)</option><option>Afternoon (1–5)</option><option>Evening (5–8)</option><option>Sunday (by appointment)</option></select></div>
<div class="full"><label class="f" for="bf-m">Anything we should know? <span class="muted">(optional)</span></label><textarea class="i" id="bf-m" name="message" rows="3" placeholder="e.g. pain in lower left tooth since 3 days"></textarea></div>
<div class="full"><button class="btn btn-primary" type="submit" style="width:100%">Request a call back</button></div></div>
<div class="form-ok" role="status"></div></form>'''

def page(path, title, desc, body, active=None, trail=None, schema=None, priority="0.7"):
    schema = list(schema or [])
    schema.insert(0, dentist_schema())
    if trail:
        schema.append(crumb_schema(trail))
    doc = head(title, desc, path, schema) + header(active) + (crumbs(trail) if trail else "") + body + footer()
    rel = path.strip("/")
    target = os.path.join(OUT, rel, "index.html") if rel else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(doc)
    PAGES.append((path, priority))
