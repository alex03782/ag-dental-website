from lib import *

AL_FAQ = [
 ("How much do clear aligners cost at AG Dental?", "Clear aligner plans start from <b>₹99,999</b>. Mild cases (small gaps or minor crowding) sit at the lower end, while complex bite corrections that need more trays cost more. Your price is fixed in writing once your digital plan is ready."),
 ("Is Invisalign different from other clear aligners?", "Invisalign is the best-known brand of clear aligner. Other reputable systems work on the same principle: a series of custom trays moves your teeth in small planned steps. The brand matters less than the orthodontist planning your case and how consistently you wear the trays. AG Dental is a certified Invisalign® provider, and we'll explain which system suits your case and what each costs."),
 ("How many hours a day do I have to wear aligners?", "20 to 22 hours a day. You take them out only to eat, drink anything other than water, and brush. Wearing them less is the most common reason treatment takes longer than planned."),
 ("Do aligners hurt?", "Each new set feels tight for a day or two. That pressure is the trays moving your teeth. Most people describe it as discomfort rather than pain, and it is usually milder than having braces tightened."),
 ("How long does aligner treatment take?", "Mild cases can finish in about 4–8 months. Typical cases take 8–14 months, and complex bite corrections 12–24 months. Your digital plan shows the expected number of trays before you commit."),
 ("Can aligners fix an overbite or underbite?", "Many mild-to-moderate bite problems, yes, often with small elastics. Severe skeletal problems may need braces or jaw surgery. Our orthodontist will tell you honestly what aligners can and can't achieve for you."),
 ("Will people notice I'm wearing them?", "Very rarely. Aligners are thin and transparent. Small tooth-coloured bumps called attachments are bonded to some teeth to help the trays grip, and they are barely visible."),
 ("What happens after treatment?", "You wear a retainer, usually full-time for a short period and then at night, long-term. Teeth naturally try to drift back, and retainers are what keep your result."),
 ("Am I too old for aligners?", "No. Adults of any age with healthy gums can straighten their teeth. Many of our aligner patients are in their 30s, 40s and 50s."),
 ("Can teenagers have aligners?", "Yes, once most adult teeth have come through. Teen-specific aligner options exist. Our orthodontist and pedodontist will assess growth before deciding."),
]

def build():
    trail = [("/clear-aligners/", "Clear aligners")]
    body = f'''
<section class="phero"><div class="blob a"></div><div class="wrap hero-grid">
<div class="reveal"><span class="eyebrow">Certified Invisalign® provider · Miyapur</span>
<h1>Straighter teeth, <em class="hl">without anyone noticing</em></h1>
<p class="lead">Clear aligners are thin, removable trays that move your teeth step by step into a planned position. There are no wires or brackets, you take them out to eat, and you can see your expected result on screen before you begin.</p>
<div class="price-tag"><b>₹99,999</b><span>starting price<br>complete aligner plan</span></div>
<div class="btn-row"><a class="btn btn-primary" href="/contact/?t=Clear%20Aligners">Book aligner consultation</a><a class="btn btn-wa" href="{wa("Hi AG Dental, I'd like to know more about clear aligners / Invisalign.")}" target="_blank" rel="noopener">{ICON['wa']} Ask on WhatsApp</a></div>
<div class="kpis"><div><b>20–22 h</b><span>daily wear</span></div><div><b>1–2 wks</b><span>per set of trays</span></div><div><b>4–24 mo</b><span>depending on your case</span></div></div></div>
<div class="reveal d2"><div class="aligner-sim" data-aligner>{aligner_svg()}
<label class="field-l" for="sim" style="margin-top:14px">Drag to move through treatment <span class="sim-month">Month 0</span></label>
<input id="sim" type="range" min="0" max="12" value="0" step="1">
<div class="sim-meta"><span class="sim-stage"></span></div>
<p class="note" style="margin-top:8px">Illustration only. Your own plan shows your teeth and your timeline.</p></div></div>
</div></section>

<section class="section bg-white"><div class="wrap">
<div class="center reveal"><span class="eyebrow">What aligners can fix</span><h2>Common problems we straighten</h2><p class="lead">Most adults who want straighter teeth fall into one of these groups. Many have a mix.</p></div>
<div class="grid-3" style="margin-top:36px">
<div class="card reveal"><span class="n">Crowding</span><h3>Overlapping teeth</h3><p class="muted">Crowded teeth trap food and plaque, are harder to clean and wear unevenly. Aligners create space and line them up.</p></div>
<div class="card reveal d1"><span class="n">Spacing</span><h3>Gaps between teeth</h3><p class="muted">A gap between the front teeth, or spaces anywhere in the arch. Usually among the quickest cases to close.</p></div>
<div class="card reveal d2"><span class="n">Relapse</span><h3>Teeth moved after braces</h3><p class="muted">Had braces as a teen and stopped wearing your retainer? Short aligner courses are ideal for re-straightening.</p></div>
<div class="card reveal"><span class="n">Overbite</span><h3>Deep bite</h3><p class="muted">Upper teeth overlapping the lower ones too much. Mild to moderate cases respond well to aligners with elastics.</p></div>
<div class="card reveal d1"><span class="n">Crossbite</span><h3>Teeth biting inside</h3><p class="muted">Some upper teeth bite inside the lower ones, which can cause uneven wear and gum recession.</p></div>
<div class="card reveal d2"><span class="n">Open bite</span><h3>Front teeth don't meet</h3><p class="muted">The front teeth don't touch when you bite. Aligners can often treat this, and sometimes better than braces.</p></div>
</div></div></section>

<section class="section"><div class="wrap">
<div class="center reveal" style="margin-bottom:36px"><span class="eyebrow">Interactive timeline</span><h2>From scan to straight smile</h2></div>
<div class="journey panel reveal" data-journey><ul class="journey-list" role="tablist">
<li><button type="button"><i>1</i><span>Consultation<small>Is it right for you?</small></span></button></li>
<li><button type="button"><i>2</i><span>Records & scan<small>Photos, X-rays, impressions</small></span></button></li>
<li><button type="button"><i>3</i><span>Your digital plan<small>See it before you start</small></span></button></li>
<li><button type="button"><i>4</i><span>Fitting day<small>Attachments & first trays</small></span></button></li>
<li><button type="button"><i>5</i><span>Wear & switch<small>New trays every 1–2 weeks</small></span></button></li>
<li><button type="button"><i>6</i><span>Retainers<small>Lock in your result</small></span></button></li></ul><div>
<div class="journey-pane"><span class="when">Visit 1</span><h3>Consultation with our orthodontist</h3><p>We look at your teeth, bite and gums, and talk about what bothers you. If aligners aren't the best option for your case, we'll tell you, and explain what is.</p><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Visit 1–2</span><h3>Records</h3><p>Photographs, X-rays and a precise impression or digital scan of your teeth. Any cavities or gum problems are treated first, because aligners should go onto a healthy mouth.</p><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">~2–3 weeks later</span><h3>Your 3D treatment plan</h3><p>The orthodontist plans every movement in software. You see the expected result and the number of trays, and get your fixed price, before you commit.</p><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Fitting visit</span><h3>Attachments and your first trays</h3><p>Small tooth-coloured bumps (attachments) are bonded to some teeth to help the trays grip. Sometimes a tiny amount of enamel is polished between teeth to make space (IPR). Then you get your first trays and a lesson in putting them in and taking them out.</p><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Months of treatment</span><h3>Wear, switch, check</h3><p>Wear each set 20–22 hours a day and move to the next one every 1–2 weeks as instructed. You visit us every 6–10 weeks so we can check progress. If teeth lag behind, refinement trays fine-tune the result.</p><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">After treatment</span><h3>Retainers</h3><p>Attachments are polished off and retainers are made. Wear them as instructed: full-time at first, then at night for the long term. This step is what keeps your teeth straight.</p><a class="btn btn-primary btn-sm" href="/contact/?t=Clear%20Aligners">Start with a consultation</a></div>
</div></div></div></section>

<section class="section bg-white"><div class="wrap grid-2" style="align-items:start">
<div class="prose reveal"><span class="eyebrow">Cost</span><h2>Aligner cost at AG Dental</h2>
<p>Complete aligner plans start from <b>₹99,999</b>. That includes the orthodontist's planning, your series of trays, attachments and progress visits. Retainers at the end and any refinement trays are explained up front, so there are no surprises.</p>
<p>Where your case sits in the range depends mainly on how many trays it needs, which depends on how far your teeth have to move.</p>
<div class="table-wrap"><table><tr><th>Case type</th><th>Typical duration</th></tr><tr><td>Mild (small gaps, minor crowding, relapse)</td><td>About 4–8 months</td></tr><tr><td>Moderate crowding or spacing</td><td>About 8–14 months</td></tr><tr><td>Complex bite correction</td><td>About 12–24 months</td></tr></table></div>
<p><a href="/clear-aligners/cost/">Full aligner cost guide →</a></p></div>
<div class="reveal d1">{estimator("aligner", "Estimate your aligner cost")}</div></div></section>

<section class="section"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Daily life</span><h2>The rules that make aligners work</h2></div>
<div class="grid-4" style="margin-top:34px">
<div class="card reveal"><h4>⏱ Wear 20–22 hours</h4><p class="muted small">Out only to eat, drink and brush. Wear time is the single biggest factor in your result.</p></div>
<div class="card reveal d1"><h4>💧 Only water with trays in</h4><p class="muted small">Tea, coffee and soft drinks under the trays stain them and bathe your teeth in sugar or acid.</p></div>
<div class="card reveal d2"><h4>🪥 Brush before putting them back</h4><p class="muted small">Otherwise food gets trapped against your teeth for hours.</p></div>
<div class="card reveal d3"><h4>📦 Use the case</h4><p class="muted small">Most lost aligners end up wrapped in a tissue and thrown away by mistake.</p></div>
</div>
<p class="center" style="margin-top:20px"><a href="/clear-aligners/living-with-aligners/">Living with aligners: the complete guide →</a></p>
</div></section>

<section class="section bg-white"><div class="wrap narrow">
<div class="center reveal"><span class="eyebrow">Aligner FAQ</span><h2>Your questions, answered</h2></div>
<div class="reveal" style="margin-top:28px">{faq_block(AL_FAQ, "al-faq", search=True)}</div></div></section>
<section class="section tight"><div class="wrap">{related([("/clear-aligners/aligners-vs-braces/","Aligners vs braces","Which is right for you?"),("/clear-aligners/cost/","Aligner cost","From ₹99,999"),("/clear-aligners/living-with-aligners/","Living with aligners","Food, cleaning, wear-time")])}</div></section>
{cta_band("See your future smile before you start", "Book an aligner consultation. If you're suitable, we'll take your records and show you a 3D plan of your result.")}'''
    page("/clear-aligners/", "Invisalign & Clear Aligners in Miyapur, Hyderabad | From ₹99,999 | AG Dental",
         "Straighten teeth without braces. Clear aligners and Invisalign in Miyapur from ₹99,999, planned digitally by an orthodontist. See your result before you start.",
         body, active="/clear-aligners/", trail=trail, schema=[faq_schema(AL_FAQ)], priority="0.95")

    # ---------- cost ----------
    CF = [
      ("Are cheaper online aligner kits worth it?", "Mail-order aligners skip the in-person examination. Hidden problems such as gum disease, cavities or root issues can be missed, and nobody is checking how your teeth are moving. A clinic-supervised plan costs more, but an orthodontist plans your case and monitors it in person."),
      ("Is the price fixed?", "Your price is confirmed in writing once your digital plan is ready, before you pay for trays. It states what is included, such as refinements and retainers."),
      ("Can I pay in instalments?", "Yes. EMI options are available on aligner treatment. Ask the front desk for the current plans."),
    ]
    cost = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Clear aligner cost · Hyderabad</span><h1>How much do clear aligners cost in Hyderabad?</h1>
<p class="lead">At AG Dental, complete clear aligner plans start from <b>₹99,999</b>. Here is what's included, what changes the price, and how aligners compare on cost with braces.</p></div></section>
<section class="section bg-white"><div class="wrap">{estimator("aligner", "Your aligner estimate")}</div></section>
<section class="section"><div class="wrap narrow prose reveal">
<h2>What's included in an aligner fee?</h2>
<ul><li>Orthodontic examination, records and digital planning</li><li>The full series of aligner trays for your plan</li><li>Attachments and any enamel polishing (IPR) needed</li><li>Progress check visits during treatment</li></ul>
<p>Ask us how refinement trays and end-of-treatment retainers are handled in your plan. We put it in writing.</p>
<h2>What makes one case cost more than another?</h2>
<ol><li><b>Number of trays:</b> bigger movements need more stages.</li><li><b>Bite correction:</b> fixing an overbite or crossbite takes longer than closing a small gap.</li><li><b>Aligner system:</b> Invisalign and other reputable brands are priced differently.</li><li><b>Preparatory work:</b> fillings or gum treatment needed first.</li></ol>
<h2>Aligners vs braces: cost</h2>
<p>Metal braces generally cost less upfront than aligners, and ceramic braces sit in between. Aligners cost more but are nearly invisible, removable and usually need fewer emergency visits for broken wires. See the <a href="/clear-aligners/aligners-vs-braces/">full comparison</a>.</p>
</div></section>
<section class="section bg-white"><div class="wrap narrow">{faq_block(CF, "acf")}</div></section>
{cta_band("Get your exact aligner price", "Your fixed quote comes with your 3D plan, so you know the result, the timeline and the cost before you start.")}'''
    page("/clear-aligners/cost/", "Clear Aligners & Invisalign Cost in Hyderabad | From ₹99,999 | AG Dental Miyapur",
         "Clear aligner and Invisalign cost in Hyderabad: AG Dental plans start from ₹99,999. What's included, what changes the price, EMI, and aligners vs braces cost.",
         cost, active="/clear-aligners/", trail=trail+[("/clear-aligners/cost/","Aligner cost")], schema=[faq_schema(CF)], priority="0.85")

    # ---------- vs braces ----------
    vdata = {
      "look":[["Nearly invisible",10],["Metal: very visible. Ceramic: tooth-coloured, less visible",4]],
      "comfort":[["Smooth plastic, pressure for 1–2 days per set",8],["Brackets can rub the cheeks, soreness after tightening",5]],
      "food":[["No restrictions, trays come out to eat",10],["Avoid hard and sticky food that breaks brackets",4]],
      "clean":[["Brush and floss normally",9],["Cleaning around wires takes extra time and tools",5]],
      "discipline":[["Depends on you wearing them 20–22 h/day",5],["Always working, fixed in place",10]],
      "complex":[["Most mild–moderate cases, many complex ones",7],["Handles the widest range, including severe cases",10]],
      "cost":[["From ₹99,999",5],["Usually lower upfront",8]],
    }
    vt = [("look","Appearance"),("comfort","Comfort"),("food","Food"),("clean","Cleaning"),("discipline","Self-discipline"),("complex","Complex cases"),("cost","Cost")]
    vs = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Aligners vs braces</span><h1>Clear aligners or braces: <em class="hl">which suits you?</em></h1>
<p class="lead">Both straighten teeth well. The right choice depends on your case, your lifestyle and how disciplined you'll be. Tap a factor to compare.</p></div></section>
<section class="section bg-white"><div class="wrap"><div class="panel reveal" data-compare="{esc(json.dumps(vdata, ensure_ascii=False))}">
<div class="cmp-tabs">{''.join(f'<button type="button" data-k="{k}">{l}</button>' for k, l in vt)}</div>
<div class="cmp-grid" style="grid-template-columns:1fr 1fr">
<div class="cmp-col"><h4>Clear aligners</h4><p class="muted small">Invisalign & other systems</p><div class="val"></div><div class="meter"><i></i></div></div>
<div class="cmp-col"><h4>Braces</h4><p class="muted small">Metal or ceramic</p><div class="val"></div><div class="meter"><i></i></div></div>
</div></div></div></section>
<section class="section"><div class="wrap grid-2">
<div class="card reveal"><h3>Aligners are usually better if…</h3><ul><li>You're an adult or teen who cares about appearance at work or college</li><li>You'll reliably wear them 20–22 hours a day</li><li>Your case is mild to moderate crowding, spacing or relapse</li><li>You play sport or wind instruments</li></ul></div>
<div class="card reveal d1"><h3>Braces are usually better if…</h3><ul><li>You have a severe bite problem or large tooth rotations</li><li>You (or your child) may struggle to wear removable trays consistently</li><li>Budget is the top priority</li><li>You'd prefer not to have to remember anything</li></ul></div>
</div>
<div class="wrap narrow prose" style="margin-top:40px"><h2>Metal vs ceramic braces</h2><p>Metal braces are the most robust and economical. Ceramic braces use tooth-coloured brackets that blend in better but can stain and are slightly bulkier. Both are fixed and supervised by our orthodontist. Ask for current prices at your consultation.</p></div></section>
{cta_band("Let our orthodontist decide with you", "In one consultation we'll show you which option will work for your teeth, and what each would cost.")}'''
    page("/clear-aligners/aligners-vs-braces/", "Clear Aligners vs Braces: Which Is Right for You? | AG Dental Miyapur",
         "Invisalign and clear aligners vs metal or ceramic braces, compared on appearance, comfort, food, cleaning, complex cases and cost. Interactive guide from AG Dental, Miyapur.",
         vs, active="/clear-aligners/", trail=trail+[("/clear-aligners/aligners-vs-braces/","Aligners vs braces")], priority="0.8")

    # ---------- living with aligners ----------
    live = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Living with aligners</span><h1>Living with aligners: <em class="hl">eating, cleaning and wear-time</em></h1>
<p class="lead">Aligners only work while they're in your mouth. These are the habits that keep your treatment on schedule.</p></div></section>
<section class="section bg-white"><div class="wrap"><div class="panel reveal" data-wear style="max-width:760px;margin:0 auto">
<span class="eyebrow">Wear-time check</span><h3>How many hours are your aligners out each day?</h3>
<label class="field-l" for="wt">Hours out of the mouth <span class="wt-v">2 h</span></label>
<input id="wt" type="range" min="0" max="12" value="2" step="0.5">
<div class="sym-out on l0 wt-out" style="margin-top:16px"></div></div></div></section>
<section class="section"><div class="wrap narrow prose reveal">
<h2>Eating and drinking</h2><ul><li>Take the trays out for every meal and snack, and for any drink except plain water.</li><li>Group your snacking. Constant grazing means constant tray removal and lost wear time.</li><li>Brush, or at least rinse thoroughly, before putting the trays back in.</li><li>Hot tea or coffee can warp the trays. Never drink it with them in.</li></ul>
<h2>Cleaning your trays</h2><ul><li>Rinse in cool water every time you take them out.</li><li>Brush the trays gently, morning and night, with a soft brush and plain soap. Toothpaste is abrasive and makes them cloudy.</li><li>Never use hot water, which can distort them.</li></ul>
<h2>When a new set feels tight</h2><p>That's normal for 1–2 days and means the trays are working. Switching to a new set at bedtime lets you sleep through the tightest part. Chewies (small foam cylinders) help the trays seat fully.</p>
<h2>Lost or broken tray?</h2><p>Call us. Usually you move to the next set or go back to the previous one while a replacement is made. Don't go without trays for days, because teeth can start to move back.</p>
<h2>Travel, weddings and festivals</h2><p>Carry your case, a travel toothbrush and your next set. For a big event you can take them out for the meal, then brush and put them back. Long gaps every day add up, though.</p>
</div></section>
{cta_band("Thinking about aligners?", "Book a consultation to see whether aligners suit your teeth and lifestyle.")}'''
    page("/clear-aligners/living-with-aligners/", "Living With Clear Aligners: Eating, Cleaning & Wear-Time Guide | AG Dental",
         "Practical guide to life with Invisalign or clear aligners: 22-hour wear-time check, eating and drinking rules, cleaning trays, tight new sets, and lost aligners.",
         live, active="/clear-aligners/", trail=trail+[("/clear-aligners/living-with-aligners/","Living with aligners")], priority="0.7")
