from lib import *

IMPL_FAQ = [
 ("How much does a dental implant cost in Hyderabad at AG Dental?", "Single-tooth implants at AG Dental start from <b>₹13,500</b>. The final figure depends on the implant system chosen, the crown material (metal-ceramic or zirconia) and whether you need a bone graft or sinus lift. We confirm it in writing after your X-ray or 3D scan."),
 ("Does getting an implant hurt?", "The area is fully numbed, so placement itself feels like pressure and vibration rather than pain. For most single implants, the soreness afterwards is less than after a difficult extraction and is controlled with ordinary painkillers for two or three days."),
 ("How long does the whole process take?", "Usually 3 to 6 months from placement to the final crown, because the implant needs time to fuse with the bone. Simple cases can be quicker. Cases that need bone grafting take longer. You are not left with a visible gap: front teeth get a temporary tooth in the meantime."),
 ("How long do dental implants last?", "With good brushing, flossing and regular check-ups, implants can last decades and often a lifetime. The crown on top may need replacing after 10–15 years because of normal wear. The biggest risks to an implant are gum infection around it (peri-implantitis), smoking and uncontrolled diabetes."),
 ("Am I too old for implants?", "There is no upper age limit. What matters is your general health, bone and gums. Many of our implant patients are in their 60s and 70s. Children and young teenagers usually wait until jaw growth is complete."),
 ("I was told I don't have enough bone. Can I still get an implant?", "Often, yes. Bone grafting, a sinus lift, shorter or narrower implants, or angled implants (as used in All-on-4 style full-arch treatment) can all get around low bone. A 3D scan shows exactly how much bone you have."),
 ("I have diabetes. Can I get implants?", "Yes, if your diabetes is well controlled. We'll usually ask for a recent HbA1c. Uncontrolled blood sugar slows healing and raises the risk of failure, so we plan around it with your physician."),
 ("What if an implant fails?", "Early failures are uncommon and usually happen in the first few months, before the implant has fused with the bone. In most cases the site can heal and a new implant can be placed. Your specialist will explain what happens in that situation before you start."),
 ("Implant or bridge: which is better?", "An implant replaces a single tooth without touching the healthy teeth beside it. A bridge needs those teeth to be filed down for crowns. Bridges are faster and sometimes cheaper. Implants protect the bone and usually last longer. Try our <a href='/dental-implants/implant-vs-bridge-vs-denture/'>interactive comparison</a>."),
 ("Do you offer EMI for implants?", "Yes, EMI options are available on implant treatment. Ask at the front desk for the current plans."),
]

def build():
    # ---------------- pillar ----------------
    trail = [("/dental-implants/", "Dental implants")]
    journey = [
      ("Consultation & scan","Day 1","We examine your mouth and gums, take a digital X-ray and, where needed, a 3D CBCT scan to measure your bone. You leave with a written plan covering the number of implants, the timeline and the cost."),
      ("Preparation","If needed","Some cases need a damaged tooth removed, gum disease treated, or bone built up with a graft first. Many straightforward cases skip this step entirely."),
      ("Implant placement","Visit 2 · ~1 hour","Under local anaesthesia, the periodontist-implantologist places the titanium implant into the jawbone. Most people go back to normal routine the next day."),
      ("Healing","3–6 months","The bone grows around the implant and locks it in place (osseointegration). Front teeth get a temporary tooth, so there is never a visible gap."),
      ("Abutment & impression","1–2 short visits","A connector (the abutment) is attached and a digital or putty impression is taken so the lab can make your crown."),
      ("Your new tooth","Final visit","The custom crown is shade-matched, tried in and fixed in place. You can bite, chew and smile normally."),
      ("Lifetime care","Every 6 months","Brush, floss around the implant and keep your regular cleanings. Most implant problems can be prevented at these check-ups."),
    ]
    jl = "".join(f'<li><button type="button" role="tab"><i>{i+1}</i><span>{t}<small>{w}</small></span></button></li>' for i, (t, w, _) in enumerate(journey))
    jp = "".join(f'<div class="journey-pane" role="tabpanel"><span class="when">Step {i+1} · {w}</span><h3>{t}</h3><p>{d}</p>' + ('<button class="btn btn-ghost btn-sm jnext" type="button">Next step →</button>' if i < len(journey)-1 else '<a class="btn btn-primary btn-sm" href="/contact/?t=Dental%20Implants">Start with a consultation</a>') + '</div>' for i, (t, w, d) in enumerate(journey))

    body = f'''
<section class="phero"><div class="blob a"></div><div class="wrap hero-grid">
<div class="reveal"><span class="eyebrow">Dental implants · Miyapur, Hyderabad</span>
<h1>Dental implants that look, feel and work like <em class="hl">your own teeth</em></h1>
<p class="lead">One missing tooth, several, or a full arch: a dental implant replaces the root as well as the tooth, so it stays fixed, protects your jawbone and leaves your healthy teeth untouched.</p>
<div class="price-tag"><b>₹13,500</b><span>starting price per implant<br>written quote after your scan</span></div>
<div class="btn-row"><a class="btn btn-primary" href="/contact/?t=Dental%20Implants">Book implant consultation</a><a class="btn btn-wa" href="{wa("Hi AG Dental, I'd like to know more about dental implants (from ₹13,500).")}" target="_blank" rel="noopener">{ICON['wa']} Ask on WhatsApp</a></div>
<div class="kpis"><div><b>3–6 mo</b><span>typical start to finish</span></div><div><b>~1 hr</b><span>per implant placement</span></div><div><b>Decades</b><span>lifespan with good care</span></div></div></div>
<div class="reveal d2"><div class="panel"><div class="hotspots" data-hotspots style="max-width:340px;margin:0 auto">{implant_svg()}
<button class="hs" style="left:50%;top:24%" data-title="1 · The crown" data-text="The visible tooth. Made in metal-ceramic or zirconia and shade-matched to your neighbouring teeth, so nobody can tell it apart.">1</button>
<button class="hs" style="left:50%;top:48%" data-title="2 · The abutment" data-text="A small connector that sits at the gum line and holds the crown firmly onto the implant.">2</button>
<button class="hs" style="left:57%;top:72%" data-title="3 · The implant" data-text="A biocompatible titanium screw that replaces the tooth root. Over 3–6 months the bone grows tightly around it, so it carries chewing forces like a natural root.">3</button>
<button class="hs" style="left:82%;top:86%" data-title="4 · Your jawbone" data-text="Without a root, the bone under a missing tooth shrinks over time. An implant keeps loading the bone, which helps preserve it and the shape of your face.">4</button>
</div><div class="hs-info" style="margin-top:16px"></div><p class="note center" style="margin-top:10px">Tap the numbers to explore an implant</p></div></div>
</div></section>

<section class="section bg-white"><div class="wrap with-toc">
<aside class="toc" aria-label="On this page"><b>On this page</b>
<a href="#what">What is an implant</a><a href="#types">Types of implant treatment</a><a href="#candidate">Are you a candidate?</a><a href="#journey">The step-by-step journey</a><a href="#cost">Implant cost</a><a href="#why">Why get it done here</a><a href="#risks">Risks, honestly</a><a href="#faq">FAQ</a></aside>
<div class="prose">
<h2 id="what">What is a dental implant?</h2>
<p>A dental implant is a small titanium post that replaces the <b>root</b> of a missing tooth. Once it has fused with your jawbone, a custom crown is fixed on top. The result is a tooth that doesn't move, doesn't come out at night, and doesn't rely on the teeth next to it.</p>
<p>That is the key difference from older options. A <b>bridge</b> needs the healthy teeth on either side to be filed down to hold it. A <b>removable denture</b> rests on the gums and can slip, rub and change how food tastes. Neither one replaces the root, so the jawbone underneath slowly shrinks.</p>
<div class="callout blue"><b>Why the jawbone matters:</b> bone needs the pressure of chewing to stay healthy. After a tooth is lost, the bone in that area can shrink noticeably within the first year. Over time this lets neighbouring teeth drift, and with several missing teeth it can make the face look older. An implant is the only replacement that loads the bone the way a natural root does.</div>

<h2 id="types">Types of implant treatment</h2>
<div class="grid-2" style="gap:16px;margin:20px 0">
<div class="card"><h3>Single-tooth implant</h3><p class="muted">One implant, one crown. The standard answer to one missing or unsaveable tooth. Your neighbouring teeth are not touched.</p><b>From ₹13,500</b></div>
<div class="card"><h3>Implant-supported bridge</h3><p class="muted">Several missing teeth in a row? Two implants can carry a 3- or 4-tooth bridge, so you need fewer implants and pay less.</p><b>Quoted after scan</b></div>
<div class="card"><h3>Full-mouth fixed teeth</h3><p class="muted">For people with no teeth or failing teeth: a full arch of fixed teeth on 4–6 implants per jaw (All-on-4 / All-on-6 style).</p><b>From ₹2,99,999</b> · <a href="/dental-implants/full-mouth/">Learn more</a></div>
<div class="card"><h3>Implant-retained denture</h3><p class="muted">Already wear a loose denture? Two to four implants with snap-on attachments can stop it moving. It's a cost-effective upgrade.</p><b>Quoted after scan</b></div>
</div>
<p>Some patients can have an <b>immediate implant</b>, placed on the same day the damaged tooth is removed. This depends on the infection status and bone at the site, and your specialist will tell you whether it's suitable.</p>

<h2 id="candidate">Are you a good candidate?</h2>
<p>Most adults who have lost a tooth can have an implant. The things we check are:</p>
<ul>
<li><b>Bone:</b> is there enough height and width to hold the implant? If not, bone grafting or a different implant design often solves it.</li>
<li><b>Gums:</b> active gum disease needs treating first, because it is the main cause of implant problems later.</li>
<li><b>General health:</b> well-controlled diabetes and blood pressure are fine. Some medicines, particularly certain bone-strengthening drugs and blood thinners, need planning, so bring your medicine list.</li>
<li><b>Smoking:</b> smokers can get implants, but smoking roughly doubles the risk of failure. Stopping for at least a few weeks around surgery makes a real difference.</li>
<li><b>Age:</b> no upper limit. Young people wait until jaw growth has finished, usually in the late teens.</li>
</ul>
</div></div></section>

<section class="section" id="journey"><div class="wrap">
<div class="center reveal" style="margin-bottom:36px"><span class="eyebrow">Interactive timeline</span><h2>Your implant journey, step by step</h2><p class="lead">Click through each stage to see what happens, how long it takes and what you'll feel.</p></div>
<div class="journey panel reveal" data-journey><ul class="journey-list" role="tablist">{jl}</ul><div>{jp}</div></div>
</div></section>

<section class="section bg-white" id="cost"><div class="wrap">
<div class="grid-2" style="align-items:start">
<div class="prose reveal"><span class="eyebrow">Implant cost</span><h2>What you pay, and what changes it</h2>
<p>A single implant at AG Dental starts from <b>₹13,500</b>. We publish that figure because cost is the first thing most people want to know, and they shouldn't have to visit to find out.</p>
<p>Your final quote depends on:</p>
<ul><li><b>The implant system:</b> several reputable brands are available, at different prices.</li><li><b>The crown:</b> metal-ceramic or full zirconia.</li><li><b>Extra procedures:</b> bone grafting, a sinus lift or an extraction on the same day.</li><li><b>How many teeth:</b> several missing teeth can often share implants on a bridge.</li></ul>
<p>Everything is in writing before treatment starts. <a href="/dental-implants/cost/">Read the full cost guide →</a></p></div>
<div class="reveal d1">{estimator("implant", "Estimate your implant cost")}</div>
</div></div></section>

<section class="section"><div class="wrap">
<div class="center reveal"><span class="eyebrow" id="why">Why AG Dental for implants</span><h2>Planned precisely, placed by a specialist</h2></div>
<div class="grid-3" style="margin-top:36px">
<div class="card icon-card reveal"><div class="ico">{ICON['scan']}</div><h3>Planned on imaging</h3><p class="muted">Implant position, angle and size are planned from your X-ray and, where needed, a 3D scan. That avoids nerves and the sinus, and makes the most of the bone you have.</p></div>
<div class="card icon-card reveal d1"><div class="ico">{ICON['team']}</div><h3>Gum specialist on the team</h3><p class="muted">Implants are placed by our periodontist-implantologist, who also treats the gums. Healthy gums are what keep an implant lasting.</p></div>
<div class="card icon-card reveal d2"><div class="ico">{ICON['rupee']}</div><h3>Clear, published pricing</h3><p class="muted">From ₹13,500 per implant, with a written quote and EMI options. No surprise charges halfway through.</p></div>
</div></div></section>

<section class="section bg-white" id="risks"><div class="wrap narrow prose">
<span class="eyebrow">Being honest about risks</span><h2>What can go wrong, and how we prevent it</h2>
<p>Implants have high long-term success rates in published research. No surgery is risk-free, though, and you should know the main risks:</p>
<ul><li><b>Failure to integrate:</b> occasionally the bone does not bond to the implant. This usually shows within the first few months, and the site can normally be re-treated.</li>
<li><b>Peri-implantitis:</b> a gum infection around the implant, similar to gum disease. Good cleaning and regular check-ups are the best protection.</li>
<li><b>Nerve or sinus involvement:</b> rare, and the reason we plan on imaging before placing anything.</li>
<li><b>Crown wear or loosening:</b> crowns and screws can be repaired or replaced without removing the implant.</li></ul>
<div class="callout">Before your surgery, tell us about all medicines you take, especially blood thinners and bone medicines such as bisphosphonates, and any history of radiotherapy to the head or neck.</div>
</div></section>

<section class="section" id="faq"><div class="wrap narrow">
<div class="center reveal"><span class="eyebrow">Implant FAQ</span><h2>Your implant questions, answered</h2></div>
<div class="reveal" style="margin-top:28px">{faq_block(IMPL_FAQ, "impl-faq", search=True)}</div>
</div></section>

<section class="section tight bg-white"><div class="wrap"><h3 class="reveal">Keep reading</h3>{related([("/dental-implants/full-mouth/","Full-mouth implants","Fixed teeth for a whole arch"),("/dental-implants/implant-vs-bridge-vs-denture/","Implant vs bridge vs denture","Compare them side by side"),("/dental-implants/aftercare/","Implant aftercare","Day-by-day recovery guide")])}</div></section>
{cta_band("Find out if implants are right for you", "A consultation includes an examination and a clear written plan with your price. If you need an X-ray or 3D scan, we'll tell you before it's taken.")}'''
    page("/dental-implants/", "Dental Implants in Miyapur, Hyderabad | From ₹13,500 | AG Dental",
         "Dental implants in Miyapur from ₹13,500 per tooth. Single tooth to full-mouth fixed teeth, planned on 3D imaging and placed by a periodontist-implantologist. Book a consultation.",
         body, active="/dental-implants/", trail=trail, schema=[faq_schema(IMPL_FAQ)], priority="0.95")

    # ---------------- full mouth ----------------
    FM_FAQ = [
      ("How many implants does a full arch need?", "Usually 4 to 6 implants per jaw carry a fixed bridge of 10–14 teeth. The exact number depends on your bone and bite, and is decided from a 3D scan."),
      ("Will I be without teeth during treatment?", "In most cases, no. Depending on your bone, you leave with either a fixed temporary bridge or a temporary denture, and the final teeth are fitted once healing is complete."),
      ("How much do full-mouth implants cost?", "Full-mouth implant rehabilitation at AG Dental starts from <b>₹2,99,999</b>. The total depends on one or both jaws, the number of implants, grafting and the final bridge material. We give you a written quote after the scan."),
      ("Is it better than a complete denture?", "For most people, yes. Fixed teeth don't move, don't cover the palate, let you bite much harder and help preserve the bone. Dentures are cheaper and need no surgery, so they remain a good option for some patients. We'll discuss both honestly."),
      ("How do I clean fixed full-arch teeth?", "You brush them like natural teeth and clean underneath with a water flosser or special floss. Professional maintenance visits, where the bridge may occasionally be removed for deep cleaning, keep the implants healthy."),
    ]
    fm = f'''
<section class="phero"><div class="blob a"></div><div class="wrap narrow reveal">
<span class="eyebrow">Full-mouth dental implants</span><h1>A full set of <em class="hl">fixed</em> teeth, no more loose dentures</h1>
<p class="lead">For people who have lost most or all of their teeth, or whose remaining teeth are failing: a fixed arch of natural-looking teeth anchored on 4–6 implants per jaw. You don't take them out at night, there's no adhesive, and the palate stays uncovered.</p>
<div class="price-tag"><b>₹2,99,999</b><span>starting price<br>full-mouth rehabilitation</span></div>
<div class="btn-row"><a class="btn btn-primary" href="/contact/?t=Full-Mouth%20Implants">Book a full-mouth consultation</a><a class="btn btn-ghost" href="#compare">Fixed teeth vs dentures</a></div></div></section>
<section class="section bg-white"><div class="wrap grid-2" style="align-items:start">
<div class="prose reveal"><h2>Who is it for?</h2><ul><li>Denture wearers tired of slipping, sore spots and food restrictions</li><li>People with several loose or failing teeth because of advanced gum disease</li><li>Anyone told they "don't have enough bone" for implants. Angled implants can often avoid the need for grafting.</li></ul>
<h2>How it works</h2><ol><li><b>3D scan & smile design:</b> we plan the implant positions and the look of your new teeth together.</li><li><b>Surgery day:</b> failing teeth are removed and 4–6 implants placed per jaw, under local anaesthesia with sedation options available.</li><li><b>Temporary teeth:</b> where the implants are stable enough, a fixed temporary bridge can be fitted within days. Otherwise you wear a temporary denture.</li><li><b>Final bridge:</b> after 3–6 months of healing, your final, stronger bridge is made and fixed.</li></ol></div>
<div class="reveal d1"><div class="panel"><h3>What changes for you</h3>
<div class="grid-2" style="gap:12px;margin-top:14px">
<div class="card"><h4>Bite force</h4><p class="muted small" style="margin:0">Fixed teeth let you bite far harder than a denture, so roti, nuts and meat are back on the menu.</p></div>
<div class="card"><h4>Taste & speech</h4><p class="muted small" style="margin:0">No plate covering the palate, so food tastes normal and speech feels natural.</p></div>
<div class="card"><h4>Confidence</h4><p class="muted small" style="margin:0">Nothing comes loose when you laugh, talk or eat in public.</p></div>
<div class="card"><h4>Bone & face</h4><p class="muted small" style="margin:0">Implants load the jawbone, which helps limit the shrinkage that makes long-term denture wearers look older.</p></div>
</div></div></div></div></section>
<section class="section" id="compare"><div class="wrap narrow prose reveal"><h2>Fixed implant teeth vs complete dentures</h2>
<div class="table-wrap"><table><tr><th></th><th>Full-arch implants</th><th>Complete denture</th></tr>
<tr><td>Stays in place</td><td>Fixed, never removed by you</td><td>Removable, can slip</td></tr>
<tr><td>Chewing ability</td><td>Close to natural teeth</td><td>Much lower</td></tr>
<tr><td>Covers the palate</td><td>No</td><td>Yes (upper)</td></tr>
<tr><td>Protects jawbone</td><td>Yes</td><td>No, the bone keeps shrinking</td></tr>
<tr><td>Surgery needed</td><td>Yes</td><td>No</td></tr>
<tr><td class="price">Starting price</td><td class="price">₹2,99,999</td><td class="price">₹29,999</td></tr></table></div>
<p class="note">Implant-retained "snap-on" dentures are a middle option. Ask us about them.</p></div></section>
<section class="section bg-white"><div class="wrap narrow"><h2 class="center">Full-mouth implant FAQ</h2>{faq_block(FM_FAQ, "fm-faq")}</div></section>
<section class="section tight"><div class="wrap">{related([("/dental-implants/","Dental implants guide","Everything about implants"),("/dental-implants/cost/","Implant cost","Price breakdown"),("/dental-implants/aftercare/","Aftercare","Recovery guide")])}</div></section>
{cta_band("Get your teeth back, fixed for good", "Book a full-mouth assessment. We'll scan your jaws, design your new smile with you and give you a written plan and price.")}'''
    page("/dental-implants/full-mouth/", "Full-Mouth Dental Implants in Hyderabad | From ₹2,99,999 | AG Dental Miyapur",
         "Fixed full-arch teeth on 4–6 implants (All-on-4 / All-on-6 style) in Miyapur, Hyderabad, from ₹2,99,999. Replace loose dentures with teeth that stay put.",
         fm, active="/dental-implants/", trail=trail+[("/dental-implants/full-mouth/","Full-mouth implants")], schema=[faq_schema(FM_FAQ)], priority="0.85")

    # ---------------- cost ----------------
    C_FAQ = [
      ("Why are some implants in Hyderabad advertised much cheaper?", "Price differences usually come down to the implant brand, the crown material, whether the crown and abutment are included, and who places the implant. Always ask what exactly is included, and get it in writing."),
      ("Is the consultation charged?", "Ask our front desk for the current consultation fee. If an X-ray or 3D scan is needed, we tell you the cost before it's taken."),
      ("Is an implant more expensive than a bridge?", "At the start, sometimes. But a bridge typically needs replacing after 10–15 years and puts the supporting teeth at risk. An implant usually costs less over a lifetime."),
      ("Does insurance cover implants?", "Most Indian health insurance policies don't cover elective dental implants, though some cover dental treatment after an accident. Check your policy. We can give you itemised bills for reimbursement."),
    ]
    cost = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Dental implant cost · Hyderabad</span><h1>Dental implant cost in Hyderabad: <em class="hl">a straight answer</em></h1>
<p class="lead">At AG Dental, single-tooth implants start from <b>₹13,500</b>. Here is what goes into an implant fee, what can add to it, and how to compare quotes fairly.</p></div></section>
<section class="section bg-white"><div class="wrap">{estimator("implant", "Your implant estimate")}</div></section>
<section class="section"><div class="wrap narrow prose reveal">
<h2>AG Dental implant price list</h2>
<div class="table-wrap"><table><tr><th>Treatment</th><th class="price">Starting price</th><th>Notes</th></tr>
<tr class="hot"><td><b>Single-tooth implant</b></td><td class="price">₹13,500</td><td>Per implant</td></tr>
<tr><td>Full-mouth fixed teeth on implants</td><td class="price">₹2,99,999</td><td>4–6 implants per jaw with a fixed bridge</td></tr>
<tr><td>Implant-supported bridge</td><td class="price">On scan</td><td>Fewer implants than missing teeth</td></tr>
<tr><td>Bone graft / sinus lift</td><td class="price">If needed</td><td>Quoted after the 3D scan</td></tr>
<tr><td>Tooth extraction (if needed)</td><td class="price">₹3,999</td><td>Molar / surgical extraction</td></tr></table></div>
<h2>Five questions to ask about any implant quote</h2>
<ol><li><b>Which implant brand is it?</b> Ask for the brand name and whether the implant card or sticker will be given to you.</li>
<li><b>Are the abutment and crown included?</b> Some low advertised prices cover only the screw.</li>
<li><b>What crown material?</b> Metal-ceramic and zirconia differ in look and price.</li>
<li><b>Who places the implant?</b> A specialist with implant training, or a general dentist?</li>
<li><b>What happens if it fails to integrate?</b> Ask what the clinic's policy is.</li></ol>
<div class="callout blue">At AG Dental, your written quote names the implant system, crown type and every extra procedure, so you can compare it fairly with any other clinic.</div>
<h2>How to make implants more affordable</h2>
<ul><li><b>EMI:</b> available on implant treatment. Ask the front desk for the current plans.</li>
<li><b>Implant bridges:</b> two implants can replace three or four teeth.</li>
<li><b>Snap-on dentures:</b> two implants can secure a lower denture at a fraction of the cost of full fixed teeth.</li>
<li><b>Treat early:</b> replacing a tooth soon after losing it can avoid bone grafting later.</li></ul>
</div></section>
<section class="section bg-white"><div class="wrap narrow">{faq_block(C_FAQ, "c-faq")}</div></section>
{cta_band("Get your exact implant quote", "Visit for an examination. We'll take the right imaging and give you a written, itemised quote.")}'''
    page("/dental-implants/cost/", "Dental Implant Cost in Hyderabad (2026) | From ₹13,500 | AG Dental Miyapur",
         "What a dental implant costs in Hyderabad: AG Dental's implants start from ₹13,500 per tooth. Price list, what affects the cost, EMI options, and how to compare quotes.",
         cost, active="/dental-implants/", trail=trail+[("/dental-implants/cost/","Implant cost")], schema=[faq_schema(C_FAQ)], priority="0.85")

    # ---------------- compare ----------------
    data = {
      "look": [["Looks like a natural tooth growing from the gum",9],["Looks natural, but the neighbouring teeth are crowned",7],["Acceptable, can look bulky",4]],
      "feel": [["Feels and works like your own tooth",10],["Fixed and comfortable",8],["Removable, can move while eating",4]],
      "neighbours": [["Neighbouring teeth untouched",10],["Healthy neighbours must be filed down",3],["Clasps can strain the teeth they hold",5]],
      "bone": [["Loads and preserves the jawbone",10],["Bone under the gap still shrinks",3],["Bone keeps shrinking, fit loosens",2]],
      "life": [["Implant can last decades; crown may need replacing",9],["Typically 10–15 years",6],["Usually 5–8 years, relines needed",4]],
      "cost": [["From ₹13,500 per implant, best value long-term",6],["Often similar upfront, more over a lifetime",7],["Lowest upfront: dentures from ₹29,999 (full)",9]],
      "time": [["3–6 months total",4],["About 1–2 weeks",9],["About 2–4 weeks",8]],
    }
    tabs = [("look","Appearance"),("feel","Comfort"),("neighbours","Other teeth"),("bone","Jawbone"),("life","Lifespan"),("cost","Cost"),("time","Speed")]
    cmp = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Interactive comparison</span><h1>Implant vs bridge vs denture: <em class="hl">which should you choose?</em></h1>
<p class="lead">All three replace missing teeth, but they work very differently. Tap a factor below to see how they compare. The green border shows the strongest option for that factor.</p></div></section>
<section class="section bg-white"><div class="wrap"><div class="panel reveal" data-compare="{esc(json.dumps(data, ensure_ascii=False))}">
<div class="cmp-tabs">{''.join(f'<button type="button" data-k="{k}">{l}</button>' for k, l in tabs)}</div>
<div class="cmp-grid">
<div class="cmp-col"><h4>Dental implant</h4><p class="muted small">Titanium root plus crown</p><div class="val"></div><div class="meter"><i></i></div></div>
<div class="cmp-col"><h4>Bridge</h4><p class="muted small">False tooth held by crowns on the neighbouring teeth</p><div class="val"></div><div class="meter"><i></i></div></div>
<div class="cmp-col"><h4>Removable denture</h4><p class="muted small">Plate resting on the gums</p><div class="val"></div><div class="meter"><i></i></div></div>
</div><p class="note" style="margin-top:16px">Scores are a general guide. Your own best option depends on your bone, gums, the neighbouring teeth and your budget.</p></div></div></section>
<section class="section"><div class="wrap grid-3">
<div class="card reveal"><h3>Choose an implant if…</h3><p class="muted">The teeth on either side of the gap are healthy, you want the longest-lasting fixed option, and you're medically fit for minor surgery.</p></div>
<div class="card reveal d1"><h3>Consider a bridge if…</h3><p class="muted">The neighbouring teeth already need crowns, you need a fixed result quickly, or implant surgery isn't suitable for you.</p></div>
<div class="card reveal d2"><h3>Consider a denture if…</h3><p class="muted">Many teeth are missing, you want the lowest upfront cost or no surgery. You can upgrade to implant-retained dentures later.</p></div>
</div></section>
<section class="section tight bg-white"><div class="wrap">{related([("/dental-implants/","Dental implants guide","How implants work"),("/dental-implants/cost/","Implant cost","From ₹13,500"),("/other-treatments/#bridges","Crowns & bridges","When a bridge makes sense")])}</div></section>
{cta_band("Still unsure? Let a specialist look", "Your bone, gums and neighbouring teeth decide what will work best. A consultation answers it in one visit.")}'''
    page("/dental-implants/implant-vs-bridge-vs-denture/", "Implant vs Bridge vs Denture: Interactive Comparison | AG Dental Miyapur",
         "Compare dental implants, bridges and dentures on appearance, comfort, lifespan, cost and effect on your jawbone, with an interactive tool from AG Dental, Miyapur.",
         cmp, active="/dental-implants/", trail=trail+[("/dental-implants/implant-vs-bridge-vs-denture/","Implant vs bridge vs denture")], priority="0.8")

    # ---------------- aftercare ----------------
    after = f'''
<section class="phero"><div class="wrap narrow reveal"><span class="eyebrow">Implant aftercare</span><h1>After your implant: <em class="hl">a day-by-day guide</em></h1>
<p class="lead">How you look after the first few days decides how comfortably you heal. Good long-term habits decide how long the implant lasts. Here is what to do and when.</p></div></section>
<section class="section bg-white"><div class="wrap"><div class="journey panel reveal" data-journey><ul class="journey-list" role="tablist">
<li><button type="button"><i>1</i><span>First 24 hours<small>Protect the clot</small></span></button></li>
<li><button type="button"><i>2</i><span>Days 2–3<small>Swelling peaks</small></span></button></li>
<li><button type="button"><i>3</i><span>Week 1–2<small>Stitches & soft food</small></span></button></li>
<li><button type="button"><i>4</i><span>Months 1–6<small>Bone is bonding</small></span></button></li>
<li><button type="button"><i>5</i><span>For life<small>Keep it healthy</small></span></button></li></ul><div>
<div class="journey-pane"><span class="when">Day 0–1</span><h3>First 24 hours</h3><ul><li>Bite gently on the gauze for 30–45 minutes.</li><li>Use a cold pack on the cheek: 15 minutes on, 15 off.</li><li>Take the painkillers we prescribe <b>before</b> the numbness wears off.</li><li>No spitting, straws, smoking or hot drinks. Don't rinse vigorously.</li><li>Eat cool, soft food (curd rice, idli, khichdi at room temperature) on the other side.</li></ul><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Day 2–3</span><h3>Swelling peaks, then settles</h3><ul><li>Some swelling and bruising is normal and peaks around day 2–3.</li><li>Switch to warm salt-water rinses, gently, 3–4 times a day after meals.</li><li>Brush your other teeth normally. Clean near the implant very gently.</li><li>Sleep with your head slightly raised.</li></ul><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Week 1–2</span><h3>Stitches and a soft diet</h3><ul><li>Stitches are removed or dissolve in 7–14 days.</li><li>Keep to soft foods and avoid chewing hard things (nuts, bones, hard candy) on the implant.</li><li>Finish any antibiotics exactly as prescribed.</li></ul><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Month 1–6</span><h3>The implant is bonding with the bone</h3><ul><li>You'll feel normal, but the bone is still growing around the implant, so don't put heavy biting force on it.</li><li>If you have a temporary tooth, treat it gently.</li><li>Not smoking during this period gives your implant the best chance.</li></ul><button class="btn btn-ghost btn-sm jnext" type="button">Next →</button></div>
<div class="journey-pane"><span class="when">Lifetime</span><h3>Keeping your implant for decades</h3><ul><li>Brush twice daily and clean around the implant with floss, an interdental brush or a water flosser.</li><li>Professional cleaning and a check every 6 months.</li><li>Grind your teeth at night? Ask about a night guard.</li></ul><a class="btn btn-primary btn-sm" href="/contact/">Book your review</a></div>
</div></div></div></section>
<section class="section"><div class="wrap narrow prose reveal"><div class="callout red"><b>Call us straight away if you notice:</b> bleeding that doesn't slow after an hour of firm pressure, swelling that gets worse after day 3, fever, pus or a bad taste, numbness that persists after the anaesthetic should have worn off, or an implant or temporary tooth that feels loose. Phone or WhatsApp <a href="tel:{TEL}">{PHONE}</a>.</div></div></section>
{cta_band("Questions after your surgery?", "Message us on WhatsApp any time during clinic hours. Your implant team is here to help.")}'''
    page("/dental-implants/aftercare/", "Dental Implant Aftercare: Day-by-Day Recovery Guide | AG Dental Miyapur",
         "What to do after dental implant surgery: first 24 hours, swelling, diet, stitches, healing months and lifelong care, plus warning signs to call your dentist about.",
         after, active="/dental-implants/", trail=trail+[("/dental-implants/aftercare/","Aftercare")], priority="0.7")
