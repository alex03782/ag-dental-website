import os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import p_home, p_implants, p_aligners, p_rct, p_misc

for p in [p_home, p_implants, p_aligners, p_rct, p_misc]:
    p.build()

# thank-you: noindex
ty = os.path.join(OUT, "thank-you", "index.html")
s = open(ty, encoding="utf-8").read().replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"')
open(ty, "w", encoding="utf-8").write(s)

# 404
nf = f'''<section class="section"><div class="wrap narrow center"><span class="eyebrow">Page not found</span><h1>This page has moved</h1>
<p class="lead">We've reorganised our website around our three specialities. Pick one below, or head home.</p>
<div class="pillars" style="margin-top:30px;text-align:left">
<a class="pillar" href="/dental-implants/"><h3>Dental implants</h3><p class="muted">From ₹13,500</p><span class="go">Go</span></a>
<a class="pillar" href="/clear-aligners/"><h3>Clear aligners</h3><p class="muted">From ₹99,999</p><span class="go">Go</span></a>
<a class="pillar" href="/root-canal-treatment/"><h3>Root canal</h3><p class="muted">From ₹3,999</p><span class="go">Go</span></a></div>
<div class="btn-row" style="justify-content:center"><a class="btn btn-ghost" href="/">Back to home</a></div></div></section>'''
doc = head("Page not found | AG Dental, Miyapur", "Page not found.", "/404", [dentist_schema()]).replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"') + header(None) + nf + footer()
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(doc)

# sitemap + robots
from datetime import date
today = date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {SITE}/sitemap.xml\n")

# 301 redirects from the old site's URLs
I, IC, IF, IV, IA = "/dental-implants/", "/dental-implants/cost/", "/dental-implants/full-mouth/", "/dental-implants/implant-vs-bridge-vs-denture/", "/dental-implants/aftercare/"
A, AC, AV, AL = "/clear-aligners/", "/clear-aligners/cost/", "/clear-aligners/aligners-vs-braces/", "/clear-aligners/living-with-aligners/"
R, RC, RD, RA = "/root-canal-treatment/", "/root-canal-treatment/cost/", "/root-canal-treatment/do-i-need-a-root-canal/", "/root-canal-treatment/aftercare/"
O, P, AB, C = "/other-treatments/", "/pricing/", "/about/", "/contact/"
old = {
 "index": "/", "dental-implants-miyapur": I, "full-mouth-dental-implants-hyderabad": IF, "dental-implant-cost-hyderabad": IC,
 "single-tooth-implant-hyderabad": I, "best-dental-implant-clinic-hyderabad": I, "tooth-implant-near-me": I, "painless-dental-implants-hyderabad": I,
 "missing-tooth-replacement-hyderabad": IV, "how-long-do-dental-implants-last": I, "questions-to-ask-before-dental-implant": IC, "dental-implant-aftercare-tips": IA,
 "root-canal-treatment-miyapur": R, "root-canal-cost-hyderabad": RC, "how-much-does-root-canal-cost-in-india": RC, "painless-root-canal-near-me": R,
 "rct-treatment-hyderabad": R, "root-canal-specialist-miyapur": R, "root-canal-aftercare-tips": RA, "tooth-pain-treatment-hyderabad": RD,
 "tooth-pain-relief": RD, "tooth-pain-home-remedy": RD, "tooth-infection-treatment": RD, "how-to-stop-tooth-pain-at-night": RD,
 "when-to-see-a-dentist-for-tooth-pain": RD, "sensitive-teeth-treatment": RD, "broken-tooth-treatment": R, "wisdom-tooth-pain-relief": RD,
 "invisalign-clear-aligners-hyderabad": A, "clear-aligners-cost-hyderabad": AC, "invisalign-provider-miyapur": A, "teeth-straightening-without-braces-hyderabad": A,
 "invisalign-near-me": A, "aligners-for-crooked-teeth-hyderabad": A, "orthodontist-braces-miyapur": AV, "orthodontist-near-me": A, "braces-cost-india": AV,
 "ceramic-braces-vs-metal-braces": AV, "invisalign-vs-braces": AV, "gap-between-teeth-treatment": A, "why-are-my-teeth-crooked": A,
 "dental-bridges-crowns-miyapur": O + "#bridges", "tooth-crown-miyapur": O + "#bridges", "full-mouth-dentures-hyderabad": O + "#dentures", "denture-clinic-near-me": O + "#dentures",
 "scaling-polishing-teeth-cleaning-miyapur": O + "#cleaning", "yellow-teeth-removal": O + "#cleaning", "bad-breath-treatment": O + "#cleaning",
 "tooth-filling-cavity-treatment-hyderabad": O + "#fillings", "what-causes-tooth-decay": O + "#fillings", "baby-teeth-cavity-treatment": O + "#kids",
 "laser-gum-treatment-flap-surgery-miyapur": O + "#gums", "laser-gum-treatment-hyderabad": O + "#gums", "flap-surgery-cost-miyapur": O + "#gums",
 "bleeding-gums-treatment-near-me": O + "#gums", "gum-bleeding-causes": O + "#gums", "swollen-gums-treatment": O + "#gums", "periodontist-gum-specialist-miyapur": O + "#gums",
 "molar-tooth-extraction-miyapur": O + "#extraction", "wisdom-tooth-removal": O + "#extraction", "food-to-avoid-after-tooth-extraction": O + "#extraction",
 "pediatric-dentist-miyapur": O + "#kids", "childrens-dentist-near-me": O + "#kids", "first-dental-visit-what-to-expect": AB,
 "best-dentist-miyapur": AB, "ag-dental-miyapur": AB, "ag-healthcare-services": AB, "how-to-choose-a-dentist": AB,
 "all-treatments": P, "dental-checkup-cost": P, "affordable-dental-clinic-miyapur": P, "dental-clinic-emi-payment-plans-miyapur": P, "dental-clinic-open-sunday-miyapur": C,
 "dental-xray-near-me": O, "jaw-pain-treatment": O, "teeth-grinding-bruxism-treatment": O, "mouth-ulcer-treatment": O, "tooth-knocked-out-what-to-do": C,
 "dentist-near-me-miyapur": "/", "dental-clinic-near-me-miyapur": "/", "dental-clinic-near-icici-bank-miyapur": C, "dentist-mayuri-nagar": "/",
 "dentist-in-bachupally": "/", "dentist-in-chandanagar": "/", "dentist-in-kondapur": "/", "dentist-in-nizampet": "/", "dentist-in-kphb": "/",
}
import json as _j
routes = [{"type":"redirect","source":f"/{slug}.html","destination":dest} for slug, dest in old.items() if slug!="index"]
routes += [{"type":"redirect","source":f"/{slug}","destination":dest} for slug, dest in old.items() if slug!="index"]
yaml = ["services:","  - type: web","    name: ag-dental-miyapur","    runtime: static","    buildCommand: echo static","    staticPublishPath: ./site","    pullRequestPreviewsEnabled: false",
        "    domains:","      - aghc.co.in","      - www.aghc.co.in","    headers:",
        "      - path: /*","        name: X-Content-Type-Options","        value: nosniff",
        "      - path: /*","        name: Referrer-Policy","        value: strict-origin-when-cross-origin",
        "      - path: /assets/*","        name: Cache-Control","        value: public, max-age=604800",
        "    routes:"]
for r in routes:
    yaml += [f"      - type: redirect", f"        source: {r['source']}", f"        destination: {_j.dumps(r['destination'])}"]
open(os.path.join(OUT, "..", "render.yaml"), "w").write("\n".join(yaml) + "\n")
print("pages:", len(PAGES), "redirect routes:", len(routes))
