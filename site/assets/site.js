/* AG Dental — interactions */
(function(){
  "use strict";
  var WA = "919885436838";
  var $ = function(s, r){ return (r||document).querySelector(s); };
  var $$ = function(s, r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
  var inr = function(n){ return "₹" + Math.round(n).toLocaleString("en-IN"); };
  window.waLink = function(msg){ return "https://wa.me/" + WA + "?text=" + encodeURIComponent(msg); };

  /* header */
  var hdr = $("header.site");
  var onScroll = function(){ if(hdr) hdr.classList.toggle("scrolled", window.scrollY > 10); };
  window.addEventListener("scroll", onScroll, {passive:true}); onScroll();
  var burger = $(".burger");
  if(burger){ burger.addEventListener("click", function(){
    var open = document.body.classList.toggle("nav-open");
    burger.setAttribute("aria-expanded", open ? "true" : "false");
  });
  $$(".menu a").forEach(function(a){ a.addEventListener("click", function(){ document.body.classList.remove("nav-open"); }); }); }

  /* reveal */
  if("IntersectionObserver" in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add("in"); io.unobserve(e.target);} }); }, {threshold:.12, rootMargin:"0px 0px -40px 0px"});
    $$(".reveal").forEach(function(el){ io.observe(el); });
    var co = new IntersectionObserver(function(es){ es.forEach(function(e){
      if(!e.isIntersecting) return; co.unobserve(e.target);
      var el = e.target, end = parseFloat(el.dataset.count), suf = el.dataset.suffix || "", t0 = null;
      var step = function(t){ if(!t0) t0 = t; var p = Math.min((t - t0)/1400, 1); var v = end * (1 - Math.pow(1-p, 3));
        el.textContent = (end % 1 ? v.toFixed(1) : Math.round(v).toLocaleString("en-IN")) + suf; if(p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }); }, {threshold:.5});
    $$("[data-count]").forEach(function(el){ co.observe(el); });
  } else { $$(".reveal").forEach(function(el){ el.classList.add("in"); }); }

  /* cost estimator */
  $$("[data-est]").forEach(function(root){
    var T = {
      implant: {name:"Dental implants", unit:"implant", base:13500, per:true, max:10, note:["Implant from ₹13,500 per tooth","Crown type and any bone grafting confirmed after your scan","Usually 2–3 visits over 3–6 months"], weeks:"3–6 months to the final tooth"},
      fullmouth: {name:"Full-mouth implants", unit:"case", base:299999, per:false, note:["Fixed teeth on implants for a full arch or full mouth","Planned with a 3D scan and a temporary set of teeth","Final cost depends on the number of implants and bone"], weeks:"About 3–6 months"},
      aligner: {name:"Clear aligners / Invisalign", unit:"case", base:99999, per:false, note:["Includes your digital scan and treatment plan","Trays changed every 1–2 weeks","Retainers at the end are essential"], weeks:"Typically 6–18 months"},
      rct: {name:"Root canal treatment", unit:"tooth", base:3999, per:true, max:6, note:["From ₹3,999 per tooth, under local anaesthesia","Often finished in a single sitting","A crown is usually advised for back teeth"], weeks:"Often 1 sitting (60–90 min)"}
    };
    var state = {t: root.dataset.est || "implant", n:1, emi:false};
    var segBtns = $$(".seg button", root), out = $(".big", root), unit = $(".unit", root), list = $("ul", root), time = $(".time", root),
        stepWrap = $(".stepper-wrap", root), nOut = $("output", root), wa = $(".est-wa", root), emi = $(".emi", root);
    function render(){
      var c = T[state.t];
      segBtns.forEach(function(b){ b.classList.toggle("on", b.dataset.t === state.t); b.setAttribute("aria-pressed", b.dataset.t === state.t); });
      if(stepWrap) stepWrap.style.display = c.per ? "" : "none";
      if(!c.per) state.n = 1;
      if(c.max && state.n > c.max) state.n = c.max;
      if(nOut) nOut.textContent = state.n;
      var total = c.base * (c.per ? state.n : 1);
      out.textContent = inr(total);
      unit.textContent = c.per ? ("starting estimate for " + state.n + " " + c.unit + (state.n>1?"s":"")) : "starting price";
      list.innerHTML = c.note.map(function(x){ return "<li>"+x+"</li>"; }).join("");
      time.textContent = c.weeks;
      if(emi) emi.style.display = total >= 20000 ? "" : "none";
      wa.href = window.waLink("Hi AG Dental, I used the cost estimator on your website: " + c.name + (c.per ? " × " + state.n : "") + ", starting estimate " + inr(total) + ". I'd like to book a consultation.");
    }
    segBtns.forEach(function(b){ b.addEventListener("click", function(){ state.t = b.dataset.t; render(); }); });
    $$(".stepper button", root).forEach(function(b){ b.addEventListener("click", function(){
      var c = T[state.t]; state.n = Math.max(1, Math.min(c.max || 10, state.n + parseInt(b.dataset.d, 10))); render(); }); });
    render();
  });

  /* smile quiz */
  $$("[data-quiz]").forEach(function(root){
    var qs = $$(".q", root), bar = $(".bar i", root), score = {implant:0, aligner:0, rct:0}, i = 0;
    function show(k){ qs.forEach(function(q, j){ q.classList.toggle("on", j === k); }); bar.style.width = (k / qs.length * 100) + "%"; }
    $$(".opts button", root).forEach(function(b){ b.addEventListener("click", function(){
      (b.dataset.s || "").split(",").forEach(function(p){ if(!p) return; var kv = p.split(":"); score[kv[0]] += parseInt(kv[1], 10); });
      i++; if(i < qs.length){ show(i); return; }
      bar.style.width = "100%"; qs.forEach(function(q){ q.classList.remove("on"); });
      var best = Object.keys(score).sort(function(a, b){ return score[b] - score[a]; })[0];
      if(score[best] === 0) best = "general";
      var r = $('.res[data-r="'+best+'"]', root); if(r) r.classList.add("on");
    }); });
    $$(".restart", root).forEach(function(b){ b.addEventListener("click", function(){ score = {implant:0, aligner:0, rct:0}; i = 0; $$(".res", root).forEach(function(r){ r.classList.remove("on"); }); show(0); }); });
    show(0);
  });

  /* journey stepper */
  $$("[data-journey]").forEach(function(root){
    var btns = $$(".journey-list button", root), panes = $$(".journey-pane", root);
    function go(k){ btns.forEach(function(b, j){ b.classList.toggle("on", j === k); b.classList.toggle("done", j < k); b.setAttribute("aria-selected", j === k); });
      panes.forEach(function(p, j){ p.classList.toggle("on", j === k); }); }
    btns.forEach(function(b, j){ b.addEventListener("click", function(){ go(j); }); });
    $$(".jnext", root).forEach(function(b){ b.addEventListener("click", function(){ var k = btns.findIndex(function(x){ return x.classList.contains("on"); }); go(Math.min(k + 1, btns.length - 1)); }); });
    go(0);
  });

  /* hotspots */
  $$("[data-hotspots]").forEach(function(root){
    var info = $(".hs-info", root.parentNode) || $(".hs-info", root);
    var hs = $$(".hs", root);
    function pick(h){ hs.forEach(function(x){ x.classList.toggle("on", x === h); }); info.innerHTML = "<h4>" + h.dataset.title + "</h4><p>" + h.dataset.text + "</p>"; }
    hs.forEach(function(h){ h.addEventListener("click", function(){ pick(h); }); h.addEventListener("mouseenter", function(){ pick(h); }); });
    if(hs[0]) pick(hs[0]);
  });

  /* root canal animation */
  $$("[data-rct]").forEach(function(root){
    var tooth = $("#rct-tooth", root), btns = $$(".rct-steps button", root), txt = $(".rct-txt", root), timer = null, s = 0;
    var copy = JSON.parse(root.dataset.rct);
    function go(k){ s = k; tooth.setAttribute("data-s", k); btns.forEach(function(b, j){ b.classList.toggle("on", j === k); });
      txt.innerHTML = "<h4>" + copy[k][0] + "</h4><p>" + copy[k][1] + "</p>"; }
    btns.forEach(function(b, j){ b.addEventListener("click", function(){ clearInterval(timer); go(j); }); });
    var play = $(".rct-play", root);
    if(play) play.addEventListener("click", function(){ clearInterval(timer); go(0); timer = setInterval(function(){ if(s >= btns.length - 1){ clearInterval(timer); return; } go(s + 1); }, 2200); });
    go(0);
  });

  /* aligner simulator */
  $$("[data-aligner]").forEach(function(root){
    var r = $("input[type=range]", root), teeth = $$(".tooth-r", root), m = $(".sim-month", root), st = $(".sim-stage", root), total = parseInt(r.max, 10);
    var stages = [[0,"Day 1 — first set of trays"],[.15,"Attachments placed, teeth start moving"],[.45,"Visible straightening"],[.8,"Fine-tuning the bite"],[1,"Done — retainers keep it there"]];
    function upd(){ var p = r.value / total;
      teeth.forEach(function(t){ var dx = parseFloat(t.dataset.dx)||0, dy = parseFloat(t.dataset.dy)||0, rot = parseFloat(t.dataset.r)||0, cx = t.dataset.cx, cy = t.dataset.cy, k = 1 - p;
        t.setAttribute("transform", "translate(" + (dx*k) + " " + (dy*k) + ") rotate(" + (rot*k) + " " + cx + " " + cy + ")"); });
      m.textContent = "Month " + r.value; var lab = stages[0][1]; stages.forEach(function(s){ if(p >= s[0]) lab = s[1]; }); st.textContent = lab; }
    r.addEventListener("input", upd); upd();
  });

  /* symptom checker */
  $$("[data-sym]").forEach(function(root){
    var out = $(".sym-out", root), boxes = $$("input", root);
    var msgs = [
      ["l0","No strong warning signs ticked","A routine check-up every 6 months is still the best way to catch problems early, before they need a root canal."],
      ["l1","Worth a check-up soon","These signs can come from a cavity, gum problem or sensitive teeth. A quick exam and X-ray will show whether the nerve is involved. Early treatment is usually simpler and cheaper."],
      ["l2","Book an appointment this week","These are classic signs that the nerve inside the tooth may be inflamed or infected. A root canal can often save the tooth. Waiting tends to make the infection, pain and cost worse."],
      ["l3","Get seen today","Swelling that is spreading, fever or difficulty swallowing or breathing can mean a spreading infection. Call us now. If swelling reaches the eye or neck, or you struggle to breathe or swallow, go to a hospital emergency department straight away."]];
    function upd(){ var lv = 0, n = 0;
      boxes.forEach(function(b){ if(b.checked){ n++; lv = Math.max(lv, parseInt(b.dataset.w, 10)); } });
      if(n === 0){ out.className = "sym-out"; return; }
      if(lv === 1 && n >= 3) lv = 2;
      var m = msgs[lv]; out.className = "sym-out on " + m[0];
      out.innerHTML = "<h4>" + m[1] + "</h4><p>" + m[2] + "</p><p class='small muted'>This checker is general guidance, not a diagnosis. Only an examination and X-ray can confirm what is happening.</p>" +
        "<div class='btn-row' style='margin-top:12px'><a class='btn btn-primary btn-sm' href='/contact/?t=Root%20Canal'>Book a check</a><a class='btn btn-wa btn-sm' target='_blank' rel='noopener' href='" + window.waLink("Hi AG Dental, I have tooth pain and would like to be seen for a root canal check.") + "'>WhatsApp us</a></div>";
    }
    boxes.forEach(function(b){ b.addEventListener("change", upd); });
  });

  /* compare tool */
  $$("[data-compare]").forEach(function(root){
    var data = JSON.parse(root.dataset.compare), tabs = $$(".cmp-tabs button", root), cols = $$(".cmp-col", root);
    function go(k){ tabs.forEach(function(t){ t.classList.toggle("on", t.dataset.k === k); });
      var row = data[k], best = Math.max.apply(null, row.map(function(x){ return x[1]; }));
      cols.forEach(function(c, j){ $(".val", c).textContent = row[j][0]; $(".meter i", c).style.width = (row[j][1] * 10) + "%"; c.classList.toggle("win", row[j][1] === best); }); }
    tabs.forEach(function(t){ t.addEventListener("click", function(){ go(t.dataset.k); }); });
    go(tabs[0].dataset.k);
  });

  /* faq search */
  $$("[data-faq-search]").forEach(function(inp){
    var items = $$(inp.dataset.faqSearch + " details");
    inp.addEventListener("input", function(){ var q = inp.value.trim().toLowerCase();
      items.forEach(function(d){ d.style.display = !q || d.textContent.toLowerCase().indexOf(q) > -1 ? "" : "none"; }); });
  });

  /* table of contents highlight */
  var toc = $(".toc");
  if(toc && "IntersectionObserver" in window){
    var links = $$("a", toc), map = {};
    links.forEach(function(a){ map[a.getAttribute("href").slice(1)] = a; });
    var to = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ links.forEach(function(a){ a.classList.remove("on"); }); var a = map[e.target.id]; if(a) a.classList.add("on"); } }); }, {rootMargin:"-30% 0px -60% 0px"});
    Object.keys(map).forEach(function(id){ var el = document.getElementById(id); if(el) to.observe(el); });
  }

  /* booking form → Netlify Forms + WhatsApp */
  $$("form[data-book]").forEach(function(f){
    var p = new URLSearchParams(location.search), t = p.get("t"), sel = $("select[name=treatment]", f);
    if(t && sel){ $$("option", sel).forEach(function(o){ if(o.value.toLowerCase().indexOf(t.toLowerCase()) === 0) sel.value = o.value; }); }
    f.addEventListener("submit", function(ev){
      ev.preventDefault();
      if(!f.reportValidity()) return;
      var fd = new FormData(f), body = new URLSearchParams(fd).toString();
      var msg = "Hi AG Dental, I'd like to book an appointment.\nName: " + fd.get("name") + "\nPhone: " + fd.get("phone") + "\nTreatment: " + fd.get("treatment") + (fd.get("when") ? "\nPreferred time: " + fd.get("when") : "") + (fd.get("message") ? "\nNote: " + fd.get("message") : "");
      if(fd.get("_honey")) return;
      fetch(f.action, {method:"POST", headers:{"Accept":"application/json"}, body: fd}).catch(function(){});
      var link = window.waLink(msg);
      var ok = $(".form-ok", f);
      ok.innerHTML = "Thank you, " + (fd.get("name") || "") + "! Your request has been sent and we'll call you back during clinic hours. <br><a class='btn btn-wa btn-sm' style='margin-top:12px' target='_blank' rel='noopener' href='" + link + "'>Also send it on WhatsApp for a faster reply</a>";
      ok.style.display = "block";
      $("button[type=submit]", f).disabled = true;
      try { window.open(link, "_blank", "noopener"); } catch(e) {}
      if(window.gtag) window.gtag("event", "generate_lead", {treatment: fd.get("treatment")});
    });
  });

  /* aligner wear-time check */
  $$("[data-wear]").forEach(function(root){
    var r = $("input", root), v = $(".wt-v", root), o = $(".wt-out", root);
    function upd(){ var out = parseFloat(r.value), worn = 24 - out; v.textContent = out + " h";
      var lv, h, t;
      if(out <= 2){ lv = "l0"; h = "On track: " + worn + " hours of wear"; t = "That's the 22-hour target. Your teeth should move on schedule."; }
      else if(out <= 4){ lv = "l1"; h = worn + " hours: just about okay"; t = "20 hours is the minimum. Try to cut snacking time, and brush quickly so the trays go back in sooner."; }
      else if(out <= 7){ lv = "l2"; h = worn + " hours: treatment will slow"; t = "Teeth may not keep up with the trays, they may stop fitting, and you may need extra refinement trays. Aim to wear them at least 20 hours a day."; }
      else { lv = "l3"; h = "Only " + worn + " hours of wear"; t = "At this level the aligners can't move your teeth as planned. Talk to us. We'll help you build a routine that works, or discuss whether fixed braces suit you better."; }
      o.className = "sym-out on wt-out " + lv; o.innerHTML = "<h4>" + h + "</h4><p style='margin:0'>" + t + "</p>"; }
    r.addEventListener("input", upd); upd();
  });

  /* year */
  $$("[data-year]").forEach(function(el){ el.textContent = new Date().getFullYear(); });
})();

/* ===== Dynamic layer (v3) ===== */
(function(){
  "use strict";
  var $ = function(s, r){ return (r||document).querySelector(s); };
  var $$ = function(s, r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* scroll progress + back-to-top ring */
  var bar = document.createElement("div"); bar.className = "scroll-prog"; document.body.appendChild(bar);
  var top = document.createElement("button"); top.className = "totop"; top.setAttribute("aria-label", "Back to top");
  top.innerHTML = '<svg viewBox="0 0 52 52"><circle class="trk" cx="26" cy="26" r="24"/><circle class="val" cx="26" cy="26" r="24"/></svg><b>↑</b>';
  document.body.appendChild(top);
  var ring = $(".val", top);
  top.addEventListener("click", function(){ window.scrollTo({top:0, behavior: reduce ? "auto" : "smooth"}); });
  var ticking = false;
  function onScroll(){
    var h = document.documentElement.scrollHeight - innerHeight, p = h > 0 ? Math.min(scrollY / h, 1) : 0;
    bar.style.transform = "scaleX(" + p + ")";
    ring.style.strokeDashoffset = 150.8 * (1 - p);
    top.classList.toggle("on", scrollY > 600);
    ticking = false;
  }
  addEventListener("scroll", function(){ if(!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
  onScroll();

  /* live open / closed status (clinic time, IST) */
  function ist(){ var d = new Date(); return new Date(d.getTime() + (d.getTimezoneOffset() + 330) * 60000); }
  function status(){
    var t = ist(), day = t.getDay(), m = t.getHours() * 60 + t.getMinutes(), open = 600, close = 1200;
    if(day !== 0 && m >= open && m < close){
      var left = close - m;
      return {open:true, text: left <= 60 ? "Open now · closes in " + left + " min" : "Open now · until 8 PM"};
    }
    var next = (day === 6 && m >= close) || day === 0 ? "Monday 10 AM" : (m < open && day !== 0 ? "today 10 AM" : "tomorrow 10 AM");
    if(day === 0) return {open:false, text:"Sunday: by appointment · opens " + next};
    return {open:false, text:"Closed now · opens " + next};
  }
  function paint(){
    var s = status();
    $$("[data-open]").forEach(function(el){
      el.classList.toggle("closed", !s.open);
      if(el.classList.contains("live-chip")) el.innerHTML = "<i></i>" + s.text;
      else el.textContent = s.text + " ·";
    });
  }
  paint(); setInterval(paint, 30000);

  /* rotating headline word */
  $$(".rot[data-words]").forEach(function(el){
    if(reduce) return;
    var w = el.dataset.words.split("|"), i = 0;
    setInterval(function(){
      el.classList.add("out");
      setTimeout(function(){ i = (i + 1) % w.length; el.textContent = w[i]; el.classList.remove("out"); }, 350);
    }, 2600);
  });

  /* rotating topbar promo */
  $$("[data-rotate]").forEach(function(el){
    var w = el.dataset.rotate.split("|"), i = 0;
    el.innerHTML = w[0];
    if(reduce) return;
    setInterval(function(){
      el.classList.add("out");
      setTimeout(function(){ i = (i + 1) % w.length; el.innerHTML = w[i]; el.classList.remove("out"); }, 400);
    }, 4200);
  });

  /* varied reveal directions in two-column layouts */
  $$(".grid-2").forEach(function(g){
    var kids = $$(":scope > .reveal", g);
    if(kids[0]) kids[0].classList.add("from-l");
    if(kids[1]) kids[1].classList.add("from-r");
  });
  $$(".stat, .est").forEach(function(el){ if(el.classList.contains("reveal")) el.classList.add("zoom"); });

  /* hero: sparkles + floating tooth particles + cursor parallax */
  var hero = $(".hero, .phero");
  if(hero && !reduce){
    var tooth = '<svg width="S" height="S" viewBox="0 0 24 24" fill="currentColor"><path d="M12 5.5C10.5 4 9 3.5 7.5 3.5 5 3.5 3.5 5.5 3.5 8c0 2 .8 3.3 1.3 5 .6 2 .6 7.5 2.7 7.5 2 0 1.5-5 3-6.5h3c1.5 1.5 1 6.5 3 6.5 2.1 0 2.1-5.5 2.7-7.5.5-1.7 1.3-3 1.3-5 0-2.5-1.5-4.5-4-4.5-1.5 0-3 .5-4.5 2z"/></svg>';
    if(getComputedStyle(hero).position === "static") hero.style.position = "relative";
    hero.style.overflow = "hidden";
    for(var k = 0; k < 9; k++){
      var p = document.createElement("span"), sz = 14 + Math.round(Math.random() * 22);
      p.className = "ptc"; p.innerHTML = tooth.replace(/S/g, sz);
      p.style.left = (Math.random() * 100) + "%"; p.style.bottom = (-40 - Math.random() * 60) + "px";
      p.style.animationDuration = (14 + Math.random() * 14) + "s"; p.style.animationDelay = (-Math.random() * 20) + "s";
      hero.insertBefore(p, hero.firstChild);
    }
    var panel = $(".hero-art .panel");
    if(panel){
      [[12,18],[78,12],[88,60],[20,70]].forEach(function(xy, j){
        var s = document.createElement("span"); s.className = "sparkle"; s.style.left = xy[0] + "%"; s.style.top = xy[1] + "%"; s.style.animationDelay = (j * .8) + "s"; panel.appendChild(s);
      });
      if(fine){
        hero.addEventListener("mousemove", function(e){
          var r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
          panel.style.transform = "perspective(900px) rotateY(" + (x * 10) + "deg) rotateX(" + (-y * 8) + "deg)";
        });
        hero.addEventListener("mouseleave", function(){ panel.style.transform = ""; });
      }
    }
  }

  /* 3D tilt + glare on cards */
  if(fine && !reduce){
    $$(".pillar, .card, .stat").forEach(function(c){
      c.classList.add("tilt");
      var g = document.createElement("span"); g.className = "glare"; c.appendChild(g);
      c.addEventListener("mousemove", function(e){
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        c.style.transform = "perspective(800px) rotateY(" + ((x - .5) * 8) + "deg) rotateX(" + ((.5 - y) * 8) + "deg) translateY(-4px)";
        c.style.setProperty("--gx", (x * 100) + "%"); c.style.setProperty("--gy", (y * 100) + "%");
      });
      c.addEventListener("mouseleave", function(){ c.style.transform = ""; });
    });
    /* magnetic buttons */
    $$(".btn-primary, .btn-wa").forEach(function(b){
      b.addEventListener("mousemove", function(e){
        var r = b.getBoundingClientRect();
        b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * .18) + "px," + ((e.clientY - r.top - r.height / 2) * .25) + "px)";
      });
      b.addEventListener("mouseleave", function(){ b.style.transform = ""; });
    });
    /* spotlight on navy sections */
    $$(".bg-navy").forEach(function(s){
      s.addEventListener("mousemove", function(e){
        var r = s.getBoundingClientRect();
        s.style.setProperty("--mx", (e.clientX - r.left) + "px"); s.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
    });
  }

  /* ripple on every button click */
  document.addEventListener("click", function(e){
    var b = e.target.closest && e.target.closest(".btn");
    if(!b || reduce) return;
    var r = b.getBoundingClientRect(), d = Math.max(r.width, r.height), s = document.createElement("span");
    s.className = "rip"; s.style.width = s.style.height = d + "px";
    s.style.left = (e.clientX - r.left - d / 2) + "px"; s.style.top = (e.clientY - r.top - d / 2) + "px";
    b.appendChild(s); setTimeout(function(){ s.remove(); }, 650);
  });

  /* slide-in implant offer card, once per visit, after 45% scroll or 25 s */
  var seen = false; try { seen = sessionStorage.getItem("agOffer") === "1"; } catch(e) {}
  if(!seen && !/\/(contact|thank-you)\//.test(location.pathname)){
    var pop = document.createElement("aside"); pop.className = "offer-pop"; pop.setAttribute("aria-label", "Implant offer");
    pop.innerHTML = '<button class="x" aria-label="Close">×</button><span class="eyebrow" style="color:#ffb38f;margin-bottom:6px">Missing a tooth?</span><h4>Dental implants from</h4><div class="big">₹13,500</div><p>Per implant, placed by our periodontist-implantologist. Your exact quote is given in writing after an X-ray.</p><div class="btn-row" style="margin-top:0"><a class="btn btn-primary btn-sm" href="/contact/?t=Dental%20Implant">Book a consultation</a><a class="btn btn-wa btn-sm" target="_blank" rel="noopener" href="' + window.waLink("Hi AG Dental, I saw the implant offer from ₹13,500 on your website and would like to book a consultation.") + '">WhatsApp</a></div>';
    document.body.appendChild(pop);
    var shown = false;
    var show = function(){ if(shown) return; shown = true; pop.classList.add("on"); try { sessionStorage.setItem("agOffer", "1"); } catch(e) {} };
    $(".x", pop).addEventListener("click", function(){ pop.classList.remove("on"); });
    addEventListener("scroll", function(){ var h = document.documentElement.scrollHeight - innerHeight; if(h > 0 && scrollY / h > .45) show(); }, {passive:true});
    setTimeout(show, 25000);
  }
})();

/* ===== Hero price slider ===== */
(function(){
  "use strict";
  var root = document.querySelector("[data-hslider]"); if(!root) return;
  var $$ = function(s, r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var track = root.querySelector(".hs-track"), slides = $$(".hslide", root), tabs = $$(".hs-tabs button", root);
  var DUR = 7000, cur = -1, timer = null, paused = false, anim = null;
  root.style.setProperty("--dur", DUR / 1000 + "s");

  function aligner(slide){
    var g = $$(".tooth-r", slide), m = slide.querySelector(".al-m"), st = slide.querySelector(".al-s"), bar = slide.querySelector(".al-bar i"), t0 = null, T = 4200;
    var labels = [[0,"Before treatment"],[.2,"Teeth start moving"],[.55,"Visibly straighter"],[.9,"Straight — retainers keep it there"]];
    function frame(t){ if(!t0) t0 = t; var p = Math.min((t - t0) / T, 1), e = p < .5 ? 2*p*p : 1 - Math.pow(-2*p + 2, 2)/2, k = 1 - e;
      g.forEach(function(el){ var d = el.dataset; el.setAttribute("transform", "translate(" + (d.dx*k) + " " + (d.dy*k) + ") rotate(" + (d.r*k) + " " + d.cx + " " + d.cy + ")"); });
      m.textContent = "Month " + Math.round(e * 12); bar.style.width = (e * 100) + "%";
      var l = labels[0][1]; labels.forEach(function(x){ if(e >= x[0]) l = x[1]; }); st.textContent = l;
      if(p < 1) anim = requestAnimationFrame(frame); }
    cancelAnimationFrame(anim); anim = requestAnimationFrame(frame);
  }
  var rctTimer = null;
  function rct(slide){
    var svg = slide.querySelector("svg"), li = $$(".rc-steps li", slide), s = 0;
    function go(k){ svg.setAttribute("data-s", k); li.forEach(function(x, j){ x.classList.toggle("on", j === k); }); }
    clearInterval(rctTimer); go(0);
    rctTimer = setInterval(function(){ s++; if(s > 5){ clearInterval(rctTimer); return; } go(s); }, 950);
  }
  function activate(i){
    if(i === cur) return; cur = i;
    slides.forEach(function(s, j){ s.classList.toggle("on", j === i); s.setAttribute("aria-hidden", j === i ? "false" : "true");
      $$("a,button", s).forEach(function(el){ el.tabIndex = j === i ? 0 : -1; }); });
    tabs.forEach(function(t, j){ t.classList.toggle("on", j === i); t.setAttribute("aria-selected", j === i);
      var bar = t.querySelector("i"); bar.style.animation = "none"; void bar.offsetWidth; bar.style.animation = ""; });
    var s = slides[i];
    if(s.querySelector(".al-art")) aligner(s);
    if(s.querySelector(".rc-art")) rct(s);
    schedule();
  }
  function go(i){ i = (i + slides.length) % slides.length; track.scrollTo({left: slides[i].offsetLeft - track.offsetLeft, behavior: reduce ? "auto" : "smooth"}); activate(i); }
  function schedule(){ clearTimeout(timer); if(reduce || paused) return; timer = setTimeout(function(){ go(cur + 1); }, DUR); }
  function pause(p){ paused = p; root.classList.toggle("paused", p); if(p) clearTimeout(timer); else schedule(); }

  tabs.forEach(function(t){ t.addEventListener("click", function(){ go(parseInt(t.dataset.go, 10)); }); });
  root.querySelector(".prev").addEventListener("click", function(){ go(cur - 1); });
  root.querySelector(".next").addEventListener("click", function(){ go(cur + 1); });
  track.addEventListener("keydown", function(e){ if(e.key === "ArrowRight"){ e.preventDefault(); go(cur + 1); } if(e.key === "ArrowLeft"){ e.preventDefault(); go(cur - 1); } });
  root.addEventListener("keydown", function(e){ if(e.target.closest(".hs-tabs") && (e.key === "ArrowRight" || e.key === "ArrowLeft")){ e.preventDefault(); go(cur + (e.key === "ArrowRight" ? 1 : -1)); tabs[cur].focus(); } });
  /* swipe / manual scroll sync */
  var st = null;
  track.addEventListener("scroll", function(){ clearTimeout(st); st = setTimeout(function(){
    var i = Math.round(track.scrollLeft / track.clientWidth); if(i !== cur) activate(i); }, 120); }, {passive:true});
  root.addEventListener("mouseenter", function(){ pause(true); });
  root.addEventListener("mouseleave", function(){ pause(false); });
  root.addEventListener("focusin", function(){ pause(true); });
  root.addEventListener("focusout", function(e){ if(!root.contains(e.relatedTarget)) pause(false); });
  track.addEventListener("touchstart", function(){ pause(true); setTimeout(function(){ pause(false); }, 9000); }, {passive:true});
  document.addEventListener("visibilitychange", function(){ if(document.hidden) clearTimeout(timer); else schedule(); });
  addEventListener("resize", function(){ track.scrollLeft = slides[cur].offsetLeft - track.offsetLeft; });
  activate(0);
})();

/* ===== v4: cursor glow ===== */
(function(){
  if(!(window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var g = document.createElement("div"); g.className = "glow"; document.body.appendChild(g);
  var x = innerWidth/2, y = innerHeight/2, cx = x, cy = y;
  addEventListener("mousemove", function(e){ x = e.clientX; y = e.clientY; }, {passive:true});
  (function loop(){ cx += (x - cx) * .12; cy += (y - cy) * .12; g.style.transform = "translate(" + cx + "px," + cy + "px)"; requestAnimationFrame(loop); })();
})();
