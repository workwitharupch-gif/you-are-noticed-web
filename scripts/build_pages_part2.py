import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared_components import render_page, calc_widget_html, faq_section_html, agency_sim_html, testimonials_band_html

# ==================== 1. STORYTELLING SERVICE: 60-DAY GROWTH FOUNDATION ====================
FOUNDATION_BODY = f'''
    <section class="sub-hero">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html">Home</a> / <span>Services</span> / <span>60-Day Growth Foundation</span></div>
          <span class="pill pill-dark">Step 1 · 60 Calendar Days · Day-30 Milestone Guarantee</span>
          <h1 class="h-poster" style="margin-top:16px;">End the weekly fight over where your ad money went<span class="red-sq"></span></h1>
          <p class="lead-serif" style="margin-top:16px;">
            Meta Ads Manager claims 94 signups. Your CRM shows 28. Sales blames marketing, marketing blames the landing page, and co-founders argue every Monday standup. In 60 focused days, we rebuild your attribution, conversion funnel, creative engine, and AI search foundation end to end.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-ink btn-lg" type="button" data-open-drawer="brief-drawer">Apply for 60-Day Foundation →</button>
            <a class="text-cta" href="#deliverable-ledger">See ₹14L vs ₹3.5L breakdown ↓</a>
          </div>
        </div>
        <div class="vault-art-frame" style="border-color:rgba(14,13,20,0.16);">
          <img src="../assets/img/bento_foundation_pipeline_3d.jpg" alt="3D SaaS growth engineering and creative strategy team connecting golden tracking, creative, and conversion pipelines" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- STORYTELLING SCENE: TWO FOUNDERS ARGUING + WHY DO THIS BEFORE SCALING -->
    <section class="band band-aurora">
      <div class="wrap split-2">
        <div>
          <span class="pill pill-red">Why Fix This Before Your Growth Journey Starts</span>
          <h2 class="h-section" style="color:#FFFFFF;margin-top:14px;">Pouring ad spend onto broken signals burns 40% to 60% of capital<span class="red-sq"></span></h2>
          <p class="muted-dark" style="margin:14px 0 0;font-size:16px;">
            Scaling budgets, hiring creators, or launching a big product campaign before fixing server-side conversion tracking and landing-page message match trains ad algorithms on the wrong buyers from Day 1. Fixing the foundation first ensures every rupee or dollar you spend afterward compounds.
          </p>
          <div style="display:grid;gap:10px;margin-top:22px;">
            <div class="glass-dark" style="padding:14px 18px;border-radius:14px;display:flex;justify-content:space-between;align-items:center;">
              <span class="mono" style="font-size:12.5px;color:#FF7A8A;">Before: Browser Pixel Claims 94 Trials</span>
              <span class="mono" style="font-size:12.5px;color:#FFD400;">Stripe Shows: 28 Real Users</span>
            </div>
            <div class="glass-dark" style="padding:14px 18px;border-radius:14px;display:flex;justify-content:space-between;align-items:center;">
              <span class="mono" style="font-size:12.5px;color:#22D38A;">After Day 7 CAPI + PostHog:</span>
              <span class="mono" style="font-size:12.5px;color:#FFFFFF;">99%+ Verified Revenue Match</span>
            </div>
          </div>
        </div>

        <div class="vault-art-frame">
          <img src="../assets/img/founders_fighting_3d.jpg" alt="3D illustration of two SaaS co-founders grabbing each other's collars in front of opposing green and red analytics charts" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- INTERACTIVE MONDAY STANDUP MEME / REALITY TRANSLATOR -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <div class="meme-stage" data-meme-group>
          <span class="pill pill-red">Monday 10:00 AM Standup Translator</span>
          <h2 class="h-section" style="margin-top:12px;font-size:clamp(1.75rem,2.9vw,2.45rem);">Click each tab to hear why your dashboards never agree<span class="red-sq"></span></h2>
          <p class="muted" style="margin:6px 0 0;font-size:15px;">If this conversation happens in your Slack every Monday morning, your ad creative is not the only thing broken.</p>

          <div class="meme-tabs" role="tablist" aria-label="Dashboard perspective">
            <button class="meme-tab" type="button" data-meme-tab="meta" aria-selected="true">1. What Meta Ads Manager Claims</button>
            <button class="meme-tab" type="button" data-meme-tab="google" aria-selected="false">2. What Google Ads Claims</button>
            <button class="meme-tab" type="button" data-meme-tab="stripe" aria-selected="false">3. What Stripe Actually Collected</button>
            <button class="meme-tab" type="button" data-meme-tab="fixed" aria-selected="false">4. After Our Day-7 CAPI Fix</button>
          </div>

          <div class="meme-panel" data-meme-panel="meta">
            <div style="font-size:44px;text-align:center;">🥳</div>
            <div>
              <span class="mono" style="font-size:11px;color:#FFD400;">META PIXEL (BROWSER-ONLY)</span>
              <h3 class="h-card" style="color:#FFFFFF;font-size:1.35rem;margin-top:4px;">"We generated 94 trials at $19 CPA! Scale budget 3x immediately!"</h3>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14.5px;">Translation: One user refreshed your thank-you URL three times, 22 bots clicked a free-tool button, and Meta took credit for all of them.</p>
            </div>
          </div>

          <div class="meme-panel" data-meme-panel="google" hidden>
            <div style="font-size:44px;text-align:center;">🕵️</div>
            <div>
              <span class="mono" style="font-size:11px;color:#FFD400;">GOOGLE BRANDED SEARCH CAMPAIGN</span>
              <h3 class="h-card" style="color:#FFFFFF;font-size:1.35rem;margin-top:4px;">"Actually WE closed 61 of those trials at 6.2x ROAS!"</h3>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14.5px;">Translation: Buyers watched your video on Meta, typed your brand name into Google two hours later, and both platforms claimed 100% of the same human.</p>
            </div>
          </div>

          <div class="meme-panel" data-meme-panel="stripe" hidden>
            <div style="font-size:44px;text-align:center;">💀</div>
            <div>
              <span class="mono" style="font-size:11px;color:#FF7A8A;">STRIPE &amp; BACKEND DATABASE</span>
              <h3 class="h-card" style="color:#FFFFFF;font-size:1.35rem;margin-top:4px;">"28 real workspaces created. 4 paying upgrades. 11 lost UTMs after Google OAuth."</h3>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14.5px;">Translation: Nobody knows which hook drove the 4 real buyers, so next week's budget gets guessed in a spreadsheet.</p>
            </div>
          </div>

          <div class="meme-panel" data-meme-panel="fixed" hidden style="background:linear-gradient(145deg,#130F1E 0%,#24183A 100%);border:1.5px solid #FFD400;">
            <div style="font-size:44px;text-align:center;">🎯</div>
            <div>
              <span class="mono" style="font-size:11px;color:#22D38A;">DAY-7 DEDUPLICATED SERVER CAPI + POSTHOG</span>
              <h3 class="h-card" style="color:#FFFFFF;font-size:1.35rem;margin-top:4px;">"28 verified signups. 0 duplicates. Exact ad hook tied to every Stripe upgrade."</h3>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14.5px;">Now Meta and Google train strictly on qualified software buyers, setting up Day-30 Wave 1 creatives to scale cleanly.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SCROLLABLE 6-CHAPTER BUILD SPINE -->
    <section class="band band-paper b-bot" id="chapters">
      <div class="wrap">
        <div style="text-align:center;max-width:760px;margin-inline:auto;">
          <span class="pill pill-dark">60-Day Build Spine · 6 Chapters</span>
          <h2 class="h-editorial" style="margin-top:14px;">Every gap we fix, when it ships, and who leads it<span class="red-sq"></span></h2>
        </div>

        <div class="spine-section">
          <div class="spine-row">
            <span class="spine-node active" aria-hidden="true"></span>
            <div class="spine-copy align-right">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 01 · DAY 3 · ARUP CHATTERJEE</span>
              <h3 style="margin-top:8px;">Auction &amp; Budget Reality Sheet</h3>
              <p>Stop pitting $50/day budgets against $13 Google Search keywords. By Day 3 we map competitor CPCs, Meta's 35% click discount, and your exact 50-signup/week learning floor before spending ₹1.</p>
            </div>
            <div class="spine-art" style="min-height:225px;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill pill-glass" style="font-size:11px;">20 NORMAL HRS SAVED</span><span class="mono" style="font-size:11px;color:#FFD400;">₹45,000 / $1,200 VALUE</span></div>
              <div class="mini-ui" style="margin-top:14px;">
                <span class="mono" style="font-size:11px;color:#FFD400;">DAY 3 DELIVERABLE</span>
                <strong style="font-size:15px;">Signed Competitor CPC, Learning Floor &amp; Channel Split Sheet</strong>
              </div>
            </div>
          </div>

          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-art" style="min-height:225px;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill pill-glass" style="font-size:11px;">35 NORMAL HRS SAVED</span><span class="mono" style="font-size:11px;color:#22D38A;">₹85,000 / $2,200 VALUE</span></div>
              <div class="mini-ui" style="margin-top:14px;border-color:rgba(34,211,138,0.45);">
                <span class="mono" style="font-size:11px;color:#22D38A;">DAY 7 VERIFIED · 128 QA CHECKS</span>
                <strong style="font-size:15px;">Deduplicated Server CAPI + Enhanced Conv. + PostHog Revenue Sync</strong>
              </div>
            </div>
            <div class="spine-copy">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 02 · DAY 7 · ABHIJEET CHATTERJEE</span>
              <h3 style="margin-top:8px;">Server-Side Attribution Repair</h3>
              <p>Eliminate duplicate browser triggers, OAuth UTM drops, and iOS cookie loss. Your ad accounts finally train on verified workspace signups synced straight to billing.</p>
            </div>
          </div>

          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-copy align-right">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 03 · DAY 21 · STRATEGY + ENGINEERING</span>
              <h3 style="margin-top:8px;">Conversion Lander &amp; Brand Asset Vault</h3>
              <p>Stop sending paid clicks onto broad multi-persona homepages. We ship a focused, message-matched conversion landing page plus an indexed footage and proof library.</p>
            </div>
            <div class="spine-art" style="min-height:225px;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill pill-glass" style="font-size:11px;">60 NORMAL HRS SAVED</span><span class="mono" style="font-size:11px;color:#FFD400;">₹1.45L / $3,400 VALUE</span></div>
              <div class="mini-ui" style="margin-top:14px;">
                <span class="mono" style="font-size:11px;color:#FFD400;">5% → 15% TO 25% SIGNUP LIFT TARGET</span>
                <strong style="font-size:15px;">Message-Matched Paid Lander + Indexed Brand Media Taxonomy</strong>
              </div>
            </div>
          </div>

          <div class="spine-row">
            <span class="spine-node active" aria-hidden="true"></span>
            <div class="spine-art warm-aurora" style="min-height:225px;border-color:#FFD400;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:11px;">DAY-30 GUARANTEE · 25% OFF IF MISSED</span><span class="mono" style="font-size:11px;color:#FFD400;">70 HRS</span></div>
              <div class="mini-ui" style="margin-top:14px;">
                <span class="mono" style="font-size:11px;color:#FFD400;">WAVE 1 LIVE CREATIVES</span>
                <strong style="font-size:15px;">10 Kinetic Video Ads + 15 High-Contrast Statics Live in Account</strong>
              </div>
            </div>
            <div class="spine-copy">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 04 · DAY 30 · ARUP &amp; SUMIT CHAKRABORTY</span>
              <h3 style="margin-top:8px;">Wave 1 Live Creative Launch</h3>
              <p>25 pattern-interrupt video and receipt-static creatives modeled against our 13,000+ Ad Library go live by Day 30. Miss this milestone and your second-half invoice drops 25% automatically.</p>
            </div>
          </div>

          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-copy align-right">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 05 · DAYS 15 TO 35 · FULL STUDIO POD</span>
              <h3 style="margin-top:8px;">AI SEO &amp; Eavesdrop Video Engine</h3>
              <p>6 bottom-of-funnel comparison pages engineered for ChatGPT &amp; Google AI Overviews, paced directory citations, custom AI avatars, Kinomat setup, and Slack/call-to-video automation.</p>
            </div>
            <div class="spine-art" style="min-height:225px;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill pill-glass" style="font-size:11px;">185 NORMAL HRS SAVED</span><span class="mono" style="font-size:11px;color:#22D38A;">₹5.3L / $12,100 VALUE</span></div>
              <div class="mini-ui" style="margin-top:14px;">
                <span class="mono" style="font-size:11px;color:#22D38A;">COMPOUNDING ORGANIC + VIDEO VELOCITY</span>
                <strong style="font-size:15px;">6 AI Citation Pages + Custom Avatars + Slack/Call Video Pipeline</strong>
              </div>
            </div>
          </div>

          <div class="spine-row">
            <span class="spine-node" aria-hidden="true"></span>
            <div class="spine-art" style="min-height:225px;">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill pill-glass" style="font-size:11px;">90 NORMAL HRS SAVED</span><span class="mono" style="font-size:11px;color:#FFD400;">₹3.7L / $6,450 VALUE</span></div>
              <div class="mini-ui" style="margin-top:14px;">
                <span class="mono" style="font-size:11px;color:#FFD400;">DAYS 31 TO 60 · LIVE SCALE</span>
                <strong style="font-size:15px;">30 Days Active Buying + Wave 2 Winners + Onboarding Friction Audit</strong>
              </div>
            </div>
            <div class="spine-copy">
              <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">CHAPTER 06 · DAYS 31 TO 60 · FULL STUDIO POD</span>
              <h3 style="margin-top:8px;">Live Optimization &amp; Wave 2 Scale</h3>
              <p>We manage live media through the 7-to-15 day learning window, cut weak angles, ship Wave 2 variations from verified signup data, and hand over 100% ownership.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- INLINE LINE-BY-LINE DELIVERABLE & COST TABLE (VISIBLE ON SITE, NO POP-UP NEEDED!) -->
    <section class="band band-white b-bot" id="deliverable-ledger">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:18px;margin-bottom:28px;">
          <div style="max-width:740px;">
            <span class="pill">Complete Line-By-Line Deliverable Math</span>
            <h2 class="h-editorial" style="margin-top:14px;">What it costs to build alone vs. 60 days with our studio<span class="red-sq"></span></h2>
            <p class="muted" style="margin:10px 0 0;font-size:15.5px;">Every single deliverable included in your 60-Day Growth Foundation, laid out transparently with zero pop-ups required.</p>
          </div>
          <div class="seg-switch" role="group" aria-label="Table currency">
            <button class="seg-btn" type="button" data-price-region="inr" aria-pressed="true">India (₹)</button>
            <button class="seg-btn" type="button" data-price-region="usd" aria-pressed="false">Global / UAE ($)</button>
          </div>
        </div>

        <div class="ledger-shell">
          <table class="ledger-table">
            <thead>
              <tr>
                <th>#</th>
                <th>Included Deliverable &amp; Milestone</th>
                <th>Normal DIY / Shop Hours</th>
                <th>Standalone Market Cost</th>
              </tr>
            </thead>
            <tbody>
              <tr><td class="mono">01</td><td><strong>Day-3 Competitor Auction, CPC &amp; Learning-Floor Sheet</strong><br><span class="muted" style="font-size:13px;">Exact Search vs. Meta (-35%) budget reality &amp; consolidated campaign architecture.</span></td><td class="mono">20 hrs</td><td class="mono" data-inr="₹45,000" data-usd="$1,200">₹45,000</td></tr>
              <tr><td class="mono">02</td><td><strong>Day-7 Server-Side Attribution &amp; Analytics Repair</strong><br><span class="muted" style="font-size:13px;">Deduplicated Meta CAPI, Google Enhanced Conversions, GA4, and PostHog revenue sync (128 QA checks).</span></td><td class="mono">35 hrs</td><td class="mono" data-inr="₹85,000" data-usd="$2,200">₹85,000</td></tr>
              <tr><td class="mono">03</td><td><strong>Brand Media Vault &amp; Proof Taxonomy</strong><br><span class="muted" style="font-size:13px;">Structured raw screen-capture, customer testimonial, and B-roll library ready for rapid remixing.</span></td><td class="mono">15 hrs</td><td class="mono" data-inr="₹25,000" data-usd="$600">₹25,000</td></tr>
              <tr><td class="mono">04</td><td><strong>Day-21 Dedicated Conversion Lander &amp; CRM Wiring</strong><br><span class="muted" style="font-size:13px;">Message-matched high-converting paid lander built to lift 5% baseline pages toward 15% to 25% signup CVR.</span></td><td class="mono">45 hrs</td><td class="mono" data-inr="₹1,20,000" data-usd="$2,800">₹1,20,000</td></tr>
              <tr><td class="mono">05</td><td><strong>AI SEO Plan, 6 Comparison Pages &amp; Paced Directory Setup</strong><br><span class="muted" style="font-size:13px;">Server-rendered BOFU comparison pages structured for ChatGPT, Perplexity &amp; Google AI Overviews.</span></td><td class="mono">55 hrs</td><td class="mono" data-inr="₹1,40,000" data-usd="$3,200">₹1,40,000</td></tr>
              <tr><td class="mono">06</td><td><strong>Day-30 Wave 1 Paid Creative Suite (25 Live Creatives)</strong><br><span class="muted" style="font-size:13px;">10 kinetic video ads + 15 high-contrast static/carousel ads modeled from our 13,000+ Ad Vault.</span></td><td class="mono">70 hrs</td><td class="mono" data-inr="₹2,25,000" data-usd="$4,800">₹2,25,000</td></tr>
              <tr><td class="mono">07</td><td><strong>Organic Social Architecture, Custom AI Avatars &amp; Kinomat Setup</strong><br><span class="muted" style="font-size:13px;">Trained founder/brand AI avatars and visual editing style setup so organic output never stalls.</span></td><td class="mono">90 hrs</td><td class="mono" data-inr="₹2,60,000" data-usd="$5,900">₹2,60,000</td></tr>
              <tr><td class="mono">08</td><td><strong>Eavesdrop Slack &amp; Sales-Call-to-Video Pipeline</strong><br><span class="muted" style="font-size:13px;">Automated workflow turning daily voice notes and meeting recordings into buyer-language scripts.</span></td><td class="mono">40 hrs</td><td class="mono" data-inr="₹1,30,000" data-usd="$3,000">₹1,30,000</td></tr>
              <tr><td class="mono">09</td><td><strong>Days 31 to 60 Live Paid Media Buying + Wave 2 Creative Winners</strong><br><span class="muted" style="font-size:13px;">30 full days of active campaign management through learning phase plus Wave 2 hook iterations.</span></td><td class="mono">65 hrs</td><td class="mono" data-inr="₹2,10,000" data-usd="$4,200">₹2,10,000</td></tr>
              <tr><td class="mono">10</td><td><strong>Included Bonuses: Pro Ad Vault Access, Day-45 Onboarding Audit &amp; 6 Clips</strong><br><span class="muted" style="font-size:13px;">PostHog signup-to-activation friction review so internal product gaps do not kill ad ROI.</span></td><td class="mono">25 hrs</td><td class="mono" data-inr="₹1,60,000" data-usd="$2,250">₹1,60,000</td></tr>
              <tr class="ledger-total">
                <td colspan="2"><strong>Total Standalone Market Cost (10 Specialist Workstreams)</strong></td>
                <td class="mono">460 hrs</td>
                <td class="mono" data-inr="₹14,00,000" data-usd="$30,150">₹14,00,000</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- GIANT UNMISSABLE 3-CARD VALUE SAVINGS BILLBOARD -->
        <div class="value-billboard">
          <div class="vb-card anchor">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">TOTAL STANDALONE MARKET VALUE</span>
              <div class="vb-num strike" style="margin-top:10px;" data-inr="₹14,00,000" data-usd="$30,150">₹14,00,000</div>
              <p class="muted" style="margin:10px 0 0;font-size:14px;">460 hours if hired piecemeal across tracking engineers, copywriters, video editors, and SEO consultants.</p>
            </div>
            <span class="mono" style="font-size:12px;font-weight:700;color:var(--yan-red);">Takes 4 to 6 months alone</span>
          </div>

          <div class="vb-card hero-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:800;color:#0E0D14;">NEW SAAS BRANDS PAY ONLY</span>
              <div class="vb-num" style="margin-top:10px;color:#0E0D14;" data-inr="₹3,50,000" data-usd="$6,000">₹3,50,000</div>
              <p style="margin:10px 0 0;font-size:14px;color:#1E2430;">Complete 60-day build from scratch + Day-30 Milestone Guarantee (25% off Month 2 if Wave 1 misses Day 30).</p>
            </div>
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;">
              <span class="vb-save-badge" data-inr="YOU SAVE ₹10,50,000 (75%)" data-usd="YOU SAVE $24,150 (80%)">YOU SAVE ₹10,50,000 (75%)</span>
              <button class="text-cta" type="button" data-open-drawer="brief-drawer">Claim slot →</button>
            </div>
          </div>

          <div class="vb-card velvet-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#FFD400;">EXISTING BRANDS (+30H FORENSIC AUDIT)</span>
              <div class="vb-num" style="margin-top:10px;color:#FFFFFF;" data-inr="₹4,25,000" data-usd="$7,500">₹4,25,000</div>
              <p class="muted-dark" style="margin:10px 0 0;font-size:14px;">Includes +30 forensic audit hours untangling historical pixels, GTM debt, and ad-account overlap before rebuilding.</p>
            </div>
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;">
              <span class="vb-save-badge" style="background:rgba(255,255,255,0.14);color:#FFD400;" data-inr="YOU SAVE ₹9,75,000 (70%)" data-usd="YOU SAVE $22,650 (75%)">YOU SAVE ₹9,75,000 (70%)</span>
              <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Book audit →</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MEASURABLE BUSINESS IMPACT SECTION -->
    <section class="band band-mesh-light b-bot">
      <div class="wrap">
        <span class="pill pill-dark">Expected Business Impact</span>
        <h2 class="h-editorial" style="margin-top:14px;">What changes inside your numbers by Day 60<span class="red-sq"></span></h2>
        <div class="vault-stats">
          <div class="v-stat"><div class="v-num" style="color:#5B21B6;">15–25%</div><div class="v-lbl"><strong>Lower Cost Per Qualified Signup</strong> driven by objection-led creatives and dedicated landing-page message match.</div></div>
          <div class="v-stat"><div class="v-num" style="color:#0D8A4E;">99%+</div><div class="v-lbl"><strong>Attribution Signal Accuracy</strong> aligning Meta/Google conversions directly with verified backend and Stripe records.</div></div>
          <div class="v-stat"><div class="v-num">15–25%</div><div class="v-lbl"><strong>Target Paid Lander Signup Rate</strong> lifting tired 4% to 6% homepage traffic onto focused single-action pages.</div></div>
          <div class="v-stat"><div class="v-num">&lt;45m/wk</div><div class="v-lbl"><strong>Founder Time Required</strong> once Slack voice notes and sales calls feed your weekly Eavesdrop video pipeline.</div></div>
        </div>
      </div>
    </section>

    <!-- EXISTING MARTECH SETUP VS RECOMMENDED STACK SECTION (NO RIGID SECRET STACK REVEAL!) -->
    <section class="band band-white b-bot">
      <div class="wrap split-2">
        <div>
          <span class="pill">Martech Compatibility</span>
          <h2 class="h-section" style="margin-top:14px;">Do we work with your existing setup, or require a new one?</h2>
          <p class="muted" style="margin:14px 0 0;font-size:16px;">
            <strong>We work around what your team already uses whenever it holds clean data.</strong> You do not have to rip out a working CRM, billing engine, or analytics workspace just to onboard with our studio.
          </p>
          <p class="muted" style="margin:12px 0 0;font-size:16px;">
            We maintain our own battle-tested internal Martech architecture that we recommend for greenfield SaaS builds. During Week 1, we audit your current tools side by side with you: if everything passes signal QA, we wire straight into your stack; if a legacy plugin or tag setup is leaking conversions, we tell you upfront before Day 3 with a clear reason and migration path.
          </p>
        </div>
        <div style="display:grid;gap:14px;">
          <div class="glass-light" style="padding:22px;background:#FAF9F5;">
            <span class="pill pill-dark" style="font-size:11px;">SCENARIO A · EXISTING SAAS STACK</span>
            <h3 class="h-card" style="margin-top:10px;">Keep your working tools, fix the broken pipes</h3>
            <p class="muted" style="margin:4px 0 0;font-size:14px;">We audit your live event flows, repair server-side webhooks and UTM persistence around your existing setup, and flag only what genuinely hurts attribution.</p>
          </div>
          <div class="glass-light" style="padding:22px;background:linear-gradient(180deg,#FFFDF2 0%,#FFF5C2 100%);border-color:#0E0D14;">
            <span class="pill pill-dark" style="font-size:11px;">SCENARIO B · NEW / GREENFIELD BUILD</span>
            <h3 class="h-card" style="margin-top:10px;">Deploy our recommended lean blueprint</h3>
            <p style="margin:4px 0 0;font-size:14px;color:#1E2430;">Starting fresh? On our kickoff call we walk through our recommended low-bloat Martech blueprint and install it directly inside your own cloud accounts.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- DAY-60 100% OWNERSHIP VAULT -->
    <section class="band band-aurora">
      <div class="wrap">
        <span class="pill">Zero Hostage Infrastructure</span>
        <h2 class="h-section" style="color:#FFFFFF;margin-top:14px;">Six permanent assets living inside your accounts on Day 60<span class="red-sq"></span></h2>
        <div class="own-grid">
          <div class="own-card"><span class="mono" style="font-size:11px;color:#22D38A;">OWNED ASSET 01</span><strong style="font-size:17px;">Server-Side CAPI &amp; Analytics</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">Deduplicated Meta CAPI, Enhanced Conversions, and revenue dashboards inside your cloud.</p></div>
          <div class="own-card"><span class="mono" style="font-size:11px;color:#FFD400;">OWNED ASSET 02</span><strong style="font-size:17px;">High-Converting Paid Lander</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">Dedicated message-matched conversion page wired cleanly to your CRM and onboarding flow.</p></div>
          <div class="own-card"><span class="mono" style="font-size:11px;color:#FFD400;">OWNED ASSET 03</span><strong style="font-size:17px;">25+ Wave 1 &amp; 2 Ad Masters</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">All tested kinetic video ads, high-contrast receipt statics, scripts, and raw editable project files.</p></div>
          <div class="own-card"><span class="mono" style="font-size:11px;color:#22D38A;">OWNED ASSET 04</span><strong style="font-size:17px;">6 AI SEO Comparison Pages</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">Server-rendered BOFU comparison pages and paced directory backlinks winning ChatGPT shortlists.</p></div>
          <div class="own-card"><span class="mono" style="font-size:11px;color:#FF7A8A;">OWNED ASSET 05</span><strong style="font-size:17px;">Custom AI Avatars &amp; Kinomat</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">Trained founder/spokesperson avatars plus your organized footage and B-roll taxonomy.</p></div>
          <div class="own-card"><span class="mono" style="font-size:11px;color:#FFFFFF;">OWNED ASSET 06</span><strong style="font-size:17px;">Eavesdrop Slack-to-Video Pipe</strong><p class="muted-dark" style="margin:0;font-size:13.5px;">Automated workflow turning daily customer calls and Slack voice notes into weekly scripts.</p></div>
        </div>
      </div>
    </section>

    {calc_widget_html(root="..", section_id="foundation-calc", heading="Check your Day-3 ad budget readiness right now")}

    {testimonials_band_html("saas", band_cls="band band-white b-bot")}

    {faq_section_html(
        "60-Day Build FAQ",
        "Everything to know before starting Day 1",
        [
            ("How many hours per week does our founder need to spend on this?", "Under 45 minutes a week after Week 1 kickoff. Our Eavesdrop pipeline pulls real buyer language straight from your existing sales calls and Slack voice notes so you never sit in all-day shoots."),
            ("What happens on Day 61? Are we locked into a monthly contract?", "Zero lock-in. On Day 60 you own the entire operating stack inside your accounts. Teams that want us running ongoing monthly creatives, media, and AI SEO move into our Growth Team; teams that want to run it internally keep everything."),
            ("Why do existing brands pay ₹4.25L ($7,500) instead of ₹3.5L ($6,000)?", "Existing brands carry historical pixel debt, duplicate GTM tags, overlapping audiences, and legacy funnel leaks requiring +30 forensic audit hours in Week 1 before clean data can flow.")
        ],
        band_cls="band band-paper"
    )}
'''

render_page(
    "services/growth-foundation.html",
    "60-Day Growth Foundation",
    "End broken tracking and boring SaaS ads in 60 days. Full 10-deliverable cost breakdown, Martech compatibility, Day-30 Milestone Guarantee, and expected business impact.",
    FOUNDATION_BODY
)


# ==================== 2. STORYTELLING SERVICE: 30-DAY LAUNCH & AMPLIFIER ====================
LAUNCH_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Services</span> / <span>30-Day Launch &amp; Amplifier</span></div>
          <span class="pill">Step 2 · 30-Day High-Velocity Launch &amp; Product Booster</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Turn launch day into a category-wide event<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            One unskippable 45 to 60s hero launch film, 18 performance launch creatives, a high-converting launch lander, and a synchronized 72-hour creator wave engineered to make your entire niche pay attention at once.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Plan My 30-Day Launch →</button>
            <a class="text-cta on-dark" href="#launch-hall-of-fame">Study iconic SaaS launches ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/creators_wave_3d.jpg" alt="3D illustration of four tech and SaaS creators in studio pods simultaneously broadcasting a glowing golden launch film" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- QUESTION-FIRST HOOK + ACTUAL LAUNCH MOMENTUM GRAPH -->
    <section class="band band-white b-bot">
      <div class="wrap split-2">
        <div>
          <span class="pill pill-dark">The 60-Day Prerequisite</span>
          <h2 class="h-section" style="margin-top:14px;">Why wait until your 60-day foundation is fixed before launching?</h2>
          <p class="muted" style="margin:14px 0 0;font-size:15.5px;">
            Because a viral launch film without deduplicated CAPI pixels, message-matched landing pages, and ChatGPT comparison pages loses up to 80% of curious visitors within 72 hours.
          </p>
          <p class="muted" style="margin:10px 0 0;font-size:15.5px;">
            When you spend the first 60 days fixing your tracking and retargeting pipes first, every creator view and launch-day click enters a warm retargeting and search-citation loop that keeps converting weeks after launch day ends.
          </p>
          <div style="display:grid;gap:12px;margin-top:20px;">
            <div style="padding:16px 18px;background:var(--yan-paper);border-radius:14px;border:1px solid rgba(14,13,20,0.08);">
              <strong style="display:block;font-size:14.5px;">Track A · New SaaS Launch Sprint</strong>
              <span class="muted" style="font-size:13.5px;">For brand-new products, major v2 releases, or Product Hunt / regional market debuts.</span>
            </div>
            <div style="padding:16px 18px;background:var(--yan-paper);border-radius:14px;border:1px solid rgba(14,13,20,0.08);">
              <strong style="display:block;font-size:14.5px;">Track B · Existing Product Booster</strong>
              <span class="muted" style="font-size:13.5px;">Already live but growth feels flat? We craft a sharp category-contrast product film and amplify it across vetted creators and paid ads.</span>
            </div>
          </div>
        </div>

        <!-- ACTUAL PIPELINE MOMENTUM GRAPH -->
        <div style="padding:28px;border-radius:24px;background:linear-gradient(155deg,#130F1E 0%,#1F1632 100%);color:#FFFFFF;border:1px solid rgba(255,255,255,0.16);box-shadow:0 24px 56px rgba(15,10,28,0.2);">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
            <span class="mono" style="font-size:11.5px;color:#FFD400;font-weight:700;">QUALIFIED SIGNUP VELOCITY · 90-DAY TRAJECTORY</span>
            <span class="pill pill-glass" style="font-size:10.5px;">Captured Pipeline</span>
          </div>
          <svg viewBox="0 0 480 260" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="90-day signup velocity graph comparing a cold launch spike that collapses by Day 65 against a Foundation-backed launch that holds a 3x higher post-launch signup floor">
            <defs>
              <linearGradient id="launchArea" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#FFD400" stop-opacity="0.42"/>
                <stop offset="100%" stop-color="#A855F7" stop-opacity="0.02"/>
              </linearGradient>
            </defs>
            <!-- Grid lines & Y-axis labels -->
            <line x1="46" y1="215" x2="456" y2="215" stroke="rgba(255,255,255,0.22)" stroke-width="1"/>
            <line x1="46" y1="160" x2="456" y2="160" stroke="rgba(255,255,255,0.09)" stroke-dasharray="4 4"/>
            <line x1="46" y1="105" x2="456" y2="105" stroke="rgba(255,255,255,0.09)" stroke-dasharray="4 4"/>
            <line x1="46" y1="50" x2="456" y2="50" stroke="rgba(255,255,255,0.09)" stroke-dasharray="4 4"/>
            <text x="10" y="218" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#A6A2B8">1x</text>
            <text x="10" y="163" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#A6A2B8">2x</text>
            <text x="10" y="108" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#A6A2B8">3x</text>
            <text x="10" y="53" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#FFD400">5x</text>

            <!-- Cold Launch Without Foundation (Red Dashed: spikes briefly, drops straight back to 1x) -->
            <path d="M 50 202 L 195 202 C 218 200, 232 95, 250 92 C 268 95, 282 198, 312 201 L 452 202" fill="none" stroke="#FF5A6E" stroke-width="2.2" stroke-dasharray="5 5"/>

            <!-- Foundation (Days 1-60) + Day-60 Launch Blitz + Retargeting/SEO Compounding Floor -->
            <path d="M 50 202 C 105 190, 155 168, 205 152 C 228 144, 240 42, 265 36 C 292 32, 315 88, 355 96 C 395 102, 425 92, 452 82 L 452 215 L 50 215 Z" fill="url(#launchArea)"/>
            <path d="M 50 202 C 105 190, 155 168, 205 152 C 228 144, 240 42, 265 36 C 292 32, 315 88, 355 96 C 395 102, 425 92, 452 82" fill="none" stroke="#FFD400" stroke-width="3.8" stroke-linecap="round"/>

            <!-- Milestone Dots -->
            <circle cx="205" cy="152" r="5" fill="#22D38A" stroke="#130F1E" stroke-width="2"/>
            <circle cx="265" cy="36" r="6.5" fill="#FFD400" stroke="#130F1E" stroke-width="2"/>
            <circle cx="452" cy="82" r="5.5" fill="#A855F7" stroke="#FFFFFF" stroke-width="1.5"/>

            <text x="140" y="140" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#22D38A">CAPI + Lander Ready</text>
            <text x="215" y="24" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#FFD400">72H FILM + CREATOR DROP</text>
            <text x="336" y="74" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#E9D5FF">Retargeting + AI SEO Hold</text>

            <!-- X-axis timeline -->
            <text x="50" y="236" font-family="JetBrains Mono, monospace" font-size="10" fill="#C9C5D8">Day 1</text>
            <text x="186" y="236" font-family="JetBrains Mono, monospace" font-size="10" fill="#22D38A">Day 60</text>
            <text x="250" y="236" font-family="JetBrains Mono, monospace" font-size="10" fill="#FFD400">Launch</text>
            <text x="412" y="236" font-family="JetBrains Mono, monospace" font-size="10" fill="#C9C5D8">Day 90</text>
          </svg>
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;font-size:11.5px;margin-top:8px;" class="mono muted-dark">
            <span><span style="color:#FF5A6E;">---</span> Cold launch on leaky funnel (80% traffic lost)</span>
            <span><span style="color:#FFD400;">───</span> Foundation + 30-Day Launch Amplifier</span>
          </div>
        </div>
      </div>
    </section>

    <!-- DETAILED 4-PILLAR LAUNCH EXECUTION & AD PLANNING BREAKDOWN -->
    <section class="band band-mesh-light b-bot" id="launch-execution">
      <div class="wrap">
        <div style="max-width:760px;">
          <span class="pill">Complete 30-Day Execution Architecture</span>
          <h2 class="h-editorial" style="margin-top:14px;">Exactly how we plan your film, ad funnel, and creator blitz<span class="red-sq"></span></h2>
          <p class="muted" style="margin:10px 0 0;font-size:16px;">Every launch combines four synchronized weapons so buyers see your story across creators, feeds, and search in the same 72-hour window.</p>
        </div>

        <div class="bespoke-row" style="margin-top:32px;align-items:stretch;">
          <article class="glass-light" style="padding:28px;">
            <span class="pill pill-dark">Pillar 01 · Hero Film + 3 Hook Cutdowns</span>
            <h3 class="h-sub" style="margin-top:12px;">The 45 to 60s Flagship Launch Film</h3>
            <p class="muted" style="margin:8px 0 14px;font-size:14.5px;">We script a category-defining product story pairing sharp dry wit or visual contrast with 2x Retina live UI proof, delivered as 1 widescreen master (Product Hunt, YouTube, Hero) plus 3 vertical 9:16 paid-social hook variations.</p>
            <div class="mono" style="font-size:12px;color:var(--yan-red);font-weight:700;">80 PRODUCTION HRS · DIRECTED BY SUMIT CHAKRABORTY</div>
          </article>

          <article class="glass-light" style="padding:28px;">
            <span class="pill pill-teal">Pillar 02 · 3-Layer Launch Ad Matrix</span>
            <h3 class="h-sub" style="margin-top:12px;">6 to 8 Video Ads + 10 High-Contrast Statics</h3>
            <p class="muted" style="margin:8px 0 14px;font-size:14.5px;">We do not boost one post and pray. We structure three dedicated ad layers: <strong>Layer 1 Cold Problem Interruption</strong>, <strong>Layer 2 Competitor Switch Receipt Ads</strong>, and <strong>Layer 3 Creator-Viewer Retargeting Closers</strong> driving to a dedicated launch lander.</p>
            <div class="mono" style="font-size:12px;color:#5B21B6;font-weight:700;">70 STRATEGY &amp; AD HRS · LED BY ARUP CHATTERJEE</div>
          </article>

          <article class="glass-light" style="padding:28px;">
            <span class="pill pill-red">Pillar 03 · Zero-Markup Creator Wave</span>
            <h3 class="h-sub" style="margin-top:12px;">Verified 20-Post Medians &amp; Honest Reach Bands</h3>
            <p class="muted" style="margin:8px 0 14px;font-size:14.5px;">We vet B2B SaaS YouTubers, LinkedIn/X operators, and short-form tech creators. Before you approve ₹1 of creator budget, you see each creator's exact pass-through cost, <strong>Conservative Lower Reach Floor</strong>, and <strong>Upper Upside Limit</strong>.</p>
            <div class="mono" style="font-size:12px;color:#0D8A4E;font-weight:700;">0% AGENCY MARKUP ON CREATOR PAYOUTS</div>
          </article>

          <article class="glass-light" style="padding:28px;background:linear-gradient(180deg,#FFFDF2 0%,#FFF5C0 100%);border-color:#0E0D14;">
            <span class="pill pill-dark">Pillar 04 · Day-30 War Room</span>
            <h3 class="h-sub" style="margin-top:12px;">72-Hour Synchronized Drop + 7-Day Live Tuning</h3>
            <p style="margin:8px 0 14px;font-size:14.5px;color:#1E2430;">Hero film, creator posts, email sequence, and retargeting ads go live together on Day 30, followed by 7 days of daily bid shifts, hook swaps, and PostHog signup-cohort monitoring.</p>
            <div class="mono" style="font-size:12px;color:#0E0D14;font-weight:700;">PACKAGE FEE: ₹2.25L (INDIA) · $4,500 (GLOBAL)</div>
          </article>
        </div>

        <h2 class="h-section" style="margin-top:56px;">Your 30-day launch countdown</h2>
        <div class="timeline-grid">
          <div class="t-step"><span class="t-phase">DAYS 1 TO 7</span><h3 class="h-card">Narrative, Ad Matrix &amp; Creators</h3><p class="muted" style="margin:0;font-size:14px;">Lock launch wedge, hero script, 18-ad matrix, and vetted creator shortlist with Conservative Lower and Upper reach bands.</p></div>
          <div class="t-step"><span class="t-phase">DAYS 8 TO 20</span><h3 class="h-card">Film, 18 Ads &amp; Launch Lander</h3><p class="muted" style="margin:0;font-size:14px;">Produce the 45 to 60s hero launch film, 3 social cutdowns, 6 to 8 video ads, 10 statics, and dedicated launch landing page.</p></div>
          <div class="t-step"><span class="t-phase">DAYS 21 TO 29</span><h3 class="h-card">Creator Seeding &amp; Pixel QA</h3><p class="muted" style="margin:0;font-size:14px;">Brief approved creators, pre-build custom retargeting audiences, and verify server CAPI conversion events.</p></div>
          <div class="t-step highlight"><span class="t-phase">DAY 30 + 7 DAYS</span><h3 class="h-card">Synchronized Blitz &amp; Scale</h3><p style="margin:0;font-size:14px;">All channels fire simultaneously on Day 30 with 7 days of live war-room optimization across winning hooks.</p></div>
        </div>

        <!-- GIANT 30-DAY LAUNCH VALUE SAVINGS BILLBOARD -->
        <div class="value-billboard" style="margin-top:44px;">
          <div class="vb-card anchor">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">STANDALONE LAUNCH PRODUCTION VALUE</span>
              <div class="vb-num strike" style="margin-top:10px;" data-inr="₹8,90,000" data-usd="$18,400">₹8,90,000</div>
              <p class="muted" style="margin:10px 0 0;font-size:14px;">225 hours across a 60s launch film, 18 paid ads, dedicated launch lander, creator negotiation, and war-room buying.</p>
            </div>
            <span class="mono" style="font-size:12px;font-weight:700;color:var(--yan-red);">Separate film house + PR agency rates</span>
          </div>

          <div class="vb-card hero-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:800;color:#0E0D14;">YOU PAY ONLY (30-DAY SPRINT)</span>
              <div class="vb-num" style="margin-top:10px;color:#0E0D14;" data-inr="₹2,25,000" data-usd="$4,500">₹2,25,000</div>
              <p style="margin:10px 0 0;font-size:14px;color:#1E2430;">Complete film, 18-ad funnel, creator coordination, and Day-30 launch war room shipped in 30 calendar days.</p>
            </div>
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;">
              <span class="vb-save-badge" data-inr="YOU SAVE ₹6,65,000 (75%)" data-usd="YOU SAVE $13,900 (75%)">YOU SAVE ₹6,65,000 (75%)</span>
              <button class="text-cta" type="button" data-open-drawer="brief-drawer">Reserve launch →</button>
            </div>
          </div>

          <div class="vb-card velvet-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#FFD400;">CREATOR FEE TRANSPARENCY</span>
              <div class="vb-num" style="margin-top:10px;color:#FFFFFF;">0% Markup</div>
              <p class="muted-dark" style="margin:10px 0 0;font-size:14px;">Every shortlisted creator comes with Conservative Lower &amp; Upper 20-post median reach bands and direct pass-through billing.</p>
            </div>
            <span class="vb-save-badge" style="background:rgba(255,255,255,0.14);color:#22D38A;">100% APPROVED BY YOU FIRST</span>
          </div>
        </div>
      </div>
    </section>

    <!-- LAUNCH EXPECTATION VS UNPREPARED REALITY COMIC + FAILED LAUNCH GRAVEYARD METRICS -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill pill-red">Launch Postmortem Data</span>
        <h2 class="h-editorial" style="margin-top:14px;">Why most SaaS launches fizzle out in 48 hours<span class="red-sq"></span></h2>

        <div class="meme-comic-grid">
          <div class="meme-pane bad">
            <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">WHAT HAPPENS WITHOUT AN AMPLIFICATION SYSTEM</span>
            <h3 class="h-card" style="font-size:1.3rem;">"We worked 6 months on v2. Launch post got 19 likes from our own cousins."</h3>
            <p class="muted" style="margin:0;font-size:14.5px;">One Product Hunt post, zero retargeting pixels, a slow 2-minute Loom tutorial with no hook, and 5 creators posting across 5 disconnected weeks. Traffic spikes Tuesday, hits zero Thursday.</p>
          </div>
          <div class="meme-pane good">
            <span class="mono" style="font-size:11px;font-weight:700;color:#0E0D14;">HOW CATEGORY-DEFINING LAUNCHES ENGINEER ATTENTION</span>
            <h3 class="h-card" style="font-size:1.3rem;">"Buyers saw our 45s film from 6 creators, LinkedIn, and Meta in the same 48 hours."</h3>
            <p style="margin:0;font-size:14.5px;color:#1E2430;">One unforgettable 45s hero film, 12+ vetted creators reacting inside the same 72-hour window, and CAPI retargeting capturing every single viewer on a dedicated launch page.</p>
          </div>
        </div>

        <div class="vault-stats" style="margin-top:24px;">
          <div class="v-stat"><div class="v-num" style="color:var(--yan-red);">82%</div><div class="v-lbl"><strong>Launch-Day Traffic Lost Forever</strong> when startups launch without server-side CAPI retargeting pools pre-wired.</div></div>
          <div class="v-stat"><div class="v-num" style="color:var(--yan-red);">74%</div><div class="v-lbl"><strong>Viewers Gone By Second 6</strong> on traditional "Hi, let me show you our dashboard" product walkthroughs.</div></div>
          <div class="v-stat"><div class="v-num" style="color:#5B21B6;">3.4x</div><div class="v-lbl"><strong>Higher Recall &amp; Signup Rate</strong> when creator drops and paid social retargeting hit inside a single 72-hour blitz.</div></div>
          <div class="v-stat"><div class="v-num" style="color:#0D8A4E;">15–25%</div><div class="v-lbl"><strong>Dedicated Launch Lander CVR</strong> compared to 4% to 5% when dumping launch traffic onto a broad homepage.</div></div>
        </div>
      </div>
    </section>

    <!-- BEST WORLDWIDE SAAS LAUNCHES HALL OF FAME GALLERY -->
    <section class="band band-paper b-bot" id="launch-hall-of-fame">
      <div class="wrap">
        <div style="max-width:780px;">
          <span class="pill pill-dark">Global SaaS Launch Hall of Fame</span>
          <h2 class="h-editorial" style="margin-top:14px;">Six iconic SaaS launches worldwide, and what we steal from each<span class="red-sq"></span></h2>
          <p class="muted" style="margin:10px 0 0;font-size:16px;">Great software launches are never accidents. Here are six benchmark rollouts whose mechanics inform every 30-Day Launch &amp; Amplifier we run.</p>
        </div>

        <div class="launch-gallery-grid">
          <article class="launch-shot-card">
            <div class="launch-shot-top">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">AI DEVTOOLS</span><span class="mono" style="font-size:11px;color:#FFD400;">ZERO-FRICTION PROOF</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">Cursor · Multi-File AI Drops</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> 25-second raw speed clips proving 1-click VS Code migration + real codebase edits, amplified simultaneously by respected developer creators.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Kill switching fear in Frame 2</div>
            </div>
          </article>

          <article class="launch-shot-card">
            <div class="launch-shot-top" style="background:linear-gradient(145deg,#1E112A 0%,#33183E 100%);">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">PRODUCTIVITY</span><span class="mono" style="font-size:11px;color:#FFD400;">KINETIC FILM CRAFT</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">Raycast · Tactile Speed Anthems</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> Percussive keyboard foley, razor-sharp 60fps UI choreography, and sub-45-second films people rewatched just for the editing rhythm.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Sound design carries 50% of retention</div>
            </div>
          </article>

          <article class="launch-shot-card">
            <div class="launch-shot-top" style="background:linear-gradient(145deg,#12101E 0%,#211C34 100%);">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">B2B CRM</span><span class="mono" style="font-size:11px;color:#22D38A;">DESIGN AUTHORITY</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">Attio · Next-Gen CRM Rollout</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> Contrasted clunky 2010 legacy CRMs against industrial-grade interface motion so buyers equated visual taste directly with engineering superiority.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Out-design the category incumbent</div>
            </div>
          </article>

          <article class="launch-shot-card">
            <div class="launch-shot-top" style="background:linear-gradient(145deg,#19122B 0%,#2B1A38 100%);">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">INDIA → US PLG</span><span class="mono" style="font-size:11px;color:#FFD400;">UNGATED SANDBOX</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">Storylane · 2-Min Tour Drops</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> Instead of gating launch traffic behind SDR forms, every launch visitor clicked straight into an interactive guided product flow in 5 seconds.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Let launch clicks touch the product</div>
            </div>
          </article>

          <article class="launch-shot-card">
            <div class="launch-shot-top" style="background:linear-gradient(145deg,#151122 0%,#281B3D 100%);">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">WEB DESIGN</span><span class="mono" style="font-size:11px;color:#22D38A;">72H CREATOR BLITZ</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">Framer · Creator Wave Releases</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> Rallied dozens of niche creators to showcase real builds during the exact same release week, dominating every buyer feed simultaneously.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Compress creators into one 72h wave</div>
            </div>
          </article>

          <article class="launch-shot-card">
            <div class="launch-shot-top" style="background:linear-gradient(145deg,#1A1020 0%,#311528 100%);">
              <div style="display:flex;justify-content:space-between;align-items:center;"><span class="pill" style="font-size:10.5px;">PRODUCT ANALYTICS</span><span class="mono" style="font-size:11px;color:#FFD400;">DRY COMEDY + DOCS</span></div>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:12px;">PostHog · Anti-Enterprise Drops</h3>
            </div>
            <div class="launch-shot-body">
              <p class="muted" style="margin:0;font-size:14px;"><strong>Why it exploded:</strong> Used self-aware developer humor, transparent pricing sliders, and brutally honest competitor tables that engineers actually enjoyed sharing.</p>
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Rule applied: Personality beats corporate jargon</div>
            </div>
          </article>
        </div>
      </div>
    </section>

    {testimonials_band_html("saas", band_cls="band band-white b-bot")}

    {faq_section_html(
        "30-Day Launch FAQ",
        "Creator reach bands, ad budgets & prerequisites",
        [
            ("Can we book the 30-Day Launch without the 60-Day Foundation?", "Only if your server-side Meta CAPI, PostHog/GA4 attribution, and conversion landing pages pass our technical readiness check. Launching a big film and creator wave onto a leaky funnel wastes up to 80% of buyer curiosity."),
            ("How do you calculate Conservative Lower vs. Upper creator reach?", "We pull every shortlisted creator's last 20 non-pinned organic posts, use their verified median view count as your Conservative Lower Reach floor, and model realistic upside (±10% to 15% normal variance stated upfront) before you approve any creator fee.")
        ],
        band_cls="band band-paper"
    )}
'''

render_page(
    "services/launch-amplifier.html",
    "30-Day Launch & Amplifier",
    "Turn launch day into a category-wide event with a 45-60s hero launch film, 3-layer paid ad matrix, and coordinated creator wave with verified reach bands.",
    LAUNCH_BODY
)


# ==================== 3. DETAILED SERVICE: GROWTH TEAM ====================
TEAM_SRV_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Services</span> / <span>Growth Team</span></div>
          <span class="pill">Step 3 · Dedicated 4-Role Monthly Pod · 3-Month Minimum</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Your full creative &amp; growth team, ready Monday<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Hiring a senior creative director, performance editor, paid-media buyer, and account manager in-house costs ₹6.25L+ ($13k+) every month and takes 5 months to recruit. Plug in our complete 4-seat Growth Team with crystal-clear monthly deliverables.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Book Growth Team Call →</button>
            <a class="text-cta on-dark" href="#what-you-pay-for">See monthly deliverables ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/growth_pod_3d.jpg" alt="3D illustration of our four-specialist Growth Team collaborating around holographic ad storyboards, vertical video timelines, auction sliders, and a green SLA shield" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- 4-ROLE TEAM ROSTER -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill">Who Is Assigned To Your Account</span>
        <h2 class="h-editorial" style="margin-top:14px;">Four specialist seats working as one unit<span class="red-sq"></span></h2>

        <div class="vault-stats" style="margin-top:28px;">
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SEAT 01</div><h3 class="h-card" style="margin-top:8px;">Creative Director</h3><p class="muted" style="margin:0;font-size:13.5px;">Owns positioning wedges, monthly ad scripts, competitor hook teardowns, and final creative taste.</p></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SEAT 02</div><h3 class="h-card" style="margin-top:8px;">Performance Editor</h3><p class="muted" style="margin:0;font-size:13.5px;">Ships 15 to 30 video ads, raw founder/UGC edits, AI avatar Reels, and 30 to 50 static variations monthly.</p></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SEAT 03</div><h3 class="h-card" style="margin-top:8px;">Paid Media &amp; AI SEO Lead</h3><p class="muted" style="margin:0;font-size:13.5px;">Manages Meta, Google Search, YouTube budgets, weekly bid shifts, and 4 to 6 BOFU ChatGPT comparison pages.</p></div>
          <div class="v-stat"><div class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">SEAT 04</div><h3 class="h-card" style="margin-top:8px;">Account Manager</h3><p class="muted" style="margin:0;font-size:13.5px;">Shared Slack channel, weekly PostHog + Stripe revenue digests, 24h standard SLA and 6h emergency outage SLA.</p></div>
        </div>

        <!-- FULL CLARITY DELIVERABLE LEDGER: EXACTLY WHAT THEY ARE PAYING FOR -->
        <div id="what-you-pay-for" style="margin-top:64px;">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:24px;">
            <div>
              <span class="pill pill-dark">100% Scope Clarity</span>
              <h2 class="h-section" style="margin-top:12px;">Exactly what you are paying for every month<span class="red-sq"></span></h2>
            </div>
            <div class="seg-switch" role="group" aria-label="Growth Team currency">
              <button class="seg-btn" type="button" data-price-region="inr" aria-pressed="true">India (₹)</button>
              <button class="seg-btn" type="button" data-price-region="usd" aria-pressed="false">Global / UAE ($)</button>
            </div>
          </div>

          <div class="ledger-shell">
            <table class="ledger-table">
              <thead>
                <tr>
                  <th>Monthly Deliverable</th>
                  <th>Hiring 4 Seniors In-House</th>
                  <th>Core Growth Team</th>
                  <th>Scale Growth Team</th>
                  <th>App-Only Hybrid</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Monthly Investment</strong></td>
                  <td class="mono" style="color:var(--yan-red);" data-inr="₹6.25L+ / mo" data-usd="$13,200+ / mo">₹6.25L+ / mo</td>
                  <td class="mono"><strong><span data-inr="₹2.25L / mo" data-usd="$4,000 / mo">₹2.25L / mo</span></strong><br><span class="muted" style="font-size:11.5px;">0% revenue share</span></td>
                  <td class="mono"><strong><span data-inr="₹3.5L / mo" data-usd="$6,500 / mo">₹3.5L / mo</span></strong><br><span class="muted" style="font-size:11.5px;">0% revenue share</span></td>
                  <td class="mono"><strong><span data-inr="₹1.5L / mo + 3–4%" data-usd="$2,500 / mo + 3–4%">₹1.5L / mo + 3–4%</span></strong><br><span class="muted" style="font-size:11.5px;">of verified new sales</span></td>
                </tr>
                <tr>
                  <td><strong>Performance Video Creatives</strong><br><span class="muted" style="font-size:12.5px;">Scripted ads, Kinomat UI demos, UGC &amp; AI avatar Reels</span></td>
                  <td>Slow 5-month ramp</td>
                  <td><strong>15 videos / month</strong></td>
                  <td><strong>30 videos / month</strong></td>
                  <td><strong>15 to 25 videos / month</strong></td>
                </tr>
                <tr>
                  <td><strong>Static &amp; Carousel Ad Variations</strong><br><span class="muted" style="font-size:12.5px;">Receipt statics, comparison cards &amp; retargeting hooks</span></td>
                  <td>Requires separate designer</td>
                  <td><strong>30 statics / month</strong></td>
                  <td><strong>50 statics / month</strong></td>
                  <td><strong>30+ statics / month</strong></td>
                </tr>
                <tr>
                  <td><strong>Active Paid Media Management</strong><br><span class="muted" style="font-size:12.5px;">Daily pacing, creative testing &amp; CAPI signal monitoring</span></td>
                  <td>Separate media buyer salary</td>
                  <td><strong>Meta + Google Search &amp; YT</strong></td>
                  <td><strong>Meta + Google + YT + LinkedIn</strong></td>
                  <td><strong>Meta + Google Search &amp; YT</strong></td>
                </tr>
                <tr>
                  <td><strong>Compounding AI SEO &amp; Citations</strong><br><span class="muted" style="font-size:12.5px;">Bottom-of-funnel comparison pages for ChatGPT &amp; Google</span></td>
                  <td>Extra content writer cost</td>
                  <td><strong>4 BOFU pages / month</strong></td>
                  <td><strong>6 BOFU pages + Creator Seeding</strong></td>
                  <td><strong>4 BOFU pages / month</strong></td>
                </tr>
                <tr>
                  <td><strong>Dedicated Response &amp; Outage SLA</strong></td>
                  <td>Single-employee leave risk</td>
                  <td><strong>24h standard · 6h outage</strong></td>
                  <td><strong>24h standard · 6h outage</strong></td>
                  <td><strong>24h standard · 6h outage</strong></td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- GIANT MONTHLY GROWTH TEAM SAVINGS BILLBOARD -->
          <div class="value-billboard">
            <div class="vb-card anchor">
              <div>
                <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">4-SEAT IN-HOUSE MONTHLY PAYROLL</span>
                <div class="vb-num strike" style="margin-top:10px;" data-inr="₹6,25,000/mo" data-usd="$13,200/mo">₹6,25,000/mo</div>
                <p class="muted" style="margin:10px 0 0;font-size:14px;">Full-time Creative Director + Performance Editor + Media Buyer + Account Manager, plus 5 months of recruiting lag.</p>
              </div>
              <span class="mono" style="font-size:12px;font-weight:700;color:var(--yan-red);">₹75L+ / $158k+ annual payroll burn</span>
            </div>

            <div class="vb-card hero-deal">
              <div>
                <span class="mono" style="font-size:11.5px;font-weight:800;color:#0E0D14;">CORE GROWTH TEAM</span>
                <div class="vb-num" style="margin-top:10px;color:#0E0D14;" data-inr="₹2,25,000/mo" data-usd="$4,000/mo">₹2,25,000/mo</div>
                <p style="margin:10px 0 0;font-size:14px;color:#1E2430;">15 videos + 30 statics + Meta/Google buying + 4 BOFU AI SEO pages monthly with 24h / 6h SLA and 0% revenue share.</p>
              </div>
              <span class="vb-save-badge" data-inr="SAVE ₹4,00,000 EVERY MONTH" data-usd="SAVE $9,200 EVERY MONTH">SAVE ₹4,00,000 EVERY MONTH</span>
            </div>

            <div class="vb-card velvet-deal">
              <div>
                <span class="mono" style="font-size:11.5px;font-weight:700;color:#FFD400;">12-MONTH RUNWAY SAVED</span>
                <div class="vb-num" style="margin-top:10px;color:#FFFFFF;" data-inr="₹48,00,000/yr" data-usd="$110,400/yr">₹48,00,000/yr</div>
                <p class="muted-dark" style="margin:10px 0 0;font-size:14px;">Reinvest saved payroll directly into live Meta and Google ad auctions where it compounds customer acquisition.</p>
              </div>
              <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Book Growth Team call →</button>
            </div>
          </div>
        </div>

        <!-- INTERACTIVE MONTH-2 RETAINER ROULETTE MEME SWITCHER -->
        <div class="meme-stage" data-meme-group style="margin-top:42px;">
          <span class="pill pill-dark">Month-2 Retainer Reality Check</span>
          <h3 class="h-sub" style="margin-top:10px;">Toggle between a typical retainer shop and our Growth Team</h3>
          <div class="meme-tabs" role="tablist">
            <button class="meme-tab" type="button" data-meme-tab="old-retainer" aria-selected="true">Month 2 at a Typical Marketing Shop</button>
            <button class="meme-tab" type="button" data-meme-tab="our-pod" aria-selected="false">Month 2 With You Are Noticed Growth Team</button>
          </div>
          <div class="meme-panel" data-meme-panel="old-retainer">
            <div style="font-size:42px;text-align:center;">🫠</div>
            <div>
              <span class="mono" style="font-size:11px;color:#FF7A8A;">THE CLASSIC BAIT-AND-SWITCH</span>
              <h4 class="h-card" style="color:#FFFFFF;font-size:1.28rem;margin-top:4px;">"Sorry for the delay! Our new junior coordinator is still reading your onboarding doc..."</h4>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14px;">The senior partner from the pitch call vanished, you got 4 Canva templates with stock handshakes, and nobody checked whether trials converted in Stripe.</p>
            </div>
          </div>
          <div class="meme-panel" data-meme-panel="our-pod" hidden style="background:linear-gradient(145deg,#130F1E 0%,#24183A 100%);border:1.5px solid #FFD400;">
            <div style="font-size:42px;text-align:center;">⚡</div>
            <div>
              <span class="mono" style="font-size:11px;color:#22D38A;">FOUNDER-LED 4-SEAT MACHINE</span>
              <h4 class="h-card" style="color:#FFFFFF;font-size:1.28rem;margin-top:4px;">"15 new objection-first videos live, 3 losing hooks killed in 72h, 4 ChatGPT pages indexed."</h4>
              <p class="muted-dark" style="margin:4px 0 0;font-size:14px;">Weekly Slack voice notes turn into fresh creative batches automatically while weekly reports tie every dollar spent straight to PostHog &amp; Stripe cohorts.</p>
            </div>
          </div>
        </div>

        <!-- INTERACTIVE 4-GATE HYBRID ELIGIBILITY CHECKER -->
        <div class="glass-light" style="margin-top:42px;padding:30px;background:var(--yan-paper);">
          <span class="pill pill-red">Application Only · 4 Qualification Gates</span>
          <h3 class="h-sub" style="margin-top:10px;">Check if you qualify for the Performance Hybrid (₹1.5L / $2.5k + 3% to 4% Sales)</h3>
          <p class="muted" style="margin:6px 0 18px;font-size:14.5px;">Tick every requirement your SaaS meets today:</p>
          <div style="display:grid;gap:10px;">
            <label style="display:flex;gap:10px;align-items:center;font-size:14.5px;cursor:pointer;"><input type="checkbox" data-hybrid-gate> 1. Operating continuously for 1+ full year with verified revenue history.</label>
            <label style="display:flex;gap:10px;align-items:center;font-size:14.5px;cursor:pointer;"><input type="checkbox" data-hybrid-gate> 2. At least 300 active paying users (if priced under $50/mo) OR 100 active paying users (if $50+/mo).</label>
            <label style="display:flex;gap:10px;align-items:center;font-size:14.5px;cursor:pointer;"><input type="checkbox" data-hybrid-gate> 3. Ready for our internal product onboarding, tracking and SEO health review.</label>
            <label style="display:flex;gap:10px;align-items:center;font-size:14.5px;cursor:pointer;"><input type="checkbox" data-hybrid-gate> 4. Committed to funding the honest auction media spend floor for your category.</label>
          </div>
          <div id="hybrid-gate-result" style="margin-top:16px;padding:14px 16px;border-radius:12px;border:1px solid rgba(8,8,8,0.12);font-size:14px;font-weight:700;"></div>
        </div>

        <!-- 4-WEEK MONTHLY OPERATING CADENCE -->
        <h2 class="h-section" style="margin-top:58px;">How every 30-day sprint runs on your account</h2>
        <div class="timeline-grid">
          <div class="t-step"><span class="t-phase">WEEK 01</span><h3 class="h-card">Hook Mining &amp; Media Pacing</h3><p class="muted" style="margin:0;font-size:14px;">Extract fresh objections from customer calls, script Batch 1 videos/statics, and rebalance Meta &amp; Google Search budgets.</p></div>
          <div class="t-step highlight"><span class="t-phase">WEEK 02</span><h3 class="h-card">Creative Batch 1 + BOFU SEO</h3><p style="margin:0;font-size:14px;">Launch first wave of new video and static creatives plus publish 2 server-rendered ChatGPT comparison pages.</p></div>
          <div class="t-step"><span class="t-phase">WEEK 03</span><h3 class="h-card">Winner Cutdowns &amp; Batch 2</h3><p class="muted" style="margin:0;font-size:14px;">Kill underperforming hooks inside 72 hours, ship 3 hook variations on winning angles, and ship remaining BOFU pages.</p></div>
          <div class="t-step"><span class="t-phase">WEEK 04</span><h3 class="h-card">Cohort Readout &amp; Next Sprint</h3><p class="muted" style="margin:0;font-size:14px;">PostHog + Stripe verified cost-per-signup and activation review, locking next month's creative thesis.</p></div>
        </div>
      </div>
    </section>

    {testimonials_band_html("saas", band_cls="band band-paper b-bot")}

    {faq_section_html(
        "Growth Team FAQ",
        "SLAs, revisions & hybrid performance terms",
        [
            ("What is covered by the 24-hour standard SLA and 6-hour outage SLA?", "Every Slack message, creative edit request, or campaign question gets an actionable response and turnaround plan inside 24 hours on business days. Broken tracking pixels, CAPI drops, disapproved hero ads, or landing-page outages trigger our 6-hour emergency fix SLA."),
            ("What if our team also shoots raw founder or customer UGC clips?", "Send them straight into your shared Slack folder. Your dedicated Performance Editor cuts, captions, scores, and ships them alongside our AI avatar and Kinomat productions at no extra editing fee.")
        ],
        band_cls="band band-white"
    )}
'''

render_page(
    "services/growth-team.html",
    "Growth Team",
    "Your 4-role monthly SaaS creative, paid media, and AI SEO team with full line-by-line scope clarity across Fixed Core, Fixed Scale, and Performance Hybrid.",
    TEAM_SRV_BODY
)


# ==================== 4. NEXT-LEVEL SERVICE: FLAGSHIP AD FILMS ====================
FILMS_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Services</span> / <span>Flagship Ad Films</span></div>
          <span class="pill">Commercial-Grade Cinema · Zero Physical Shoots</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Award-caliber brand films without a ₹25L shoot<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Impossible camera moves, sharp dry comedy, tactile world-building, and theatrical foley sound design delivered in 14 to 21 days. Directed by human filmmakers using virtual AI soundstages and frame-by-frame compositing.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Request 3 Film Treatments &amp; Estimate →</button>
            <a class="text-cta on-dark" href="#film-archetypes">Explore 4 commercial styles ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/flagship_film_shoot_3d.jpg" alt="3D commercial film director in a black and gold chair holding a glowing framing viewfinder while a robotic cinema crane films a holographic skyscraper set" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- WHAT YOU GET IN EVERY FLAGSHIP FILM PACKAGE -->
    <section class="band band-mesh-light b-bot">
      <div class="wrap">
        <div style="max-width:760px;">
          <span class="pill pill-dark">Complete Commercial Deliverables</span>
          <h2 class="h-editorial" style="margin-top:14px;">Everything delivered inside one Flagship Film commission<span class="red-sq"></span></h2>
        </div>

        <div class="character-grid" style="margin-top:32px;">
          <article class="glass-light" style="padding:26px;">
            <span class="pill" style="font-size:11px;">01 · CREATIVE DIRECTION</span>
            <h3 class="h-card" style="margin-top:12px;font-size:1.25rem;">3 Original Script Treatments &amp; Animatic</h3>
            <p class="muted" style="margin:6px 0 0;font-size:14.5px;">Before a single final shot renders, you choose from three distinct creative scripts and approve a locked frame-by-frame storyboard animatic.</p>
          </article>
          <article class="glass-light" style="padding:26px;">
            <span class="pill pill-teal" style="font-size:11px;">02 · MULTI-FORMAT MASTERS</span>
            <h3 class="h-card" style="margin-top:12px;font-size:1.25rem;">4K 16:9 Master + Three 9:16 Hook Cuts</h3>
            <p class="muted" style="margin:6px 0 0;font-size:14.5px;">One theatrical widescreen film for your Homepage, YouTube, and launch keynote, plus three thumb-stop vertical cutdowns engineered for Meta &amp; LinkedIn paid scale.</p>
          </article>
          <article class="glass-light" style="padding:26px;">
            <span class="pill pill-dark" style="font-size:11px;">03 · ESTIMATE &amp; RIGHTS PROTECTION</span>
            <h3 class="h-card" style="margin-top:12px;font-size:1.25rem;">Locked ±10–15% Estimate &amp; Global Rights</h3>
            <p class="muted" style="margin:6px 0 0;font-size:14.5px;">Custom scoped to your shot count with an upfront estimate band that never balloons unexpectedly, including full global commercial broadcast rights.</p>
          </article>
        </div>

        <div class="ledger-shell" style="margin-top:42px;">
          <table class="ledger-table">
            <thead>
              <tr><th>Dimension</th><th>Traditional Mumbai / Dubai Live Shoot</th><th>You Are Noticed Flagship Ad Film</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>Production Timeline</strong></td><td>60 to 90 days (casting, sets, permits, weather)</td><td><strong>14 to 21 days from approved script</strong></td></tr>
              <tr><td><strong>Visual Scope</strong></td><td>Limited by physical studio &amp; location budgets</td><td><strong>Zero physical limits: surreal comedy, macro worlds &amp; crane shots</strong></td></tr>
              <tr><td><strong>Product UI Accuracy</strong></td><td>Glare or fake green-screen monitor replacements</td><td><strong>Crisp 2x Retina real product UI composited frame by frame</strong></td></tr>
              <tr><td><strong>Budget Predictability</strong></td><td>₹15L to ₹40L+ with frequent shoot-day overruns</td><td><strong>Upfront custom estimate locked strictly within ±10% to 15%</strong></td></tr>
            </tbody>
          </table>
        </div>

        <!-- RAW AI SLOP VS DIRECTED CINEMA COMIC CONTRAST -->
        <div class="meme-comic-grid" style="margin-top:34px;">
          <div class="meme-pane bad">
            <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">WHAT "CHEAP AI VIDEO" LOOKS LIKE</span>
            <h3 class="h-card" style="font-size:1.25rem;">6-fingered avatars, melting laptops &amp; robotic voiceovers</h3>
            <p class="muted" style="margin:0;font-size:14px;">Buyers spot raw prompt-dumped AI slop in 0.5 seconds and immediately assume your software is equally low-effort.</p>
          </div>
          <div class="meme-pane good">
            <span class="mono" style="font-size:11px;font-weight:700;color:#0E0D14;">OUR DIRECTED COMMERCIAL CRAFT</span>
            <h3 class="h-card" style="font-size:1.25rem;">Human comedy script + virtual soundstage + real 2x Retina UI</h3>
            <p style="margin:0;font-size:14px;color:#1E2430;">Every broken frame is rejected or hand-repaired by Sumit's editing desk, composited with real product screens and custom foley sound.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-obsidian" id="film-archetypes">
      <div class="wrap">
        <span class="pill">Four Signature Commercial Directions</span>
        <h2 class="h-section" style="color:#FFFFFF;margin-top:14px;">Commercial formats built to get forwarded in Slack<span class="red-sq"></span></h2>

        <div class="work-rail" style="margin-top:32px;">
          <article class="work-card" data-work-id="w4" tabindex="0" role="button">
            <div class="work-visual" style="background:#1A132B;"><img class="work-bg-img" src="../assets/img/founders_fighting_3d.jpg" alt="Expressive 3D comedy scene" width="640" height="360">
              <span class="work-badge">01 · Dry Comedy</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;">The Monday Workday Absurdity</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Best For: B2B SaaS Category Entry</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Turns the ridiculous spreadsheet or broken-tool chaos your buyers endure into a 45s commercial teams share organically.</p></div>
          </article>

          <article class="work-card" data-work-id="w4" tabindex="0" role="button">
            <div class="work-visual" style="background:#26101E;"><img class="work-bg-img" src="../assets/img/lab_burglar_v3.jpg" alt="Challenger heist visual" width="640" height="360">
              <span class="work-badge" style="background:#080808;color:#FFD400;">02 · Challenger Contrast</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;">The Bloated Dinosaur Takedown</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Best For: Stealing Incumbent Share</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Contrasts slow, 14-tab legacy enterprise software against your clean modern workflow in one unforgettable visual metaphor.</p></div>
          </article>

          <article class="work-card" data-work-id="w4" tabindex="0" role="button">
            <div class="work-visual" style="background:#161126;"><img class="work-bg-img" src="../assets/img/flagship_film_shoot_3d.jpg" alt="Cinema soundstage world-building" width="640" height="360">
              <span class="work-badge">03 · Tactile Cinema</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;">Impossible World-Building</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Best For: AI, Cloud &amp; Security SaaS</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Makes invisible API, data, or security infrastructure feel physical, cinematic, and immediately intuitive.</p></div>
          </article>

          <article class="work-card" data-work-id="w2" tabindex="0" role="button">
            <div class="work-visual" style="background:#1A1528;"><img class="work-bg-img" src="../assets/img/eavesdrop_engine_plate.jpg" alt="Kinetic product rhythm plate" width="640" height="360">
              <span class="work-badge">04 · Kinetic Launch</span>
              <div class="work-frame"><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;">High-Tempo Product Anthem</div></div>
            </div>
            <div class="work-info"><div class="work-metric">Best For: Product Hunt &amp; Major v2</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Percussive sound design, bold Bricolage kinetic typography, and razor-sharp product choreography.</p></div>
          </article>
        </div>

        <div class="glass-dark" style="margin-top:42px;padding:34px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px;">
          <div style="max-width:650px;">
            <strong style="font-size:21px;display:block;color:#FFFFFF;">Have a launch or flagship campaign coming up?</strong>
            <p class="muted-dark" style="margin:6px 0 0;font-size:15px;">Share your product URL and target launch date. Sumit and Arup will come back with treatment direction and a clear upfront estimate band.</p>
          </div>
          <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Pitch Us Your Film Brief →</button>
        </div>
      </div>
    </section>

    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill pill-dark">14-To-21 Day Production Pipeline</span>
        <h2 class="h-section" style="margin-top:14px;">From blank brief to 4K master in three weeks<span class="red-sq"></span></h2>
        <div class="timeline-grid">
          <div class="t-step"><span class="t-phase">DAYS 1 TO 4</span><h3 class="h-card">3 Treatments &amp; Estimate</h3><p class="muted" style="margin:0;font-size:14px;">Three distinct commercial scripts with locked shot counts and an upfront ±10% to 15% estimate band.</p></div>
          <div class="t-step"><span class="t-phase">DAYS 5 TO 9</span><h3 class="h-card">Storyboard &amp; Look Dev</h3><p class="muted" style="margin:0;font-size:14px;">Every camera move, character design, lighting palette, and voice track approved in animatic form.</p></div>
          <div class="t-step highlight"><span class="t-phase">DAYS 10 TO 16</span><h3 class="h-card">Virtual Shoot &amp; UI Composite</h3><p style="margin:0;font-size:14px;">Directed AI cinematography blended frame by frame with real 2x Retina product screens and zero uncanny artifacts.</p></div>
          <div class="t-step"><span class="t-phase">DAYS 17 TO 21</span><h3 class="h-card">Foley, Grade &amp; 4 Masters</h3><p class="muted" style="margin:0;font-size:14px;">Bespoke sound score, color grade, 16:9 commercial master, and three 9:16 paid-social hook cutdowns.</p></div>
        </div>
      </div>
    </section>

    {testimonials_band_html("saas", band_cls="band band-paper b-bot")}

    {faq_section_html(
        "Flagship Ad Films FAQ",
        "Commercial rights, realism & estimate bands",
        [
            ("Will the film look obviously AI-generated?", "No. Generic AI videos fail because people dump raw model outputs onto timelines. We treat AI strictly as a virtual soundstage, then composite real product interfaces, custom typography, human editorial pacing, and theatrical foley sound design."),
            ("Do we get full global paid-ad and broadcast rights?", "Yes. Upon final delivery, you own full worldwide commercial usage rights across your website, YouTube, Meta, LinkedIn, events, and paid ad campaigns.")
        ],
        band_cls="band band-white"
    )}
'''

render_page(
    "services/ai-ad-films.html",
    "Flagship Ad Films",
    "Award-caliber commercial ad films crafted with directed virtual soundstages and human frame-by-frame finishing in 14 to 21 days. Zero physical shoots.",
    FILMS_BODY
)


# ==================== 5. DEEP SERVICE: AGENCY PARTNER PROGRAM ====================
PARTNER_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Services</span> / <span>Agency Partner Program</span></div>
          <span class="pill">White-Label SaaS Creative Pod · Built Strictly For Agencies</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Your invisible senior SaaS creative department<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Keep 100% ownership of your client relationships, media retainers, and strategy. Plug our senior creative pod silently behind your Slack and ship 10 B2B SaaS videos + 25 high-contrast statics every month on a strict 48-hour SLA.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Apply as Agency Partner →</button>
            <a class="text-cta on-dark" href="#partner-margin-sim">Calculate your agency margin ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/persona_agency_3d.jpg" alt="3D agency commander orchestrating three creative specialists around holographic client ad storyboards" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- WHY PARTNER WITH US: 4 UNFAIR AGENCY ADVANTAGES -->
    <section class="band band-mesh-light b-bot">
      <div class="wrap">
        <div style="max-width:760px;">
          <span class="pill pill-dark">Why Agencies Partner With Us</span>
          <h2 class="h-editorial" style="margin-top:14px;">Four unfair advantages your agency unlocks on Day 1<span class="red-sq"></span></h2>
          <p class="muted" style="margin:10px 0 0;font-size:16px;">Most agencies lose SaaS accounts not because media buying failed, but because creative output stalled in Month 2. We turn creative velocity into your moat.</p>
        </div>

        <div class="bespoke-row" style="margin-top:32px;align-items:stretch;">
          <article class="glass-light" style="padding:28px;">
            <span class="pill">Advantage 01 · Pitch &amp; Win Higher Retainers</span>
            <h3 class="h-sub" style="margin-top:12px;">Backed by 13,000+ Real SaaS &amp; Meta Ad Breakdowns</h3>
            <p class="muted" style="margin:8px 0 0;font-size:14.5px;">Walk into prospective SaaS pitches armed with real B2B creative hooks, receipt statics, and interactive product-tour videos general freelance editors simply do not know how to script.</p>
          </article>
          <article class="glass-light" style="padding:28px;">
            <span class="pill pill-teal">Advantage 02 · Protect Operating Margin</span>
            <h3 class="h-sub" style="margin-top:12px;">Save 60%+ vs. Recruiting 2 Senior In-House Editors</h3>
            <p class="muted" style="margin:8px 0 0;font-size:14.5px;">For <strong>₹1.1L/mo (India) or $2,000/mo (Global)</strong>, cover up to 3 active client accounts immediately without 90-day hiring delays, software overhead, or bench risk.</p>
          </article>
          <article class="glass-light" style="padding:28px;background:linear-gradient(180deg,#FFFDF2 0%,#FFF5C0 100%);border-color:#0E0D14;">
            <span class="pill pill-dark">Advantage 03 · Pure Upsell Profit</span>
            <h3 class="h-sub" style="margin-top:12px;">20% Wholesale Partner Margin on Flagship Ad Films</h3>
            <p style="margin:8px 0 0;font-size:14.5px;color:#1E2430;">Whenever your client wants a big commercial launch film, you earn 20% pure wholesale margin (₹35k to ₹70k / $1k to $2k profit per film) while our studio handles 100% of production.</p>
          </article>
          <article class="glass-light" style="padding:28px;">
            <span class="pill pill-red">Advantage 04 · Ironclad Trust</span>
            <h3 class="h-sub" style="margin-top:12px;">Signed White-Label NDA &amp; Zero Client Poaching</h3>
            <p class="muted" style="margin:8px 0 0;font-size:14.5px;">We never offer standalone media buying against you, never contact your clients directly, and deliver 100% unbranded master files ready for your account managers to present.</p>
          </article>
        </div>

        <!-- EXACT DELIVERABLES BOX -->
        <div class="ledger-shell" style="margin-top:44px;">
          <h3 class="h-sub" style="margin-bottom:14px;">Exact Monthly Pod Deliverables (₹1.1L/mo · $2,000/mo)</h3>
          <table class="ledger-table">
            <thead>
              <tr><th>Included Item</th><th>Monthly Allocation</th><th>How It Works For Your Team</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>B2B SaaS Performance Video Ads</strong></td><td class="mono"><strong>10 Videos / mo</strong></td><td>Scripted hooks, 2x Retina UI captures, kinetic captions &amp; sound mix in 9:16 + 1:1/16:9.</td></tr>
              <tr><td><strong>High-Contrast Static &amp; Carousel Ads</strong></td><td class="mono"><strong>25 Statics / mo</strong></td><td>Receipt cards, before/after splits, and comparison carousels ready for Meta &amp; LinkedIn.</td></tr>
              <tr><td><strong>Multi-Client Workspace Flexibility</strong></td><td class="mono"><strong>Up to 3 Client Brands</strong></td><td>Shift volume freely between launching and steady accounts every month.</td></tr>
              <tr><td><strong>Turnaround &amp; Communication</strong></td><td class="mono"><strong>48-Hour SLA</strong></td><td>Dedicated private Slack channel with 24h script alignment and 48h creative turnaround.</td></tr>
              <tr><td><strong>Flagship Commercial Film Upsells</strong></td><td class="mono"><strong>20% Partner Margin</strong></td><td>Wholesale agency rate on all 14 to 21 day commercial ad films pitched to your clients.</td></tr>
            </tbody>
          </table>
        </div>

        <!-- GIANT AGENCY SAVINGS BILLBOARD + FRIDAY 4:55 PM CLIENT SLACK COMIC -->
        <div class="value-billboard" style="margin-top:34px;">
          <div class="vb-card anchor">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">2 IN-HOUSE SENIOR SAAS EDITORS</span>
              <div class="vb-num strike" style="margin-top:10px;" data-inr="₹2,80,000/mo" data-usd="$5,400/mo">₹2,80,000/mo</div>
              <p class="muted" style="margin:10px 0 0;font-size:14px;">Fixed monthly salaries, 90-day hiring lag, software seats, and idle payroll whenever client volume dips.</p>
            </div>
            <span class="mono" style="font-size:12px;font-weight:700;color:var(--yan-red);">Crushes agency gross margin</span>
          </div>

          <div class="vb-card hero-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:800;color:#0E0D14;">WHITE-LABEL PARTNER POD</span>
              <div class="vb-num" style="margin-top:10px;color:#0E0D14;" data-inr="₹1,10,000/mo" data-usd="$2,000/mo">₹1,10,000/mo</div>
              <p style="margin:10px 0 0;font-size:14px;color:#1E2430;">10 SaaS videos + 25 statics monthly across 3 client brands on a 48-hour SLA under strict white-label NDA.</p>
            </div>
            <span class="vb-save-badge" data-inr="SAVE ₹1,70,000/MO (61%)" data-usd="SAVE $3,400/MO (63%)">SAVE ₹1,70,000/MO (61%)</span>
          </div>

          <div class="vb-card velvet-deal">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;color:#FFD400;">FLAGSHIP FILM WHOLESALE BONUS</span>
              <div class="vb-num" style="margin-top:10px;color:#FFFFFF;">+20% Margin</div>
              <p class="muted-dark" style="margin:10px 0 0;font-size:14px;">Net ₹35k to ₹70k ($1k to $2k) pure agency profit on every Flagship Commercial Film your clients book.</p>
            </div>
            <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Lock partner rate →</button>
          </div>
        </div>

        <div class="meme-comic-grid" style="margin-top:28px;">
          <div class="meme-pane bad">
            <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">FRIDAY 4:55 PM WITHOUT PARTNER POD</span>
            <h3 class="h-card" style="font-size:1.22rem;">Client Slack: "CPA spiked. Need 5 fresh video hooks live by Monday."</h3>
            <p class="muted" style="margin:0;font-size:14px;">Your lone overloaded editor is out sick, your media buyer tries hacking Canva slides together, and client retention goes on thin ice.</p>
          </div>
          <div class="meme-pane good">
            <span class="mono" style="font-size:11px;font-weight:700;color:#0E0D14;">FRIDAY 4:55 PM WITH OUR 48H WHITE-LABEL POD</span>
            <h3 class="h-card" style="font-size:1.22rem;">Drop the URL in your private partner Slack. Unbranded masters arrive inside 48h.</h3>
            <p style="margin:0;font-size:14px;color:#1E2430;">Your account manager looks like a superhero on Monday morning, and your client never sees our name anywhere.</p>
          </div>
        </div>

        <h2 class="h-section" style="margin-top:54px;">How the white-label workflow runs week to week</h2>
        <div class="timeline-grid">
          <div class="t-step"><span class="t-phase">STEP 01</span><h3 class="h-card">Drop Brief in Shared Slack</h3><p class="muted" style="margin:0;font-size:14px;">Share client URL, offer angle, or raw screen recording inside your private white-label Slack channel.</p></div>
          <div class="t-step"><span class="t-phase">STEP 02</span><h3 class="h-card">24h Hook &amp; Script Alignment</h3><p class="muted" style="margin:0;font-size:14px;">Our creative director pulls proven B2B structures from our 13,000+ Ad Library and sends crisp scripts inside 24 hours.</p></div>
          <div class="t-step highlight"><span class="t-phase">STEP 03 · 48H SLA</span><h3 class="h-card">Unbranded Master Delivery</h3><p style="margin:0;font-size:14px;">Clean unbranded video and static masters across aspect ratios ready for your account manager to ship.</p></div>
          <div class="t-step"><span class="t-phase">STEP 04</span><h3 class="h-card">Upsell Flagship Films</h3><p class="muted" style="margin:0;font-size:14px;">Pitch commercial launch films to top accounts and pocket 20% wholesale margin with zero production lift.</p></div>
        </div>
      </div>
    </section>

    {agency_sim_html("partner-margin-sim")}

    {testimonials_band_html("agency", band_cls="band band-white b-bot")}

    {faq_section_html(
        "Agency Partner FAQ",
        "White-label NDA, rollovers & Kinomat pairing",
        [
            ("Can we pair the White-Label Pod with Kinomat Multi-Account for our internal editors?", "Yes. Many agency partners use our 48-hour pod for senior hero hooks and new client launches while arming their junior in-house editors with Kinomat Multi-Account (₹75k / $999 once) for daily product walkthroughs across up to 15 client workspaces."),
            ("Do our clients ever see You Are Noticed in file names or review links?", "Never. Every file, folder, and frame is delivered 100% white-labeled under your agency's naming convention.")
        ],
        band_cls="band band-paper"
    )}
'''

render_page(
    "services/agency-partner.html",
    "Agency Partner Program",
    "Invisible white-label SaaS creative pod for modern agencies: 10 videos and 25 statics monthly across 3 client brands, 48-hour SLA, strict NDA, and 20% film margin.",
    PARTNER_BODY
)


# ==================== 6. LAB HUB PAGE (lab/index.html — WITH "WHY TO BUY WHAT" GUIDE + LINK TO DEDICATED KINOMAT PAGE!) ====================
LAB_BODY = f'''
    <section class="vault-hero-band">
      <div class="wrap vault-split">
        <div>
          <div class="crumb" style="color:#FFD400;"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>You Are Noticed Lab</span></div>
          <span class="pill">13,000+ Ads · Growth Plugins · Kinomat Desktop</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Steal the winning idea.<br>Build it yourself<span style="color:#FFD400;">.</span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Every ad vault, attribution QA database, Claude/ChatGPT growth plugin, and native desktop video machine our studio uses internally, ready for founders and agencies.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <a class="btn btn-yellow btn-lg" href="./ad-library.html">Open 13,000+ Ad Library →</a>
            <a class="text-cta on-dark" href="./kinomat.html">Explore Kinomat →</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/lab_vault_heist_3d.jpg" alt="3D creative strategist opening a glowing golden Vault of Ideas overflowing with floating video storyboards and ad blueprints" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- WHY TO BUY WHAT: BOTTLENECK-TO-TOOL DECISION MATRIX -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill pill-dark">Start With The Right Tool</span>
        <h2 class="h-editorial" style="margin-top:14px;">Which Lab resource solves your bottleneck today?</h2>
        <div class="ledger-shell" style="margin-top:26px;">
          <table class="ledger-table">
            <thead>
              <tr><th>Your Exact Bottleneck Right Now</th><th>What To Pick</th><th>Why It Pays Back Immediately</th><th>Price</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>"Our ads look generic and we need fresh hooks today."</strong></td><td><a href="./ad-library.html" style="font-weight:700;text-decoration:underline;">13,000+ Ad Library</a> + <strong>Pro Prompt Pack</strong></td><td>Study 5,500+ Meta winners &amp; 5,500+ ChatGPT cards free; upgrade to Pro for copy-paste adaptation prompts.</td><td class="mono">₹0 Free · Pro ₹2,499 ($49)</td></tr>
              <tr><td><strong>"Meta/Google numbers do not match Stripe or PostHog."</strong></td><td><strong>128 Tracking QA Pack</strong> + <strong>2,006 Ads Leak Rules</strong></td><td>Catches duplicate CAPI triggers, OAuth UTM drops, audience overlap, and wasted ad-set spend in one afternoon.</td><td class="mono">₹299 ($9) &amp; ₹2,000 ($39)</td></tr>
              <tr><td><strong>"We have zero SEO traffic, backlinks, or ChatGPT mentions."</strong></td><td><strong>Connected AI SEO Plugin</strong> + <strong>3,000+ Directory Agent</strong></td><td>Drafts AI-citation comparison pages and paces niche startup directory submissions safely one by one.</td><td class="mono">₹4,999 ($99) &amp; ₹3,999 ($79)</td></tr>
              <tr><td><strong>"We need 20+ product walkthroughs &amp; Reels every month."</strong></td><td><a href="./kinomat.html" style="font-weight:700;text-decoration:underline;">Kinomat Native Desktop App</a></td><td>Records your live app at 2x Retina, recalls old B-roll from your local vault, and edits videos with zero cloud subscription tax.</td><td class="mono">₹39k ($499) · Agency ₹75k ($999)</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="band band-paper b-bot" id="skills">
      <div class="wrap">
        <span class="pill pill-dark">Internal Studio Tools · One-Time Purchase</span>
        <h2 class="h-section" style="margin-top:14px;">Our internal growth plugins, now available for you<span class="red-sq"></span></h2>
        <p class="muted" style="margin:10px 0 0;max-width:66ch;font-size:16px;">Each plugin below connects directly into your own Claude, ChatGPT, or Cursor workspace. Dedicated individual checkout pages roll out per plugin; bundle or reserve early access anytime.</p>

        <div class="skills-grid">
          <article class="glass-light skill-card"><div><span class="pill">Free · Open &amp; Email</span><h3 class="h-card" style="margin-top:10px;">13,000+ Ad Library</h3><p class="muted" style="margin:0;font-size:14px;">Search 5,500+ Meta ads, 5,500+ ChatGPT sponsored cards, E-commerce swipe files, and our dedicated SaaS vault.</p></div><a class="srv-link" href="./ad-library.html">Open Library Free →</a></article>
          <article class="glass-light skill-card"><div><span class="pill pill-teal">Pro Vault · ₹2,499 / $49</span><h3 class="h-card" style="margin-top:10px;">Premium Ad Frameworks &amp; Prompts</h3><p class="muted" style="margin:0;font-size:14px;">Deep psychology anatomy plus copy-paste concept adaptation and static image generation prompts across winning formats.</p></div><div class="mono" style="font-weight:700;">One-time · Zero subscription</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">Tracking QA · ₹299 / $9</span><h3 class="h-card" style="margin-top:10px;">128-Scenario Attribution QA Pack</h3><p class="muted" style="margin:0;font-size:14px;">Spot duplicate Meta CAPI fires, broken PostHog triggers, and misattributed OAuth trials in one afternoon.</p></div><div class="mono" style="font-weight:700;">Instant diagnostic sheet</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">Ads Audit · ₹2,000 / $39</span><h3 class="h-card" style="margin-top:10px;">2,006 Paid Ads Leak Rules</h3><p class="muted" style="margin:0;font-size:14px;">Structured specification rules you feed into your AI agent to audit Meta and Google Search pacing, overlap, and waste.</p></div><div class="mono" style="font-weight:700;">Claude / ChatGPT ruleset</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-teal">SEO Plugin · ₹4,999 / $99</span><h3 class="h-card" style="margin-top:10px;">Connected AI SEO Execution Plugin</h3><p class="muted" style="margin:0;font-size:14px;">Runs content refreshes, interlinking checks, and AI-overview comparison pages inside your workspace.</p></div><div class="mono" style="font-weight:700;">End-to-end SEO agent</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">Directories + PR · ₹3,999 / $79</span><h3 class="h-card" style="margin-top:10px;">3,000+ Paced Directory &amp; HARO Agent</h3><p class="muted" style="margin:0;font-size:14px;">Lists your SaaS safely one directory at a time while drafting sharp journalist pitches for early backlinks.</p></div><div class="mono" style="font-weight:700;">Safe paced backlinks</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">Video Skills · ₹3,999 / $79</span><h3 class="h-card" style="margin-top:10px;">AI Avatar &amp; Reels Production Pack</h3><p class="muted" style="margin:0;font-size:14px;">11 visual editing styles, hook-mining prompts, and quality linters for consistent short-form video output.</p></div><div class="mono" style="font-weight:700;">11 studio edit skills</div></article>
          <article class="glass-light skill-card"><div><span class="pill pill-soft">Strategy · ₹2,499 / $35</span><h3 class="h-card" style="margin-top:10px;">SaaS &amp; Social Strategy Plugins</h3><p class="muted" style="margin:0;font-size:14px;">Positioning, pricing wedge, and weekly editorial calendar plugins trained on 520+ real SaaS GTM teardowns.</p></div><div class="mono" style="font-weight:700;">GTM + Content planner</div></article>
          <article class="glass-light skill-card" style="background:var(--yan-yellow);"><div><span class="pill pill-dark">Done For You</span><h3 class="h-card" style="margin-top:10px;">Want Our Studio to Install All of This?</h3><p style="margin:0;font-size:14px;">Every single plugin on this page is installed, customized, and wired into your stack inside our 60-Day Growth Foundation.</p></div><a class="srv-link" href="../services/growth-foundation.html">See 60-Day Foundation →</a></article>
        </div>
      </div>
    </section>

    <section class="band band-white" id="kinomat">
      <div class="wrap">
        <div class="kinomat-keynote" style="margin-top:0;">
          <div>
            <span class="pill">Dedicated Product · Launching Feb 2027</span>
            <h2 class="h-section" style="color:#FFFFFF;margin-top:16px;">Kinomat: Record, edit and ship SaaS videos locally<span class="red-sq"></span></h2>
            <p class="muted-dark" style="margin:14px 0 0;font-size:15.5px;">
              <strong>100% Native Desktop App (macOS &amp; Windows). Zero recurring cloud credit gouging.</strong> Unlock once with an Activation Key, plug in your own Claude, Gemini, ChatGPT, ElevenLabs or HeyGen keys, and automate 2x Retina product demos and Reels locally.
            </p>
            <div class="cta-row" style="margin-top:24px;">
              <a class="btn btn-yellow btn-lg" href="./kinomat.html">Explore Kinomat →</a>
              <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Reserve early access key →</button>
            </div>
          </div>
          <div class="vault-art-frame">
            <img src="../assets/img/kinomat_studio_3d.jpg" alt="3D founder relaxing with coffee while desktop robotic editing arms capture app screens and assemble a glowing vertical video timeline" width="1280" height="720">
          </div>
        </div>
      </div>
    </section>

    {faq_section_html(
        "Lab & Plugins FAQ",
        "Licensing, API keys & setup questions",
        [
            ("Where can I see full Kinomat Desktop specs, multi-account workspaces, and style tuning?", "Visit our dedicated Kinomat Desktop page at /lab/kinomat.html for the complete feature breakdown, cloud-vs-local cost comparison, and Activation Key tiers."),
            ("Why does the 3,000+ Directory Agent submit one by one instead of blasting all 3,000 at once?", "Blasting 3,000 directory links overnight triggers search spam filters and wastes domain trust. Our agent paces submissions cleanly one directory at a time matched to your SaaS niche.")
        ],
        band_cls="band band-paper"
    )}
'''

render_page(
    "lab/index.html",
    "You Are Noticed Lab, Growth Plugins & Kinomat",
    "Access our 13,000+ Ad Library, internal Claude & ChatGPT growth plugins, decision guide, and Kinomat native desktop video software.",
    LAB_BODY,
    active_nav="lab"
)


# ==================== 7. WORK PORTFOLIO PAGE (work/index.html — VELVET AMETHYST PALETTE, ZERO DEMO REMINDERS!) ====================
WORK_BODY = '''
    <section class="sub-hero dark">
      <div class="wrap">
        <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>Work</span></div>
        <span class="pill">Case Studies &amp; Creative Ads Portfolio</span>
        <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;max-width:16ch;">Work engineered to stop crowded feeds<span class="red-sq"></span></h1>
        <p class="lead-serif muted-dark" style="margin-top:16px;max-width:56ch;">
          Click any case architecture, kinetic video format, or high-contrast static creative below to inspect the opening hook, funnel handoff, and measurement design.
        </p>
      </div>
    </section>

    <section class="band band-obsidian">
      <div class="wrap">
        <div class="cf-featured" style="margin-top:0;margin-bottom:28px;cursor:pointer;" tabindex="0" role="button" data-work-id="w1">
          <div>
            <span class="mono" style="font-size:11.5px;color:#FFD400;letter-spacing:0.06em;">01 · FEATURED CASE STUDY</span>
            <h2 class="cf-featured-title">Stopping a $13/click bloodbath and trimming signup cost 22%.</h2>
            <div class="mono muted-dark" style="font-size:13px;">B2B Billing SaaS · 60-Day Growth Foundation + Wave 1 Video Ads</div>
          </div>
          <div class="cf-featured-stage">
            <span class="pill" style="width:fit-content;">CAPI Repair + 25 Live Creatives</span>
            <div>
              <div style="font-family:var(--font-campaign);font-weight:800;font-size:28px;line-height:1.05;color:#FFFFFF;">0 Duplicate Fires.<br>-22% Cost / Signup.</div>
              <div class="mono" style="font-size:11.5px;color:#FFD400;margin-top:8px;">Click to open full Day-1 to Day-60 architecture →</div>
            </div>
          </div>
        </div>

        <div class="showcase-tabs" role="tablist" aria-label="Filter portfolio">
          <button class="tab-pill" type="button" role="tab" data-work-filter="all" aria-selected="true">All Work (8)</button>
          <button class="tab-pill" type="button" role="tab" data-work-filter="case" aria-selected="false">Case Studies</button>
          <button class="tab-pill" type="button" role="tab" data-work-filter="video" aria-selected="false">Video Ads</button>
          <button class="tab-pill" type="button" role="tab" data-work-filter="static" aria-selected="false">Static Ads</button>
        </div>

        <div class="work-rail">
          <article class="work-card" data-cat="case" data-work-id="w1" tabindex="0" role="button"><div class="work-visual" style="background:#18112B;"><img class="work-bg-img" src="../assets/img/founders_fighting_3d.jpg" alt="3D co-founders arguing in front of mismatched analytics charts" width="640" height="360"><span class="work-badge">Case Study</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">B2B BILLING SAAS</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">CAPI Repair + Objection-First Video Wave</div></div></div><div class="work-info"><div class="work-metric">-18% to -24% Cost/Signup</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Cleaned 4 broken pixel events in Week 1 and shipped 25 high-contrast B2B creatives. Inspect →</p></div></article>
          <article class="work-card" data-cat="video" data-work-id="w2" tabindex="0" role="button"><div class="work-visual" style="background:linear-gradient(145deg,#EF001D 0%,#6B0015 100%);"><img class="work-bg-img" src="../assets/img/creators_wave_3d.jpg" alt="3D creators broadcasting short-form video hooks" width="640" height="360"><span class="work-badge" style="background:#080808;color:#FFD400;">Video Ad · 28s</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">META REELS HOOK</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">"Your SDRs are not lazy. Your ads are boring."</div></div></div><div class="work-info"><div class="work-metric">Pattern-Interrupt Cut</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Hard scroll-stop opener snapping into a crisp 14-second live product flow. Inspect →</p></div></article>
          <article class="work-card" data-cat="static" data-work-id="w3" tabindex="0" role="button"><div class="work-visual" style="background:linear-gradient(145deg,#FFE03B 0%,#C99800 100%);"><img class="work-bg-img" src="../assets/img/persona_yacht_3d.jpg" alt="3D SaaS founder tossing ad spend banknotes" width="640" height="360"><span class="work-badge" style="background:#080808;color:#FFFFFF;">Static Ad</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">COST RECEIPT CARD</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">Paying $14/click on Google? Read this first.</div></div></div><div class="work-info"><div class="work-metric">Ugly-Truth Receipt Static</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Breaks feed fatigue by showing real itemized acquisition costs in plain sight. Inspect →</p></div></article>
          <article class="work-card" data-cat="video" data-work-id="w4" tabindex="0" role="button"><div class="work-visual" style="background:#161024;"><img class="work-bg-img" src="../assets/img/flagship_film_shoot_3d.jpg" alt="3D commercial director filming holographic set" width="640" height="360"><span class="work-badge">Flagship Film · 45s</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">ZERO PHYSICAL SHOOTS</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">Commercial Launch Film Built in 18 Days</div></div></div><div class="work-info"><div class="work-metric">Directed Virtual Cinema</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Custom storyboard, bespoke sound design, and human-finished frames. Inspect →</p></div></article>
          <article class="work-card" data-cat="case" data-work-id="w5" tabindex="0" role="button"><div class="work-visual" style="background:#19122C;"><img class="work-bg-img" src="../assets/img/lab_vault_heist_3d.jpg" alt="3D vault of ideas and ad intelligence" width="640" height="360"><span class="work-badge">Case Study</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#22D38A;">AI SEO + CITATIONS</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">6 Comparison Pages Winning ChatGPT Citations</div></div></div><div class="work-info"><div class="work-metric">ChatGPT + Google AI Overviews</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Server-rendered comparison pages putting challengers inside AI shortlists. Inspect →</p></div></article>
          <article class="work-card" data-cat="static" data-work-id="w6" tabindex="0" role="button"><div class="work-visual" style="background:#1E142C;"><img class="work-bg-img" src="../assets/img/lab_burglar_v3.jpg" alt="Editorial burglar lifting creative hook" width="640" height="360"><span class="work-badge" style="background:#EF001D;color:#FFFFFF;">Carousel · 5 Slides</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">LINKEDIN + META</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">Nobody wakes up wishing for a new dashboard.</div></div></div><div class="work-info"><div class="work-metric">Outcome Flip Carousel</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Translates product specs into the exact headache buyers forward in Slack. Inspect →</p></div></article>
          <article class="work-card" data-cat="video" data-work-id="w7" tabindex="0" role="button"><div class="work-visual" style="background:#181226;"><img class="work-bg-img" src="../assets/img/eavesdrop_engine_plate.jpg" alt="Editorial eavesdrop call-to-video plate" width="640" height="360"><span class="work-badge">Call-to-Video · 35s</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">EAVESDROP ENGINE</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">Pulled straight from Tuesday's sales call.</div></div></div><div class="work-info"><div class="work-metric">Insight to 3 Edited Clips</div><p class="muted-dark" style="margin:0;font-size:13.5px;">Turns authentic sales objections into short-form ads without founder shoots. Inspect →</p></div></article>
          <article class="work-card" data-cat="case" data-work-id="w8" tabindex="0" role="button"><div class="work-visual" style="background:#1B1330;"><img class="work-bg-img" src="../assets/img/persona_agency_3d.jpg" alt="3D agency creative command squad" width="640" height="360"><span class="work-badge">Agency Pod</span><div class="work-frame"><div class="mono" style="font-size:10.5px;color:#FFD400;">WHITE-LABEL POD</div><div style="font-family:var(--font-campaign);font-weight:800;font-size:20px;color:#FFFFFF;margin-top:6px;">3 SaaS Client Accounts. 1 White-Label Pod.</div></div></div><div class="work-info"><div class="work-metric">10 Videos + 25 Statics/mo</div><p class="muted-dark" style="margin:0;font-size:13.5px;">48-hour SLA, zero extra agency payroll, and 20% film partner margin. Inspect →</p></div></article>
        </div>

        <div style="margin-top:38px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px;padding:26px 30px;border-radius:22px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);">
          <div>
            <strong style="font-size:18px;color:#FFFFFF;display:block;">Want to see how we would script and track your category?</strong>
            <span class="muted-dark" style="font-size:14.5px;">Send your product URL for a 24-hour creative and auction breakdown.</span>
          </div>
          <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
        </div>
      </div>
    </section>

    <section class="press-band" aria-label="Press and media features">
      <div class="wrap">
        <div style="margin-bottom:18px;">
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
'''

render_page(
    "work/index.html",
    "Case Studies & Creative Ads",
    "Browse You Are Noticed case studies, kinetic video ads, high-contrast static creatives, and flagship commercial film treatments.",
    WORK_BODY,
    active_nav="work"
)


# ==================== 8. GTM PLAYBOOKS & BLOGS HUB (blogs/index.html — STANDALONE GTM PAGES, ZERO "FIELD NOTES"!) ====================
GTM_CARDS = [
    ("india", "INDIA SAAS · GLOBAL PLG", "Postman", "gtm-postman.html", "Free local API client developers installed without asking procurement, expanding into enterprise API governance."),
    ("india", "INDIA SAAS · INTERACTIVE DEMO", "Storylane", "gtm-storylane.html", "2-minute self-guided interactive product tours replacing high-friction B2B 'Book a Demo' gates."),
    ("india", "INDIA SAAS · EMAIL CONVERSION", "Mailmodo", "gtm-mailmodo.html", "Interactive AMP forms right inside Gmail eliminating landing-page click drop-off."),
    ("uae", "UAE / MENA · FINOPS", "Alaan", "gtm-alaan.html", "Corporate cards and automated UAE VAT reconciliation engineered specifically for GCC finance teams."),
    ("uae", "UAE / MENA · SPEND MANAGEMENT", "Pemo", "gtm-pemo.html", "Instant virtual cards eliminating petty-cash chaos across fast-growing MENA companies."),
    ("uae", "UAE / MENA · CORPORATE CARDS", "Qashio", "gtm-qashio.html", "Turning unavoidable B2B company spend into measurable rewards and ERP-synced spend control."),
    ("global", "US & GLOBAL · AI-NATIVE CRM", "Attio", "gtm-attio.html", "Self-building CRM synced from email and calendar streams, scaling through design-led social video."),
    ("global", "US & GLOBAL · DEVTOOLS", "Cursor", "gtm-cursor.html", "30-second VS Code migration wedge driving explosive developer word-of-mouth and seat expansion."),
    ("global", "US & GLOBAL · PRODUCT ANALYTICS", "PostHog", "gtm-posthog.html", "Transparent usage pricing, developer comedy, and honest competitor comparison pages.")
]

gtm_links_html = []
for reg, reg_lbl, brand, slug, summary in GTM_CARDS:
    pill_cls = "pill" if reg == "india" else ("pill pill-teal" if reg == "uae" else "pill pill-soft")
    gtm_links_html.append(f'''
            <a class="gtm-card" data-region="{reg}" href="./{slug}">
              <div>
                <span class="{pill_cls}" style="font-size:10.5px;">{reg_lbl}</span>
                <h3 class="h-card" style="margin-top:10px;font-size:1.28rem;">{brand} GTM Playbook</h3>
                <p class="muted" style="margin:6px 0 0;font-size:14px;">{summary}</p>
              </div>
              <div class="mono" style="font-size:12px;font-weight:700;color:#0E0D14;">Read full GTM teardown page →</div>
            </a>''')

BLOGS_BODY = f'''
    <section class="sub-hero paper">
      <div class="wrap">
        <div class="crumb"><a href="../index.html">Home</a> / <span>GTM Playbooks &amp; Blogs</span></div>
        <span class="pill pill-dark">520+ Real Business GTM Playbooks · Deep Research Blogs · Zero Paywall</span>
        <h1 class="h-poster" style="margin-top:16px;max-width:17ch;">GTM playbooks from 520+ real businesses<span class="red-sq"></span></h1>
        <p class="lead-serif muted" style="margin-top:16px;max-width:58ch;">
          Open standalone go-to-market teardowns across India, UAE, and US software leaders alongside deep essays on SaaS auction math, server-side attribution, and AI search citations.
        </p>
      </div>
    </section>

    <section class="band band-white b-bot">
      <div class="wrap">
        <!-- 520 COMPLETELY OPEN GTM PLAYBOOKS (EACH OPENS ITS OWN STANDALONE PAGE!) -->
        <div id="gtm" style="padding:40px;border-radius:26px;background:var(--yan-paper);border:1px solid rgba(14,13,20,0.1);">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:18px;">
            <div style="max-width:680px;">
              <span class="pill">100% Open Access · Standalone GTM Pages</span>
              <h2 class="h-section" style="margin-top:12px;font-size:clamp(1.85rem,3vw,2.6rem);">520+ SaaS Go-To-Market Playbooks<span class="red-sq"></span></h2>
              <p class="muted" style="margin:8px 0 0;font-size:15.5px;">Click any company below to open its full standalone GTM teardown page covering entry wedge, pricing architecture, growth loop, and stealable ad strategy.</p>
            </div>
            <div class="seg-switch" role="group" aria-label="Filter GTM playbooks by region">
              <button class="seg-btn" type="button" data-gtm-region="all" aria-pressed="true">All (520+)</button>
              <button class="seg-btn" type="button" data-gtm-region="india" aria-pressed="false">India (71)</button>
              <button class="seg-btn" type="button" data-gtm-region="uae" aria-pressed="false">UAE (17)</button>
              <button class="seg-btn" type="button" data-gtm-region="global" aria-pressed="false">US &amp; Global (432)</button>
            </div>
          </div>

          <div class="gtm-grid">
            {''.join(gtm_links_html)}
          </div>
        </div>

        <h2 class="h-section" style="margin-top:72px;">Latest Research Blogs</h2>
        <div class="blog-grid">
          <a class="glass-light blog-card" href="./meta-ads-saas-math.html" style="background:linear-gradient(180deg,#FFE24A 0%,#FFD400 100%);border:2px solid var(--yan-ink);">
            <div>
              <span class="mono" style="font-size:11.5px;font-weight:700;">PAID ACQUISITION · 7 MIN READ</span>
              <h3 class="blog-title" style="margin-top:12px;">Why a $50/day Meta budget cannot fight a $13 Google keyword</h3>
              <p style="margin:12px 0 0;font-size:15px;">The exact weekly signup math separating a 7-day learning window from a money-burning ad account, and what creative can and cannot fix.</p>
            </div>
            <span style="font-weight:700;font-size:14px;">Read full article →</span>
          </a>

          <a class="glass-light blog-card" href="./chatgpt-sponsored-ads-study.html">
            <div>
              <span class="mono" style="font-size:11.5px;color:var(--yan-red);font-weight:700;">AI SEARCH &amp; CITATIONS · 6 MIN READ</span>
              <h3 class="blog-title" style="margin-top:12px;">Inside 5,500+ ChatGPT sponsored cards: who is buying AI search?</h3>
              <p class="muted" style="margin:12px 0 0;font-size:14.5px;">Dissecting real AI-search sponsored placements from Postman, Asana, Attio, and Cursor, plus how challengers win citations organically.</p>
            </div>
            <span style="font-weight:700;font-size:13.5px;">Read full article →</span>
          </a>

          <a class="glass-light blog-card" href="./junk-trial-pixel-capi-fix.html">
            <div>
              <span class="mono" style="font-size:11.5px;color:var(--yan-red);font-weight:700;">ATTRIBUTION ENGINEERING · 6 MIN READ</span>
              <h3 class="blog-title" style="margin-top:12px;">The junk-trial trap: how duplicate pixels train Meta to hunt broke clicks</h3>
              <p class="muted" style="margin:12px 0 0;font-size:14.5px;">How our 128-point server-side CAPI and PostHog QA audit cleans broken B2B SaaS attribution in 7 days.</p>
            </div>
            <span style="font-weight:700;font-size:13.5px;">Read full article →</span>
          </a>
        </div>
      </div>
    </section>
'''

render_page(
    "blogs/index.html",
    "520+ SaaS GTM Playbooks & Blogs",
    "Read standalone GTM playbooks from 520+ real India, UAE, and US businesses alongside deep SaaS paid acquisition and attribution blogs.",
    BLOGS_BODY,
    active_nav="blogs"
)


# ==================== 9. FULL 3-COLUMN ESSAY: META ADS SAAS MATH ====================
MONSTER_EYE_BADGE = '''<svg data-monster-eye viewBox="0 0 120 120" width="68" height="68" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <rect x="4" y="4" width="112" height="112" rx="24" fill="#080808" stroke="#FFD400" stroke-width="4"/>
  <path d="M22 62 C26 30, 50 18, 60 18 C70 18, 94 30, 98 62 C94 84, 76 96, 60 96 C44 96, 26 84, 22 62 Z" fill="#FFD400"/>
  <circle cx="60" cy="56" r="24" fill="#FFFFFF" stroke="#080808" stroke-width="4.5"/>
  <g class="yan-eye-pupil">
    <circle cx="60" cy="56" r="12" fill="#080808"/>
    <circle cx="65" cy="51" r="4.2" fill="#FFFFFF"/>
    <rect x="52" y="61" width="5" height="5" fill="#EF001D"/>
  </g>
  <path d="M18 96 L32 82 L44 96 M76 96 L88 82 L102 96" stroke="#FFD400" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
</svg>'''

ARTICLE_BODY = f'''
    <article class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:860px;margin-bottom:36px;">
          <div class="crumb"><a href="../index.html">Home</a> / <a href="./index.html">GTM Playbooks &amp; Blogs</a> / <span>Paid Acquisition</span></div>
          <span class="pill">Paid Acquisition · 7 Min Read</span>
          <h1 class="h-editorial" style="margin-top:16px;font-weight:600;font-size:clamp(2.3rem,4.1vw,3.4rem);line-height:1.08;">
            Why a $50/day Meta budget cannot fight a $13 Google keyword
          </h1>
          <div class="mono muted" style="font-size:12.5px;margin-top:16px;">
            By Arup Chatterjee · Co-Founder, You Are Noticed · Updated Q1 2027
          </div>
        </div>

        <div class="blog-3col">
          <aside class="blog-sidebar" aria-label="Table of contents">
            <div class="toc-box">
              <div class="mono" style="font-size:11px;font-weight:700;letter-spacing:0.06em;color:#52525E;">ON THIS PAGE</div>
              <ul class="toc-list">
                <li><a href="#tldr" class="is-active">TL;DR Summary</a></li>
                <li><a href="#sec-cpc">1. Search CPC Predicts Meta CPC</a></li>
                <li><a href="#sec-50">2. Why 50 Signups/Week Matters</a></li>
                <li><a href="#sec-door">3. Creative vs. App Onboarding</a></li>
                <li><a href="#sec-calc">4. Run Your Category Math</a></li>
              </ul>
            </div>

            <div class="toc-box" style="background:#FFFFFF;">
              <div class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">FREE TOOL</div>
              <strong style="display:block;font-size:14.5px;margin-top:6px;">20-Second Ad Budget Check</strong>
              <p class="muted" style="font-size:12.5px;margin:6px 0 12px;">Test whether your budget clears Meta's 50-event weekly learning floor.</p>
              <a class="btn btn-outline" style="width:100%;padding:9px 14px;font-size:12.5px;" href="../index.html#calculator">Open Calculator →</a>
            </div>
          </aside>

          <div class="article-prose">
            <div id="tldr" class="tldr-card">
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#0E0D14;letter-spacing:0.05em;">TL;DR · EXECUTIVE TAKEAWAYS</div>
              <ul>
                <li><strong>Meta CPC tracks Search CPC:</strong> Expect Meta clicks in your B2B SaaS category to cost roughly <strong>30% to 40% less</strong> than Google Search clicks, not 90% less.</li>
                <li><strong>The 50-signup/week floor:</strong> Sub-$500/day budgets in $10 to $15 CPC categories take <strong>15+ days minimum</strong> to exit algorithm learning.</li>
                <li><strong>Know who owns what:</strong> Sharp creative and focused landing pages cut <strong>cost per signup by 15% to 25%</strong>; trial-to-paid still lives inside your app onboarding.</li>
              </ul>
            </div>

            <p>
              Every week a SaaS founder asks whether ₹1 lakh or $2,000 can crack a vertical dominated by billion-dollar incumbents. You cannot out-talk auction math, so here is the exact model we run on Day 3 of every studio engagement.
            </p>
            <p>
              Suppose you are growing an e-commerce checkout or SaaS workflow tool in a category where giants like Shopify and WooCommerce bid heavily on Google Search. When high-intent search clicks sit at <strong>$13 per click</strong>, no amount of clever ad copy can force a $50/day campaign to produce stable conversions overnight.
            </p>

            <h2 id="sec-cpc">1. Google Search CPC predicts your Meta CPC</h2>
            <p>
              Founders often assume Meta ads are magically cheap compared to Google Search. In practice, Meta clicks in the same B2B SaaS vertical typically land roughly <strong>30% to 40% below Search CPC</strong> (we model 35% conservatively). Meta interrupts buyers inside their feed instead of waiting for active search intent, so clicks cost less while buyer warmth depends heavily on your hook and landing page.
            </p>

            <div class="data-receipt">
              AUCTION RECEIPT EXAMPLE (COMPETITIVE CATEGORY)<br>
              ----------------------------------------------<br>
              Category Google Search CPC ........ $13.00<br>
              Expected Meta CPC (-35%) .......... $8.45<br>
              Landing Page Signup Rate (15%) .... $56.33 / signup<br>
              Meta 7-Day Learning Floor (50/wk) . $2,817 / week (~$12,200/mo)<br>
              Sub-$500/day Reality .............. Expect 15+ days to exit learning
            </div>

            <div class="inline-monster-cta">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <span class="mono" style="font-size:11px;color:#FFD400;font-weight:700;">WE ARE WATCHING YOUR CPA</span>
                <div style="font-family:var(--font-campaign);font-weight:800;font-size:21px;line-height:1.15;margin-top:4px;">Want our studio to audit your competitors' exact CPCs and creative hooks?</div>
                <div class="cta-row" style="margin-top:14px;">
                  <button class="btn btn-yellow" style="padding:9px 18px;font-size:13px;" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
                  <a class="text-cta on-dark" href="../lab/ad-library.html">Steal 13,000+ Ads Free →</a>
                </div>
              </div>
            </div>

            <h2 id="sec-50">2. Why 50 signups per week changes everything</h2>
            <p>
              From live SaaS campaigns we have scaled firsthand: when an account spends $1,000/day with verified server-side CAPI signals, Meta typically exits learning inside <strong>7 days</strong>. When you run sub-$500/day in a competitive vertical, expect a bare minimum of <strong>15 days</strong> just to collect enough conversion signals to see which creative hooks and landing pages hold up.
            </p>
            <p>
              That is why promising "guaranteed SaaS growth in 30 days" is unrealistic. You need 60 disciplined days to repair tracking, launch Wave 1 creatives, clear the learning phase, cut losing angles, and ship Wave 2 based on real signup costs.
            </p>

            <h2 id="sec-door">3. What creative controls vs. what your app controls</h2>
            <p>
              With sharp creative hooks and a focused landing page, realistic B2B signup conversion sits around 15% to 25% (reaching up to 40% only on rare breakout free tools). Stronger ads and landing pages reliably trim your <strong>cost per signup by 15% to 25%</strong>.
            </p>
            <p>
              Turning free signups into paying customers lives inside your product onboarding. Any vendor claiming ad creative alone fixes broken product activation is hiding the true bottleneck.
            </p>

            <div id="sec-calc" class="inline-monster-cta" style="background:linear-gradient(135deg,#FFE24A 0%,#FFD400 100%);color:#0E0D14;">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <strong style="font-family:var(--font-campaign);font-size:22px;display:block;line-height:1.12;">Plug your own category CPC into our calculator</strong>
                <p style="font-family:var(--font-body);font-size:14.5px;margin:6px 0 14px;color:#1E2430;">See in 20 seconds whether you should scale paid ads or start lean in You Are Noticed Lab.</p>
                <a class="btn btn-ink" href="../index.html#calculator">Open the Ad Budget Calculator →</a>
              </div>
            </div>
          </div>

          <aside class="blog-sidebar" aria-label="Newsletter and vault">
            <div class="newsletter-box">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
                <div style="width:36px;height:36px;flex-shrink:0;">{MONSTER_EYE_BADGE.replace('width="68" height="68"', 'width="36" height="36"')}</div>
                <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">WEEKLY GTM &amp; AD BREAKDOWNS</span>
              </div>
              <h3 class="h-card" style="font-size:18px;">Get 1 real SaaS ad &amp; GTM teardown every Tuesday</h3>
              <p class="muted" style="font-size:13px;margin:6px 0 14px;">Read by SaaS founders &amp; creative directors across India, UAE and the US.</p>
              <form data-newsletter-form style="display:grid;gap:8px;">
                <input type="email" required placeholder="you@company.com" style="padding:11px 14px;border:1.5px solid rgba(15,20,28,0.18);border-radius:10px;font-size:13.5px;">
                <button class="btn btn-ink" type="submit" style="width:100%;">Subscribe Free →</button>
                <p data-newsletter-msg hidden style="margin:6px 0 0;padding:10px;background:#FFF4B8;border-radius:8px;font-size:12px;font-weight:600;"></p>
              </form>
            </div>

            <div class="newsletter-box" style="background:linear-gradient(145deg,#130F1E 0%,#211636 100%);color:#FFFFFF;border-color:transparent;">
              <span class="pill" style="font-size:11px;">13,000+ Ads Free</span>
              <h3 class="h-card" style="font-size:18px;color:#FFFFFF;margin-top:10px;">Steal winning Meta &amp; ChatGPT ad hooks</h3>
              <p class="muted-dark" style="font-size:13px;margin:6px 0 16px;">Search 5,500+ Meta ads and 5,500+ live ChatGPT sponsored cards with psychology breakdowns.</p>
              <a class="btn btn-yellow" style="width:100%;" href="../lab/ad-library.html">Open Ad Library →</a>
            </div>
          </aside>
        </div>

        <div style="margin-top:52px;padding-top:34px;border-top:1px solid rgba(15,20,28,0.1);">
          <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">CONTINUE READING</span>
          <div class="bespoke-row" style="margin-top:14px;">
            <a class="glass-light" style="padding:22px;display:block;" href="./gtm-postman.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">GTM PLAYBOOK · POSTMAN</span>
              <h3 class="h-card" style="margin-top:8px;">How Postman turned a free local API utility into global enterprise expansion →</h3>
            </a>
            <a class="glass-light" style="padding:22px;display:block;" href="./chatgpt-sponsored-ads-study.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">AI SEARCH RESEARCH</span>
              <h3 class="h-card" style="margin-top:8px;">Inside 5,500+ ChatGPT sponsored cards across 1,824 brands →</h3>
            </a>
          </div>
        </div>
      </div>
    </article>
'''

render_page(
    "blogs/meta-ads-saas-math.html",
    "Why a $50/day Meta budget cannot fight a $13 Google keyword",
    "Real SaaS auction math for Meta and Google Ads: 35% CPC delta, 50 signups per week learning floor, and what creative actually controls.",
    ARTICLE_BODY,
    active_nav="blogs"
)


# ==================== 10. ABOUT OUR STUDIO (WITH ARUP CHATTERJEE, SUMIT CHAKRABORTY & ABHIJEET CHATTERJEE!) ====================
ABOUT_BODY = '''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <span>About You Are Noticed</span></div>
          <span class="pill">Creative Distribution Studio + Product Lab · India · UAE · Global</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Building India's creative distribution house for global software<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Most software companies are forced to pick between boring performance shops that burn money on forgettable feature ads, or traditional creative boutiques that treat attribution math like an allergy. Arup Chatterjee, Sumit Chakraborty, and Abhijeet Chatterjee built You Are Noticed to put commercial creative craft, server-side attribution truth, and proprietary AI software under one roof.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Work With Our Studio →</button>
            <a class="text-cta on-dark" href="../lab/kinomat.html">Explore Kinomat →</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/about_studio_trio_3d.jpg" alt="3D illustration of co-founders Arup Chatterjee, Sumit Chakraborty, and Abhijeet Chatterjee collaborating across ad storyboards, film editing monitors, and AI software inside a sunlit studio" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- PUBLIC INTELLIGENCE FOOTPRINT -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <div class="vault-stats" style="margin-top:0;">
          <div class="v-stat"><div class="v-num">13,000+</div><div class="v-lbl">Curated Meta, ChatGPT, SaaS &amp; E-commerce ad breakdowns indexed inside our Lab</div></div>
          <div class="v-stat"><div class="v-num">520+</div><div class="v-lbl">Open India, UAE &amp; US software GTM playbooks published with zero paywall</div></div>
          <div class="v-stat"><div class="v-num">2,006</div><div class="v-lbl">Paid-ad account leak diagnostics codified across Meta, Google Search &amp; LinkedIn</div></div>
          <div class="v-stat"><div class="v-num">128</div><div class="v-lbl">Server-side CAPI, OAuth UTM &amp; PostHog revenue attribution QA checks</div></div>
        </div>
      </div>
    </section>

    <!-- OUR VISION & WHERE WE ARE GOING -->
    <section class="band band-mesh-light b-bot">
      <div class="wrap">
        <div style="max-width:780px;">
          <span class="pill pill-dark">Our Vision &amp; Direction</span>
          <h2 class="h-editorial" style="margin-top:14px;">Why we exist, and what we are building toward<span class="red-sq"></span></h2>
          <p class="muted" style="margin:12px 0 0;font-size:16.5px;">Software got 10x easier to ship, which made distribution 10x noisier. Winning attention in 2027 and beyond requires three disciplines working as one machine.</p>
        </div>

        <div class="character-grid" style="margin-top:36px;">
          <article class="glass-light" style="padding:28px;display:flex;flex-direction:column;gap:12px;">
            <span class="pill pill-red" style="width:fit-content;">01 · The Problem We Refuse</span>
            <h3 class="h-sub" style="font-size:1.35rem;">Death of the safe B2B checklist ad</h3>
            <p class="muted" style="margin:0;font-size:14.5px;line-height:1.6;">Buyers scroll past generic UI screenshots in 0.4 seconds while duplicate browser pixels train ad algorithms on junk signups. Safe marketing is now the riskiest line item on a SaaS P&amp;L.</p>
          </article>

          <article class="glass-light" style="padding:28px;display:flex;flex-direction:column;gap:12px;background:linear-gradient(180deg,#FFFDF2 0%,#FFF6CC 100%);border-color:rgba(15,20,28,0.16);">
            <span class="pill pill-dark" style="width:fit-content;">02 · Our North Star Vision</span>
            <h3 class="h-sub" style="font-size:1.35rem;">Set the global SaaS creative bar out of India</h3>
            <p style="margin:0;font-size:14.5px;line-height:1.6;color:#1E2430;">Prove that a compact, high-taste studio and product lab built in India can deliver category-defining commercial films, honest auction engineering, and sharper growth tooling for India, UAE, and global SaaS leaders.</p>
          </article>

          <article class="glass-light" style="padding:28px;display:flex;flex-direction:column;gap:12px;">
            <span class="pill pill-teal" style="width:fit-content;">03 · Long-Term Direction</span>
            <h3 class="h-sub" style="font-size:1.35rem;">Studio craft feeding real builder software</h3>
            <p class="muted" style="margin:0;font-size:14.5px;line-height:1.6;">Every painful bottleneck we solve inside live client accounts gets engineered into standalone tools: our 13,000+ Ad Vault, 520+ open GTM teardowns, internal AI plugins, and Kinomat Desktop.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- WHAT WE ARE BUILDING: TWO-ENGINE ECOSYSTEM -->
    <section class="band band-aurora">
      <div class="wrap">
        <div style="text-align:center;max-width:760px;margin-inline:auto;">
          <span class="pill">What We Are Building</span>
          <h2 class="h-section" style="color:#FFFFFF;margin-top:14px;">One house. Two compounding engines<span class="red-sq"></span></h2>
          <p class="muted-dark" style="margin:12px auto 0;font-size:16px;">Live campaign data sharpens our software, and our software gives every studio partner an unfair speed advantage.</p>
        </div>

        <div class="bespoke-row" style="margin-top:38px;align-items:stretch;">
          <div class="glass-dark" style="padding:32px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;">
            <div>
              <span class="pill">Engine 01 · Done-With-You &amp; Done-For-You</span>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:14px;">You Are Noticed Studio</h3>
              <p class="muted-dark" style="font-size:14.5px;margin:10px 0 18px;">Full-stack creative and distribution execution for revenue-generating SaaS companies and modern agencies.</p>
              <div style="display:grid;gap:10px;">
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>60-Day Growth Foundation</strong><span class="mono" style="font-size:11.5px;color:#FFD400;">CAPI + 25 Ads + AI SEO</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>30-Day Launch &amp; Amplifier</strong><span class="mono" style="font-size:11.5px;color:#22D38A;">Hero Film + Creator Wave</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>Growth Team &amp; Flagship Ad Films</strong><span class="mono" style="font-size:11.5px;color:#FFFFFF;">4-Seat Pod + Cinema Craft</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>White-Label Agency Partner Pod</strong><span class="mono" style="font-size:11.5px;color:#FF7A8A;">48h SLA Across 3 Brands</span></div>
              </div>
            </div>
            <a class="btn btn-yellow" href="../pricing/index.html">Inspect Studio Packages →</a>
          </div>

          <div class="glass-dark" style="padding:32px;display:flex;flex-direction:column;justify-content:space-between;gap:20px;">
            <div>
              <span class="pill pill-glass">Engine 02 · Open Intelligence &amp; Local Software</span>
              <h3 class="h-sub" style="color:#FFFFFF;margin-top:14px;">You Are Noticed Lab &amp; Kinomat</h3>
              <p class="muted-dark" style="font-size:14.5px;margin:10px 0 18px;">Self-serve creative intelligence, tested AI growth plugins, and desktop video machinery open to builders at every stage.</p>
              <div style="display:grid;gap:10px;">
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>13,000+ Ad Intelligence Library</strong><span class="mono" style="font-size:11.5px;color:#FFD400;">Meta + ChatGPT + SaaS</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>520+ Open SaaS GTM Playbooks</strong><span class="mono" style="font-size:11.5px;color:#22D38A;">Standalone Pages · Zero Gate</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>Internal Claude &amp; ChatGPT Plugins</strong><span class="mono" style="font-size:11.5px;color:#FFFFFF;">AI SEO · 2,006 Ad Rules · QA</span></div>
                <div class="mini-ui" style="flex-direction:row;align-items:center;"><strong>Kinomat Native Desktop App</strong><span class="mono" style="font-size:11.5px;color:#FFD400;">One-Time Key · Local Engine</span></div>
              </div>
            </div>
            <a class="btn btn-glass" href="../lab/kinomat.html">Explore Kinomat Desktop →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- FOUR OPERATING PRINCIPLES + REAL CO-FOUNDER TRIO -->
    <section class="band band-paper b-bot">
      <div class="wrap">
        <div class="split-2" style="margin-bottom:44px;">
          <div>
            <span class="pill pill-dark">How We Operate</span>
            <h2 class="h-editorial" style="margin-top:14px;">Four studio rules we never bend<span class="red-sq"></span></h2>
            <p class="muted" style="margin:12px 0 0;font-size:16px;">Every decision across our client campaigns and software releases runs through four non-negotiable standards.</p>
          </div>
          <div style="display:flex;align-items:center;gap:18px;background:#FFFFFF;border:1px solid rgba(15,20,28,0.09);border-radius:20px;padding:18px 22px;">
            <img src="../assets/img/philosopher.png" alt="Our studio thinker figurine holding a blank strategy note" style="width:84px;height:auto;flex-shrink:0;">
            <div>
              <strong style="font-size:14.5px;display:block;">Chief Attribution Skeptic</strong>
              <span class="muted" style="font-size:13px;">Unimpressed by platform-reported ROAS screenshots until Stripe and PostHog agree.</span>
            </div>
          </div>
        </div>

        <div class="principles-grid">
          <article class="principle-card">
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">RULE 01</span>
            <h3 class="h-card">Math Before Retainers</h3>
            <p class="muted" style="margin:0;font-size:14px;">If your category CPC and budget cannot clear Meta's 50-signup/week learning floor, we tell you on Day 1 and point you straight to our free tools.</p>
          </article>
          <article class="principle-card">
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">RULE 02</span>
            <h3 class="h-card">Taste Over Templates</h3>
            <p class="muted" style="margin:0;font-size:14px;">Every script, static, launch film, and landing page is built to earn a genuine stare from skeptical buyers, never recycled B2B filler.</p>
          </article>
          <article class="principle-card">
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">RULE 03</span>
            <h3 class="h-card">Zero Hostage Setups</h3>
            <p class="muted" style="margin:0;font-size:14px;">Every server-side CAPI pipe, PostHog board, comparison page, avatar, and asset vault lives inside your own accounts from Day 1.</p>
          </article>
          <article class="principle-card">
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">RULE 04</span>
            <h3 class="h-card">Co-Founders On The Work</h3>
            <p class="muted" style="margin:0;font-size:14px;">Zero pitch-team bait-and-switch. We keep studio intake deliberately focused each quarter so Arup, Sumit, and Abhijeet directly touch every ship.</p>
          </article>
        </div>

        <!-- THE THREE CO-FOUNDERS -->
        <div style="margin-top:68px;">
          <span class="pill">The Founding Trio</span>
          <h2 class="h-section" style="margin-top:14px;">Three co-founders. Three interlocking crafts<span class="red-sq"></span></h2>

          <div class="team-grid">
            <article class="glass-light team-card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <div class="team-avatar">AC</div>
                <span class="pill pill-soft">Creative Strategy &amp; Growth</span>
              </div>
              <div>
                <span class="mono" style="font-size:11.5px;color:var(--yan-red);font-weight:700;">CO-FOUNDER · DISTRIBUTION ARCHITECTURE</span>
                <h3 class="h-card" style="margin-top:6px;font-size:1.35rem;">Arup Chatterjee</h3>
                <p class="muted" style="margin:6px 0 0;font-size:14.5px;">7+ years scaling SaaS businesses inside competitive global auctions. Leads positioning, paid creative strategy, Day-3 auction modeling, server-side attribution diagnostics, and AI search growth.</p>
              </div>
            </article>

            <article class="glass-light team-card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <div class="team-avatar" style="background:#0E0D14;color:#FFD400;">SC</div>
                <span class="pill pill-soft">Film Craft &amp; Studio Ops</span>
              </div>
              <div>
                <span class="mono" style="font-size:11.5px;color:var(--yan-red);font-weight:700;">CO-FOUNDER · VIDEO CRAFT &amp; OPERATIONS</span>
                <h3 class="h-card" style="margin-top:6px;font-size:1.35rem;">Sumit Chakraborty</h3>
                <p class="muted" style="margin:6px 0 0;font-size:14.5px;">Directs Flagship Ad Films, kinetic SaaS performance edits, custom visual editing systems, and 24-hour/48-hour delivery operations so every frame ships with human taste and precision.</p>
              </div>
            </article>

            <article class="glass-light team-card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <div class="team-avatar" style="background:#F2ECFF;color:#4C1D95;">AB</div>
                <span class="pill pill-soft">Kinomat &amp; AI Engineering</span>
              </div>
              <div>
                <span class="mono" style="font-size:11.5px;color:var(--yan-red);font-weight:700;">CO-FOUNDER · SOFTWARE &amp; MARTECH SYSTEMS</span>
                <h3 class="h-card" style="margin-top:6px;font-size:1.35rem;">Abhijeet Chatterjee</h3>
                <p class="muted" style="margin:6px 0 0;font-size:14.5px;">Architects the native Kinomat desktop video engine, internal Claude and ChatGPT growth plugins, Eavesdrop Slack-to-video pipelines, and server-side CAPI/PostHog infrastructure.</p>
              </div>
            </article>
          </div>
        </div>

        <!-- REGIONAL THESIS: BUILT IN INDIA FOR INDIA, UAE & GLOBAL SAAS -->
        <div style="margin-top:64px;padding:34px;border-radius:24px;background:#FFFFFF;border:1px solid rgba(15,20,28,0.1);">
          <span class="pill pill-dark">Where We Operate</span>
          <h2 class="h-sub" style="margin-top:12px;">Built in India for three high-leverage software corridors</h2>
          <div class="character-grid" style="margin-top:22px;">
            <div style="padding:18px;background:#FAF9F5;border-radius:16px;">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">CORRIDOR 01 · INDIA GLOBAL SAAS</span>
              <h3 class="h-card" style="margin-top:6px;">900+ New SaaS &amp; AI Teams Monthly</h3>
              <p class="muted" style="margin:6px 0 0;font-size:13.5px;">Helping capital-efficient Indian SaaS founders win domestic and US/global buyers with sharp creative differentiation instead of generic feature checklists.</p>
            </div>
            <div style="padding:18px;background:#FAF9F5;border-radius:16px;">
              <span class="mono" style="font-size:11px;color:#5B21B6;font-weight:700;">CORRIDOR 02 · UAE &amp; MENA SAAS</span>
              <h3 class="h-card" style="margin-top:6px;">Fast-Scaling GCC Software Leaders</h3>
              <p class="muted" style="margin:6px 0 0;font-size:13.5px;">Serving Dubai and MENA B2B challengers across FinOps, workflow, and vertical AI where organic content and high-taste paid video remain wide open.</p>
            </div>
            <div style="padding:18px;background:#FAF9F5;border-radius:16px;">
              <span class="mono" style="font-size:11px;color:#0D8A4E;font-weight:700;">CORRIDOR 03 · US &amp; GLOBAL AGENCIES</span>
              <h3 class="h-card" style="margin-top:6px;">High-ACV Auctions &amp; Agency Pods</h3>
              <p class="muted" style="margin:6px 0 0;font-size:13.5px;">Powering global software challengers and performance agencies with 48-hour white-label SaaS creative velocity and local-first Kinomat software.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
'''

render_page(
    "about/index.html",
    "About You Are Noticed Studio",
    "Meet co-founders Arup Chatterjee, Sumit Chakraborty, and Abhijeet Chatterjee behind You Are Noticed, India's creative distribution studio and product lab for SaaS and modern agencies.",
    ABOUT_BODY,
    active_nav="about"
)

print("Part 2 complete: All 5 upgraded Service pages, Lab, Work, GTM/Blogs Hub, Essay 1, and About built.")
