from lib import *

FAQ = [
 ("How much does a dental implant cost at AG Dental?", "Single-tooth implants start from <b>₹13,500</b>. Full-mouth fixed teeth on implants start from ₹2,99,999. Your exact quote depends on the implant system, the type of crown and whether you need bone grafting. We give it to you in writing after an examination and X-ray, before any treatment starts."),
 ("Is root canal treatment painful?", "Not with modern anaesthesia. The tooth is fully numbed, so most patients feel pressure rather than pain. A root canal usually relieves the toothache that brought you in. Expect mild tenderness for a day or two, which ordinary painkillers handle."),
 ("Can I straighten my teeth without metal braces?", "Usually, yes. Clear aligners such as Invisalign treat most crowding, gaps and mild-to-moderate bite problems with removable, near-invisible trays. Our orthodontist will tell you honestly if braces would work better for your case."),
 ("Do you offer EMI?", "Yes. We accept cash, cards and UPI, and EMI options are available on larger treatments such as implants and aligners. Ask at the front desk for the current plans."),
 ("Do I need an appointment?", "Walk-ins are welcome Monday to Saturday, 10 AM to 8 PM. For implant and aligner consultations we recommend booking so the specialist and scan time are reserved for you. Sundays are by appointment only."),
 ("Where exactly is the clinic?", "First floor, Sriven Grand Mall, C-8, directly above ICICI Bank in Mayuri Nagar, Miyapur, close to Miyapur X Roads. It is easy to reach from Bachupally, Nizampet, Chandanagar, KPHB and Kondapur."),
]

def ctas(book_t, msg):
    return (f'<div class="btn-row hcta"><a class="btn btn-primary" href="/contact/?t={book_t}">Book a visit</a>'
            f'<a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener">{ICON["wa"]} WhatsApp</a>'
            f'<a class="btn btn-call" href="tel:{TEL}">{ICON["phone"]} Call now</a></div>')

def build():
    implant_hero = implant_svg('class="float assemble"')
    aligner_art = aligner_svg()
    rct_art = rct_svg().replace('id="rct-tooth"', 'id="rct-tooth" class="hero-rct"')
    CTAS_IMPLANT = ctas("Dental%20Implant", "Hi AG Dental, I'm interested in a dental implant (from ₹13,500). I'd like to book a consultation.")
    CTAS_ALIGNER = ctas("Clear%20Aligners", "Hi AG Dental, I'm interested in clear aligners / Invisalign (from ₹99,999). I'd like to book a consultation.")
    CTAS_RCT = ctas("Root%20Canal", "Hi AG Dental, I have tooth pain and I'd like to book a root canal check (from ₹3,999).")
    CTAS_GENERAL = ctas("General", "Hi AG Dental, I'd like to book a check-up / cleaning.")
    body = f'''
<section class="hero hero-slider" data-hslider aria-roledescription="carousel" aria-label="Treatments and prices"><div class="blob a"></div><div class="blob b"></div>
<div class="hs-track" tabindex="0">
<div class="hslide" data-i="0" role="group" aria-roledescription="slide" aria-label="1 of 4: Dental implants"><div class="wrap hero-grid">
<div class="reveal">
<span class="eyebrow">Dental implants · Miyapur</span>
<h1>Replace, straighten and save your teeth, <em class="hl rot" data-words="properly.|painlessly.|beautifully.|in Miyapur.">properly.</em></h1>
<div class="hprice"><span>Implants from</span><b>₹13,500</b><small>per tooth · placed by our implantologist</small></div>
<p class="lead">A fixed, natural-feeling replacement for a missing tooth, planned with digital X-ray and 3D imaging. Your exact quote is given in writing before treatment starts.</p>
{CTAS_IMPLANT}
</div>
<div class="hero-art reveal d2"><div class="panel" style="padding:24px;position:relative">
<div class="hotspots" data-hotspots style="max-width:340px;margin:0 auto">{implant_hero}
<button class="hs" style="left:50%;top:24%" data-title="Crown" data-text="Custom-shaded ceramic tooth, matched to your neighbouring teeth.">1</button>
<button class="hs" style="left:50%;top:48%" data-title="Abutment" data-text="Connects the crown to the implant, just under the gum line.">2</button>
<button class="hs" style="left:56%;top:72%" data-title="Titanium implant" data-text="Fuses with your jawbone over 3–6 months and works like a natural root.">3</button>
</div>
<div class="hs-info" style="margin-top:14px;min-height:0;padding:16px 18px;box-shadow:none"></div>
<div class="slide-tag">₹13,500<small>per implant</small></div>
</div></div>
</div></div>

<div class="hslide" data-i="1" role="group" aria-roledescription="slide" aria-label="2 of 4: Clear aligners"><div class="wrap hero-grid">
<div>
<span class="eyebrow">Invisalign® & clear aligners</span>
<h2 class="h1">Straighter teeth, <em class="hl">without anyone noticing</em></h2>
<div class="hprice"><span>Aligner plans from</span><b>₹99,999</b><small>full plan · certified Invisalign® provider</small></div>
<p class="lead">Near-invisible, removable trays for crowding, gaps and crooked teeth, planned and monitored by our orthodontist. See your result digitally before you start.</p>
{CTAS_ALIGNER}
</div>
<div class="hero-art"><div class="panel al-panel" style="padding:26px;position:relative">
<div class="al-art">{aligner_art}</div>
<div class="al-meta"><span class="al-m">Month 0</span><span class="al-s">Before treatment</span></div>
<div class="al-bar"><i></i></div>
<div class="slide-tag">₹99,999<small>full plan</small></div>
</div></div>
</div></div>

<div class="hslide" data-i="2" role="group" aria-roledescription="slide" aria-label="3 of 4: Root canal treatment"><div class="wrap hero-grid">
<div>
<span class="eyebrow">Painless root canal</span>
<h2 class="h1">Stop the toothache and <em class="hl">keep your tooth</em></h2>
<div class="hprice"><span>Root canal from</span><b>₹3,999</b><small>per tooth · often in one sitting</small></div>
<p class="lead">Rotary root canal treatment by our endodontist, under local anaesthesia. Most patients are back at work the same day.</p>
{CTAS_RCT}
</div>
<div class="hero-art"><div class="panel rc-panel" style="padding:26px;position:relative">
<div class="rc-art">{rct_art}</div>
<ol class="rc-steps"><li>Infected nerve</li><li>Numbed</li><li>Opened</li><li>Cleaned</li><li>Sealed</li><li>Crowned</li></ol>
<div class="slide-tag">₹3,999<small>per tooth</small></div>
</div></div>
</div></div>

<div class="hslide" data-i="3" role="group" aria-roledescription="slide" aria-label="4 of 4: Prices for everyday care"><div class="wrap hero-grid">
<div>
<span class="eyebrow">Published prices</span>
<h2 class="h1">Everyday care for the <em class="hl">whole family</em></h2>
<div class="hprice"><span>Cleaning from</span><b>₹999</b><small>scaling & polishing</small></div>
<p class="lead">Check-ups, cleaning, fillings, extractions, dentures, gum care and kids' dentistry. Starting prices are published openly; your final quote is confirmed after examination.</p>
{CTAS_GENERAL}
</div>
<div class="hero-art"><div class="panel price-board">
<h3>Starting prices</h3>
<ul>
<li><span>Scaling & polishing</span><b>₹999</b></li>
<li><span>Tooth-coloured filling</span><b>₹1,999</b></li>
<li><span>Root canal (per tooth)</span><b>₹3,999</b></li>
<li><span>Wisdom / molar extraction</span><b>₹3,999</b></li>
<li class="hot"><span>Dental implant (per tooth)</span><b>₹13,500</b></li>
<li><span>Full-mouth dentures</span><b>₹29,999</b></li>
<li><span>Clear aligners (full plan)</span><b>₹99,999</b></li>
<li><span>Full-mouth implants</span><b>₹2,99,999</b></li>
</ul>
<a href="/pricing/" class="small">See the full price list →</a>
</div></div>
</div></div>
</div>

<div class="hs-nav wrap">
<button class="hs-arrow prev" aria-label="Previous slide">‹</button>
<div class="hs-tabs" role="tablist">
<button role="tab" data-go="0"><b>Implants</b><span>₹13,500</span><i></i></button>
<button role="tab" data-go="1"><b>Aligners</b><span>₹99,999</span><i></i></button>
<button role="tab" data-go="2"><b>Root canal</b><span>₹3,999</span><i></i></button>
<button role="tab" data-go="3"><b>Everyday care</b><span>from ₹999</span><i></i></button>
</div>
<button class="hs-arrow next" aria-label="Next slide">›</button>
</div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">{''.join(f"<span>{t}</span>" for t in ["Single-tooth implants","Full-mouth fixed teeth","Invisalign & clear aligners","Single-sitting root canal","Rotary endodontics","Digital smile planning","Laser gum care","Kids' dentistry"]*2)}</div></div>

<section class="section"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Our three specialities</span><h2>Start with the problem you have</h2><p class="lead">Each treatment has its own in-depth guide, interactive tool and transparent starting price.</p></div>
<div class="pillars" style="margin-top:44px">
<a class="pillar reveal" href="/dental-implants/"><span class="tag">Most popular</span><div class="ico" style="background:var(--peach);color:var(--orange)">{ICON['tooth'].replace('<svg','<svg width="34" height="34"')}</div>
<h3>Dental implants</h3><p class="muted">For a missing tooth, several teeth or a whole arch. A fixed, natural-feeling replacement that protects your jawbone.</p>
<div class="price">₹13,500<small>starting price, per implant</small></div>
<ul><li>Single tooth to full-mouth fixed teeth</li><li>Planned with digital X-ray and 3D imaging</li><li>Placed by our periodontist-implantologist</li></ul><span class="go">Explore implants</span></a>
<a class="pillar reveal d1" href="/clear-aligners/"><div class="ico" style="background:var(--sky);color:var(--blue)">{ICON['smile'].replace('<svg','<svg width="34" height="34"')}</div>
<h3>Clear aligners & Invisalign</h3><p class="muted">Straighten crowded, gapped or crooked teeth with near-invisible trays you can take out to eat.</p>
<div class="price">₹99,999<small>starting price, full plan</small></div>
<ul><li>Certified Invisalign® provider</li><li>See your result digitally before you start</li><li>Planned and monitored by our orthodontist</li><li>No wires, fewer clinic visits</li></ul><span class="go">Explore aligners</span></a>
<a class="pillar reveal d2" href="/root-canal-treatment/"><div class="ico" style="background:var(--mint);color:var(--green)">{ICON['shield'].replace('<svg','<svg width="34" height="34"')}</div>
<h3>Painless root canal</h3><p class="muted">Stop the toothache and keep your natural tooth. Often done in one sitting, under local anaesthesia.</p>
<div class="price">₹3,999<small>starting price, per tooth</small></div>
<ul><li>Rotary instruments by our endodontist</li><li>Most patients are back at work the same day</li><li>Crowns made to protect the tooth afterwards</li></ul><span class="go">Explore root canal</span></a>
</div></div></section>

<section class="section bg-white"><div class="wrap">
<div class="center reveal"><span class="eyebrow">60-second smile quiz</span><h2>Not sure which treatment you need?</h2><p class="lead">Answer four quick questions and we'll point you to the right guide. It's not a diagnosis, just a good place to start.</p></div>
<div style="margin-top:36px">{quiz()}</div>
</div></section>

<section class="section bg-navy"><div class="wrap">
<div class="grid-2"><div class="reveal"><span class="eyebrow" style="color:#ffb38f">Why AG Dental</span><h2>Specialists for each treatment, in one clinic</h2>
<p>Most neighbourhood clinics have one general dentist doing everything. At AG Dental, root canals are done by an endodontist, aligners and braces by an orthodontist, implants and gum surgery by a periodontist-implantologist, and children are seen by a pedodontist.</p>
<p>That matters most in exactly the treatments we focus on, where precision decides how long the result lasts.</p></div>
<div class="stats reveal d1">
<div class="stat"><b data-count="4">4</b><span>in-house specialists</span></div>
<div class="stat"><b data-count="13500" data-suffix="">13,500</b><span>₹ starting price per implant</span></div>
<div class="stat"><b data-count="1">1</b><span>sitting for most root canals</span></div>
<div class="stat"><b data-count="6">6</b><span>days a week, 10 AM – 8 PM</span></div>
</div></div></div></section>

<section class="section" id="estimator"><div class="wrap">
<div class="center reveal" style="margin-bottom:36px"><span class="eyebrow">Transparent pricing</span><h2>See your starting price in seconds</h2><p class="lead">We publish our prices. Choose a treatment, set the number of teeth and send the estimate to us on WhatsApp to book.</p></div>
{estimator("implant")}
<p class="center" style="margin-top:22px"><a href="/pricing/">See the full price list →</a></p>
</div></section>

<section class="section bg-white"><div class="wrap">
<div class="center reveal"><span class="eyebrow">How it works</span><h2>Your first visit, step by step</h2></div>
<div class="grid-4" style="margin-top:40px">
<div class="card icon-card reveal"><div class="ico">{ICON['cal']}</div><span class="n">01</span><h3>Book or walk in</h3><p class="muted">Call, WhatsApp or use the form. Tell us what's bothering you.</p></div>
<div class="card icon-card reveal d1"><div class="ico">{ICON['scan']}</div><span class="n">02</span><h3>Examine & image</h3><p class="muted">A specialist examines you. We take a digital X-ray or scan only if it's needed.</p></div>
<div class="card icon-card reveal d2"><div class="ico">{ICON['rupee']}</div><span class="n">03</span><h3>Written plan & price</h3><p class="muted">You get your options, the timeline and the cost in writing. No pressure, no surprises.</p></div>
<div class="card icon-card reveal d3"><div class="ico">{ICON['smile']}</div><span class="n">04</span><h3>Treatment & follow-up</h3><p class="muted">Treatment at your pace, with follow-up visits to make sure it lasts.</p></div>
</div></div></section>

<section class="section"><div class="wrap grid-2">
<div class="reveal"><span class="eyebrow">Also at AG Dental</span><h2>Everyday care for the whole family</h2><p>Alongside our three main treatments, we look after your routine dental needs: cleanings, fillings, extractions, crowns and bridges, dentures, gum treatment and children's dentistry.</p>
<div class="btn-row"><a class="btn btn-ghost" href="/other-treatments/">See all treatments</a></div></div>
<div class="grid-2 reveal d1" style="gap:14px">
<div class="card"><h4>Scaling & polishing</h4><p class="muted small" style="margin:0">From ₹999</p></div>
<div class="card"><h4>Tooth-coloured fillings</h4><p class="muted small" style="margin:0">From ₹1,999</p></div>
<div class="card"><h4>Wisdom & molar extraction</h4><p class="muted small" style="margin:0">From ₹3,999</p></div>
<div class="card"><h4>Full-mouth dentures</h4><p class="muted small" style="margin:0">From ₹29,999</p></div>
</div></div></section>

<section class="section tight"><div class="wrap">{reviews_cta()}</div></section>

<section class="section bg-white"><div class="wrap narrow">
<div class="center reveal"><span class="eyebrow">Questions</span><h2>Answers before you visit</h2></div>
<div style="margin-top:30px" class="reveal">{faq_block(FAQ, "home-faq")}</div>
</div></section>

{cta_band()}

<section class="section bg-navy" id="visit"><div class="wrap grid-2" style="align-items:stretch">
<div class="reveal"><span class="eyebrow" style="color:#ffb38f">Visit us</span><h2>Above ICICI Bank, Mayuri Nagar</h2>
<ul class="info-list">
<li>{ICON['pin']}<span>{'<br>'.join(ADDRESS_LINES)}<br><a href="{MAPS_URL}" target="_blank" rel="noopener">Get directions →</a></span></li>
<li>{ICON['clock']}<span>{HOURS}</span></li>
<li>{ICON['phone']}<span><a href="tel:{TEL}">{PHONE}</a> (call or WhatsApp)</span></li>
<li>{ICON['car']}<span>Parking and access from the main Miyapur road</span></li></ul></div>
<div class="reveal d1"><iframe class="map" src="{MAP_EMBED}" loading="lazy" title="Map to AG Dental, Sriven Grand Mall, Miyapur" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''
    page("/", "AG Dental Miyapur | Dental Implants from ₹13,500, Aligners & Root Canal",
         "Dental implants from ₹13,500, Invisalign & clear aligners, and painless root canal from ₹3,999 in Miyapur, Hyderabad. In-house specialists. Call +91 98854 36838.",
         body, active=None, schema=[faq_schema(FAQ)], priority="1.0")
