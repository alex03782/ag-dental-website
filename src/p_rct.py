from lib import *

R_FAQ = [
 ("How much does a root canal cost at AG Dental?", "Root canal treatment starts from <b>₹3,999</b> per tooth. Front teeth with a single canal are at the lower end. Molars with three or four canals, re-treatments of an old root canal, and badly infected teeth cost more. A crown, if needed, is quoted separately. You'll know the full cost before we begin."),
 ("Is a root canal painful?", "The treatment itself shouldn't hurt. The tooth is fully numbed with local anaesthetic, and most patients say it feels like having a filling. It's the infection that causes the pain, and the root canal removes it. Mild tenderness for a day or two afterwards is normal."),
 ("Can a root canal be done in one sitting?", "Often, yes. With rotary instruments, many root canals are completed in a single 60–90 minute visit. Severely infected teeth, or teeth with complex canals, sometimes need two visits so medication can settle the infection in between."),
 ("Do I need a crown after a root canal?", "Usually, for back teeth (premolars and molars). A root-canal-treated tooth is more brittle and can crack under chewing forces, and a crown protects it. Front teeth often only need a filling."),
 ("Why not just pull the tooth out?", "Extraction is cheaper on the day, but it leaves a gap. Neighbouring teeth drift, the bone shrinks, and replacing the tooth with an implant or bridge later costs far more than saving it. Keeping your natural tooth is almost always the better choice when it can be saved."),
 ("How long does a root-canal-treated tooth last?", "With a good seal and a crown where needed, a treated tooth can last many years, often a lifetime. Regular check-ups and good brushing make the biggest difference."),
 ("Can I go to work after a root canal?", "Most people go back to work or college the same day. You'll be numb for a few hours, so avoid chewing on that side until the feeling comes back."),
 ("Is a root canal safe during pregnancy?", "Yes, when needed. The second trimester is usually the most comfortable time. Local anaesthetic is considered safe, and a dental X-ray uses a very low dose with shielding. Tell us you're pregnant, and we'll plan around it."),
 ("What is a re-root canal?", "If an old root canal has become re-infected, it can often be re-treated: the old filling material is removed, and the canals are cleaned and sealed again. It's more complex than a first root canal, but it can still save the tooth."),
]

STAGES = [
 ["1 · Infected nerve","Decay or a crack lets bacteria reach the soft pulp inside the tooth. It becomes inflamed or infected, causing lingering pain, sensitivity to heat or a swelling at the root tip."],
 ["2 · Painless numbing","Local anaesthetic numbs the tooth and the area around it. We wait until it's fully numb before starting, so you should feel pressure but not pain."],
 ["3 · Opening the tooth","A small opening is made in the top of the tooth to reach the pulp chamber. A rubber dam isolates the tooth and keeps it clean and dry."],
 ["4 · Cleaning the canals","Fine rotary files remove the infected pulp and shape each canal, while disinfecting solutions wash out the bacteria. An electronic apex locator measures each canal's length precisely."],
 ["5 · Sealing","The clean canals are filled and sealed with a rubber-like material (gutta-percha) so bacteria can't get back in. The opening is then closed with a filling."],
 ["6 · Protective crown","Back teeth usually get a crown to protect the treated tooth from cracking. You chew normally again, on your own natural tooth."],
]

def build():
    trail = [("/root-canal-treatment/", "Root canal treatment")]
    steps = "".join(f'<button type="button">{s[0].split(" · ")[1]}</button>' for s in STAGES)
    body = f'''
<section class="phero"><div class="blob a"></div><div class="wrap hero-grid">
<div class="reveal"><span class="eyebrow">Root canal treatment · Miyapur</span>
<h1>A painless root canal that <em class="hl">saves your tooth</em></h1>
<p class="lead">A toothache that keeps you up at night, pain when you bite, or a swelling on the gum: these usually mean the nerve inside the tooth is infected. A root canal removes the infection, stops the pain and keeps your own tooth. It's often done in a single sitting.</p>
<div class="price-tag"><b>₹3,999</b><span>starting price per tooth<br>under local anaesthesia</span></div>
<div class="btn-row"><a class="btn btn-primary" href="/contact/?t=Root%20Canal">Book an appointment today</a><a class="btn btn-ghost" href="/root-canal-treatment/do-i-need-a-root-canal/">Do I need one? Take the check</a></div>
<div class="kpis"><div><b>60–90 min</b><span>typical single sitting</span></div><div><b>Same day</b><span>back to work for most</span></div><div><b>Endodontist</b><span>root canal specialist</span></div></div></div>
<div class="reveal d2"><div class="panel" data-rct="{esc(json.dumps(STAGES, ensure_ascii=False))}">
<div style="max-width:250px;margin:0 auto">{rct_svg()}</div>
<div class="rct-steps">{steps}</div>
<div class="rct-txt hs-info" style="min-height:140px;box-shadow:none"></div>
<button class="btn btn-ghost btn-sm rct-play" type="button" style="margin-top:12px">▶ Play the whole procedure</button></div></div>
</div></section>

<section class="section bg-white"><div class="wrap with-toc">
<aside class="toc" aria-label="On this page"><b>On this page</b><a href="#what">What is a root canal</a><a href="#signs">Signs you may need one</a><a href="#myths">Myths vs facts</a><a href="#save">Root canal vs extraction</a><a href="#cost">Cost</a><a href="#faq">FAQ</a></aside>
<div class="prose">
<h2 id="what">What is a root canal?</h2>
<p>Inside every tooth, under the enamel and dentine, is soft tissue called the <b>pulp</b>. It contains the nerve and blood vessels and runs down through narrow channels in the roots, which are the root canals. When deep decay, a crack or repeated dental work lets bacteria reach the pulp, it becomes inflamed and then infected. It can't heal on its own.</p>
<p>Root canal treatment removes that infected tissue, disinfects the canals and seals them. The tooth no longer needs its nerve to function. It is held in place by its roots and the surrounding bone, exactly as before.</p>
<div class="callout blue"><b>Why see a specialist?</b> Molars can have three, four or more canals, some curved and narrower than a hair. A missed or badly cleaned canal is the most common reason a root canal fails. Our root canals are done by an <b>endodontist</b>, a dentist with specialist training in this treatment, using rotary instruments and electronic length measurement.</div>

<h2 id="signs">Signs you may need a root canal</h2>
<ul><li><b>Lingering pain</b> after hot or cold, lasting more than 30 seconds</li><li><b>Throbbing toothache</b> that wakes you at night or comes on by itself</li><li><b>Pain on biting</b> or when tapping the tooth</li><li>A <b>pimple or boil on the gum</b> near the tooth, sometimes leaking a bad taste</li><li><b>Swelling</b> of the gum or face</li><li>A tooth that has turned <b>grey or dark</b> after an injury</li></ul>
<p>Sometimes there are no symptoms at all, and the infection is found on a routine X-ray. <a href="/root-canal-treatment/do-i-need-a-root-canal/">Try our 2-minute symptom check →</a></p>
</div></div></section>

<section class="section" id="myths"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Myths vs facts</span><h2>What people get wrong about root canals</h2></div>
<div class="grid-2" style="margin-top:34px;gap:18px">
<div class="card reveal"><h4 style="color:#c43c3c">Myth: "Root canals are extremely painful."</h4><p class="muted" style="margin:0"><b style="color:var(--green)">Fact:</b> with modern anaesthesia it feels much like a filling. The infection is what hurts, and the treatment relieves it.</p></div>
<div class="card reveal d1"><h4 style="color:#c43c3c">Myth: "It takes many visits."</h4><p class="muted" style="margin:0"><b style="color:var(--green)">Fact:</b> many root canals are finished in one 60–90 minute sitting with rotary instruments.</p></div>
<div class="card reveal"><h4 style="color:#c43c3c">Myth: "Pulling the tooth is better."</h4><p class="muted" style="margin:0"><b style="color:var(--green)">Fact:</b> your own tooth is hard to beat. Extraction leads to drifting teeth and bone loss, and replacing the tooth costs far more.</p></div>
<div class="card reveal d1"><h4 style="color:#c43c3c">Myth: "The pain went away, so it healed."</h4><p class="muted" style="margin:0"><b style="color:var(--green)">Fact:</b> pain can stop when the nerve dies, but the infection stays and can spread to the bone. Get it checked.</p></div>
</div></div></section>

<section class="section bg-white" id="save"><div class="wrap narrow prose reveal">
<span class="eyebrow">Save or extract?</span><h2>Root canal vs extraction</h2>
<div class="table-wrap"><table><tr><th></th><th>Root canal + crown</th><th>Extraction</th></tr>
<tr><td>Keeps your natural tooth</td><td>Yes</td><td>No</td></tr>
<tr><td>Teeth drift into the gap</td><td>No</td><td>Over time, yes</td></tr>
<tr><td>Jawbone shrinks</td><td>No</td><td>Yes</td></tr>
<tr><td>Cost today</td><td>From ₹3,999 + crown</td><td>Lower</td></tr>
<tr><td>Cost to replace the tooth later</td><td>Not needed</td><td>Implant from ₹13,500, or a bridge</td></tr></table></div>
<p>Sometimes a tooth truly can't be saved, for example with a vertical root fracture or too little tooth left to restore. Then extraction and an <a href="/dental-implants/">implant</a> is the right path, and we'll tell you so plainly.</p>
</div></section>

<section class="section" id="cost"><div class="wrap grid-2" style="align-items:start">
<div class="prose reveal"><span class="eyebrow">Cost</span><h2>Root canal cost</h2><p>Root canal treatment at AG Dental starts from <b>₹3,999</b> per tooth. The price depends on:</p>
<ul><li><b>Which tooth:</b> front teeth usually have one canal, molars three or more</li><li><b>First treatment or re-treatment</b> of an older root canal</li><li><b>The crown</b> afterwards, if your tooth needs one</li></ul><p><a href="/root-canal-treatment/cost/">Full root canal cost guide →</a></p></div>
<div class="reveal d1">{estimator("rct", "Estimate your root canal cost")}</div></div></section>

<section class="section bg-white" id="faq"><div class="wrap narrow">
<div class="center reveal"><span class="eyebrow">Root canal FAQ</span><h2>Everything you wanted to ask</h2></div>
<div class="reveal" style="margin-top:28px">{faq_block(R_FAQ, "rct-faq", search=True)}</div></div></section>
<section class="section tight"><div class="wrap">{related([("/root-canal-treatment/do-i-need-a-root-canal/","Do I need a root canal?","2-minute symptom check"),("/root-canal-treatment/cost/","Root canal cost","From ₹3,999"),("/root-canal-treatment/aftercare/","After your root canal","Recovery guide")])}</div></section>
{cta_band("In pain right now? We can usually see you today.", "Call or WhatsApp us. Walk-ins are welcome Monday to Saturday, 10 AM – 8 PM, and emergencies are prioritised.")}'''
    page("/root-canal-treatment/", "Painless Root Canal Treatment in Miyapur | From ₹3,999 | AG Dental",
         "Painless, often single-sitting root canal treatment in Miyapur, Hyderabad from ₹3,999. Done by an endodontist with rotary instruments. Walk-ins welcome for tooth pain.",
         body, active="/root-canal-treatment/", trail=trail, schema=[faq_schema(R_FAQ)], priority="0.95")

    # ---------- symptom checker ----------
    syms = [
      (1,"Short, sharp twinge with cold that goes away within seconds"),
      (1,"Sensitivity when eating sweets"),
      (1,"A visible hole, dark spot or broken filling"),
      (2,"Pain with hot or cold that lingers for 30 seconds or more"),
      (2,"Throbbing pain that comes on by itself or wakes me at night"),
      (2,"Pain when biting down or tapping the tooth"),
      (2,"A pimple, boil or bad-tasting discharge on the gum"),
      (2,"Tooth has turned grey or dark"),
      (2,"Pain went away suddenly after days of toothache"),
      (3,"Facial swelling that is spreading, or fever"),
      (3,"Difficulty swallowing, breathing or opening my mouth"),
    ]
    sl = "".join(f'<label><input type="checkbox" data-w="{w}"><span>{t}</span></label>' for w, t in syms)
    chk = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">2-minute symptom check</span><h1>Do I need a <em class="hl">root canal?</em></h1>
<p class="lead">Tick everything that matches how your tooth feels. You'll see how urgently you should be seen and what's likely going on.</p></div></section>
<section class="section bg-white"><div class="wrap narrow"><div class="panel reveal" data-sym>
<div class="sym-list">{sl}</div><div class="sym-out" aria-live="polite"></div></div>
<p class="note" style="margin-top:14px">This tool gives general guidance only and is not a diagnosis. A dentist's examination and X-ray are needed to confirm whether you need a root canal.</p></div></section>
<section class="section"><div class="wrap narrow prose reveal"><h2>What your symptoms usually mean</h2>
<h3>Short twinges with cold</h3><p>Often <b>reversible</b>: exposed root surfaces, a small cavity or a worn filling. Usually fixed with a filling, a desensitising treatment or gum care, not a root canal.</p>
<h3>Lingering or spontaneous pain</h3><p>Typical of <b>irreversible pulpitis</b>: the nerve is inflamed beyond recovery. A root canal is usually the treatment that saves the tooth.</p>
<h3>Pain on biting, gum boil, swelling</h3><p>Usually means the infection has reached the tip of the root, an <b>abscess</b>. It needs prompt treatment: a root canal, or sometimes extraction, plus antibiotics if it is spreading.</p>
<h3>Pain that suddenly stopped</h3><p>This can mean the nerve has died. It doesn't mean the problem has gone. The infection can keep spreading silently into the bone.</p>
<div class="callout red"><b>Emergency signs:</b> swelling that is spreading towards the eye or neck, fever, or difficulty breathing, swallowing or opening your mouth. Go to the nearest hospital emergency department straight away, then call us.</div>
<h2>While you wait for your appointment</h2><ul><li>An over-the-counter painkiller you normally tolerate, taken as directed on the pack</li><li>Avoid chewing on that side and avoid very hot or cold food</li><li>Don't put aspirin or clove oil directly on the gum. It can burn the tissue.</li><li>Don't start leftover antibiotics on your own. They don't fix the tooth and can mask the infection.</li></ul>
</div></section>
{cta_band("Tooth pain? Get it checked today", "Walk in Monday to Saturday, 10 AM – 8 PM, or call ahead and we'll fit you in as soon as we can.")}'''
    page("/root-canal-treatment/do-i-need-a-root-canal/", "Do I Need a Root Canal? 2-Minute Symptom Check | AG Dental Miyapur",
         "Tooth pain, sensitivity, swelling or a gum boil? Use our interactive symptom checker to see whether you may need a root canal and how urgently to see a dentist.",
         chk, active="/root-canal-treatment/", trail=trail+[("/root-canal-treatment/do-i-need-a-root-canal/","Do I need a root canal?")], priority="0.85")

    # ---------- cost ----------
    CF = [
      ("Why do molars cost more than front teeth?", "Molars have three or four canals, sometimes more, which are often curved and harder to reach. That means more time, more instruments and more skill than a single-canal front tooth."),
      ("Is the crown included?", "No, the crown is a separate item. You'll know whether your tooth needs one, and what it costs, before treatment starts."),
      ("Is a root canal cheaper than an implant?", "Yes, much cheaper. A root canal starts from ₹3,999 and an implant from ₹13,500, plus the cost of removing the tooth. Saving the tooth is almost always the more economical choice."),
    ]
    cost = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Root canal cost · Hyderabad</span><h1>Root canal cost in Hyderabad, <em class="hl">explained</em></h1>
<p class="lead">At AG Dental, root canal treatment starts from <b>₹3,999</b> per tooth. Here's what affects the price, and why saving the tooth usually costs less in the long run.</p></div></section>
<section class="section bg-white"><div class="wrap">{estimator("rct", "Your root canal estimate")}</div></section>
<section class="section"><div class="wrap narrow prose reveal">
<h2>AG Dental root canal prices</h2>
<div class="table-wrap"><table><tr><th>Treatment</th><th class="price">Starting price</th></tr>
<tr class="hot"><td><b>Root canal treatment (per tooth)</b></td><td class="price">₹3,999</td></tr>
<tr><td>Re-treatment of an old root canal</td><td class="price">On examination</td></tr>
<tr><td>Crown after a root canal</td><td class="price">On examination</td></tr>
<tr><td>Tooth-coloured filling (if no root canal needed)</td><td class="price">₹1,999</td></tr>
<tr><td>Extraction (if the tooth can't be saved)</td><td class="price">₹3,999</td></tr></table></div>
<h2>The real cost of not treating it</h2><p>A small cavity costs a filling. Left alone, it becomes a root canal. Left longer, the tooth may be lost and need an implant. Treating early is always the cheapest option.</p>
</div></section>
<section class="section bg-white"><div class="wrap narrow">{faq_block(CF, "rcf")}</div></section>
{cta_band("Get a clear price for your tooth", "An examination and X-ray show exactly what your tooth needs, and you get the full cost before we start.")}'''
    page("/root-canal-treatment/cost/", "Root Canal Cost in Hyderabad | From ₹3,999 per Tooth | AG Dental Miyapur",
         "Root canal treatment cost in Hyderabad: AG Dental starts from ₹3,999 per tooth. What affects the price, crowns, re-treatment, and why saving the tooth costs less.",
         cost, active="/root-canal-treatment/", trail=trail+[("/root-canal-treatment/cost/","Root canal cost")], schema=[faq_schema(CF)], priority="0.85")

    # ---------- aftercare ----------
    after = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">After your root canal</span><h1>Root canal aftercare: <em class="hl">what's normal, what isn't</em></h1>
<p class="lead">Most people feel better within a day or two. Here's how to look after the tooth until it's fully restored.</p></div></section>
<section class="section bg-white"><div class="wrap grid-3">
<div class="card reveal"><span class="n">First few hours</span><h3>While you're numb</h3><ul><li>Don't eat until the numbness wears off, so you don't bite your cheek or tongue</li><li>Take the painkiller we advise before the anaesthetic fades</li></ul></div>
<div class="card reveal d1"><span class="n">Days 1–3</span><h3>Mild tenderness is normal</h3><ul><li>The tooth may feel bruised when you bite</li><li>Chew on the other side</li><li>Brush and floss normally</li></ul></div>
<div class="card reveal d2"><span class="n">Until your crown</span><h3>Protect the tooth</h3><ul><li>A treated back tooth is brittle until it's crowned</li><li>Avoid hard food (nuts, bones, ice) on that side</li><li>Don't delay the crown appointment</li></ul></div>
</div></section>
<section class="section"><div class="wrap narrow prose reveal">
<div class="callout red"><b>Call us if you have:</b> severe pain that gets worse after day 3, swelling inside or outside the mouth, a rash or itching after taking medicine, a temporary filling that has fallen out, or a bite that feels high. Phone or WhatsApp <a href="tel:{TEL}">{PHONE}</a>.</div>
<h2>Making your root canal last</h2><ul><li>Get the final crown or filling done on time. A leaking temporary filling is a common cause of re-infection.</li><li>Brush twice a day, clean between your teeth, and have six-monthly check-ups.</li><li>Grind your teeth? A night guard protects crowned and root-treated teeth.</li></ul>
</div></section>
{cta_band("Questions after treatment?", "WhatsApp us during clinic hours. We'd rather hear from you early.")}'''
    page("/root-canal-treatment/aftercare/", "After a Root Canal: Recovery & Aftercare Guide | AG Dental Miyapur",
         "What to expect after root canal treatment: numbness, tenderness, eating, when to get the crown, and warning signs to call your dentist about.",
         after, active="/root-canal-treatment/", trail=trail+[("/root-canal-treatment/aftercare/","Aftercare")], priority="0.7")
