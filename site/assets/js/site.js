/* You Are Noticed: Shared Multi-Page Interactive Engine (v5.0) */
/* Zero em-dashes. Multi-instance Apple Glass Calculator, Ad Library Modal, Drawers & Live Eye Tracking. */
(function () {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  // 1. Mobile Navigation Toggle
  const mobBtn = document.getElementById('mobile-nav-btn');
  const mobPanel = document.getElementById('mobile-nav-panel');
  if (mobBtn && mobPanel) {
    mobBtn.addEventListener('click', () => {
      const open = mobPanel.classList.toggle('is-open');
      mobBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // 2. Living Peeping Cyclops Cursor Tracking
  const eyes = Array.from(document.querySelectorAll('[data-monster-eye]'));
  if (!prefersReduced && finePointer && eyes.length) {
    window.addEventListener('pointermove', (e) => {
      for (const svg of eyes) {
        const pupil = svg.querySelector('.yan-eye-pupil');
        if (!pupil) continue;
        const r = svg.getBoundingClientRect();
        const dx = e.clientX - (r.left + r.width / 2);
        const dy = e.clientY - (r.top + r.height / 2);
        const a = Math.atan2(dy, dx);
        const d = Math.min(7.5, Math.hypot(dx, dy) / 36);
        pupil.style.transform = `translate(${(Math.cos(a) * d).toFixed(2)}px, ${(Math.sin(a) * d).toFixed(2)}px)`;
      }
    }, { passive: true });
  }

  // 3. Hero 3D Depth Parallax + WebGL Shader
  const heroStage = document.getElementById('hero-3d-stage');
  const heroCard = document.getElementById('hero-3d-card');
  const canvas = document.getElementById('hero-3d-canvas');
  const imgEl = document.getElementById('hero-3d-img');
  const bubbles = Array.from(document.querySelectorAll('.hero-bubble'));
  const ptr = { tx: 0, ty: 0, x: 0, y: 0, active: false };

  if (!prefersReduced && finePointer && heroStage) {
    heroStage.addEventListener('pointermove', (e) => {
      const r = heroStage.getBoundingClientRect();
      ptr.tx = ((e.clientX - r.left) / r.width - 0.5) * 2;
      ptr.ty = ((e.clientY - r.top) / r.height - 0.5) * 2;
      ptr.active = true;
    }, { passive: true });
    heroStage.addEventListener('pointerleave', () => {
      ptr.tx = 0; ptr.ty = 0; ptr.active = false;
    });
  }

  let gl = null, uLoc = null, glReady = false;
  function initWebGL() {
    if (prefersReduced || !canvas || !imgEl) return;
    const ctx = canvas.getContext('webgl', { alpha: true, antialias: true });
    if (!ctx) return;
    const vs = `attribute vec2 p; varying vec2 v; void main(){ v=p*0.5+0.5; v.y=1.0-v.y; gl_Position=vec4(p,0.0,1.0); }`;
    const fs = `
      precision mediump float;
      uniform sampler2D uImg; uniform sampler2D uDep; uniform vec2 uM; uniform float uIn;
      varying vec2 v;
      void main(){
        float d = texture2D(uDep, clamp(v, 0.0, 1.0)).r;
        float lift = (1.0 - uIn) * (0.038 * (1.0 - d));
        vec2 uv = clamp(v - vec2(uM.x * (d - 0.45) * 0.03, uM.y * (d - 0.45) * 0.02 + lift), 0.002, 0.998);
        gl_FragColor = texture2D(uImg, uv);
      }`;
    const sh = (t, s) => { const o = ctx.createShader(t); ctx.shaderSource(o, s); ctx.compileShader(o); return ctx.getShaderParameter(o, ctx.COMPILE_STATUS) ? o : null; };
    const a = sh(ctx.VERTEX_SHADER, vs), b = sh(ctx.FRAGMENT_SHADER, fs);
    if (!a || !b) return;
    const pr = ctx.createProgram(); ctx.attachShader(pr, a); ctx.attachShader(pr, b); ctx.linkProgram(pr);
    if (!ctx.getProgramParameter(pr, ctx.LINK_STATUS)) return;
    ctx.useProgram(pr);
    const buf = ctx.createBuffer(); ctx.bindBuffer(ctx.ARRAY_BUFFER, buf);
    ctx.bufferData(ctx.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), ctx.STATIC_DRAW);
    const loc = ctx.getAttribLocation(pr, 'p'); ctx.enableVertexAttribArray(loc); ctx.vertexAttribPointer(loc, 2, ctx.FLOAT, false, 0, 0);

    let count = 0;
    const loadTex = (unit, src) => {
      const im = new Image(); im.crossOrigin = 'anonymous';
      im.onload = () => {
        try {
          const tx = ctx.createTexture(); ctx.activeTexture(ctx.TEXTURE0 + unit); ctx.bindTexture(ctx.TEXTURE_2D, tx);
          ctx.texParameteri(ctx.TEXTURE_2D, ctx.TEXTURE_WRAP_S, ctx.CLAMP_TO_EDGE);
          ctx.texParameteri(ctx.TEXTURE_2D, ctx.TEXTURE_WRAP_T, ctx.CLAMP_TO_EDGE);
          ctx.texParameteri(ctx.TEXTURE_2D, ctx.TEXTURE_MIN_FILTER, ctx.LINEAR);
          ctx.texParameteri(ctx.TEXTURE_2D, ctx.TEXTURE_MAG_FILTER, ctx.LINEAR);
          ctx.texImage2D(ctx.TEXTURE_2D, 0, ctx.RGBA, ctx.RGBA, ctx.UNSIGNED_BYTE, im);
          count++;
          if (count === 2) {
            gl = ctx;
            uLoc = {
              uImg: ctx.getUniformLocation(pr, 'uImg'),
              uDep: ctx.getUniformLocation(pr, 'uDep'),
              uM: ctx.getUniformLocation(pr, 'uM'),
              uIn: ctx.getUniformLocation(pr, 'uIn')
            };
            ctx.uniform1i(uLoc.uImg, 0); ctx.uniform1i(uLoc.uDep, 1);
            glReady = true;
            canvas.classList.add('is-active');
            resizeGL();
          }
        } catch (_e) {}
      };
      im.src = src;
    };
    loadTex(0, imgEl.getAttribute('src'));
    loadTex(1, canvas.dataset.depthSrc);
  }
  function resizeGL() {
    if (!glReady || !gl || !canvas || !heroCard) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(heroCard.clientWidth * dpr));
    canvas.height = Math.max(1, Math.floor(heroCard.clientHeight * dpr));
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  window.addEventListener('resize', resizeGL, { passive: true });
  initWebGL();

  const t0 = performance.now();
  function animate(now) {
    if (prefersReduced) return;
    const dt = (now - t0) / 1000;
    const intro = Math.min(1, 1 - Math.pow(1 - Math.min(1, dt / 1.1), 3));
    const tx = ptr.active ? ptr.tx : Math.sin(dt * 0.85) * 0.2;
    const ty = ptr.active ? ptr.ty : Math.cos(dt * 0.65) * 0.12;
    ptr.x += (tx - ptr.x) * 0.08;
    ptr.y += (ty - ptr.y) * 0.08;

    if (glReady && gl && uLoc) {
      gl.uniform2f(uLoc.uM, ptr.x, ptr.y);
      gl.uniform1f(uLoc.uIn, intro);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    if (heroCard) {
      heroCard.style.transform = `rotateX(${(-ptr.y * 2).toFixed(2)}deg) rotateY(${(ptr.x * 2.6).toFixed(2)}deg) scale(1.014)`;
    }
    for (const b of bubbles) {
      const z = parseFloat(b.dataset.depth || '1');
      b.style.transform = `translate3d(${(ptr.x * z * 14).toFixed(2)}px, ${(ptr.y * z * 10).toFixed(2)}px, ${Math.round(z * 40)}px)`;
    }
    requestAnimationFrame(animate);
  }
  if (!prefersReduced && (heroCard || bubbles.length)) requestAnimationFrame(animate);

  // 4. Drawers (Brief, Pricing Breakdown, Video Testimonial, Ad Library Detail)
  function openDrawer(id) {
    const el = document.getElementById(id);
    if (el) el.classList.add('is-open');
  }
  function closeAllDrawers() {
    document.querySelectorAll('.drawer-backdrop.is-open').forEach((d) => d.classList.remove('is-open'));
  }
  document.querySelectorAll('[data-open-drawer]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openDrawer(btn.dataset.openDrawer);
    });
  });
  document.querySelectorAll('.drawer-backdrop').forEach((bg) => {
    bg.addEventListener('click', (e) => {
      if (e.target === bg) closeAllDrawers();
    });
  });
  document.querySelectorAll('[data-close-drawer]').forEach((btn) => {
    btn.addEventListener('click', closeAllDrawers);
  });
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeAllDrawers();
  });

  // 5. Pricing Full Breakdowns (Zero Em-Dashes)
  const BREAKDOWNS = {
    foundation: {
      title: '60-Day Growth Foundation: Full Deliverable Breakdown',
      sub: '460 normal DIY or agency hours compressed into 60 calendar days (72% to 80% cost advantage).',
      rows: [
        ['1. Competitor Auction & Budget Plan (Day 3)', '20 hrs', '₹45,000 / $1,200'],
        ['2. Meta CAPI, Google Enhanced Conv., GA4 & PostHog (Day 7)', '35 hrs', '₹85,000 / $2,200'],
        ['3. Brand Media Library & Asset Taxonomy', '15 hrs', '₹25,000 / $600'],
        ['4. Conversion Lander / Funnel + CRM Attribution', '45 hrs', '₹1,20,000 / $2,800'],
        ['5. AI SEO & AI Overview Plan + 6 Comparison Pages + Directories', '55 hrs', '₹1,40,000 / $3,200'],
        ['6. Creative Strategy + Wave 1 Live Ads (10 Videos + 15 Statics)', '70 hrs', '₹2,25,000 / $4,800'],
        ['7. Organic Social Strategy + Custom AI Avatars + Kinomat Setup', '90 hrs', '₹2,60,000 / $5,900'],
        ['8. Slack & Meeting-Call Insight-to-Video Pipeline', '40 hrs', '₹1,30,000 / $3,000'],
        ['9. 30 Days Live Paid Media + Wave 2 Creative Iterations', '65 hrs', '₹2,10,000 / $4,200'],
        ['10. 4 Built-In Bonuses: Vault Access, Onboarding Audit, 6 Clips', '25 hrs', '₹1,60,000 / $2,250']
      ],
      total: 'Standalone Value: 460 hrs (₹14,00,000 / $30,150). Existing brands add +30 audit hours (₹4.25L / $7.5k Q1 Pilot, never discounted).',
      guarantee: 'Day-30 Milestone Guarantee: If tracking, core lander, or Wave 1 ads miss Day 30, Month 2 drops 25% automatically.'
    },
    launch: {
      title: '30-Day Launch & Amplifier: Full Deliverable Breakdown',
      sub: 'Unlocks after your 60-Day Foundation is live. Built for launches and major product boosts.',
      rows: [
        ['1. Launch Strategy & Offer Positioning Architecture', '16 hrs', '₹40,000 / $900'],
        ['2. 1 Hero Launch Film (45 to 60s + 3 Social Cutdowns)', '80 hrs', '₹4,50,000 / $8,500'],
        ['3. Launch Funnel Lander + Attribution QA', '25 hrs', '₹75,000 / $1,800'],
        ['4. 6 to 8 Launch Performance Video Ads + 10 Statics', '45 hrs', '₹1,65,000 / $3,500'],
        ['5. Creator Vetting, Reach-Band Modeling & Briefing', '35 hrs', '₹95,000 / $2,200'],
        ['6. Day-30 Launch Blitz & 7-Day Live Optimization', '24 hrs', '₹65,000 / $1,500']
      ],
      total: 'Standalone Value: 225 hrs (₹8,90,000 / $18,400). Creator fees pass through at exact cost.',
      guarantee: 'Every approved creator shortlist comes with a Conservative Lower Reach Limit and Upper Upside Limit from real 20-post medians.'
    },
    retainer: {
      title: 'Growth Team: Full Monthly Deliverable Breakdown',
      sub: 'Dedicated Creative Director, Video Editor, Media Buyer & Account Manager (3-month minimum).',
      rows: [
        ['1. Meta + Google Search/YouTube Management & Weekly Reporting', '40 hrs/mo', '₹1,10,000 / $2,500'],
        ['2. Monthly Performance Ads (15 Videos + 30 Statics; Scale: 30+50)', '95 hrs/mo', '₹2,60,000 / $5,200'],
        ['3. Ongoing AI Avatar + Call-to-Video Organic Content', '35 hrs/mo', '₹95,000 / $2,000'],
        ['4. Compounding AI SEO (4 to 6 Bottom-of-Funnel Pages + Citations)', '35 hrs/mo', '₹85,000 / $1,800'],
        ['5. Monthly Funnel Review + 24h Standard / 6h Live-Outage SLA', '25 hrs/mo', '₹75,000 / $1,700']
      ],
      total: 'In-House 4-Person Cost: 230 hrs/mo (₹6,25,000 / $13,200 per mo). Fixed Core: ₹2.25L/mo ($4k). App-Only Hybrid: ₹1.5L ($2.5k) + 3% to 4% New Sales.',
      guarantee: 'Performance Hybrid requires 1+ year operating history, 100/300+ active paying users, health audit pass, and real ad spend floor.'
    }
  };

  document.querySelectorAll('[data-breakdown]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const b = BREAKDOWNS[btn.dataset.breakdown];
      if (!b) return;
      const t = document.getElementById('bd-title');
      const s = document.getElementById('bd-sub');
      const r = document.getElementById('bd-rows');
      const f = document.getElementById('bd-foot');
      if (t) t.textContent = b.title;
      if (s) s.textContent = b.sub;
      if (r) r.innerHTML = b.rows.map((row) => `<tr><td>${row[0]}</td><td class="mono">${row[1]}</td><td class="mono">${row[2]}</td></tr>`).join('');
      if (f) f.innerHTML = `<p style="margin:0 0 8px;font-weight:700;">${b.total}</p><p style="margin:0;color:var(--yan-text-secondary);font-size:13px;">${b.guarantee}</p>`;
      openDrawer('breakdown-drawer');
    });
  });

  // 6. Pricing Region Toggle (India vs Global)
  document.querySelectorAll('[data-price-region]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const group = btn.closest('.seg-switch');
      if (group) group.querySelectorAll('[data-price-region]').forEach((b) => b.setAttribute('aria-pressed', 'false'));
      btn.setAttribute('aria-pressed', 'true');
      const reg = btn.dataset.priceRegion;
      document.querySelectorAll('[data-inr][data-usd]').forEach((el) => {
        el.textContent = el.dataset[reg];
      });
    });
  });

  // 7. Work / Creative Ads Filter Tabs
  document.querySelectorAll('[data-work-filter]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const bar = btn.closest('.showcase-tabs');
      if (bar) bar.querySelectorAll('[data-work-filter]').forEach((b) => b.setAttribute('aria-selected', 'false'));
      btn.setAttribute('aria-selected', 'true');
      const f = btn.dataset.workFilter;
      document.querySelectorAll('.work-card').forEach((c) => {
        c.hidden = f !== 'all' && c.dataset.cat !== f;
      });
    });
  });

  // 8. Reusable Multi-Instance Apple Glass Ad Budget Calculator
  document.querySelectorAll('[data-calc-widget]').forEach((root) => {
    let curr = 'USD';
    const FX = 85;
    const cpcEl = root.querySelector('[data-calc-cpc]');
    const budEl = root.querySelector('[data-calc-budget]');
    const cvrEl = root.querySelector('[data-calc-cvr]');
    if (!cpcEl || !budEl || !cvrEl) return;

    const fmt = (usd, dec = 0) => {
      const val = curr === 'INR' ? usd * FX : usd;
      return (curr === 'INR' ? '₹' : '$') + val.toLocaleString(curr === 'INR' ? 'en-IN' : 'en-US', {
        minimumFractionDigits: dec, maximumFractionDigits: dec
      });
    };

    const update = () => {
      const scpc = parseFloat(cpcEl.value);
      const mbud = parseFloat(budEl.value);
      const cvr = parseFloat(cvrEl.value) / 100;
      const mcpc = scpc * 0.65;
      const cps = mcpc / cvr;
      const wk = Math.round((mbud / 4.33) / cps);
      const minMonthly = Math.round((50 * cps) * 4.33);

      const q = (sel) => root.querySelector(sel);
      q('[data-out-cpc]').textContent = fmt(scpc, curr === 'USD' ? 2 : 0);
      q('[data-out-budget]').textContent = fmt(mbud, 0);
      q('[data-out-cvr]').textContent = Math.round(cvr * 100) + '%';
      q('[data-res-meta-cpc]').textContent = fmt(mcpc, curr === 'USD' ? 2 : 0);
      q('[data-res-cps]').textContent = fmt(cps, curr === 'USD' ? 2 : 0);
      q('[data-res-wk]').textContent = wk + ' signups/wk';
      q('[data-res-floor]').textContent = fmt(minMonthly, 0) + '/mo';

      const status = q('[data-res-status]');
      const note = q('[data-res-note]');
      if (wk < 25) {
        status.textContent = 'Too Early for Paid Ads: Start with You Are Noticed Lab';
        status.className = 'pill pill-red';
        note.textContent = `At ${wk} signups per week, Meta cannot collect enough conversion signals to optimize (it needs roughly 50 per week). Hold off on paid ads and use our free 13,000+ Ad Library, SEO plugins, and organic video tools first.`;
      } else if (wk < 50) {
        status.textContent = 'Ready for 60-Day Foundation (Expect 15+ Day Learning)';
        status.className = 'pill';
        note.textContent = `You have workable media budget (${wk} signups per week), though Meta will take 15+ days to stabilize learning. Stronger video hooks and landing pages typically trim cost per signup by 15% to 25%.`;
      } else {
        status.textContent = 'Scale Ready: Clears the 50 Signups/Week Floor';
        status.className = 'pill';
        note.textContent = `Strong auction fit (${wk} signups per week clears Meta's 50-event weekly threshold for roughly 7-day learning). Ideal for our 60-Day Growth Foundation and Growth Team.`;
      }
    };

    [cpcEl, budEl, cvrEl].forEach((el) => el.addEventListener('input', update));
    root.querySelectorAll('[data-calc-curr]').forEach((b) => {
      b.addEventListener('click', () => {
        root.querySelectorAll('[data-calc-curr]').forEach((x) => x.setAttribute('aria-pressed', 'false'));
        b.setAttribute('aria-pressed', 'true');
        curr = b.dataset.calcCurr;
        update();
      });
    });
    update();
  });

  // 9. Video Testimonial Preview Drawer
  const VIDEOS = {
    v1: {
      title: 'Cutting Cost Per Signup 22% After Fixing Broken Attribution',
      speaker: 'Co-Founder · Series A Analytics SaaS (Bengaluru)',
      duration: '1:42 Founder Story',
      quote: '"Our previous team celebrated CTR while half our Meta events double-fired. You Are Noticed rebuilt CAPI in week one, replaced our feature slides with real objection hooks, and gave our board honest acquisition math."'
    },
    v2: {
      title: 'Turning Weekly Customer Calls Into 18 Live Video Ads in 30 Days',
      speaker: 'Founder · Workflow Automation SaaS (Dubai, UAE)',
      duration: '2:08 Founder Story',
      quote: '"We used to spend two weeks debating one static ad. Wiring our customer calls into their script and AI avatar pipeline turned live sales objections into our highest-converting creatives."'
    },
    v3: {
      title: 'Scaling 4 SaaS Client Accounts Without Adding Editor Payroll',
      speaker: 'Managing Partner · Performance Marketing Agency (Mumbai)',
      duration: '1:55 Agency Partner Story',
      quote: '"Hiring senior editors who actually understand B2B SaaS hooks takes months. Plugging You Are Noticed in as our white-label creative partner let us deliver 10 sharp videos a month on a 48-hour SLA."'
    }
  };
  document.querySelectorAll('[data-video-id]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const v = VIDEOS[btn.dataset.videoId];
      if (!v) return;
      const t = document.getElementById('vid-title');
      const s = document.getElementById('vid-speaker');
      const d = document.getElementById('vid-duration');
      const q = document.getElementById('vid-quote');
      if (t) t.textContent = v.title;
      if (s) s.textContent = v.speaker;
      if (d) d.textContent = v.duration;
      if (q) q.textContent = v.quote;
      openDrawer('video-drawer');
    });
  });

  // 10. Interactive 13,000+ Ad Library Filters & Detail Inspection Modal (GitHub ad_library style)
  const adlibCards = Array.from(document.querySelectorAll('.adlib-card'));
  if (adlibCards.length) {
    let curSource = 'all';
    let curFmt = 'all';
    const searchEl = document.getElementById('adlib-q');

    const filterAds = () => {
      const q = (searchEl ? searchEl.value : '').trim().toLowerCase();
      let shown = 0;
      adlibCards.forEach((card) => {
        const srcOk = curSource === 'all' || card.dataset.source === curSource || (curSource === 'saas' && card.dataset.saas === 'true');
        const fmtOk = curFmt === 'all' || card.dataset.fmt === curFmt;
        const qOk = !q || card.textContent.toLowerCase().includes(q);
        const vis = srcOk && fmtOk && qOk;
        card.hidden = !vis;
        if (vis) shown++;
      });
      const cnt = document.getElementById('adlib-count');
      if (cnt) cnt.textContent = `Showing ${shown} live preview breakdowns (13,000+ full library unlocks via email below)`;
    };

    document.querySelectorAll('[data-ad-source]').forEach((btn) => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-ad-source]').forEach((b) => b.setAttribute('aria-pressed', 'false'));
        btn.setAttribute('aria-pressed', 'true');
        curSource = btn.dataset.adSource;
        filterAds();
      });
    });
    document.querySelectorAll('[data-ad-fmt]').forEach((btn) => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-ad-fmt]').forEach((b) => b.setAttribute('aria-pressed', 'false'));
        btn.setAttribute('aria-pressed', 'true');
        curFmt = btn.dataset.adFmt;
        filterAds();
      });
    });
    if (searchEl) searchEl.addEventListener('input', filterAds);

    adlibCards.forEach((card) => {
      card.addEventListener('click', () => {
        const set = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val || ''; };
        set('ad-m-id', card.dataset.id);
        set('ad-m-brand', card.dataset.brand);
        set('ad-m-hook', card.dataset.hook);
        set('ad-m-why', card.dataset.why);
        set('ad-m-psych', card.dataset.psych);
        set('ad-m-prompt', card.dataset.prompt);
        openDrawer('ad-detail-drawer');
      });
    });
    filterAds();
  }

  // 11. Interactive 4-Gate Hybrid Checker on Growth Team Page
  const gateChecks = Array.from(document.querySelectorAll('[data-hybrid-gate]'));
  const gateOut = document.getElementById('hybrid-gate-result');
  if (gateChecks.length && gateOut) {
    const evalGates = () => {
      const passed = gateChecks.filter((c) => c.checked).length;
      if (passed === gateChecks.length) {
        gateOut.textContent = 'All 4 gates checked: You are eligible to apply for our Performance Hybrid tier (₹1.5L / $2,500 per mo + 3% to 4% new collected sales).';
        gateOut.style.background = '#E7F7EE';
        gateOut.style.color = '#0B5D34';
      } else {
        gateOut.textContent = `${passed} of ${gateChecks.length} gates checked. All 4 gates are required for Hybrid; otherwise our Fixed Core or Scale Growth Team is the cleanest fit.`;
        gateOut.style.background = '#F6F4EF';
        gateOut.style.color = '#080808';
      }
    };
    gateChecks.forEach((c) => c.addEventListener('change', evalGates));
    evalGates();
  }

  // 12. Blog Table-of-Contents Active Scroll-Spy & Newsletter Form
  const tocLinks = Array.from(document.querySelectorAll('.toc-list a[href^="#"]'));
  if (tocLinks.length) {
    const targets = tocLinks.map((a) => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const onBlogScroll = () => {
      const y = window.scrollY + 140;
      let cur = targets[0] ? targets[0].id : '';
      for (const h of targets) {
        if (h.offsetTop <= y) cur = h.id;
      }
      tocLinks.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === '#' + cur));
    };
    window.addEventListener('scroll', onBlogScroll, { passive: true });
    onBlogScroll();
  }

  document.querySelectorAll('[data-newsletter-form]').forEach((nf) => {
    nf.addEventListener('submit', (e) => {
      e.preventDefault();
      const msg = nf.querySelector('[data-newsletter-msg]');
      if (msg) {
        msg.hidden = false;
        msg.textContent = 'Subscribed in preview mode. Connect your email provider webhook to deliver weekly teardowns.';
      }
    });
  });

  // 13. Open-Access 520+ GTM Playbooks Region Filter (Each Card Loads Its Own Standalone GTM Page!)
  const gtmCards = Array.from(document.querySelectorAll('.gtm-card'));
  if (gtmCards.length) {
    document.querySelectorAll('[data-gtm-region]').forEach((btn) => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-gtm-region]').forEach((b) => b.setAttribute('aria-pressed', 'false'));
        btn.setAttribute('aria-pressed', 'true');
        const reg = btn.dataset.gtmRegion;
        gtmCards.forEach((c) => {
          c.hidden = reg !== 'all' && c.dataset.region !== reg;
        });
      });
    });
  }

  // 14. Interactive Portfolio / Case Architecture & Ad Spec Drawer
  const WORK_SPECS = {
    w1: {
      tag: 'Case Architecture · Spec',
      title: 'Stopping a $13/click bloodbath and trimming signup cost 22%',
      hook: 'Bottleneck: Duplicate browser pixels fired 3x per trial while generic UI screenshots burned $13 Google clicks at a 4.8% landing-page signup rate.',
      arch: 'Day 3 locked the real Meta (-35% CPC) vs Search budget split. Day 7 wired deduplicated server-side CAPI + PostHog revenue sync. Day 21 launched a dedicated objection-matched lander, followed by 25 Wave 1 video and receipt-static ads on Day 30.',
      kpi: '0 duplicate conversion fires, CAPI Event Match Score 8.8/10, and -18% to -24% lower cost per qualified signup inside 60 days.'
    },
    w2: {
      tag: '28s Pattern-Interrupt Video Ad · Spec',
      title: '"Your SDRs are not lazy. Your ads are boring."',
      hook: '0:00 to 0:03 Visual Hook: Split-screen of an empty sales calendar next to 14 identical blue B2B SaaS ads scrolling past on mute.',
      arch: '0:04 flips the blame from sales reps to forgettable top-of-funnel creative, then snaps at 0:09 into a 2x Retina live product capture built in Kinomat showing a prospect self-qualifying in 14 seconds.',
      kpi: 'Engineered for Meta Reels & YouTube Shorts thumb-stop rate >34% and sub-$6 B2B click costs.'
    },
    w3: {
      tag: 'High-Contrast Static Ad · Spec',
      title: '"Paying $14/click on Google? Look at this receipt."',
      hook: 'Visual Format: Crisp thermal-paper SaaS cost receipt contrasting 5 bloated legacy plugin bills against 1 clean stack.',
      arch: 'Uses loss-aversion and itemized number specificity so CFOs and technical founders decode the entire value proposition in under 1.5 seconds without clicking play.',
      kpi: 'Built for LinkedIn & Meta retargeting pools to lift click-to-signup conversion 15% to 25%.'
    },
    w4: {
      tag: '45s Flagship Commercial Film · Spec',
      title: 'Zero cameras. Zero studio rental. One 45s launch film.',
      hook: 'Concept: Surreal architectural crane lifting a glowing monolith over a frozen enterprise office while one calm founder ships in 1 click.',
      arch: 'Directed AI cinematography blended with frame-by-frame human cleanup, custom foley sound design, and crisp real-app UI compositing delivered in 18 calendar days.',
      kpi: 'Includes 16:9 Homepage/Product Hunt master + three 9:16 paid-social hook cutdowns.'
    },
    w5: {
      tag: 'AI SEO & ChatGPT Citations · Spec',
      title: '6 Comparison Pages Winning ChatGPT & AI Overview Citations',
      hook: 'Problem: Buyers ask ChatGPT "best [category] alternative for 50-person team" before ever clicking a paid search ad.',
      arch: 'Server-rendered comparison matrices, transparent pricing tables, verifiable schema, and paced directory citations so LLMs cite your product accurately inside shortlist prompts.',
      kpi: 'Compounds high-intent organic signups alongside paid acquisition from Day 30 onward.'
    },
    w6: {
      tag: '5-Slide Outcome Carousel · Spec',
      title: '"Nobody wakes up wishing for a new dashboard."',
      hook: 'Slide 1 calls out dashboard fatigue directly; Slides 2 to 4 replace 5 manual Monday reporting steps with 1 automated Slack digest.',
      arch: 'Designed for LinkedIn document feeds and Meta 1:1 carousels where every swipe deepens buyer qualification before the click.',
      kpi: 'High save-and-forward rate inside internal buyer Slack channels.'
    },
    w7: {
      tag: 'Eavesdrop Call-to-Video · Spec',
      title: '"Pulled straight from Tuesday\'s sales call."',
      hook: 'Source: Real 40-second customer objection captured on a weekly discovery call ("migration took us 3 months last time").',
      arch: 'Automatically extracted via our Slack-to-Video pipeline, scripted into a 35-second myth-vs-reality walkthrough, and rendered with your custom founder AI avatar + live screen proof.',
      kpi: 'Ships 15 to 30 authentic buyer-language video ads monthly with <30 mins of founder time.'
    },
    w8: {
      tag: 'Agency White-Label Pod · Spec',
      title: '3 SaaS Client Accounts. 1 Invisible 48-Hour Pod.',
      hook: 'Agency Bottleneck: Turning down lucrative SaaS retainers because senior B2B video editors take 90 days to recruit.',
      arch: 'Private Slack intake -> 24h script & hook alignment from our 13,000+ Ad Vault -> 48h unbranded delivery of 10 videos + 25 statics/mo across 3 client accounts under strict NDA.',
      kpi: 'Saves 60%+ vs in-house creative payroll plus adds 20% wholesale margin on Flagship Ad Films.'
    }
  };

  document.querySelectorAll('[data-work-id]').forEach((el) => {
    const trigger = (e) => {
      const spec = WORK_SPECS[el.dataset.workId];
      if (!spec) return;
      e.preventDefault();
      const set = (id, val) => { const n = document.getElementById(id); if (n) n.textContent = val || ''; };
      set('wk-m-tag', spec.tag);
      set('wk-m-title', spec.title);
      set('wk-m-hook', spec.hook);
      set('wk-m-arch', spec.arch);
      set('wk-m-kpi', spec.kpi);
      openDrawer('work-detail-drawer');
    };
    el.addEventListener('click', trigger);
    el.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') trigger(e);
    });
  });

  // 15. Interactive Agency Margin & Profit Simulator
  document.querySelectorAll('[data-agency-sim]').forEach((root) => {
    let curr = 'INR';
    const clientsEl = root.querySelector('[data-ag-clients]');
    const filmsEl = root.querySelector('[data-ag-films]');
    if (!clientsEl || !filmsEl) return;

    const fmt = (inr, usd) => curr === 'INR'
      ? '₹' + Math.round(inr).toLocaleString('en-IN')
      : '$' + Math.round(usd).toLocaleString('en-US');

    const updateAg = () => {
      const clients = parseInt(clientsEl.value, 10) || 3;
      const films = parseInt(filmsEl.value, 10) || 1;
      const pods = Math.ceil(clients / 3);
      // In-house: ~1.5 senior editors + part-time CD per 3 SaaS clients = ₹2.8L/mo or $5,400/mo per pod
      const inhouseInr = pods * 280000;
      const inhouseUsd = pods * 5400;
      const podInr = pods * 110000;
      const podUsd = pods * 2000;
      const saveInr = inhouseInr - podInr;
      const saveUsd = inhouseUsd - podUsd;
      // 20% partner margin on Flagship Film (~₹2.5L avg film -> ₹50k margin; ~$6,500 avg film -> $1,300 margin)
      const filmMarginInr = films * 50000;
      const filmMarginUsd = films * 1300;

      const q = (s) => root.querySelector(s);
      q('[data-ag-out-clients]').textContent = `${clients} SaaS client${clients > 1 ? 's' : ''} (${pods} pod${pods > 1 ? 's' : ''})`;
      q('[data-ag-out-films]').textContent = `${films} film${films === 1 ? '' : 's'} / quarter`;
      q('[data-ag-inhouse]').textContent = fmt(inhouseInr, inhouseUsd) + '/mo';
      q('[data-ag-pod]').textContent = fmt(podInr, podUsd) + '/mo';
      q('[data-ag-saved]').textContent = fmt(saveInr, saveUsd) + '/mo';
      q('[data-ag-bonus]').textContent = '+' + fmt(filmMarginInr, filmMarginUsd) + '/qtr';
    };

    [clientsEl, filmsEl].forEach((el) => el.addEventListener('input', updateAg));
    root.querySelectorAll('[data-ag-curr]').forEach((b) => {
      b.addEventListener('click', () => {
        root.querySelectorAll('[data-ag-curr]').forEach((x) => x.setAttribute('aria-pressed', 'false'));
        b.setAttribute('aria-pressed', 'true');
        curr = b.dataset.agCurr;
        updateAg();
      });
    });
    updateAg();
  });

  // 16. Interactive Meme / Reality Switcher Tabs Across Service Pages
  document.querySelectorAll('[data-meme-group]').forEach((grp) => {
    const tabs = Array.from(grp.querySelectorAll('[data-meme-tab]'));
    const panels = Array.from(grp.querySelectorAll('[data-meme-panel]'));
    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        const target = tab.dataset.memeTab;
        tabs.forEach((t) => t.setAttribute('aria-selected', t === tab ? 'true' : 'false'));
        panels.forEach((p) => { p.hidden = p.dataset.memePanel !== target; });
      });
    });
  });

  // 17. Interactive Kinomat 12-Month ROI & Stack Replacement Calculator
  document.querySelectorAll('[data-kinomat-roi]').forEach((root) => {
    let curr = 'INR';
    const vidsEl = root.querySelector('[data-km-vids]');
    const modeBtns = Array.from(root.querySelectorAll('[data-km-tier]'));
    let tier = 'brand';
    if (!vidsEl) return;

    const fmt = (inr, usd) => curr === 'INR'
      ? '₹' + Math.round(inr).toLocaleString('en-IN')
      : '$' + Math.round(usd).toLocaleString('en-US');

    const updateKm = () => {
      const vids = parseInt(vidsEl.value, 10) || 20;
      const keyInr = tier === 'agency' ? 75000 : 39000;
      const keyUsd = tier === 'agency' ? 999 : 499;
      // Cloud SaaS stack ($280/mo = ₹23.8k/mo) + freelance per-video edit cost (₹3,200 / $65 per video)
      const monthlyOldInr = 22000 + vids * 3200;
      const monthlyOldUsd = 280 + vids * 65;
      const yrOldInr = monthlyOldInr * 12;
      const yrOldUsd = monthlyOldUsd * 12;
      // Direct raw API cost (~₹120 / $1.80 per video)
      const yrApiInr = vids * 120 * 12;
      const yrApiUsd = vids * 2 * 12;
      const netSaveInr = yrOldInr - (keyInr + yrApiInr);
      const netSaveUsd = yrOldUsd - (keyUsd + yrApiUsd);
      const hrsSaved = Math.round(vids * 3.5);
      const paybackDays = Math.max(4, Math.round((keyInr / monthlyOldInr) * 30));

      const q = (s) => root.querySelector(s);
      q('[data-km-out-vids]').textContent = `${vids} videos / month`;
      q('[data-km-old-yr]').textContent = fmt(yrOldInr, yrOldUsd) + '/yr';
      q('[data-km-key-cost]').textContent = fmt(keyInr, keyUsd) + ' once';
      q('[data-km-net-save]').textContent = fmt(netSaveInr, netSaveUsd) + ' saved';
      q('[data-km-hrs]').textContent = `${hrsSaved} hrs/mo (${paybackDays}-day payback)`;
    };

    vidsEl.addEventListener('input', updateKm);
    modeBtns.forEach((b) => {
      b.addEventListener('click', () => {
        modeBtns.forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        tier = b.dataset.kmTier;
        updateKm();
      });
    });
    root.querySelectorAll('[data-km-curr]').forEach((b) => {
      b.addEventListener('click', () => {
        root.querySelectorAll('[data-km-curr]').forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        curr = b.dataset.kmCurr;
        updateKm();
      });
    });
    updateKm();
  });

  // 18. GPU-Only Scroll Reveal Choreography & Subtle 3D Card Tilt (Gated for Reduced Motion & Headless Instant View)
  if (!prefersReduced && 'IntersectionObserver' in window && !navigator.webdriver) {
    const targets = Array.from(document.querySelectorAll(
      '.char-card, .spine-row, .bento-tile, .p-card, .vb-card, .meme-stage, .launch-shot-card, .v-stat, .skill-card, .srv-card, .video-card'
    ));
    targets.forEach((el, idx) => {
      el.setAttribute('data-reveal', '');
      el.style.transitionDelay = `${(idx % 3) * 45}ms`;
    });
    document.documentElement.classList.add('js-motion');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -40px 0px', threshold: 0.08 });
    targets.forEach((el) => io.observe(el));
  }

  if (!prefersReduced && finePointer) {
    document.querySelectorAll('.char-card, .vault-art-frame').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        const nx = (e.clientX - r.left) / r.width - 0.5;
        const ny = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = `perspective(900px) rotateX(${(-ny * 3.2).toFixed(2)}deg) rotateY(${(nx * 3.8).toFixed(2)}deg) translateY(-3px)`;
      }, { passive: true });
      card.addEventListener('pointerleave', () => {
        card.style.transform = '';
      });
    });
  }

  // 19. Forms (Honest Local Preview Feedback)
  const vaultForm = document.getElementById('vault-unlock-form');
  if (vaultForm) {
    vaultForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const email = vaultForm.querySelector('input[type="email"]');
      const out = document.getElementById('vault-unlock-status');
      if (out) {
        out.hidden = false;
        out.textContent = `Preview unlock triggered for ${email ? email.value : 'your email'}. Connect your email capture webhook to deliver instant access to all 13,000+ Meta, ChatGPT, E-com, and SaaS ads.`;
      }
    });
  }
  const briefForm = document.getElementById('brief-form');
  if (briefForm) {
    briefForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const msg = document.getElementById('brief-status');
      if (msg) {
        msg.hidden = false;
        msg.textContent = 'Brief captured in local preview mode. Connect your live CRM or Calendly webhook before publishing.';
      }
    });
  }
})();
