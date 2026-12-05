from lib import *

PRICES = [
 ("Dental implants", [("Single-tooth implant", "₹13,500", True, "/dental-implants/"), ("Full-mouth fixed teeth on implants", "₹2,99,999", False, "/dental-implants/full-mouth/")]),
 ("Clear aligners", [("Clear aligners / Invisalign® (complete plan)", "₹99,999", True, "/clear-aligners/")]),
 ("Root canal", [("Painless root canal (per tooth)", "₹3,999", True, "/root-canal-treatment/")]),
 ("Everyday dentistry", [("Scaling & polishing", "₹999", False, "/other-treatments/#cleaning"), ("Tooth-coloured filling", "₹1,999", False, "/other-treatments/#fillings"), ("Molar / wisdom tooth extraction", "₹3,999", False, "/other-treatments/#extraction"), ("Full-mouth dentures", "₹29,999", False, "/other-treatments/#dentures"), ("Laser gum (perio) treatment / flap surgery", "₹29,999", False, "/other-treatments/#gums")]),
]

ALL_FAQ = [
 ("Are your prices fixed?", "They are starting prices. The final cost depends on your examination and X-ray, and is always given to you in writing before treatment begins."),
 ("What payment methods do you accept?", "Cash, debit and credit cards, and UPI. EMI options are available on larger treatments such as implants and aligners."),
 ("Do you charge for consultation?", "Please ask our front desk for the current consultation fee. Imaging such as X-rays or 3D scans is charged only when needed, and we tell you first."),
 ("Are you open on Sundays?", "Sundays are by appointment only. Call or WhatsApp ahead to arrange a visit. We're open Monday to Saturday, 10 AM to 8 PM."),
 ("Do you treat children?", "Yes. Our pedodontist (children's dentist) handles check-ups, fillings, fluoride, sealants and habit correction, gently and at a child's pace."),
 ("How far are you from Bachupally, Nizampet, KPHB or Kondapur?", "We're near Miyapur X Roads, a short drive from Bachupally, Nizampet and Chandanagar, and about 20–25 minutes from KPHB and Kondapur, depending on traffic."),
]

def build():
    # ---------- pricing ----------
    rows = ""
    for grp, items in PRICES:
        rows += f'<tr><th colspan="2" style="background:var(--blue)">{grp}</th></tr>'
        for name, price, hot, href in items:
            rows += f'<tr{" class=hot" if hot else ""}><td><a href="{href}">{name}</a></td><td class="price">{price}</td></tr>'
    body = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Prices</span><h1>Our prices, <em class="hl">published openly</em></h1>
<p class="lead">You shouldn't have to visit a clinic just to find out what treatment costs. These are our starting prices. Your exact quote is confirmed in writing after your examination.</p></div></section>
<section class="section bg-white"><div class="wrap">{estimator("implant")}</div></section>
<section class="section"><div class="wrap narrow reveal"><div class="table-wrap"><table><tr><th>Treatment</th><th class="price">Starting from</th></tr>{rows}</table></div>
<p class="note" style="margin-top:12px">Prices are per tooth or per arch where applicable. Crowns, bone grafts and other add-ons are quoted after examination. EMI options are available on larger treatments.</p></div></section>
<section class="section bg-white"><div class="wrap narrow"><h2 class="center">Payment & visit questions</h2>{faq_block(ALL_FAQ, "p-faq", search=True)}</div></section>
{cta_band()}'''
    page("/pricing/", "Dental Treatment Prices in Miyapur | Implants ₹13,500 · RCT ₹3,999 | AG Dental",
         "AG Dental's published prices: implants from ₹13,500, root canal from ₹3,999, clear aligners from ₹99,999, scaling ₹999, fillings ₹1,999. Cost estimator and EMI info.",
         body, active="/pricing/", trail=[("/pricing/","Prices")], schema=[faq_schema(ALL_FAQ)], priority="0.8")

    # ---------- other treatments ----------
    other = [
      ("cleaning","Scaling & polishing","₹999","Removes tartar that brushing can't, treats bleeding gums early and freshens breath. Recommended every 6 months."),
      ("fillings","Tooth-coloured fillings","₹1,999","Composite fillings matched to your tooth shade, for cavities and chipped or worn teeth. Caught early, a cavity never needs a root canal."),
      ("extraction","Wisdom & molar extraction","₹3,999","Gentle removal of damaged or impacted teeth, including surgical wisdom teeth, with clear aftercare. Ask about replacing the tooth with an implant."),
      ("bridges","Crowns & bridges","On examination","Crowns protect weak or root-treated teeth. Bridges replace a missing tooth using the neighbouring teeth for support. Metal-ceramic and zirconia options."),
      ("dentures","Dentures","₹29,999","Complete and partial dentures, made to fit and look natural. Loose dentures can be stabilised with implants."),
      ("gums","Gum treatment & flap surgery","₹29,999","Deep cleaning, laser-assisted gum (perio) treatment and flap surgery for advanced gum disease, done by our periodontist."),
      ("braces","Braces","On examination","Metal and ceramic braces for teens and adults, by our orthodontist. Compare them with <a href='/clear-aligners/aligners-vs-braces/'>clear aligners</a>."),
      ("kids","Children's dentistry","On examination","Our pedodontist handles first visits, cavity prevention, fluoride and sealants, fillings for milk teeth and habit correction, at a child's pace."),
    ]
    cards = "".join(f'<div class="card reveal" id="{i}"><h3>{t}</h3><p class="muted">{d}</p><b>{"From " + p if p.startswith("₹") else p}</b></div>' for i, t, p, d in other)
    ot = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Everyday dental care</span><h1>Care for the <em class="hl">whole family</em></h1>
<p class="lead">Implants, aligners and root canals are our main focus, but we look after all your routine dental needs too, with the same specialist team.</p></div></section>
<section class="section bg-white"><div class="wrap grid-2" style="gap:18px">{cards}</div></section>
{cta_band("Due for a check-up?", "A six-monthly check-up and cleaning (from ₹999) is the cheapest dental treatment there is.")}'''
    page("/other-treatments/", "Dental Treatments in Miyapur: Cleaning, Fillings, Extraction, Dentures, Kids | AG Dental",
         "Everyday dental care at AG Dental, Miyapur: scaling from ₹999, fillings from ₹1,999, extractions, crowns and bridges, dentures, gum treatment, braces and children's dentistry.",
         ot, active="/other-treatments/", trail=[("/other-treatments/","Other treatments")], priority="0.7")

    # ---------- about ----------
    team = [
      ("Endodontist","Root canal specialist","Root canals, re-treatments and saving badly damaged teeth, using rotary instruments.","#e2622c","#fdeee6"),
      ("Orthodontist","Braces & aligners","Certified Invisalign® provider. Plans and supervises clear aligner and braces treatment, from the first scan to retainers.","#1b6ea1","#e6f2fa"),
      ("Periodontist & implantologist","Gums & implants","Dental implants, full-mouth rehabilitation, gum treatment and flap surgery.","#1f8a63","#e8f6f1"),
      ("Pedodontist","Children's dentist","Gentle care for children, from first visits and prevention to fillings and habit correction.","#8a5cc4","#f1eafa"),
    ]
    tc = "".join(f'<div class="team-card reveal"><div class="av" style="background:{bg}">{avatar_svg(c, "#fff")}</div><div class="bd"><span class="role">{r}</span><h3 style="margin-top:6px">{s}</h3><p class="muted small" style="margin:0">{d}</p></div></div>' for r, s, d, c, bg in team)
    ab = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">About AG Dental</span><h1>A specialist clinic for the treatments that <em class="hl">matter most</em></h1>
<p class="lead">AG Dental, a brand of AG Healthcare, is a dental clinic in Miyapur, Hyderabad. We built the clinic around one idea: the treatments that are hardest to get right (implants, orthodontics and root canals) should be done by dentists who specialise in them.</p></div></section>
<section class="section bg-white"><div class="wrap"><div class="center reveal"><span class="eyebrow">Our in-house team</span><h2>Four specialities under one roof</h2><p class="lead">You'll meet your specialist at your consultation. You won't be passed between clinics.</p></div>
<div class="grid-4" style="margin-top:36px">{tc}</div></div></section>
<section class="section"><div class="wrap grid-3">
<div class="card icon-card reveal"><div class="ico">{ICON['rupee']}</div><h3>Honest pricing</h3><p class="muted">Starting prices are published on this website, and every plan is quoted in writing before treatment.</p></div>
<div class="card icon-card reveal d1"><div class="ico">{ICON['shield']}</div><h3>Sterilisation you can trust</h3><p class="muted">Instruments are cleaned and sterilised for each patient, and single-use items are used once only.</p></div>
<div class="card icon-card reveal d2"><div class="ico">{ICON['smile']}</div><h3>No pressure</h3><p class="muted">We explain your options, including doing nothing or something simpler, and let you decide.</p></div>
</div></section>
<section class="section tight"><div class="wrap">{reviews_cta()}</div></section>
{cta_band()}'''
    page("/about/", "About AG Dental, Miyapur | In-House Dental Specialists",
         "AG Dental in Miyapur, Hyderabad: a brand of AG Healthcare with in-house endodontist, orthodontist, periodontist-implantologist and pedodontist.",
         ab, active="/about/", trail=[("/about/","About")], priority="0.6")

    # ---------- contact ----------
    ct = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Book a visit</span><h1>Book your <em class="hl">appointment</em></h1>
<p class="lead">Call, WhatsApp or send the form, and we'll call you back during clinic hours. Walk-ins are welcome too. For implant and aligner consultations, booking ahead reserves specialist and scan time for you.</p></div></section>
<section class="section bg-white"><div class="wrap grid-2" style="align-items:start">
<div class="reveal">{book_form()}</div>
<div class="reveal d1"><div class="panel" style="background:var(--navy);color:#dbe6ef;border:0"><h3 style="color:#fff">Reach us directly</h3>
<ul class="info-list"><li>{ICON['phone']}<span><a href="tel:{TEL}">{PHONE}</a><br>Call or WhatsApp</span></li>
<li>{ICON['wa']}<span><a href="{wa("Hi AG Dental, I'd like to book an appointment.")}" target="_blank" rel="noopener">Chat on WhatsApp</a></span></li>
<li>{ICON['mail']}<span><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
<li>{ICON['pin']}<span>{'<br>'.join(ADDRESS_LINES)}<br><a href="{MAPS_URL}" target="_blank" rel="noopener">Get directions →</a></span></li>
<li>{ICON['clock']}<span>{HOURS}</span></li></ul></div>
<iframe class="map" style="margin-top:18px;min-height:300px" src="{MAP_EMBED}" loading="lazy" title="Map to AG Dental, Miyapur" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''
    page("/contact/", "Book an Appointment | AG Dental, Miyapur, Hyderabad | +91 98854 36838",
         "Book at AG Dental, Sriven Grand Mall, above ICICI Bank, Mayuri Nagar, Miyapur. Call or WhatsApp +91 98854 36838. Mon–Sat 10 AM–8 PM, Sunday by appointment.",
         ct, active="/contact/", trail=[("/contact/","Book a visit")], priority="0.8")

    # ---------- thank you ----------
    ty = f'''<section class="section"><div class="wrap narrow center reveal"><span class="eyebrow">Request received</span><h1>Thank you!</h1><p class="lead">We'll call you back during clinic hours ({HOURS}). Need us sooner? Call or WhatsApp.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-wa" href="{wa("Hi AG Dental, I just sent a booking request on your website.")}" target="_blank" rel="noopener">{ICON['wa']} WhatsApp</a></div></div></section>'''
    page("/thank-you/", "Thank You | AG Dental, Miyapur", "Your appointment request has been received.", ty)
    PAGES.pop()  # keep thank-you out of the sitemap
