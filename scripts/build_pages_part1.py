import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared_components import render_page, calc_widget_html, faq_section_html, agency_sim_html, testimonials_band_html, PERCH_EYE

# ==================== 1. FLAGSHIP HOMEPAGE (index.html) ====================
VIDEO_DRAWER = '''
  <div id="video-drawer" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="vid-title">
    <div class="drawer-panel">
      <div class="drawer-top">
        <div>
          <span class="pill">Wall of Love · Video Slot</span>
          <h3 id="vid-title" class="h-card" style="margin-top:8px;">Client Story</h3>
        </div>
        <button class="drawer-close" type="button" data-close-drawer>Close ✕</button>
      </div>
      <div style="background:#0C0D12;color:var(--yan-white);border-radius:16px;padding:36px 24px;text-align:center;">
        <div class="play-circle" style="margin-inline:auto;">▶</div>
        <div id="vid-duration" class="mono" style="font-size:12px;color:var(--yan-yellow);margin-top:14px;"></div>
        <p class="muted-dark" style="font-size:13px;margin:10px 0 0;">Embed your live YouTube, Vimeo, or Loom iframe here when verified recordings are ready.</p>
      </div>
      <blockquote id="vid-quote" class="lead-serif" style="margin:0;font-style:italic;"></blockquote>
      <div id="vid-speaker" class="mono" style="font-size:12.5px;font-weight:700;color:var(--yan-red);"></div>
      <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
    </div>
  </div>'''

HOME_BODY = f'''
    <!-- 1. HERO STAGE (ZERO CROPPED HEADS, HIGH-CONTRAST CTAs) -->
    <section class="hero-wrap" id="hero-3d-stage" aria-label="Introduction">
      <div class="hero-canvas-shell">
        <div class="hero-bg-stage" id="hero-3d-card">
          <img
            id="hero-3d-img"
            class="hero-3d-img"
            src="./assets/img/hero_saas_peeping_v3.jpg"
            alt="A SaaS founder calmly working on his laptop while rival executives, curious young builders, and a surprised aunty peep over his shoulder"
            width="1344"
            height="756"
          >
          <canvas id="hero-3d-canvas" class="hero-3d-canvas" data-depth-src="./assets/img/hero_saas_peeping_depth.png" aria-hidden="true"></canvas>
          <div class="hero-bubble dark b1" data-depth="1.15">Rival CEOs: "How is their CAC this low?"</div>
          <div class="hero-bubble b2" data-depth="0.9">Young builders taking notes</div>
          <div class="hero-bubble b3" data-depth="1.35">Even your neighbour noticed.</div>
        </div>

        <div class="hero-copy-zone">
          <div class="hero-copy">
            <span class="pill pill-dark">Creative Distribution Studio · India · UAE · Global</span>
            <h1 class="h-poster" style="margin-top:16px;">You Are<br>Noticed<span class="red-sq"></span></h1>
            <p class="hero-subline">Do we really need to explain it?</p>
            <p class="hero-positioning">
              You Are Noticed is a creative distribution studio for SaaS companies and modern agencies. We pair original creative with real market data, honest attribution, and engineered growth systems to build distribution that compounds.
            </p>
            <div class="cta-row">
              <button class="btn btn-ink btn-lg" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
              <a class="text-cta" href="./lab/ad-library.html">Steal 13,000+ ad creatives →</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. BRANDS WE WORK WITH -->
    <section class="brands-band" aria-label="Brands we work with">
      <div class="wrap">
        <div class="brands-head">
          <span class="brands-title">BRANDS WE WORK WITH</span>
        </div>
        <div class="brands-grid">
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#0F141C;color:#FFD400;">M</span><strong>MetricFlow</strong></div><span>B2B Analytics</span></div>
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#0E4D5C;color:#FFFFFF;">S</span><strong>StackPulse</strong></div><span>Cloud DevOps</span></div>
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#FFD400;color:#0F141C;">L</span><strong>LedgerBox</strong></div><span>FinOps SaaS</span></div>
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#EF001D;color:#FFFFFF;">C</span><strong>CloudMint</strong></div><span>Checkout SaaS</span></div>
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#14532D;color:#FFFFFF;">CS</span><strong>CartScale</strong></div><span>Commerce AI</span></div>
          <div class="brand-tile"><div class="brand-logo-mark"><span class="brand-dot-icon" style="background:#1E293B;color:#FFD400;">R</span><strong>RelayOps</strong></div><span>Workflow CRM</span></div>
        </div>
      </div>
    </section>

    <!-- 3. 3D CHARACTER PERSONA CARDS (UNOBSTRUCTED 3D CHARACTERS + CRISP CONVERSION COPY!) -->
    <section class="band band-mesh-light b-bot" id="solutions">
      <div class="wrap">
        <div style="text-align:center;max-width:760px;margin-inline:auto;">
          <span class="pill">Pick Your Stage</span>
          <h2 class="h-editorial" style="margin-top:14px;">Built for three very different Monday mornings<span class="red-sq"></span></h2>
          <p class="muted" style="margin:12px auto 0;max-width:58ch;font-size:16px;">Choose the scene closest to where you sit today to open the exact playbook, tools, or studio build for your stage.</p>
        </div>

        <div class="character-grid">
          <!-- CARD 1: ESTABLISHED SAAS (3D WOLF ON A YACHT) -->
          <article class="char-card">
            <a class="char-stage" href="./solutions/established-saas.html">
              <span class="char-tag">ESTABLISHED SAAS</span>
              <img src="./assets/img/persona_yacht_3d.jpg" alt="3D character of a wealthy SaaS founder on a luxury yacht throwing ad spend banknotes into the ocean wind" width="1280" height="720">
            </a>
            <div class="char-body">
              <div>
                <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">REVENUE IN · READY TO SCALE</span>
                <h3 class="char-title">Throwing ad money off the deck hoping Meta figures it out?</h3>
                <p class="char-desc">You already have paying users and ad budget, yet broken CAPI signals and tired feature ads quietly burn margin. Fix tracking in 7 days and scale winning creative.</p>
              </div>
              <a class="btn btn-ink" href="./solutions/established-saas.html">Fix My Ad Scale →</a>
            </div>
          </article>

          <!-- CARD 2: EARLY-STAGE FOUNDER (3D IRON MAN IN A CAVE) -->
          <article class="char-card">
            <a class="char-stage" href="./solutions/early-builders.html">
              <span class="char-tag">EARLY-STAGE FOUNDER</span>
              <img src="./assets/img/persona_ironman_3d.jpg" alt="3D character of a gritty startup founder forging a glowing SaaS prototype with a hammer and sparks inside a cave workshop" width="1280" height="720">
            </a>
            <div class="char-body">
              <div>
                <span class="mono" style="font-size:11px;font-weight:700;color:#0F4C5C;">BUILDING V1 · PROTECT RUNWAY</span>
                <h3 class="char-title">Forging your product in a cave? Do not hire our studio yet.</h3>
                <p class="char-desc">Win your first 100 customers without draining runway. Start with our free 13,000+ Ad Library, 520 open GTM teardowns, and AI plugins starting at ₹299.</p>
              </div>
              <a class="btn btn-yellow" href="./solutions/early-builders.html">Open Lean Builder Stack →</a>
            </div>
          </article>

          <!-- CARD 3: MODERN AGENCY (3D SQUAD COMMANDER) -->
          <article class="char-card">
            <a class="char-stage" href="./solutions/agencies.html">
              <span class="char-tag">MODERN AGENCY</span>
              <img src="./assets/img/persona_agency_3d.jpg" alt="3D character of an agency commander orchestrating a creative team in front of glowing holographic client campaign screens" width="1280" height="720">
            </a>
            <div class="char-body">
              <div>
                <span class="mono" style="font-size:11px;font-weight:700;color:#0E8A4E;">MULTI-CLIENT VELOCITY · 48H SLA</span>
                <h3 class="char-title">Clients demanding 3x more video ads while your editors are maxed?</h3>
                <p class="char-desc">Plug in our white-label SaaS creative pod (10 videos + 25 statics/mo across 3 brands) or run Kinomat Multi-Account locally across 15 client workspaces.</p>
              </div>
              <a class="btn btn-ink" href="./solutions/agencies.html">See Agency Partner Program →</a>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 4. PERPLEXITY ALTERNATING CENTER-SPINE (COLORFUL AURORA CARDS, CLEAR 60-DAY LOGIC!) -->
    <section class="band band-paper b-bot" id="how-it-works">
      <div class="wrap">
        <div style="text-align:center;max-width:740px;margin-inline:auto;">
          <span class="pill pill-dark">The 60-Day Growth Foundation</span>
          <h2 class="h-editorial" style="margin-top:14px;">How we turn messy SaaS marketing into an engine you own<span class="red-sq"></span></h2>
          <p class="muted" style="margin:12px 0 0;font-size:16px;">No 30-day miracle lies. Four disciplined builds shipped in 60 calendar days before we ever talk monthly retainers.</p>
        </div>

        <div class="spine-section">
          <!-- BEAT 01 -->
          <div class="spine-row">
            <span class="spine-node active" aria-hidden="true"></span>
            <div class="spine-copy align-right">
              <span class="pill pill-teal">Days 1 to 7 · Attribution Truth</span>
              <h3>End the Monday dashboard blame game</h3>
              <p>Meta claims 94 trials, Google claims 61, and Stripe shows 28 paid. By Day 7 we wire server-side Meta CAPI, Google Enhanced Conversions, GA4, and PostHog into one clean source of truth.</p>
            </div>
            <div class="spine-art">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span class="pill pill-glass" style="font-size:11px;">BEFORE VS AFTER DAY 7</span>
                <span class="mono" style="font-size:11px;color:#FFD400;">128 QA CHECKS</span>
              </div>
              <div style="display:grid;gap:10px;margin-block:14px;">
                <div class="pv-card">
                  <div class="pv-row"><span>Old Browser Pixel ("94 fake trials")</span><span style="color:#FF5A6E;">3x Duplicate Fires</span></div>
                  <div class="pv-meter"><div class="pv-fill red" style="width:38%;"></div></div>
                </div>
                <div class="pv-card" style="border-color:rgba(34,211,138,0.5);">
                  <div class="pv-row"><span>Day-7 Server CAPI + PostHog Sync</span><span style="color:#22D38A;">99.2% Revenue Match</span></div>
                  <div class="pv-meter"><div class="pv-fill green" style="width:99%;"></div></div>
                </div>
              </div>
              <div class="mono" style="font-size:11.5px;color:#CBD5E1;">Plus Day-3 Competitor CPC &amp; Honest Budget Plan before spending ₹1.</div>
            </div>
          </div>

          <!-- BEAT 02 -->
          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-art warm-aurora">
              <div class="device-trio">
                <div class="mini-ui">
                  <span class="mono" style="font-size:10px;color:#FFD400;">Slack Voice Note</span>
                  <strong style="font-size:13px;line-height:1.32;">"Buyer switched because legacy setup took 14 plugins..."</strong>
                  <span class="mono" style="font-size:10px;color:#22D38A;">● Hook Extracted</span>
                </div>
                <div style="display:grid;gap:10px;">
                  <div class="mini-ui">
                    <span class="mono" style="font-size:10px;color:#E2E8F0;">Kinomat + Custom AI Avatar</span>
                    <strong style="font-size:13.5px;">Rendering 3 vertical Reels + 2x Retina app walkthrough</strong>
                    <div class="pv-meter"><div class="pv-fill" style="width:82%;"></div></div>
                  </div>
                  <div class="mini-ui" style="flex-direction:row;align-items:center;">
                    <span class="mono" style="font-size:11px;color:#FFD400;">#eavesdrop-pipeline</span>
                    <span class="mono" style="font-size:10.5px;color:#22D38A;">Zero Founder Shoot</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="spine-copy">
              <span class="pill">Days 8 to 28 · Eavesdrop Video Engine</span>
              <h3>One Slack note or sales call becomes 30 videos</h3>
              <p>Founders never have time to film 20 scripts a month. We connect your team's real customer calls and Slack insights straight into custom AI avatars and Kinomat so authentic buyer hooks ship every week.</p>
            </div>
          </div>

          <!-- BEAT 03 -->
          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-copy align-right">
              <span class="pill pill-teal">Day 30 Guaranteed · Wave 1 Live</span>
              <h3>25 high-contrast ads + 6 AI SEO comparison pages</h3>
              <p>Every creative angle is modeled against 13,000+ real Meta, ChatGPT, and SaaS ads in our vault, paired with a focused conversion lander and 6 comparison pages built to win ChatGPT citations.</p>
            </div>
            <div class="spine-art">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span class="mono" style="font-size:11px;color:#FFD400;">INTELLIGENCE VAULT · 4 LIVE SOURCES</span>
                <span class="pill pill-glass" style="font-size:10.5px;">13,000+ Ads</span>
              </div>
              <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-block:14px;">
                <div class="mini-ui"><span class="mono" style="font-size:10.5px;color:#FFD400;">META WINNERS</span><strong style="font-size:19px;">5,500+</strong></div>
                <div class="mini-ui"><span class="mono" style="font-size:10.5px;color:#FF7A8A;">CHATGPT CARDS</span><strong style="font-size:19px;">5,500+</strong></div>
                <div class="mini-ui"><span class="mono" style="font-size:10.5px;color:#22D38A;">AD LEAK RULES</span><strong style="font-size:19px;">2,006</strong></div>
                <div class="mini-ui"><span class="mono" style="font-size:10.5px;color:#FFFFFF;">GTM PLAYBOOKS</span><strong style="font-size:19px;">520</strong></div>
              </div>
              <div style="background:#FFFFFF;color:#0F141C;border-radius:12px;padding:11px 14px;font-size:12.5px;font-weight:600;">
                Day-30 Guarantee: Miss Wave 1 or tracking launch, Month 2 drops 25%.
              </div>
            </div>
          </div>

          <!-- BEAT 04 -->
          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-art warm-aurora">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span class="pill" style="font-size:11px;">DAYS 31 TO 60 · LIVE SCALE</span>
                <span class="mono" style="font-size:11px;color:#22D38A;">100% CLIENT OWNED</span>
              </div>
              <div style="display:grid;gap:9px;margin-block:14px;">
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><span>✓ 30 Days Active Meta &amp; Google Optimization</span><span class="mono" style="color:#22D38A;">Included</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><span>✓ Wave 2 Creative Hooks Built From Winners</span><span class="mono" style="color:#FFD400;">Included</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><span>✓ Product Onboarding Friction Audit</span><span class="mono" style="color:#FFFFFF;">Included</span></div>
              </div>
            </div>
            <div class="spine-copy">
              <span class="pill">Days 31 to 60 · Optimize &amp; Compound</span>
              <h3>Survive the 15-day learning curve and scale winners</h3>
              <p>We manage live campaigns for 30 full days, cut weak angles, ship Wave 2 creatives from verified signup data, and hand you an acquisition machine you own 100%.</p>
              <div class="cta-row" style="margin-top:20px;">
                <a class="btn btn-ink" href="./services/growth-foundation.html">Read 60-Day Blueprint →</a>
                <a class="text-cta" href="./pricing/index.html">Compare pricing</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. PERPLEXITY AURORA AD BUDGET CALCULATOR -->
    {calc_widget_html(root=".", section_id="calculator")}

    <!-- 6. CREATIVEFUEL-INSPIRED CASE STUDIES & CREATIVE ADS ON RICH AURORA -->
    <section class="band band-aurora" id="work" style="border-top:1px solid rgba(255,255,255,0.12);">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div>
            <span class="pill pill-glass">Case Studies &amp; Creative Ads</span>
            <h2 class="h-section" style="color:#FFFFFF;margin-top:14px;">Work feeds could not scroll past<span class="red-sq"></span></h2>
          </div>
          <a class="btn btn-white" href="./work/index.html">Open Full Portfolio →</a>
        </div>

        <a class="cf-featured" href="./work/index.html" data-work-id="w1">
          <div>
            <span class="mono" style="font-size:11.5px;color:#FFD400;letter-spacing:0.06em;">01 · FEATURED CASE STUDY</span>
            <h3 class="cf-featured-title">Stopping a $13/click bloodbath and trimming signup cost 22%.</h3>
            <div class="mono muted-dark" style="font-size:13px;">B2B Billing SaaS · 60-Day Growth Foundation + Wave 1 Video Ads</div>
          </div>
          <div class="cf-featured-stage">
            <span class="pill" style="width:fit-content;">CAPI Repair + 25 Live Creatives</span>
            <div>
              <div style="font-family:var(--font-campaign);font-weight:800;font-size:28px;line-height:1.05;color:#FFFFFF;">0 Duplicate Fires.<br>-22% Cost / Signup.</div>
              <div class="mono" style="font-size:11.5px;color:#FFD400;margin-top:8px;">Inspect full Day-1 to Day-60 architecture →</div>
            </div>
          </div>
        </a>

        <div class="cf-list">
          <div class="cf-row" tabindex="0" role="button" data-work-id="w2">
            <span class="cf-num">02</span>
            <div>
              <h3 class="cf-row-title"><span class="cf-row-dot"></span>Your SDRs are not lazy. Your ads are boring.</h3>
              <p class="cf-row-sub">28s Pattern-Interrupt Video · Meta Reels &amp; YouTube Shorts Spec</p>
            </div>
            <div class="cf-right">
              <div class="cf-thumb" style="background:linear-gradient(145deg,#EF001D 0%,#70000E 100%);">
                <span class="mono" style="font-size:10px;color:#FFD400;">28S HOOK CUT</span>
                <strong style="font-size:13.5px;color:#FFFFFF;">Empty calendar → 14s demo</strong>
              </div>
              <span class="cf-tag">VIDEO AD</span>
              <span class="cf-arrow">→</span>
            </div>
          </div>

          <div class="cf-row" tabindex="0" role="button" data-work-id="w3">
            <span class="cf-num">03</span>
            <div>
              <h3 class="cf-row-title"><span class="cf-row-dot"></span>Paying $14/click on Google? Look at this receipt.</h3>
              <p class="cf-row-sub">High-Contrast Ugly-Truth Static · LinkedIn &amp; Meta Paid Spec</p>
            </div>
            <div class="cf-right">
              <div class="cf-thumb" style="background:linear-gradient(145deg,#FFE03B 0%,#D4AC00 100%);">
                <span class="mono" style="font-size:10px;color:#0F141C;">STATIC RECEIPT</span>
                <strong style="font-size:13.5px;color:#0F141C;">Itemized SaaS cost flip</strong>
              </div>
              <span class="cf-tag">STATIC AD</span>
              <span class="cf-arrow">→</span>
            </div>
          </div>

          <div class="cf-row" tabindex="0" role="button" data-work-id="w4">
            <span class="cf-num">04</span>
            <div>
              <h3 class="cf-row-title"><span class="cf-row-dot"></span>Zero cameras. Zero studio rental. One 45s launch film.</h3>
              <p class="cf-row-sub">Flagship AI Commercial · Built in 18 Days for Product Hunt &amp; Hero</p>
            </div>
            <div class="cf-right">
              <div class="cf-thumb" style="background:linear-gradient(145deg,#221536 0%,#381E56 100%);">
                <span class="mono" style="font-size:10px;color:#FFD400;">FLAGSHIP FILM</span>
                <strong style="font-size:13.5px;color:#FFFFFF;">Directed AI + Human Cut</strong>
              </div>
              <span class="cf-tag">AD FILM</span>
              <span class="cf-arrow">→</span>
            </div>
          </div>

          <div class="cf-row" tabindex="0" role="button" data-work-id="w8">
            <span class="cf-num">05</span>
            <div>
              <h3 class="cf-row-title"><span class="cf-row-dot"></span>3 SaaS client accounts. 1 invisible 48-hour pod.</h3>
              <p class="cf-row-sub">Agency Partner Program · 10 Videos + 25 Statics/mo White-Label</p>
            </div>
            <div class="cf-right">
              <div class="cf-thumb" style="background:linear-gradient(145deg,#0E362D 0%,#145243 100%);">
                <span class="mono" style="font-size:10px;color:#22D38A;">48H SLA POD</span>
                <strong style="font-size:13.5px;color:#FFFFFF;">20% Film Upsell Margin</strong>
              </div>
              <span class="cf-tag">AGENCY POD</span>
              <span class="cf-arrow">→</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. PRESS & FEATURES STRIP (RIGHT AFTER CASE STUDIES) -->
    <section class="press-band" aria-label="Press and media features">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px;">
          <span class="brands-title">PRESS &amp; MEDIA FEATURES</span>
        </div>
        <div class="press-rail">
          <span class="press-word">YourStory</span>
          <span class="press-word">Inc42</span>
          <span class="press-word">TechCrunch</span>
          <span class="press-word">Entrepreneur</span>
          <span class="press-word">Forbes</span>
        </div>
      </div>
    </section>

    <!-- 8. PERPLEXITY-STYLE VISUAL BENTO FOR STUDIO OFFERINGS -->
    <section class="band band-white b-bot" id="services">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div style="max-width:700px;">
            <span class="pill">You Are Noticed Studio</span>
            <h2 class="h-editorial" style="margin-top:14px;">Every engine we build, designed to compound<span class="red-sq"></span></h2>
          </div>
          <a class="btn btn-ink" href="./pricing/index.html">Compare All Pricing →</a>
        </div>

        <div class="bento-services">
          <!-- TILE 1: WIDE 7-COL FEATURED BENTO (FULL-HEIGHT SPLIT, ZERO DEAD WHITESPACE!) -->
          <article class="bento-tile span-7 sun-tile">
            <div class="bento-foundation-split">
              <div class="bento-foundation-left">
                <div>
                  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                    <span class="pill pill-dark">Step 1 · 60-Day Build</span>
                    <span class="mono" style="font-size:11px;font-weight:700;color:#0E0D14;">DAY-30 GUARANTEE</span>
                  </div>
                  <h3 class="h-sub" style="margin-top:12px;">60-Day Growth Foundation</h3>
                  <p class="muted" style="margin:8px 0 0;font-size:14.5px;">Server-side CAPI tracking, conversion lander, 25 live ads, 6 AI SEO comparison pages, and automated Slack-to-video pipelines installed in 60 days.</p>
                </div>

                <div class="bento-steps-2x2">
                  <div class="bento-step-chip"><strong>DAY 03</strong>Competitor CPC Math</div>
                  <div class="bento-step-chip"><strong>DAY 07</strong>Server-Side CAPI</div>
                  <div class="bento-step-chip"><strong>DAY 30</strong>25 Live Video &amp; Static Ads</div>
                  <div class="bento-step-chip"><strong>DAY 60</strong>Wave 2 &amp; Full Handover</div>
                </div>

                <div class="cta-row">
                  <a class="btn btn-ink" href="./services/growth-foundation.html">Explore 60-Day Foundation →</a>
                  <button class="text-cta" type="button" data-breakdown="foundation">See ₹14L value math</button>
                </div>
              </div>

              <div class="bento-foundation-stage">
                <img src="./assets/img/bento_foundation_pipeline_3d.jpg" alt="3D growth engineers and creative strategist connecting golden server tracking and creative pipelines" width="1280" height="720">
                <div class="bento-stage-badge">
                  <span>460 Hrs Value: <s style="color:#FF7A8A;">₹14L</s></span>
                  <strong style="color:#FFD400;">You Pay ₹3.5L · Save ₹10.5L</strong>
                </div>
              </div>
            </div>
          </article>

          <!-- TILE 2: 5-COL AURORA BENTO WITH 3D CREATOR WAVE -->
          <article class="bento-tile span-5 aurora-tile">
            <div>
              <span class="pill">Step 2 · 30-Day Launch</span>
              <h3 class="h-sub" style="margin-top:12px;color:#FFFFFF;">30-Day Launch &amp; Amplifier</h3>
              <p class="muted-dark" style="margin:6px 0 14px;font-size:14px;">Hero 45 to 60s launch film + simultaneous creator wave with verified 20-post median reach bands.</p>
              <div class="bento-thumb" style="border-color:rgba(255,255,255,0.2);">
                <img src="./assets/img/creators_wave_3d.jpg" alt="3D tech and SaaS creators broadcasting a glowing hero launch video simultaneously" width="1280" height="720">
              </div>
            </div>
            <a class="srv-link on-dark" href="./services/launch-amplifier.html">Explore Launch Sprint →</a>
          </article>

          <!-- TILE 3: 4-COL GROWTH TEAM WITH 3D POD -->
          <article class="bento-tile">
            <div>
              <span class="pill pill-teal">Step 3 · Monthly Pod</span>
              <h3 class="h-card" style="margin-top:12px;font-size:1.3rem;">Growth Team</h3>
              <div class="bento-thumb" style="margin-block:12px;">
                <img src="./assets/img/growth_pod_3d.jpg" alt="3D four-seat SaaS creative, video, paid media, and SLA pod collaborating around a glass command table" width="1280" height="720">
              </div>
              <p class="muted" style="margin:0;font-size:13.5px;">15 to 30 videos, 30 to 50 statics, live Meta &amp; Google buying, and 4 to 6 BOFU AI SEO pages monthly.</p>
            </div>
            <a class="srv-link" href="./services/growth-team.html">Explore Growth Team →</a>
          </article>

          <!-- TILE 4: 4-COL FLAGSHIP AD FILMS WITH 3D COMMERCIAL FILM SHOOT -->
          <article class="bento-tile">
            <div>
              <span class="pill pill-dark">Commercial Cinema</span>
              <h3 class="h-card" style="margin-top:12px;font-size:1.3rem;">Flagship Ad Films</h3>
              <div class="bento-thumb" style="margin-block:12px;">
                <img src="./assets/img/flagship_film_shoot_3d.jpg" alt="3D commercial film director with golden viewfinder and robotic crane camera on a soundstage" width="1280" height="720">
              </div>
              <p class="muted" style="margin:0;font-size:13.5px;">Cinema-grade commercial films in 14 to 21 days with zero physical shoots.</p>
            </div>
            <a class="srv-link" href="./services/ai-ad-films.html">Explore Flagship Films →</a>
          </article>

          <!-- TILE 5: 4-COL AGENCY PARTNER WITH 3D SQUAD ART -->
          <article class="bento-tile">
            <div>
              <span class="pill pill-red">For Modern Agencies</span>
              <h3 class="h-card" style="margin-top:12px;font-size:1.3rem;">Agency Partner Program</h3>
              <div class="bento-thumb" style="margin-block:12px;">
                <img src="./assets/img/persona_agency_3d.jpg" alt="3D agency commander and creative team orchestrating client video storyboards" width="1280" height="720">
              </div>
              <p class="muted" style="margin:0;font-size:13.5px;">White-label pod across 3 brands: 10 videos, 25 statics, 48h SLA &amp; 20% film margin.</p>
            </div>
            <a class="srv-link" href="./services/agency-partner.html">View Partner Specs →</a>
          </article>
        </div>
      </div>
    </section>

    <!-- 9. VAULT OF IDEAS (3D VAULT ARTWORK) + INTERNAL PLUGINS + KINOMAT DESKTOP -->
    <section class="vault-hero-band" id="lab-showcase">
      <div class="wrap vault-split">
        <div>
          <span class="pill">Vault of Ideas · 13,000+ Ad Creatives</span>
          <h2 class="h-section" style="color:#FFFFFF;margin-top:16px;">Steal winning ad psychology across 13,000+ real campaigns<span class="red-sq"></span></h2>
          <p class="lead-serif muted-dark" style="margin-top:14px;">
            Explore 5,500+ long-running Meta ads, 5,500+ live ChatGPT sponsored cards, E-commerce swipe winners, and our dedicated B2B SaaS vault. Inspect why each ad works and grab the adaptation prompt.
          </p>
          <div class="cta-row" style="margin-top:24px;">
            <a class="btn btn-yellow btn-lg" href="./lab/ad-library.html">Open 13,000+ Ad Library →</a>
            <a class="text-cta on-dark" href="./lab/index.html">Explore all Lab plugins →</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="./assets/img/lab_vault_heist_3d.jpg" alt="3D creative strategist opening a glowing golden Vault of Ideas overflowing with floating video ad storyboards and creative blueprints" width="1280" height="720">
        </div>
      </div>
    </section>

    <section class="band band-mesh-light b-bot" id="plugins-and-kinomat">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div style="max-width:720px;">
            <span class="pill pill-dark">You Are Noticed Lab</span>
            <h2 class="h-editorial" style="margin-top:14px;">Our internal growth plugins, now available for you<span class="red-sq"></span></h2>
            <p class="muted" style="margin:10px 0 0;font-size:16px;">Plug our tested AI agents and QA rulebooks straight into your Claude or ChatGPT workspace. Zero monthly subscriptions.</p>
          </div>
          <a class="btn btn-outline" href="./lab/index.html">Browse Full Lab Catalog →</a>
        </div>

        <div class="skills-grid">
          <article class="glass-light skill-card"><div><span class="pill">Free · Open &amp; Email</span><h3 class="h-card" style="margin-top:10px;">13,000+ Ad Library &amp; 520 Open GTM</h3><p class="muted" style="margin:0;font-size:14px;">520 GTM teardowns open with zero gate, plus 13,000+ Meta, ChatGPT &amp; SaaS ads free via email.</p></div><a class="srv-link" href="./lab/ad-library.html">Explore Free →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-teal">₹2,499 · $49</span><h3 class="h-card" style="margin-top:10px;">Pro Ad Frameworks &amp; Prompts</h3><p class="muted" style="margin:0;font-size:14px;">Copy-paste concept adaptation and static generation prompts across winning ad structures.</p></div><a class="srv-link" href="./lab/index.html#skills">See Details →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-teal">₹4,999 · $99</span><h3 class="h-card" style="margin-top:10px;">Connected AI SEO Plugin</h3><p class="muted" style="margin:0;font-size:14px;">Audits content, checks interlinking, and drafts ChatGPT &amp; AI-Overview ready comparison pages.</p></div><a class="srv-link" href="./lab/index.html#skills">See Details →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">₹3,999 · $79</span><h3 class="h-card" style="margin-top:10px;">3,000+ Directory &amp; HARO Agent</h3><p class="muted" style="margin:0;font-size:14px;">Paces startup directory listings one by one and drafts founder PR responses safely.</p></div><a class="srv-link" href="./lab/index.html#skills">See Details →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">₹299 to ₹2,000</span><h3 class="h-card" style="margin-top:10px;">2,006 Ads Leak Rules &amp; 128 QA</h3><p class="muted" style="margin:0;font-size:14px;">Agent rulesets catching Meta/Google bid waste, overlap, and broken CAPI conversion fires.</p></div><a class="srv-link" href="./lab/index.html#skills">See Details →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">₹1,499 to ₹3,999</span><h3 class="h-card" style="margin-top:10px;">AI Avatar, Reels &amp; GTM Skills</h3><p class="muted" style="margin:0;font-size:14px;">11 editing style skills, short-form Reels scripting, and SaaS positioning agents.</p></div><a class="srv-link" href="./lab/index.html#skills">See Details →</a></article>
        </div>

        <!-- KINOMAT AURORA KEYNOTE SHOWCASE -->
        <div class="kinomat-keynote">
          <div>
            <span class="pill">Kinomat Desktop · Launching Feb 2027 (In Active Build)</span>
            <h3 class="h-section" style="color:#FFFFFF;margin-top:16px;font-size:clamp(1.95rem,3.2vw,2.85rem);">Give it a link or a brief.<br>Watch it record, edit and ship your SaaS video<span class="red-sq"></span></h3>
            <p class="muted-dark" style="margin:12px 0 0;font-size:15px;">
              <strong>100% Native Desktop App only. Zero cloud subscription tax.</strong> Unlock once with an Activation Key, connect your own Claude, Gemini, ChatGPT, ElevenLabs or HeyGen keys, and automate 2x Retina app walkthroughs locally.
            </p>
            <div class="kinomat-feature-grid">
              <div class="kf-box"><div class="mono" style="font-size:11px;color:#FFD400;">2X RETINA APP RECORDER</div><div style="font-size:13px;margin-top:4px;">Captures live browser product flows automatically.</div></div>
              <div class="kf-box"><div class="mono" style="font-size:11px;color:#22D38A;">LOCAL VAULT MEMORY</div><div style="font-size:13px;margin-top:4px;">Pulls matching B-roll you recorded 3 months ago.</div></div>
              <div class="kf-box"><div class="mono" style="font-size:11px;color:#FFD400;">ACTIVATION KEY (ONCE)</div><div class="mono" style="font-size:15.5px;font-weight:700;margin-top:4px;">₹39k / $499 · Agency ₹75k / $999</div></div>
              <div class="kf-box"><div class="mono" style="font-size:11px;color:#FF7A8A;">OPTIONAL STYLE TUNING</div><div class="mono" style="font-size:15.5px;font-weight:700;margin-top:4px;">₹35k / $699 · Agency ₹65k / $1,299</div></div>
            </div>
            <div class="cta-row" style="margin-top:22px;">
              <a class="btn btn-yellow" href="./lab/kinomat.html">Explore Kinomat →</a>
              <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Join Feb 2027 early access →</button>
            </div>
          </div>

          <div class="kinomat-window" aria-label="Kinomat native desktop interface preview">
            <div class="kw-topbar">
              <div class="kw-dots"><span></span><span></span><span></span></div>
              <span>Kinomat Studio v1.0 · Simulated Preview (macOS / Win)</span>
              <span style="color:#27C93F;">● Local Engine</span>
            </div>
            <div class="kw-body">
              <div class="kw-preview-screen">
                <div>
                  <div class="mono" style="font-size:10.5px;color:#FFD400;">8 BUILT-IN FILM SKILLS · BYO API KEYS</div>
                  <div style="font-family:var(--font-campaign);font-weight:800;font-size:19px;margin-top:4px;">"Record app.demo.io checkout &amp; cut a 35s launch Reel"</div>
                </div>
                <span class="pill" style="flex-shrink:0;">16:9 + 9:16</span>
              </div>
              <div class="kw-tracks">
                <div class="kw-track"><span>01 · Auto Browser Capture + Zoom</span><div class="kw-rail"><div class="kw-bar"></div></div><span style="color:#FFD400;text-align:right;">00:24</span></div>
                <div class="kw-track"><span>02 · Skill: Kinetic SaaS Cut</span><div class="kw-rail"><div class="kw-bar red"></div></div><span style="color:#FF7A8A;text-align:right;">16 FPS</span></div>
                <div class="kw-track"><span>03 · ElevenLabs VO + HeyGen</span><div class="kw-rail"><div class="kw-bar green"></div></div><span style="color:#22D38A;text-align:right;">BYO API</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 9. ZERO-COGNITIVE-LOAD PRICING -->
    <section class="band band-white b-bot" id="pricing">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div style="max-width:680px;">
            <span class="pill pill-dark">Zero-Clutter Pricing</span>
            <h2 class="h-editorial" style="margin-top:14px;">Pick your stage. Know the exact cost<span class="red-sq"></span></h2>
          </div>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px;">
            <div class="seg-switch" role="group" aria-label="Pricing region">
              <button class="seg-btn" type="button" data-price-region="inr" aria-pressed="true">India (₹)</button>
              <button class="seg-btn" type="button" data-price-region="usd" aria-pressed="false">Global / UAE ($)</button>
            </div>
            <a class="btn btn-outline" href="./pricing/index.html">Full Pricing Page →</a>
          </div>
        </div>

        <div class="pricing-grid">
          <article class="p-card featured">
            {PERCH_EYE}
            <div>
              <span class="pill pill-dark">Step 1 · Build Once</span>
              <h3 class="h-sub" style="margin-top:14px;">60-Day Growth Foundation</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹3.5L" data-usd="$6,000">₹3.5L</span>
                <span class="p-unit">one-time build</span>
              </div>
              <div class="p-subnote" data-inr="New Brand Q1 Pilot (Existing Brand Audit: ₹4.25L)" data-usd="New Brand Q1 Pilot (Existing Brand Audit: $7,500)">New Brand Q1 Pilot (Existing Brand Audit: ₹4.25L)</div>
              <ul class="p-list">
                <li><span>Day 3 auction plan + Day 7 CAPI &amp; PostHog</span></li>
                <li><span>Conversion lander + 25 live video &amp; static ads</span></li>
                <li><span>AI SEO + 6 comparison pages + Eavesdrop video setup</span></li>
                <li><span><strong>Day-30 Guarantee:</strong> Miss launch, Month 2 drops 25%</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Get My Product Noticed</button>
              <button class="text-cta" type="button" data-breakdown="foundation">Full breakdown →</button>
            </div>
          </article>

          <article class="p-card">
            <div>
              <span class="pill pill-soft">Step 2 · Launch Push</span>
              <h3 class="h-sub" style="margin-top:14px;">30-Day Launch &amp; Amplifier</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹2.25L" data-usd="$4,500">₹2.25L</span>
                <span class="p-unit">30-day sprint</span>
              </div>
              <div class="p-subnote" data-inr="Save ₹6.65L vs standalone · Creator payouts pass through at 0% markup" data-usd="Save $13.9k vs standalone · Creator payouts pass through at 0% markup">Save ₹6.65L vs standalone · Creator payouts pass through at 0% markup</div>
              <ul class="p-list">
                <li><span>1 flagship hero launch film (45 to 60s) + 3 cuts</span></li>
                <li><span>6 to 8 launch video ads + 10 statics + launch lander</span></li>
                <li><span>Coordinated creators with conservative reach bands</span></li>
                <li><span>Day-30 war-room + 7-day live optimization</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Plan My Launch</button>
              <button class="text-cta" type="button" data-breakdown="launch">Full breakdown →</button>
            </div>
          </article>

          <article class="p-card">
            <div>
              <span class="pill pill-soft">Step 3 · Pay Per Month</span>
              <h3 class="h-sub" style="margin-top:14px;">Growth Team</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹2.25L" data-usd="$4,000">₹2.25L</span>
                <span class="p-unit">/ month</span>
              </div>
              <div class="p-subnote" data-inr="Save ₹4L/mo vs hiring in-house · Scale ₹3.5L/mo · Hybrid: ₹1.5L + 3–4% Sales" data-usd="Save $9.2k/mo vs hiring in-house · Scale $6.5k/mo · Hybrid: $2.5k + 3–4% Sales">Save ₹4L/mo vs hiring in-house · Scale ₹3.5L/mo · Hybrid: ₹1.5L + 3–4% Sales</div>
              <ul class="p-list">
                <li><span>15 video ads + 30 statics monthly (Scale: 30 + 50)</span></li>
                <li><span>Active Meta, Google Search &amp; YouTube media buying</span></li>
                <li><span>4 to 6 bottom-of-funnel AI SEO pages every month</span></li>
                <li><span>24-hour standard SLA · 6-hour outage SLA</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Book Growth Team Call</button>
              <button class="text-cta" type="button" data-breakdown="retainer">Full breakdown →</button>
            </div>
          </article>
        </div>

        <div class="bespoke-row">
          <div class="bespoke-card" style="background:#F8F7F4;border:1px solid rgba(8,8,8,0.1);">
            <div style="max-width:360px;">
              <span class="pill pill-dark">Commercial Craft</span>
              <h4 class="h-sub" style="margin-top:10px;">Flagship Ad Films</h4>
              <p class="muted" style="margin:6px 0 0;font-size:14px;">Cinema-grade commercial films with zero physical shoots. Scoped to your script.</p>
            </div>
            <div style="display:flex;flex-direction:column;gap:6px;align-items:flex-end;">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Talk to us →</button>
              <a href="./services/ai-ad-films.html" style="font-size:12.5px;font-weight:700;color:var(--yan-text-secondary);">See film process</a>
            </div>
          </div>

          <div class="bespoke-card" style="background:#0E0F14;color:#FFFFFF;border:1px solid rgba(255,255,255,0.12);">
            <div style="max-width:360px;">
              <span class="pill">For Agencies</span>
              <h4 class="h-sub" style="margin-top:10px;color:#FFFFFF;">Agency Partner Program</h4>
              <p class="muted-dark" style="margin:6px 0 0;font-size:14px;">White-label creative pod across 3 brands, 48h SLA, zero poaching, 20% film margin.</p>
            </div>
            <a class="btn btn-yellow" href="./services/agency-partner.html">View Partner Specs →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 10. WALL OF LOVE -->
    <section class="band band-white b-bot" id="wall-of-love">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;">
          <div>
            <span class="pill">Wall of Love</span>
            <h2 class="h-editorial" style="margin-top:14px;">What founders say once the numbers click<span class="red-sq"></span></h2>
          </div>
          <a class="btn btn-outline" href="./about/index.html">Meet Our 3 Co-Founders →</a>
        </div>

        <div class="video-grid">
          <article class="video-card">
            <button class="video-thumb" type="button" data-video-id="v1" aria-label="Play founder story 1">
              <div><div class="play-circle" aria-hidden="true">▶</div><div class="mono" style="font-size:11px;color:#FFD400;margin-top:12px;">1:42 · B2B ANALYTICS SAAS</div></div>
            </button>
            <div class="video-caption"><strong style="font-size:15px;">"Rebuilt CAPI in week one, then trimmed signup cost cleanly."</strong><span class="muted-dark" style="font-size:12.5px;">Co-Founder · Analytics SaaS, Bengaluru</span></div>
          </article>
          <article class="video-card">
            <button class="video-thumb" type="button" data-video-id="v2" aria-label="Play founder story 2">
              <div><div class="play-circle" aria-hidden="true">▶</div><div class="mono" style="font-size:11px;color:#FFD400;margin-top:12px;">2:08 · WORKFLOW SAAS</div></div>
            </button>
            <div class="video-caption"><strong style="font-size:15px;">"Turned customer calls into 18 live video ads in 30 days."</strong><span class="muted-dark" style="font-size:12.5px;">Founder · Workflow SaaS, Dubai</span></div>
          </article>
          <article class="video-card">
            <button class="video-thumb" type="button" data-video-id="v3" aria-label="Play agency story 3">
              <div><div class="play-circle" aria-hidden="true">▶</div><div class="mono" style="font-size:11px;color:#FFD400;margin-top:12px;">1:55 · AGENCY PARTNER</div></div>
            </button>
            <div class="video-caption"><strong style="font-size:15px;">"Scaled 4 SaaS client accounts without hiring 3 more editors."</strong><span class="muted-dark" style="font-size:12.5px;">Managing Partner · Performance Agency, Mumbai</span></div>
          </article>
        </div>

        <div class="love-wall">
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"The Day-3 budget sheet alone saved us from lighting ₹4 lakhs on fire."</p></div><div><strong style="display:block;font-size:13.5px;">Founder &amp; CEO</strong><span class="muted" style="font-size:12px;">B2B FinOps SaaS</span></div></article>
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"They read our support tickets and turned real frustrations into our best hooks."</p></div><div><strong style="display:block;font-size:13.5px;">Head of Growth</strong><span class="muted" style="font-size:12px;">Developer Tools SaaS</span></div></article>
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"Pairing Kinomat with their white-label pod turned video into our cleanest margin."</p></div><div><strong style="display:block;font-size:13.5px;">Managing Partner</strong><span class="muted" style="font-size:12px;">Paid Acquisition Agency</span></div></article>
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"Day-7 tracking caught 40% of signups dropping off before Meta ever saw the event."</p></div><div><strong style="display:block;font-size:13.5px;">Co-Founder &amp; CTO</strong><span class="muted" style="font-size:12px;">HR Tech SaaS</span></div></article>
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"Zero junior hand-offs. Talking straight to Arup, Sumit, and Abhijeet shaved weeks off launch."</p></div><div><strong style="display:block;font-size:13.5px;">Founder</strong><span class="muted" style="font-size:12px;">UAE Cloud SaaS</span></div></article>
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">"Even the free 13,000+ Ad Library beat paid courses we bought last year."</p></div><div><strong style="display:block;font-size:13.5px;">Founder</strong><span class="muted" style="font-size:12px;">AI Productivity App</span></div></article>
        </div>
      </div>
    </section>

    <!-- 11. GTM PLAYBOOKS & BLOGS PREVIEW -->
    <section class="band band-paper b-bot" id="resources">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;">
          <div>
            <span class="pill pill-dark">GTM Playbooks &amp; Blogs</span>
            <h2 class="h-editorial" style="margin-top:14px;">GTM playbooks from 520+ real businesses<span class="red-sq"></span></h2>
          </div>
          <div class="cta-row">
            <a class="btn btn-ink" href="./blogs/index.html#gtm">Explore 520+ GTM Playbooks →</a>
            <a class="text-cta" href="./blogs/index.html">Read All Blogs →</a>
          </div>
        </div>
        <div class="blog-grid">
          <a class="glass-light blog-card" href="./blogs/gtm-postman.html">
            <div><span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">GTM PLAYBOOK · INDIA GLOBAL PLG</span><h3 class="blog-title" style="margin-top:10px;">How Postman turned a free local API client into org-wide enterprise deals</h3></div>
            <span style="font-weight:700;font-size:13.5px;">Read GTM teardown →</span>
          </a>
          <a class="glass-light blog-card" href="./blogs/meta-ads-saas-math.html">
            <div><span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">PAID ACQUISITION · 7 MIN READ</span><h3 class="blog-title" style="margin-top:10px;">Why a $50/day Meta budget cannot fight a $13 Google keyword</h3></div>
            <span style="font-weight:700;font-size:13.5px;">Read article →</span>
          </a>
          <a class="glass-light blog-card" href="./blogs/chatgpt-sponsored-ads-study.html">
            <div><span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">AI SEARCH · 6 MIN READ</span><h3 class="blog-title" style="margin-top:10px;">Inside 5,500+ live ChatGPT sponsored cards across 1,824 brands</h3></div>
            <span style="font-weight:700;font-size:13.5px;">Read article →</span>
          </a>
        </div>
      </div>
    </section>

    {faq_section_html(
        "Straight Answers Before We Talk",
        "Questions SaaS founders & agencies ask first",
        [
            ("Why is your first build 60 days instead of a 30-day promise?", "Because promising SaaS acquisition miracles in 30 days ignores auction reality. Repairing server-side Meta CAPI and PostHog takes 7 days, shipping a dedicated conversion lander and 25 Wave 1 ads takes until Day 30, and clearing Meta's 50-signup/week learning phase takes another 15 to 30 days of live optimization."),
            ("Is paid media spend included in your studio package prices?", "No. Media spend goes directly from your card to Meta, Google, or LinkedIn so you keep 100% account transparency and ownership. On Day 3 we calculate the exact media floor required for your category before you spend a rupee."),
            ("What if our monthly ad budget is under $3,000 or ₹2.5L right now?", "Do not hire our studio yet. In most B2B SaaS categories, sub-$100/day budgets starve ad algorithms below 50 weekly signups. Start with our free 13,000+ Ad Library, 520 open GTM teardowns, standalone Claude/ChatGPT growth plugins (₹299 to ₹4,999), or Kinomat Desktop first."),
            ("Who owns the tracking setup, landing pages, AI avatars, and creative files?", "You do, 100%. Every server-side CAPI pipe, PostHog dashboard, comparison SEO article, custom AI avatar, and raw project file lives inside your accounts from Day 1 with zero lock-in on Day 61."),
            ("How is You Are Noticed different from a regular marketing shop?", "We are a creative distribution studio paired with a software product lab. You work directly with our three founding leads across commercial creative craft, server-side attribution math, and proprietary AI tooling like Kinomat and our 13,000+ Ad Vault.")
        ],
        band_cls="band band-white"
    )}
'''

render_page(
    "index.html",
    "Creative Distribution Studio for SaaS & Modern Agencies",
    "You Are Noticed is a creative distribution studio for SaaS companies and modern agencies. Original creative, real market data, honest attribution, and engineered growth systems.",
    HOME_BODY,
    active_nav="home",
    include_platforms=True,
    extra_drawers=VIDEO_DRAWER
)


# ==================== 2. DEDICATED STANDALONE PRICING PAGE (pricing/index.html) ====================
PRICING_BODY = f'''
    <section class="sub-hero">
      <div class="wrap">
        <div class="crumb"><a href="../index.html">Home</a> / <span>Pricing</span></div>
        <span class="pill pill-dark">Simple Decisions · Zero Hidden Retainers</span>
        <h1 class="h-poster" style="margin-top:16px;max-width:16ch;">Transparent studio &amp; lab pricing<span class="red-sq"></span></h1>
        <p class="lead-serif" style="margin-top:16px;max-width:56ch;">
          Switch between India (₹) and Global ($) rates. Every package shows exact deliverables, timeline, and risk reversal upfront so you can decide in two minutes.
        </p>
        <div style="margin-top:24px;">
          <div class="seg-switch" role="group" aria-label="Pricing region">
            <button class="seg-btn" type="button" data-price-region="inr" aria-pressed="true">India (₹)</button>
            <button class="seg-btn" type="button" data-price-region="usd" aria-pressed="false">Global / UAE ($)</button>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-white b-bot">
      <div class="wrap">
        <div class="pricing-grid" style="margin-top:24px;">
          <article class="p-card featured">
            {PERCH_EYE}
            <div>
              <span class="pill pill-dark">Step 1 · Build Once</span>
              <h2 class="h-sub" style="margin-top:14px;">60-Day Growth Foundation</h2>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹3.5L" data-usd="$6,000">₹3.5L</span>
                <span class="p-unit">one-time build</span>
              </div>
              <div class="p-subnote" data-inr="New Brand Q1 Pilot (Std ₹4L) · Existing Brand Audit: ₹4.25L (Std ₹5L)" data-usd="New Brand Q1 Pilot (Std $7.5k) · Existing Brand Audit: $7.5k (Std $9.5k)">New Brand Q1 Pilot (Std ₹4L) · Existing Brand Audit: ₹4.25L (Std ₹5L)</div>
              <ul class="p-list">
                <li><span>460 normal DIY hours shipped in 60 calendar days</span></li>
                <li><span>Day 3 auction plan + Day 7 CAPI, GA4 and PostHog setup</span></li>
                <li><span>Conversion lander + 25 Wave 1 &amp; Wave 2 live ads</span></li>
                <li><span>AI SEO roadmap + 6 comparison pages + directory setup</span></li>
                <li><span>Custom AI avatars, Kinomat + Slack/call video pipeline</span></li>
                <li><span><strong>Day-30 Guarantee:</strong> Miss Wave 1 or tracking, Month 2 drops 25%</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Apply Now</button>
              <button class="text-cta" type="button" data-breakdown="foundation">Full breakdown →</button>
            </div>
          </article>

          <article class="p-card">
            <div>
              <span class="pill pill-soft">Step 2 · Launch Push</span>
              <h2 class="h-sub" style="margin-top:14px;">30-Day Launch &amp; Amplifier</h2>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹2.25L" data-usd="$4,500">₹2.25L</span>
                <span class="p-unit">30-day sprint</span>
              </div>
              <div class="p-subnote" data-inr="Standalone value ₹8.9L (Save ₹6.65L) · Creator fees at exact cost" data-usd="Standalone value $18.4k (Save $13.9k) · Creator fees at exact cost">Standalone value ₹8.9L (Save ₹6.65L) · Creator fees at exact cost</div>
              <ul class="p-list">
                <li><span>Runs once your 60-Day Foundation tracking is live</span></li>
                <li><span>1 flagship hero launch film (45 to 60s) + 3 social cuts</span></li>
                <li><span>6 to 8 launch performance video ads + 10 statics</span></li>
                <li><span>Creator vetting with Conservative Lower &amp; Upper Reach Limits</span></li>
                <li><span>Day-30 launch war-room and 7-day live optimization</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Plan My Launch</button>
              <button class="text-cta" type="button" data-breakdown="launch">Full breakdown →</button>
            </div>
          </article>

          <article class="p-card">
            <div>
              <span class="pill pill-soft">Step 3 · Pay Per Month</span>
              <h2 class="h-sub" style="margin-top:14px;">Growth Team</h2>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹2.25L" data-usd="$4,000">₹2.25L</span>
                <span class="p-unit">/ month</span>
              </div>
              <div class="p-subnote" data-inr="Save ₹4L/mo vs in-house · Scale ₹3.5L/mo · Hybrid: ₹1.5L + 3% to 4% Sales" data-usd="Save $9.2k/mo vs in-house · Scale $6.5k/mo · Hybrid: $2.5k + 3% to 4% Sales">Save ₹4L/mo vs in-house · Scale ₹3.5L/mo · Hybrid: ₹1.5L + 3% to 4% Sales</div>
              <ul class="p-list">
                <li><span>Dedicated creative director, editor, buyer and AM</span></li>
                <li><span>15 videos + 30 statics monthly (Scale: 30 videos + 50 statics)</span></li>
                <li><span>Active Meta, Google Search and YouTube management</span></li>
                <li><span>4 to 6 bottom-of-funnel AI SEO pages monthly</span></li>
                <li><span>24-hour standard SLA and 6-hour outage SLA</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Book Growth Team Call</button>
              <button class="text-cta" type="button" data-breakdown="retainer">Full breakdown →</button>
            </div>
          </article>
        </div>

        <div class="bespoke-row">
          <div class="bespoke-card" style="background:var(--yan-paper);border:1px solid rgba(8,8,8,0.12);">
            <div style="max-width:360px;">
              <span class="pill pill-dark">Commercial Production</span>
              <h3 class="h-sub" style="margin-top:10px;">Flagship Ad Films</h3>
              <p class="muted" style="margin:6px 0 0;font-size:14.5px;">Bespoke commercial ad films crafted with directed AI visuals and frame-by-frame human editing. Scoped cleanly to your script with upfront ±10% to 15% estimate clarity.</p>
            </div>
            <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Talk to us →</button>
          </div>
          <div class="bespoke-card" style="background:#0C0D12;color:#FFFFFF;border:1px solid rgba(255,255,255,0.14);">
            <div style="max-width:360px;">
              <span class="pill">For Agencies</span>
              <h3 class="h-sub" style="margin-top:10px;color:#FFFFFF;">Agency Partner Program</h3>
              <p class="muted-dark" style="margin:6px 0 0;font-size:14.5px;">White-label creative capacity across 3 client brands, 48-hour SLA, zero client poaching, and 20% partner margin on Flagship Ad Films.</p>
            </div>
            <a class="btn btn-yellow" href="../services/agency-partner.html">View Partner Specs →</a>
          </div>
        </div>

        <!-- 4-WAY VALUE CONTRAST: WHY STUDIO + LAB BEATS THE USUAL 3 OPTIONS -->
        <div style="margin-top:64px;">
          <span class="pill">Where Your Money Actually Goes</span>
          <h2 class="h-section" style="margin-top:12px;">Compare your four real options<span class="red-sq"></span></h2>
          <div class="vs-grid">
            <article class="vs-card">
              <span class="mono" style="font-size:11px;color:#646B7A;font-weight:700;">OPTION 01 · IN-HOUSE</span>
              <h3 class="h-card">Hire 4 Seniors In-House</h3>
              <div class="mono" style="font-weight:700;font-size:18px;color:var(--yan-red);">₹6.25L+ / mo ($13k+/mo)</div>
              <p class="muted" style="margin:0;font-size:13.5px;">4 to 5 months recruiting a Creative Director, Editor, Media Buyer, and Martech Engineer before shipping 1 ad.</p>
            </article>
            <article class="vs-card">
              <span class="mono" style="font-size:11px;color:#646B7A;font-weight:700;">OPTION 02 · LEGACY RETAINER</span>
              <h3 class="h-card">Typical Marketing Shop</h3>
              <div class="mono" style="font-weight:700;font-size:18px;">₹2L to ₹4L / mo</div>
              <p class="muted" style="margin:0;font-size:13.5px;">Senior pitch on Friday, junior coordinator on Monday, zero server-side CAPI repair, and safe UI-screenshot ads.</p>
            </article>
            <article class="vs-card">
              <span class="mono" style="font-size:11px;color:#646B7A;font-weight:700;">OPTION 03 · CLOUD AI SLOP</span>
              <h3 class="h-card">Generic Cloud Video SaaS</h3>
              <div class="mono" style="font-weight:700;font-size:18px;">$300 to $550 / mo</div>
              <p class="muted" style="margin:0;font-size:13.5px;">Credit-capped templates that look unmistakably artificial and erode B2B buyer trust in 2 seconds.</p>
            </article>
            <article class="vs-card winner">
              <span class="mono" style="font-size:11px;color:#0F141C;font-weight:700;">OPTION 04 · YOU ARE NOTICED</span>
              <h3 class="h-card">Studio Craft + Owned Stack</h3>
              <div class="mono" style="font-weight:700;font-size:18px;">72% to 80% Leaner</div>
              <p style="margin:0;font-size:13.5px;color:#1E2430;">460 hours of senior tracking, ads, AI SEO, and Eavesdrop video installed in 60 days, or start self-serve from ₹0.</p>
            </article>
          </div>
        </div>

        <!-- SELF-SERVE LAB & KINOMAT PRICING BLOCK -->
        <div style="margin-top:56px;padding:32px;border-radius:24px;background:var(--yan-paper);border:1px solid rgba(15,20,28,0.1);">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:14px;">
            <div>
              <span class="pill pill-dark">Self-Serve Tools &amp; Desktop Software</span>
              <h2 class="h-sub" style="margin-top:10px;">You Are Noticed Lab &amp; Kinomat Pricing</h2>
            </div>
            <a class="btn btn-outline" href="../lab/index.html">Explore Full Lab Catalog →</a>
          </div>
          <div class="vault-stats" style="margin-top:22px;">
            <div class="v-stat"><span class="pill" style="font-size:10.5px;">Always Free</span><h3 class="h-card" style="margin-top:10px;">520 Open GTM + 13,000+ Ads</h3><div class="mono" style="font-weight:700;margin-top:6px;">₹0 / $0</div><p class="muted" style="margin:6px 0 0;font-size:12.5px;">520 GTM teardowns open with zero gate; full 13,000+ Ad Vault via work email.</p></div>
            <div class="v-stat"><span class="pill pill-teal" style="font-size:10.5px;">One-Time Plugins</span><h3 class="h-card" style="margin-top:10px;">Claude &amp; ChatGPT Growth Agents</h3><div class="mono" style="font-weight:700;margin-top:6px;" data-inr="₹299 to ₹4,999" data-usd="$9 to $99">₹299 to ₹4,999</div><p class="muted" style="margin:6px 0 0;font-size:12.5px;">128 Tracking QA, 2,006 Ad Leak Rules, AI SEO, 3,000+ Directories &amp; Avatar Skills.</p></div>
            <div class="v-stat"><span class="pill pill-dark" style="font-size:10.5px;">One-Time Key (Feb 2027)</span><h3 class="h-card" style="margin-top:10px;">Kinomat Native Desktop</h3><div class="mono" style="font-weight:700;margin-top:6px;" data-inr="₹39k Brand · ₹75k Agency" data-usd="$499 Brand · $999 Agency">₹39k Brand · ₹75k Agency</div><p class="muted" style="margin:6px 0 0;font-size:12.5px;">100% local Mac/Win engine using your own AI API keys. Zero monthly cloud tax.</p></div>
            <div class="v-stat"><span class="pill pill-soft" style="font-size:10.5px;">Optional Service</span><h3 class="h-card" style="margin-top:10px;">Kinomat Style Optimization</h3><div class="mono" style="font-weight:700;margin-top:6px;" data-inr="₹35k Brand · ₹65k Agency" data-usd="$699 Brand · $1,299 Agency">₹35k Brand · ₹65k Agency</div><p class="muted" style="margin:6px 0 0;font-size:12.5px;">We tune custom visual edit skills until 3 production brand videos pass QA.</p></div>
          </div>
        </div>

        <!-- CLEAN COMPARISON MATRIX -->
        <div style="margin-top:64px;">
          <h2 class="h-section">Quick side-by-side comparison</h2>
          <div style="overflow-x:auto;margin-top:24px;border:1px solid rgba(8,8,8,0.12);border-radius:18px;padding:18px 24px;background:var(--yan-white);">
            <table class="breakdown-table">
              <thead>
                <tr>
                  <th>What You Need</th>
                  <th>Best Fit</th>
                  <th>Timeline</th>
                  <th>Starting Investment</th>
                </tr>
              </thead>
              <tbody>
                <tr><td>Free ad swipe files and SaaS GTM teardowns</td><td><strong>13,000+ Ad Library (Lab)</strong></td><td>Instant</td><td class="mono">₹0 / $0</td></tr>
                <tr><td>AI SEO, directory listing, ads leak rules &amp; video skills</td><td><strong>Lab Growth Plugins</strong></td><td>Instant download</td><td class="mono">₹299 to ₹4,999 ($9 to $99)</td></tr>
                <tr><td>Own desktop AI video production on Mac or Windows</td><td><strong>Kinomat Desktop Key</strong></td><td>One-time license</td><td class="mono" data-inr="₹39k Brand / ₹75k Agency" data-usd="$499 Brand / $999 Agency">₹39k Brand / ₹75k Agency</td></tr>
                <tr><td>Complete tracking, ads, AI SEO and content machine</td><td><strong>60-Day Growth Foundation</strong></td><td>60 calendar days</td><td class="mono" data-inr="₹3.5L New / ₹4.25L Existing" data-usd="$6,000 New / $7,500 Existing">₹3.5L New / ₹4.25L Existing</td></tr>
                <tr><td>Hero film + coordinated creator blitz after Foundation</td><td><strong>30-Day Launch &amp; Amplifier</strong></td><td>30 days</td><td class="mono" data-inr="₹2.25L + Creator Cost" data-usd="$4,500 + Creator Cost">₹2.25L + Creator Cost</td></tr>
                <tr><td>Ongoing creative, paid media and AI SEO team</td><td><strong>Growth Team</strong></td><td>Monthly (3-mo min)</td><td class="mono" data-inr="₹2.25L/mo (Hybrid ₹1.5L + 3-4%)" data-usd="$4,000/mo (Hybrid $2.5k + 3-4%)">₹2.25L/mo (Hybrid ₹1.5L + 3-4%)</td></tr>
                <tr><td>Commercial-grade Flagship Ad Film</td><td><strong>Flagship Ad Films</strong></td><td>14 to 21 days</td><td><button class="btn btn-outline" style="padding:6px 14px;font-size:12.5px;" type="button" data-open-drawer="brief-drawer">Talk to us</button></td></tr>
                <tr><td>White-label SaaS creative pod for agencies</td><td><strong>Agency Partner Program</strong></td><td>Monthly · 48h SLA</td><td><a href="../services/agency-partner.html" style="font-weight:700;border-bottom:2px solid var(--yan-ink);">View Partner Specs</a></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    {calc_widget_html(root="..", section_id="pricing-calc", heading="Not sure if paid ads make sense at your budget?", sub="Run the numbers right here before booking a call. If your budget sits below Meta's learning floor, we will point you straight to our free Lab.")}

    {faq_section_html(
        "Pricing & Terms Clarity",
        "Every billing, audit & guarantee detail answered",
        [
            ("Why does the 60-Day Growth Foundation cost more for an existing brand (₹4.25L / $7,500) than a new brand (₹3.5L / $6,000)?", "New brands start with a clean setup where fresh tracking events flow cleanly from Day 1. Existing brands require +30 hours of forensic attribution auditing across legacy pixels, duplicate GTM containers, historical ad-account overlap, and existing funnel drop-offs before rebuilding. We never discount audit rigor."),
            ("How does the Day-30 Milestone Guarantee work?", "Written directly into your agreement: by Day 30 your server-side CAPI + PostHog tracking, core conversion lander, and Wave 1 ads (25 creatives) must be shipped and live. If our studio misses that milestone, your Month 2 / second-half invoice automatically drops by 25%."),
            ("How do you verify the 3% to 4% sales share on the Application-Only Performance Hybrid?", "We measure verified new collected revenue inside Stripe, Razorpay, or Chargebee tied cleanly to tracked acquisition cohorts, never fuzzy profit accounting. If you prefer 0% revenue share, choose Fixed Core (₹2.25L / $4,000 per mo) or Fixed Scale (₹3.5L / $6,500 per mo)."),
            ("How are creator payouts handled on the 30-Day Launch & Amplifier?", "Zero agency markup on creator fees. We vet each creator's last 20-post median views, negotiate direct rates, present Conservative Lower and Upper Upside reach bands, and pass through only the exact creator fees you approve."),
            ("Are there ongoing subscription fees on Kinomat Desktop or Lab Plugins?", "Zero mandatory monthly subscriptions. Lab plugins are one-time purchases, and Kinomat unlocks locally with a one-time Activation Key using your own Claude, Gemini, ChatGPT, ElevenLabs, or HeyGen API keys (optional Year-2 major update pass is ₹12k/$149 Brand or ₹20k/$249 Agency).")
        ],
        band_cls="band band-white"
    )}
'''

render_page(
    "pricing/index.html",
    "Pricing & Deliverable Breakdowns",
    "Clear, zero-clutter pricing for You Are Noticed Studio, Growth Team, 60-Day Growth Foundation, Lab Plugins, and Kinomat Desktop.",
    PRICING_BODY,
    active_nav="pricing"
)


# ==================== 3. INTERACTIVE 13,000+ AD LIBRARY (lab/ad-library.html) ====================
AD_DETAIL_DRAWER = '''
  <div id="ad-detail-drawer" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="ad-m-brand">
    <div class="drawer-panel">
      <div class="drawer-top">
        <div>
          <span id="ad-m-id" class="pill">META-000104</span>
          <h3 id="ad-m-brand" class="h-sub" style="margin-top:8px;">Advertiser</h3>
        </div>
        <button class="drawer-close" type="button" data-close-drawer>Close ✕</button>
      </div>
      <div style="background:#0C0D12;color:#FFFFFF;border-radius:16px;padding:22px;">
        <div class="mono" style="font-size:11px;color:#FFD400;">OPENING HOOK / CREATIVE ANGLE</div>
        <div id="ad-m-hook" style="font-family:var(--font-campaign);font-weight:800;font-size:22px;line-height:1.15;margin-top:8px;"></div>
      </div>
      <div>
        <strong class="mono" style="font-size:11.5px;color:var(--yan-red);">WHY IT WORKS</strong>
        <p id="ad-m-why" class="muted" style="margin:6px 0 0;font-size:14.5px;"></p>
      </div>
      <div>
        <strong class="mono" style="font-size:11.5px;color:var(--yan-ink);">PSYCHOLOGY TRIGGERS</strong>
        <p id="ad-m-psych" class="muted" style="margin:6px 0 0;font-size:14.5px;"></p>
      </div>
      <div style="background:var(--yan-paper);border:1px solid rgba(8,8,8,0.12);border-radius:14px;padding:16px;">
        <strong class="mono" style="font-size:11.5px;color:var(--yan-ink);">ADAPTATION CONCEPT PROMPT (PRO VAULT PREVIEW)</strong>
        <p id="ad-m-prompt" class="mono" style="margin:8px 0 0;font-size:12.5px;line-height:1.55;color:#2A2A34;"></p>
      </div>
      <a class="btn btn-ink btn-lg" href="#vault-unlock-box" data-close-drawer style="width:100%;">Unlock All 13,000+ Ads Free →</a>
    </div>
  </div>'''

SAMPLE_ADS = [
    ("META-000104", "Attio CRM", "meta", "video", "true", "218 days live", "Your CRM should build itself while you sell.", "Opens on a rep deleting messy spreadsheet columns instead of showing software menus. Pairs tactile frustration with instant auto-enrichment proof.", "Pain recognition, zero-effort contrast, visual proof inside 3 seconds.", "Write a 25s vertical video opening on [USER MANUAL TASK] taking 40 minutes, hard-cutting at second 3 into [PRODUCT FEATURE] finishing it automatically."),
    ("GPT-000412", "Postman", "gpt", "text", "true", "ChatGPT Sponsored", "Testing REST & GraphQL APIs inside one shared team workspace.", "Triggers right inside developer debugging prompts where intent is 10x sharper than cold social browsing.", "High-intent contextual timing, zero fluff developer credibility.", "Draft 3 sponsored AI-search card variants targeting developers comparing [CATEGORY] tools with zero buzzwords."),
    ("META-001892", "Storylane", "meta", "carousel", "true", "164 days live", "Stop forcing buyers to sit through a 45-minute discovery call.", "Flips the traditional B2B demo gate into an interactive 2-minute sandbox promise across 5 clean comparison slides.", "Friction removal, buyer empathy, time-saved anchoring.", "Create a 5-slide comparison carousel contrasting [OLD SLOW PROCESS] on slide 1 with [INSTANT PRODUCT DEMO] by slide 3."),
    ("GPT-001120", "Cursor AI", "gpt", "image", "true", "ChatGPT Sponsored", "Ship features 3x faster inside an AI-native code editor.", "Clean monochrome UI preview card standing out against generic enterprise illustrations inside AI search.", "Speed leverage, peer adoption proof, visual restraint.", "Design a clean monochrome static card showing one single [PRODUCT SHORTCUT] solving a real daily developer bottleneck."),
    ("META-002405", "SureCart", "meta", "image", "true", "192 days live", "Why pay 12 plugin subscriptions just to accept recurring payments?", "Receipt-style visual breakdown listing bloated legacy fees vs one clean modern checkout stack.", "Loss aversion, itemized receipt transparency, price contrast.", "Build an itemized receipt static ad listing 5 hidden costs of [LEGACY COMPETITOR] vs one clean price for [YOUR PRODUCT]."),
    ("META-003110", "Ridge Wallet", "meta", "video", "false", "310 days live", "Watch 12 bulging leather wallets fail the pocket drop test.", "Classic E-commerce visual demonstration that SaaS founders can steal directly to show workflow bloat vs simplicity.", "Physical proof, instant comprehension on mute, visceral contrast.", "Adapt the physical drop-test hook for [YOUR SAAS]: visually show 5 disconnected browser tabs collapsing into one screen."),
    ("GPT-002088", "Asana", "gpt", "text", "true", "ChatGPT Sponsored", "Turn messy Slack threads into assigned launch timelines automatically.", "Speaks directly to project managers asking ChatGPT how to organize cross-functional product launches.", "Workflow continuity, zero behavior change required.", "Write a ChatGPT sponsored answer headline directly addressing teams asking how to fix [CORE WORKFLOW BREAKDOWN]."),
    ("META-004218", "Mailmodo", "meta", "video", "true", "141 days live", "Interactive forms right inside the email. Zero landing-page drop-off.", "Demonstrates a user booking a demo inside Gmail in the very first 2 seconds with zero intro logo.", "Show-dont-tell product magic, friction elimination.", "Script a 15-second screen-first video starting at frame 1 on the exact click that saves your user 3 steps."),
    ("META-005012", "True Classic", "meta", "image", "false", "265 days live", "Same guy. Same lighting. Different fit.", "Before/after split-screen clarity that translates directly into B2B before/after onboarding or ad-creative makeovers.", "Instant side-by-side visual contrast requiring under 1 second to decode.", "Design a clean 50/50 split static comparing [UGLY BEFORE WORKFLOW] on the left with [CLEAN AFTER STATE] on the right.")
]

ad_cards_html = []
for aid, brand, src, fmt, saas, badge, hook, why, psych, prompt in SAMPLE_ADS:
    bg = "#11121A" if src == "meta" and saas == "true" else ("#16121A" if src == "gpt" else "#161410")
    tag_col = "pill" if src == "meta" else "pill pill-red"
    saas_chip = '<span class="pill pill-glass" style="font-size:10.5px;">SaaS</span>' if saas == "true" else '<span class="pill pill-glass" style="font-size:10.5px;">E-com Swipe</span>'
    ad_cards_html.append(f'''
          <article class="adlib-card" data-source="{src}" data-fmt="{fmt}" data-saas="{saas}" data-id="{aid}" data-brand="{brand}" data-hook="{hook}" data-why="{why}" data-psych="{psych}" data-prompt="{prompt}">
            <div class="adlib-stage" style="background:{bg};color:#FFFFFF;">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                <span class="{tag_col}" style="font-size:10.5px;">{badge}</span>
                {saas_chip}
              </div>
              <div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;line-height:1.15;margin-top:16px;">"{hook}"</div>
              <div class="mono" style="font-size:11px;color:#FFD400;margin-top:14px;">{aid} · {fmt.upper()} · Click to inspect anatomy →</div>
            </div>
            <div style="padding:16px 18px;display:flex;justify-content:space-between;align-items:center;">
              <strong style="font-size:14.5px;">{brand}</strong>
              <span class="muted" style="font-size:12.5px;">Why it works + Prompt</span>
            </div>
          </article>''')

ADLIB_BODY = f'''
    <section class="sub-hero paper">
      <div class="wrap">
        <div class="crumb"><a href="../index.html">Home</a> / <a href="./index.html">Lab</a> / <span>13,000+ Ad Library</span></div>
        <span class="pill pill-dark">13,000+ Curated Creatives · Meta · ChatGPT · E-com · Dedicated SaaS</span>
        <h1 class="h-poster" style="margin-top:16px;max-width:16ch;">Steal the best ad creatives and the math behind them<span class="red-sq"></span></h1>
        <p class="lead-serif muted" style="margin-top:16px;max-width:58ch;">
          Explore 5,500+ long-running Meta ads, 5,500+ live ChatGPT sponsored cards, E-commerce swipe winners, and our dedicated B2B SaaS vault. Click any card to inspect why it works, psychology triggers, and adaptation prompts.
        </p>
      </div>
    </section>

    <section class="band band-white b-bot">
      <div class="wrap">
        <div class="vault-stats" style="margin-top:0;margin-bottom:28px;">
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SOURCE 01 · META</div><div class="v-num" style="margin-top:6px;">5,500+</div><div class="v-lbl">Long-running Meta video, static &amp; carousel winners sorted by days active.</div></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SOURCE 02 · AI SEARCH</div><div class="v-num" style="margin-top:6px;">5,500+</div><div class="v-lbl">Captured ChatGPT sponsored cards across 1,824 real advertisers.</div></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:#0F4C5C;font-weight:700;">SOURCE 03 · SAAS HUB</div><div class="v-num" style="margin-top:6px;">B2B SaaS</div><div class="v-lbl">Dedicated SaaS hooks, receipt statics, interactive demo ads &amp; launch films.</div></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:#0E8A4E;font-weight:700;">SOURCE 04 · E-COM SWIPE</div><div class="v-num" style="margin-top:6px;">2,000+</div><div class="v-lbl">High-velocity DTC demonstration hooks translated into B2B SaaS prompts.</div></div>
        </div>

        <div class="adlib-toolbar">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;">
            <div class="seg-switch" role="group" aria-label="Filter by source">
              <button class="seg-btn" type="button" data-ad-source="all" aria-pressed="true">All (13,000+)</button>
              <button class="seg-btn" type="button" data-ad-source="saas" aria-pressed="false">Dedicated SaaS</button>
              <button class="seg-btn" type="button" data-ad-source="meta" aria-pressed="false">Meta (5,500+)</button>
              <button class="seg-btn" type="button" data-ad-source="gpt" aria-pressed="false">ChatGPT (5,500+)</button>
            </div>
            <input id="adlib-q" type="search" placeholder="Search advertiser, hook, ChatGPT prompt, format..." style="flex:1;min-width:240px;max-width:380px;padding:10px 16px;border:1.5px solid rgba(8,8,8,0.18);border-radius:999px;font-size:14px;">
          </div>
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;">
            <div class="seg-switch" role="group" aria-label="Filter by format">
              <button class="seg-btn" type="button" data-ad-fmt="all" aria-pressed="true">Any Format</button>
              <button class="seg-btn" type="button" data-ad-fmt="video" aria-pressed="false">Video</button>
              <button class="seg-btn" type="button" data-ad-fmt="image" aria-pressed="false">Image</button>
              <button class="seg-btn" type="button" data-ad-fmt="carousel" aria-pressed="false">Carousel</button>
              <button class="seg-btn" type="button" data-ad-fmt="text" aria-pressed="false">Text / AI Card</button>
            </div>
            <span id="adlib-count" class="mono muted" style="font-size:12px;">Showing 9 live preview breakdowns</span>
          </div>
        </div>

        <div class="adlib-grid">
          {''.join(ad_cards_html)}
        </div>

        <!-- EMAIL-ONLY GATE FOR FULL 13,000+ AD ACCESS (GTM PLAYBOOKS STAY 100% UNGATED!) -->
        <div id="vault-unlock-box" class="glass-dark" style="margin-top:44px;padding:38px;background:linear-gradient(145deg,#130F1E 0%,#211636 100%);color:#FFFFFF;">
          <div class="split-2">
            <div>
              <span class="pill">Email Only · Zero Password Required</span>
              <h2 class="h-sub" style="color:#FFFFFF;margin-top:14px;">Unlock all 13,000+ Meta, ChatGPT, E-com &amp; SaaS ads free</h2>
              <p class="muted-dark" style="margin:10px 0 0;font-size:15px;">Enter just your work email to unlock full search across all 13,000+ ad breakdowns. Looking for our 520 SaaS GTM playbooks? <a href="../blogs/index.html#gtm" style="color:#FFD400;text-decoration:underline;font-weight:700;">Read all 520 GTM teardowns openly with zero gate →</a></p>
            </div>
            <div>
              <form id="vault-unlock-form" style="display:flex;flex-wrap:wrap;gap:10px;">
                <input type="email" required placeholder="you@company.com" style="flex:1;min-width:220px;padding:13px 16px;border-radius:999px;border:1px solid rgba(255,255,255,0.22);background:rgba(255,255,255,0.08);color:#FFFFFF;font-size:14.5px;">
                <button class="btn btn-yellow btn-lg" type="submit">Unlock 13,000+ Ads →</button>
              </form>
              <p id="vault-unlock-status" hidden style="margin:12px 0 0;padding:12px 14px;background:rgba(255,212,0,0.16);border:1px solid #FFD400;border-radius:12px;font-size:13px;color:#FFD400;"></p>
            </div>
          </div>
        </div>
      </div>
    </section>
'''

render_page(
    "lab/ad-library.html",
    "13,000+ Ad Library (Meta, ChatGPT, E-com & SaaS)",
    "Search 13,000+ real ads across Meta, ChatGPT Sponsored Ads, E-commerce and dedicated SaaS campaigns with hook psychology and concept prompts.",
    ADLIB_BODY,
    active_nav="lab",
    extra_drawers=AD_DETAIL_DRAWER
)


# ==================== 4. DEEP SOLUTION PAGE 1: ESTABLISHED SAAS (SPLIT 3D YACHT HERO!) ====================
EST_SAAS_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Solutions</span> / <span>Established SaaS</span></div>
          <span class="pill">For Scaling &amp; Revenue-Generating SaaS</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Stop throwing ad money off the deck<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Once you have revenue, brute-forcing higher Google bids stops scaling. Fix broken server-side CAPI in 7 days, launch 25 pattern-interrupt creatives by Day 30, and back every ad click with ChatGPT citations.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
            <a class="text-cta on-dark" href="#est-calculator">Run your ad budget math ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/persona_yacht_3d.jpg" alt="3D character of a wealthy SaaS founder on a luxury yacht tossing golden ad spend banknotes into the wind" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- 6 REAL SCALING PROBLEMS (NOT JUST 3!) -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:760px;">
          <span class="pill pill-red">Full Diagnostic Audit</span>
          <h2 class="h-section" style="margin-top:14px;">Six silent leaks draining established SaaS ad spend<span class="red-sq"></span></h2>
          <p class="muted" style="margin:12px 0 0;font-size:16px;">Every audit we run across Indian, UAE and global SaaS accounts uncovers the same six structural leaks before creative even enters the room.</p>
        </div>

        <div class="services-grid">
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 01</span><h3 class="h-card" style="margin-top:12px;">Junk-Trial Pixel Poisoning</h3><p class="muted" style="margin:0;font-size:14.5px;">Browser pixels drop iOS/Safari events or double-fire signups. Meta optimizes for cheap tire-kickers instead of buyers who activate.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 7: Server-Side CAPI + PostHog</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 02</span><h3 class="h-card" style="margin-top:12px;">Feature-Checklist Creative Fatigue</h3><p class="muted" style="margin:0;font-size:14.5px;">Static UI screenshots and safe taglines blend into every rival. Without objection-led video hooks, click costs climb every month.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 30: 25 Wave 1 Creatives Live</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 03</span><h3 class="h-card" style="margin-top:12px;">Homepage Dumping Instead of Focused Landers</h3><p class="muted" style="margin:0;font-size:14.5px;">Sending paid traffic to a broad multi-product homepage cuts signup rates to 4% to 6%. Message-matched landers lift signup conversion cleanly.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 21: Dedicated Conversion Lander</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 04</span><h3 class="h-card" style="margin-top:12px;">Zero Presence in ChatGPT &amp; AI Overviews</h3><p class="muted" style="margin:0;font-size:14.5px;">Buyers now ask ChatGPT and Perplexity which tool to shortlist before clicking an ad. Without comparison pages and citations, you are invisible.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 30: 6 BOFU Comparison Pages</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 05</span><h3 class="h-card" style="margin-top:12px;">Founder-Bottlenecked Video Production</h3><p class="muted" style="margin:0;font-size:14.5px;">Founders know the buyer best but have zero hours to film 20 scripts a month. Content dies in week two unless calls feed the pipeline automatically.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 28: Eavesdrop Call-to-Video Setup</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">Leak 06</span><h3 class="h-card" style="margin-top:12px;">Starved Campaign Learning Budgets</h3><p class="muted" style="margin:0;font-size:14.5px;">Spreading ₹3L across 12 ad sets starves every campaign below the 50 signups/week threshold. Consolidating architecture unlocks 7-to-15 day learning.</p></div>
            <span class="mono" style="font-size:12px;font-weight:700;color:#0E8A4E;">Fixed Day 3: Honest Auction Budget Sheet</span>
          </article>
        </div>
      </div>
    </section>

    <!-- CREATIVE PROOF RIGHT ON THE SOLUTION PAGE -->
    <section class="band band-paper b-bot">
      <div class="wrap">
        <span class="pill pill-dark">What We Actually Ship For Scaling SaaS</span>
        <h2 class="h-section" style="margin-top:14px;">Creative proof, tracking architecture &amp; real numbers<span class="red-sq"></span></h2>
        <div class="vault-stats">
          <div class="v-stat"><div class="v-num">15–25%</div><div class="v-lbl">Realistic cost-per-signup improvement from creative and landing-page lifts</div></div>
          <div class="v-stat"><div class="v-num">35%</div><div class="v-lbl">Typical Meta click discount below competitive Google Search CPCs</div></div>
          <div class="v-stat"><div class="v-num">460 hrs</div><div class="v-lbl">Senior execution compressed into one 60-Day Growth Foundation</div></div>
          <div class="v-stat"><div class="v-num">100%</div><div class="v-lbl">Ad accounts, PostHog data, avatars and pages owned inside your org</div></div>
        </div>

        <div class="work-rail" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-top:32px;">
          <article class="work-card" style="background:#101118;">
            <div class="work-visual" style="height:190px;background:linear-gradient(145deg,#FFE03B 0%,#F2C200 100%);">
              <span class="work-badge" style="background:#080808;color:#FFFFFF;">Before vs After Hook</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:19px;color:#FFFFFF;">Old: "All-in-one SaaS platform"<br>New: "Stop paying 4 tools to do 1 job."</div></div>
            </div>
            <div class="work-info"><div class="work-metric">High-Contrast Static Ad Spec</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Shifts immediately from vague feature praise to concrete cost frustration buyers feel on Monday morning.</p></div>
          </article>
          <article class="work-card" style="background:#101118;">
            <div class="work-visual" style="height:190px;background:linear-gradient(145deg,#EF001D 0%,#8A0011 100%);">
              <span class="work-badge" style="background:#080808;color:#FFD400;">28s Pattern-Interrupt Video</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:19px;color:#FFFFFF;">"Your demo page is losing 60% of high-intent clicks."</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Meta Reels + YouTube Performance</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Pairs an unmistakable visual diagnosis with a 15-second live app walkthrough recorded cleanly in Kinomat.</p></div>
          </article>
          <article class="work-card" style="background:#101118;">
            <div class="work-visual" style="height:190px;background:#141622;">
              <span class="work-badge">Attribution QA Sheet</span>
              <div class="work-frame"><div class="mono" style="font-size:12px;color:#14B866;">✓ CAPI Event Match Score: 8.6/10<br>✓ Duplicate Events: 0<br>✓ PostHog Signup→Paid Sync: Live</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Day-7 Verified Signal Health</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Your ad account finally trains on verified qualified signups instead of noisy page-view triggers.</p></div>
          </article>
        </div>
      </div>
    </section>

    <!-- EMBEDDED APPLE-GLASS AD BUDGET CALCULATOR RIGHT ON THIS PAGE! -->
    {calc_widget_html(root="..", section_id="est-calculator", heading="Test your exact SaaS category math right here", sub="No redirects. Plug in your category Google CPC and monthly media budget below to verify your learning velocity immediately.")}

    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill pill-dark">Realistic Expectations</span>
        <h2 class="h-section" style="margin-top:14px;">What our studio moves vs. what your product owns<span class="red-sq"></span></h2>
        <div class="bespoke-row" style="margin-top:26px;align-items:stretch;">
          <div class="glass-light" style="padding:28px;background:linear-gradient(180deg,#FFFDF2 0%,#FFF5C0 100%);border-color:#0F141C;">
            <span class="pill pill-dark">Owned By You Are Noticed (Click → Qualified Signup)</span>
            <ul class="p-list" style="margin-top:14px;">
              <li><span><strong>Deduplicated Server Attribution:</strong> Meta CAPI + Enhanced Conversions + PostHog revenue sync live by Day 7.</span></li>
              <li><span><strong>Landing Page Conversion Lift:</strong> Lifting stagnant 5% SaaS pages toward 15% to 25% signup conversion via focused message-matched landers.</span></li>
              <li><span><strong>15% to 25% Lower Cost Per Signup:</strong> Driven by 25 Wave 1 &amp; Wave 2 pattern-interrupt video and receipt-static ads plus 6 ChatGPT citation pages.</span></li>
            </ul>
          </div>
          <div class="glass-light" style="padding:28px;">
            <span class="pill pill-soft">Collaboratively Audited · Owned Inside Your Product</span>
            <ul class="p-list" style="margin-top:14px;">
              <li><span><strong>Trial-to-Paid Activation:</strong> Ad creative brings qualified signups to the door; turning free trials into paid MRR lives inside your product onboarding.</span></li>
              <li><span><strong>Included Day-45 Onboarding Friction Audit:</strong> We inspect PostHog session drop-offs between signup and first value moment so internal product gaps do not waste ad scale.</span></li>
              <li><span><strong>Sales Follow-Up Velocity:</strong> For demo-led SaaS, sub-10-minute CRM response keeps high-intent paid leads warm.</span></li>
            </ul>
          </div>
        </div>

        <h2 class="h-section" style="margin-top:56px;">Your exact 3-step roadmap with our studio</h2>
        <div class="timeline-grid" style="grid-template-columns:repeat(3,minmax(0,1fr));">
          <div class="t-step highlight">
            <span class="t-phase">STEP 1 · 60 DAYS</span>
            <h3 class="h-card">60-Day Growth Foundation</h3>
            <p style="margin:0;font-size:14.5px;">Includes +30 forensic audit hours for existing accounts, clean CAPI/PostHog, conversion lander, 25 Wave 1 &amp; 2 ads, AI SEO, and automated video setup.</p>
            <a class="srv-link" href="../services/growth-foundation.html">Read 60-Day Blueprint →</a>
          </div>
          <div class="t-step">
            <span class="t-phase">STEP 2 · OPTIONAL 30 DAYS</span>
            <h3 class="h-card">30-Day Launch &amp; Amplifier</h3>
            <p class="muted" style="margin:0;font-size:14.5px;">Drop a hero launch film and coordinated creator blitz once your funnel and tracking are proven.</p>
            <a class="srv-link" href="../services/launch-amplifier.html">See Launch Sprint →</a>
          </div>
          <div class="t-step">
            <span class="t-phase">STEP 3 · MONTHLY</span>
            <h3 class="h-card">Growth Team</h3>
            <p class="muted" style="margin:0;font-size:14.5px;">Fixed Core/Scale monthly team or Application-Only Performance Hybrid (₹1.5L / $2.5k + 3% to 4% new sales if you pass our 4 gates).</p>
            <a class="srv-link" href="../services/growth-team.html">Inspect Growth Team →</a>
          </div>
        </div>
      </div>
    </section>

    {testimonials_band_html("saas", band_cls="band band-paper b-bot")}
'''

render_page(
    "solutions/established-saas.html",
    "Solutions for Established & Scaling SaaS",
    "Six attribution and creative leaks draining established SaaS ad spend, real proof benchmarks, and an interactive on-page ad budget calculator.",
    EST_SAAS_BODY
)


# ==================== 5. DEEP SOLUTION PAGE 2: EARLY-STAGE FOUNDERS (SPLIT 3D CAVE FORGE HERO!) ====================
EARLY_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Solutions</span> / <span>Early-Stage Founders</span></div>
          <span class="pill pill-red">Honest Advice From Fellow SaaS Operators</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Forging V1 in a cave? Do not hire our studio yet<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Over 900 new SaaS and AI companies incorporate in India every month. Paying a senior studio before you clear Meta's 50-signup/week floor drains runway. Win your first 100 users with our free 13,000+ Ad Library, 520 open GTM teardowns, and ₹299+ AI plugins first.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <a class="btn btn-yellow btn-lg" href="../lab/ad-library.html">Open 13,000+ Free Ad Library →</a>
            <a class="text-cta on-dark" href="#lean-resources">Explore lean builder stack ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/persona_ironman_3d.jpg" alt="3D startup founder in protective goggles hammering a glowing golden holographic software core inside a cave workshop" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- REAL DATA POINTS FOR EARLY FOUNDERS -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <h2 class="h-section">Why 90% of early SaaS paid-ad tests fail in Month 1</h2>
        <div class="vault-stats">
          <div class="v-stat"><div class="v-num">906/mo</div><div class="v-lbl">New Indian SaaS &amp; AI incorporations per month (verified Nov 2026 MCA data)</div></div>
          <div class="v-stat"><div class="v-num">32%</div><div class="v-lbl">Have a live product site within 4 weeks, almost zero with a marketing head</div></div>
          <div class="v-stat"><div class="v-num">50/wk</div><div class="v-lbl">Minimum weekly signups Meta needs to exit learning cleanly</div></div>
          <div class="v-stat"><div class="v-num">₹0–₹10k</div><div class="v-lbl">Total budget needed to deploy our entire lean builder stack first</div></div>
        </div>
      </div>
    </section>

    <!-- COMPLETE FREE & PAID RESOURCES + AGENTS BREAKDOWN -->
    <section class="band band-paper b-bot" id="lean-resources">
      <div class="wrap">
        <span class="pill pill-dark">Complete Lean Builder Ecosystem</span>
        <h2 class="h-section" style="margin-top:14px;">Every free resource and AI agent built for Day-1 traction<span class="red-sq"></span></h2>
        <p class="muted" style="margin:12px 0 0;max-width:66ch;font-size:16px;">Every agent below plugs straight into your existing Claude or ChatGPT subscription with zero recurring SaaS seat fees.</p>

        <div class="skills-grid">
          <article class="glass-light skill-card">
            <div>
              <span class="pill">Free · Email Only</span>
              <h3 class="h-card" style="margin-top:12px;">13,000+ Ad Library</h3>
              <p class="muted" style="margin:0;font-size:14px;">5,500+ Meta ads, 5,500+ ChatGPT sponsored cards, E-commerce swipe winners, and a dedicated SaaS catalog sorted by longest days live.</p>
            </div>
            <a class="srv-link" href="../lab/ad-library.html">Browse Free Library →</a>
          </article>

          <article class="glass-light skill-card">
            <div>
              <span class="pill">Free · Open Access</span>
              <h3 class="h-card" style="margin-top:12px;">520 SaaS GTM Playbooks</h3>
              <p class="muted" style="margin:0;font-size:14px;">Study real India (71), UAE (17), and US SaaS positioning wedges, pricing tiers, and acquisition loops openly with zero paywall or login.</p>
            </div>
            <a class="srv-link" href="../blogs/index.html#gtm">Read GTM Studies →</a>
          </article>

          <article class="glass-light skill-card">
            <div>
              <span class="pill pill-soft">₹299 · $9</span>
              <h3 class="h-card" style="margin-top:12px;">128-Scenario Tracking QA Pack</h3>
              <p class="muted" style="margin:0;font-size:14px;">Verify GA4, PostHog, and Meta CAPI yourself on Day 1 so your analytics stay spotless from your very first 100 signups.</p>
            </div>
            <a class="srv-link" href="../lab/index.html#skills">Get QA Pack →</a>
          </article>

          <article class="glass-light skill-card">
            <div>
              <span class="pill pill-soft">₹3,999 · $79</span>
              <h3 class="h-card" style="margin-top:12px;">3,000+ Paced Directory &amp; HARO Agent</h3>
              <p class="muted" style="margin:0;font-size:14px;">Lists your startup carefully one directory at a time (avoiding bulk spam penalties) while drafting targeted journalist and PR pitches.</p>
            </div>
            <a class="srv-link" href="../lab/index.html#skills">Inspect Directory Agent →</a>
          </article>

          <article class="glass-light skill-card">
            <div>
              <span class="pill pill-soft">₹4,999 · $99</span>
              <h3 class="h-card" style="margin-top:12px;">Connected AI SEO Execution Plugin</h3>
              <p class="muted" style="margin:0;font-size:14px;">Audits content gaps, drafts comparison articles structured for ChatGPT &amp; Google AI Overviews, checks interlinking, and delivers drafts for review.</p>
            </div>
            <a class="srv-link" href="../lab/index.html#skills">Inspect SEO Plugin →</a>
          </article>

          <article class="glass-light skill-card">
            <div>
              <span class="pill pill-dark">₹39,000 · $499 One-Time</span>
              <h3 class="h-card" style="margin-top:12px;">Kinomat Founder Desktop Key</h3>
              <p class="muted" style="margin:0;font-size:14px;">100% native desktop app launching Feb 2027. Automatically records your live app at 2x Retina and edits product how-to videos and Reels locally.</p>
            </div>
            <a class="srv-link" href="../lab/kinomat.html">Explore Kinomat →</a>
          </article>
        </div>
      </div>
    </section>

    <!-- ON-PAGE CALCULATOR TO TEST WHEN THEY ARE READY FOR STUDIO -->
    {calc_widget_html(root="..", section_id="early-calculator", heading="Check when you are ready to graduate to Studio", sub="Plug in your target category CPC and test budget below. Once you clear 25 to 50 weekly signups comfortably, our 60-Day Growth Foundation is ready for you.")}

    <section class="band band-white">
      <div class="wrap">
        <span class="pill pill-dark">90-Day Self-Serve Blueprint</span>
        <h2 class="h-section" style="margin-top:14px;">How to win your first 100 SaaS users on under ₹10,000<span class="red-sq"></span></h2>
        <div class="timeline-grid" style="grid-template-columns:repeat(3,minmax(0,1fr));">
          <div class="t-step highlight">
            <span class="t-phase">DAYS 1 TO 15 · ₹0</span>
            <h3 class="h-card">Steal Proven Positioning &amp; Hooks</h3>
            <p style="margin:0;font-size:14px;">Study 15 category leaders inside our 520 Open GTM Playbooks to lock your entry wedge and pricing tier, then pull 10 long-running hooks from our 13,000+ Ad Library.</p>
          </div>
          <div class="t-step">
            <span class="t-phase">DAYS 16 TO 45 · ₹299 TO ₹4,999</span>
            <h3 class="h-card">Fix Analytics &amp; Compound Organic</h3>
            <p class="muted" style="margin:0;font-size:14px;">Verify GA4 and PostHog cleanly with our ₹299 QA Pack, pace 3,000+ startup directory submissions safely one by one, and publish 6 comparison articles with our AI SEO Plugin.</p>
          </div>
          <div class="t-step">
            <span class="t-phase">DAYS 46 TO 90 · SCALE READY</span>
            <h3 class="h-card">Ship Product Videos &amp; Graduate</h3>
            <p class="muted" style="margin:0;font-size:14px;">Automate founder walkthroughs and Reels locally with Kinomat Desktop. Once MRR funds 25 to 50 weekly paid signups, plug in our 60-Day Growth Foundation.</p>
          </div>
        </div>
      </div>
    </section>

    {testimonials_band_html("saas", band_cls="band band-paper b-top")}
'''

render_page(
    "solutions/early-builders.html",
    "Solutions for Early-Stage Founders",
    "Why early SaaS founders should start lean with our 13,000+ Ad Library, 520 GTM studies, standalone AI growth plugins, and Kinomat before hiring our studio.",
    EARLY_BODY
)


# ==================== 6. DEEP SOLUTION PAGE 3: MODERN AGENCIES (VISUAL + 3D SQUAD REBUILD!) ====================
AGENCY_SOL_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Solutions</span> / <span>Modern Agencies</span></div>
          <span class="pill">Built For Performance, Paid-Media &amp; Growth Agencies</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Ship 3x more SaaS ads without hiring 3 more editors<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Your clients stay when fresh video hooks keep dropping, yet recruiting senior B2B SaaS editors eats months and crushes margins. Plug in our invisible 48-hour white-label pod or arm your in-house team with Kinomat Multi-Account.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Book Agency Partner Call →</button>
            <a class="text-cta on-dark" href="#two-weapons">Compare both agency models ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/persona_agency_3d.jpg" alt="3D agency commander and creative team orchestrating glowing holographic client ad dashboards" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- VISUAL 2-WEAPON BENTO FOR AGENCIES -->
    <section class="band band-mesh-light b-bot" id="two-weapons">
      <div class="wrap">
        <div style="text-align:center;max-width:740px;margin-inline:auto;">
          <span class="pill pill-dark">Two Agency Growth Weapons</span>
          <h2 class="h-editorial" style="margin-top:14px;">Done-for-you white-label pod, or local multi-client software<span class="red-sq"></span></h2>
        </div>

        <div class="bespoke-row" style="margin-top:42px;align-items:stretch;">
          <!-- WEAPON 1: WHITE-LABEL POD -->
          <article class="p-card featured" style="justify-content:space-between;">
            <div>
              <span class="pill pill-dark">Weapon 01 · Done-For-You White-Label</span>
              <h3 class="h-sub" style="margin-top:14px;">Agency Partner Program</h3>
              <div class="p-price-row"><span class="p-price">₹1.1L</span><span class="p-unit">/ mo ($2,000/mo)</span></div>
              <p style="font-size:14.5px;margin:10px 0 16px;color:#1E2430;">We work silently behind your brand inside a private Slack channel. You own the client relationship and media buying 100%.</p>
              <ul class="p-list">
                <li><span><strong>10 SaaS video ads + 25 static ads</strong> every month</span></li>
                <li><span>Split flexibly across up to <strong>3 active client brands</strong></span></li>
                <li><span><strong>48-hour creative turnaround SLA</strong> on briefs</span></li>
                <li><span><strong>20% wholesale partner margin</strong> whenever your client books a Flagship Ad Film (adds ₹35k–₹70k / $1k–$2k pure agency profit per film)</span></li>
                <li><span>Signed white-label NDA &amp; strict non-solicitation</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Apply as Partner →</button>
              <a class="text-cta" href="../services/agency-partner.html">See 48h workflow →</a>
            </div>
          </article>

          <!-- WEAPON 2: KINOMAT MULTI-ACCOUNT -->
          <article class="p-card" style="background:linear-gradient(145deg,#130F1E 0%,#221738 100%);color:#FFFFFF;border-color:rgba(255,255,255,0.16);">
            <div>
              <span class="pill">Weapon 02 · Native Desktop App (Feb 2027)</span>
              <h3 class="h-sub" style="margin-top:14px;color:#FFFFFF;">Kinomat Multi-Account</h3>
              <div class="p-price-row"><span class="p-price" style="color:#FFD400;">₹75,000</span><span class="p-unit" style="color:#CBD5E1;">one-time ($999)</span></div>
              <p class="muted-dark" style="font-size:14.5px;margin:10px 0 16px;">Stop paying $300 to $550/month for credit-capped cloud AI video tools. Run Kinomat locally on your editors' Macs or PCs.</p>

              <div class="mini-ui" style="margin-bottom:16px;">
                <div class="mono" style="font-size:10.5px;color:#FFD400;">15 ISOLATED CLIENT WORKSPACES</div>
                <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px;">
                  <span class="pill pill-glass" style="font-size:11px;">Client A · FinOps</span>
                  <span class="pill pill-glass" style="font-size:11px;">Client B · CRM</span>
                  <span class="pill pill-glass" style="font-size:11px;">Client C · DevTools</span>
                  <span class="pill pill-glass" style="font-size:11px;">+12 More</span>
                </div>
              </div>

              <ul class="p-list" style="color:#E2E8F0;">
                <li><span style="color:#E2E8F0;">One-time Activation Key with commercial client rights</span></li>
                <li><span style="color:#E2E8F0;">2x Retina automated live-app browser recording</span></li>
                <li><span style="color:#E2E8F0;">Connects to your own Claude, Gemini, ElevenLabs &amp; HeyGen APIs</span></li>
                <li><span style="color:#E2E8F0;">Optional Multi-Style Tuning Service: ₹65k ($1,299)</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-yellow" type="button" data-open-drawer="brief-drawer">Reserve Agency Key →</button>
              <a class="text-cta on-dark" href="../lab/kinomat.html">Explore Kinomat →</a>
            </div>
          </article>
        </div>

        <div style="overflow-x:auto;margin-top:48px;border:1px solid rgba(15,20,28,0.1);border-radius:22px;padding:20px 26px;background:#FFFFFF;">
          <h3 class="h-card" style="margin-bottom:12px;">Quick Margin Check: Hiring In-House vs. Partnering</h3>
          <table class="breakdown-table">
            <thead>
              <tr><th>Dimension</th><th>Hiring 2 Senior Editors In-House</th><th>Agency Partner Pod</th><th>Kinomat Multi-Account</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>Cost</strong></td><td class="mono">₹2.4L to ₹4.2L/mo ($4k to $9k/mo)</td><td class="mono"><strong>₹1.1L/mo ($2,000/mo)</strong></td><td class="mono"><strong>₹75k ($999 once)</strong></td></tr>
              <tr><td><strong>Ramp Time</strong></td><td>60 to 90 days recruiting</td><td><strong>Live in 5 days</strong></td><td><strong>Day-1 local install</strong></td></tr>
              <tr><td><strong>Delivery Speed</strong></td><td>5 to 10 business days</td><td><strong>48-hour SLA</strong></td><td><strong>Same-day local renders</strong></td></tr>
              <tr><td><strong>Client Protection</strong></td><td>Editor turnover risk</td><td><strong>Signed white-label NDA</strong></td><td>100% local on your machines</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    {agency_sim_html("agencies-margin-sim")}

    {testimonials_band_html("agency", band_cls="band band-white b-bot")}

    {faq_section_html(
        "Agency Partner & Kinomat FAQ",
        "Common questions from agency founders & creative directors",
        [
            ("Will our clients ever know You Are Noticed produced the creatives?", "Never. Every Agency Partner agreement includes a signed white-label NDA and strict non-solicitation clause. Project files, review links, and deliverables carry zero You Are Noticed branding."),
            ("How can we split the 10 videos and 25 statics across clients?", "Flexibly across up to 3 active client brands each month. One launching client can use 6 videos and 15 statics while two steady accounts split the rest."),
            ("How does the 20% partner margin on Flagship Ad Films work?", "Whenever one of your clients needs a commercial-grade launch or brand film, we quote you wholesale at 20% below our studio estimate (adding ₹35k to ₹70k or $1,000 to $2,000 pure profit per film to your agency while we handle 100% of production)."),
            ("Should we choose the White-Label Pod or Kinomat Multi-Account?", "Choose the White-Label Pod (₹1.1L / $2,000 per mo) when your editors are maxed out and you want senior done-for-you SaaS ads in 48 hours. Choose Kinomat Multi-Account (₹75k / $999 once) when you already have editors in-house and want them producing 3x faster across 15 isolated client workspaces.")
        ],
        band_cls="band band-white"
    )}
'''

render_page(
    "solutions/agencies.html",
    "Solutions for Modern Agencies",
    "White-label SaaS creative capacity, 48-hour SLA, 20% partner margin on Flagship Ad Films, and Kinomat Multi-Account desktop software for modern agencies.",
    AGENCY_SOL_BODY
)

print("Part 1 complete: Homepage, Pricing, Ad Library, and 3 Deep Solution pages built.")
