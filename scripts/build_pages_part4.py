import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared_components import render_page, faq_section_html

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

MINI_EYE = MONSTER_EYE_BADGE.replace('width="68" height="68"', 'width="36" height="36"')

# ==================== 1. DEDICATED KINOMAT DESKTOP PRODUCT PAGE (lab/kinomat.html) ====================
KINOMAT_BODY = f'''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <div class="crumb"><a href="../index.html" style="color:#FFD400;">Home</a> / <a href="./index.html" style="color:#FFD400;">Lab</a> / <span>Kinomat Desktop</span></div>
          <span class="pill">100% Native Desktop App (macOS &amp; Windows) · Launching Feb 2027</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Give it your app URL.<br>Watch it record, edit &amp; ship<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Kinomat is our local-first AI video production machine for SaaS founders and multi-client agencies. Buy one Activation Key, plug in your own Claude, Gemini, ChatGPT, ElevenLabs, or HeyGen keys, and turn live app links or raw clips into studio-grade videos in minutes.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Reserve Activation Key →</button>
            <a class="text-cta on-dark" href="#kinomat-roi">Calculate your 12-month ROI ↓</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="../assets/img/kinomat_studio_3d.jpg" alt="3D startup founder sipping coffee at a walnut desk while desktop robotic editing arms capture floating app screens, recall vault footage, and cut a glowing vertical video timeline" width="1280" height="720">
        </div>
      </div>
    </section>

    <!-- SECTION 1: WHAT KIND OF VIDEOS KINOMAT CREATES -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:760px;">
          <span class="pill">What Kind of Videos It Creates</span>
          <h2 class="h-editorial" style="margin-top:14px;">Six production video formats shipped straight from your desktop<span class="red-sq"></span></h2>
          <p class="muted" style="margin:10px 0 0;font-size:16px;">Whether you already have raw recordings sitting in a folder or only have a live product link, Kinomat handles the capture, pacing, captions, and cut.</p>
        </div>

        <div class="services-grid">
          <article class="glass-light srv-card">
            <div><span class="pill pill-dark">16:9 + 9:16 · Product UI</span><h3 class="h-card" style="margin-top:12px;">Automated Live App Walkthroughs</h3><p class="muted" style="margin:0;font-size:14.5px;">Paste your web-app URL. Kinomat opens the flow, captures 2x Retina clicks, adds smooth optical cursor zooms, and narrates the onboarding guide automatically.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:#5B21B6;">Replaces manual Loom re-takes</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill">9:16 + 4:5 · Paid Social</span><h3 class="h-card" style="margin-top:12px;">High-Tempo Meta &amp; YouTube Ad Reels</h3><p class="muted" style="margin:0;font-size:14.5px;">Generates pattern-interrupt 20 to 40s vertical performance ads pairing bold kinetic hooks with real product screen proof and percussive sound cues.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">Built for thumb-stop CTR</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-teal">Raw Clip → Master</span><h3 class="h-card" style="margin-top:12px;">Founder Talking-Head &amp; UGC Edits</h3><p class="muted" style="margin:0;font-size:14.5px;">Drop in an unedited iPhone or webcam recording. Kinomat strips dead air, styles word-by-word captions, and layers matching B-roll from your vault.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:#0D8A4E;">Raw recording to finished cut</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-soft">Zero Camera Shoot</span><h3 class="h-card" style="margin-top:12px;">AI Avatar + Screen-Proof Explainers</h3><p class="muted" style="margin:0;font-size:14.5px;">Connects to your HeyGen and ElevenLabs keys via CLI to pair a custom spokesperson presenter with live 2x Retina product demonstrations.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:#0E0D14;">Scale output without filming</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-soft">16:9 · Launch &amp; Changelog</span><h3 class="h-card" style="margin-top:12px;">Weekly Feature Drop &amp; Release Videos</h3><p class="muted" style="margin:0;font-size:14.5px;">Turn every Friday engineering ship into a crisp 45-second kinetic changelog video for X, LinkedIn, Product Hunt, and customer release emails.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:#0E0D14;">Ship product velocity visibly</span>
          </article>
          <article class="glass-light srv-card">
            <div><span class="pill pill-red">15 Brand Kits · Agency</span><h3 class="h-card" style="margin-top:12px;">Multi-Client Ad Hook Variations</h3><p class="muted" style="margin:0;font-size:14.5px;">Switch across 15 isolated client workspaces and batch-render 5 opening hook variations per client using their exact fonts, colors, and stored assets.</p></div>
            <span class="mono" style="font-size:11.5px;font-weight:700;color:var(--yan-red);">3x editor output per seat</span>
          </article>
        </div>
      </div>
    </section>

    <!-- SECTION 2: HOW IT HELPS (6-HOUR MANUAL GRIND VS 12-MINUTE KINOMAT RUN) -->
    <section class="band band-mesh-light b-bot">
      <div class="wrap">
        <span class="pill pill-dark">How Kinomat Helps Your Team</span>
        <h2 class="h-editorial" style="margin-top:14px;">Turn a 6-hour editing bottleneck into a 12-minute local run<span class="red-sq"></span></h2>

        <div class="meme-comic-grid" style="margin-top:28px;">
          <div class="meme-pane bad">
            <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">OLD WORKFLOW · 5 TO 6 HOURS PER VIDEO</span>
            <h3 class="h-card" style="font-size:1.28rem;">7 browser tabs, 14 screen-recording retakes &amp; hunting lost B-roll</h3>
            <p class="muted" style="margin:0;font-size:14.5px;">Record screen manually, mess up a click, re-record, upload 2GB files to a laggy cloud caption tool, dig through Google Drive for a clip you shot 3 months ago, and hit a "Upgrade Plan: Out of Cloud Credits" paywall at 98% export.</p>
          </div>
          <div class="meme-pane good">
            <span class="mono" style="font-size:11px;font-weight:700;color:#0E0D14;">KINOMAT WORKFLOW · ~12 MINUTES ON YOUR MAC OR PC</span>
            <h3 class="h-card" style="font-size:1.28rem;">Paste brief + URL → Auto-recalls 90-day-old vault clips → Exports locally</h3>
            <p style="margin:0;font-size:14.5px;color:#1E2430;">Kinomat reads your requirement, recalls matching B-roll from your local Resource Vault, captures fresh 2x Retina UI screens automatically, applies studio edit-style skills, and exports unlimited masters at raw BYO API cost.</p>
          </div>
        </div>

        <div class="kinomat-keynote">
          <div>
            <span class="pill">Local Engine Preview</span>
            <h3 class="h-section" style="color:#FFFFFF;margin-top:14px;font-size:clamp(1.85rem,2.9vw,2.5rem);">Brief it like a senior editor. Keep 100% of files offline-first<span class="red-sq"></span></h3>
            <p class="muted-dark" style="margin:12px 0 0;font-size:15px;">
              Built by Abhijeet Chatterjee and Sumit Chakraborty from the exact video pipelines we run inside You Are Noticed Studio.
            </p>
          </div>
          <div class="kinomat-window" aria-label="Kinomat native desktop interface preview">
            <div class="kw-topbar">
              <div class="kw-dots"><span></span><span></span><span></span></div>
              <span>Kinomat Desktop v1.0 · Simulated Local Preview (macOS / Win)</span>
              <span style="color:#27C93F;">● Activation Key Verified</span>
            </div>
            <div class="kw-body">
              <div class="kw-preview-screen">
                <div>
                  <div class="mono" style="font-size:10.5px;color:#FFD400;">WORKSPACE: CLOUDMINT SAAS · BYO CLAUDE + ELEVENLABS</div>
                  <div style="font-family:var(--font-campaign);font-weight:800;font-size:18.5px;margin-top:4px;">"Pull Q4 checkout clip from vault, capture new Stripe webhook tab, cut 35s Reel"</div>
                </div>
                <span class="pill" style="flex-shrink:0;">9:16 + 16:9</span>
              </div>
              <div class="kw-tracks">
                <div class="kw-track"><span>01 · 2x Retina Live App Capture</span><div class="kw-rail"><div class="kw-bar"></div></div><span style="color:#FFD400;text-align:right;">00:18</span></div>
                <div class="kw-track"><span>02 · Local Vault Clip Match (92d old)</span><div class="kw-rail"><div class="kw-bar red"></div></div><span style="color:#FF7A8A;text-align:right;">FOUND</span></div>
                <div class="kw-track"><span>03 · Kinetic SaaS Style + Audio Mix</span><div class="kw-rail"><div class="kw-bar green"></div></div><span style="color:#22D38A;text-align:right;">READY</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: WHAT KINOMAT REPLACES (ITEMIZED STACK REPLACEMENT LEDGER) -->
    <section class="band band-white b-bot">
      <div class="wrap">
        <span class="pill pill-red">What Kinomat Replaces</span>
        <h2 class="h-editorial" style="margin-top:14px;">Delete four monthly SaaS bills and freelance cutdown delays<span class="red-sq"></span></h2>

        <div class="ledger-shell" style="margin-top:28px;">
          <table class="ledger-table">
            <thead>
              <tr><th>Tool or Expense You Currently Pay</th><th>Typical Annual Burn</th><th>How Kinomat Replaces It Locally</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>1. Cloud AI Video &amp; Avatar Wrapper SaaS</strong><br><span class="muted" style="font-size:13px;">Credit-capped web editors marking up raw API tokens 4x to 6x</span></td><td class="mono">₹1.8L to ₹3.4L / yr<br><span class="muted" style="font-size:12px;">($2,100 to $4,200/yr)</span></td><td><strong>Direct BYO API Connection:</strong> Plug your own ElevenLabs, HeyGen, Claude &amp; Gemini keys straight into Kinomat with zero middleman markup.</td></tr>
              <tr><td><strong>2. Screen-Capture &amp; Auto-Zoom Apps</strong><br><span class="muted" style="font-size:13px;">Manual recording tools requiring human mouse choreography</span></td><td class="mono">₹25k to ₹50k / yr<br><span class="muted" style="font-size:12px;">($300 to $600/yr)</span></td><td><strong>Built-In 2x Retina Browser Agent:</strong> Automatically navigates your web app URL and applies optical cursor zooms.</td></tr>
              <tr><td><strong>3. Cloud Captioning &amp; Clip-Repurposing Subscriptions</strong><br><span class="muted" style="font-size:13px;">Generic subtitle templates that look identical to every rival</span></td><td class="mono">₹35k to ₹75k / yr<br><span class="muted" style="font-size:12px;">($420 to $900/yr)</span></td><td><strong>Studio Edit-Style Skills:</strong> Built-in kinetic typography, desk-collage, and high-taste SaaS motion layouts running locally.</td></tr>
              <tr><td><strong>4. Freelance Cutdown &amp; How-To Video Edits</strong><br><span class="muted" style="font-size:13px;">₹3,000 to ₹5,000 ($60 to $100) per basic product video + 5-day wait</span></td><td class="mono">₹5.4L to ₹10L+ / yr<br><span class="muted" style="font-size:12px;">($7,200 to $15,000/yr)</span></td><td><strong>Same-Day Unlimited Desktop Renders:</strong> Ship 15 to 50 product walkthroughs and Reels monthly on your own machine.</td></tr>
              <tr class="ledger-total">
                <td><strong>Total Annual Stack &amp; Cutdown Spend Replaced</strong></td>
                <td class="mono">₹7.8L to ₹14.6L / yr ($10k to $20k/yr)</td>
                <td><strong>Replaced by One ₹39,000 ($499) Brand Key or ₹75,000 ($999) Agency Key</strong></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- SECTION 4: INTERACTIVE 12-MONTH KINOMAT ROI CALCULATOR -->
    <section class="band band-pearl-calc" id="kinomat-roi" data-kinomat-roi>
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:18px;">
          <div style="max-width:700px;">
            <span class="pill pill-dark">Interactive 12-Month ROI Calculator</span>
            <h2 class="h-editorial" style="margin-top:14px;">See how fast Kinomat pays for itself<span class="red-sq"></span></h2>
            <p class="muted" style="margin:10px 0 0;font-size:16px;">Slide your monthly video output below to compare cloud subscriptions + freelance edits against owning Kinomat locally.</p>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;">
            <div class="seg-switch" role="group" aria-label="License tier">
              <button class="seg-btn" type="button" data-km-tier="brand" aria-pressed="true">Single Brand</button>
              <button class="seg-btn" type="button" data-km-tier="agency" aria-pressed="false">Agency (15 Brands)</button>
            </div>
            <div class="seg-switch" role="group" aria-label="ROI currency">
              <button class="seg-btn" type="button" data-km-curr="INR" aria-pressed="true">INR (₹)</button>
              <button class="seg-btn" type="button" data-km-curr="USD" aria-pressed="false">USD ($)</button>
            </div>
          </div>
        </div>

        <div class="calc-grid">
          <div class="calc-card-light calc-panel">
            <div class="calc-explain">
              <strong>Conservative ROI Math:</strong> Models replacing $280/mo (₹22k/mo) of cloud video/caption subscriptions plus ₹3,200 ($65) per basic freelance product/Reel edit, while accounting for your raw direct BYO API usage (~₹120 / $2 per video).
            </div>
            <div class="slider-block" style="margin-bottom:0;">
              <div class="slider-top">
                <label>How many product demos, Reels, or client ad cuts do you ship per month?</label>
                <output data-km-out-vids>20 videos / month</output>
              </div>
              <input data-km-vids type="range" min="5" max="60" step="5" value="20" aria-label="Monthly video output">
              <div class="slider-help">SaaS founders average 10 to 20 videos/mo; multi-client agencies run 30 to 60 videos/mo across accounts.</div>
            </div>
          </div>

          <div class="calc-card-readout calc-panel">
            <div class="mono" style="font-size:11.5px;color:#5B21B6;font-weight:700;letter-spacing:0.06em;">YOUR 12-MONTH KINOMAT ROI</div>
            <div class="calc-kpi-grid">
              <div class="calc-kpi">
                <div class="ck-lbl">Old Cloud + Freelance Burn</div>
                <div class="ck-val" style="text-decoration:line-through;text-decoration-color:var(--yan-red);color:#52525E;" data-km-old-yr>₹10,32,000/yr</div>
                <div class="ck-sub">Recurring every 12 months</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">Kinomat Activation Key</div>
                <div class="ck-val" data-km-key-cost>₹39,000 once</div>
                <div class="ck-sub">Plus pennies in raw BYO APIs</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">Net Year-1 Money Saved</div>
                <div class="ck-val" style="color:#0D8A4E;" data-km-net-save>₹9,64,200 saved</div>
                <div class="ck-sub">Stays on your balance sheet</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">Team Time Saved &amp; Payback</div>
                <div class="ck-val" style="font-size:21px;color:#5B21B6;" data-km-hrs>70 hrs/mo (14-day payback)</div>
                <div class="ck-sub">Pays back inside Month 1</div>
              </div>
            </div>
            <div class="cta-row">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Reserve Feb 2027 Activation Key →</button>
              <a class="text-cta" href="#kinomat-pricing">Compare license tiers ↓</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- KINOMAT PRICING: ACTIVATION KEY + SEPARATE OPTIONAL OUTPUT OPTIMIZATION -->
    <section class="band band-white b-bot" id="kinomat-pricing">
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:18px;">
          <div style="max-width:720px;">
            <span class="pill pill-dark">One-Time Activation Key · Zero Cloud Subscription</span>
            <h2 class="h-editorial" style="margin-top:14px;">Buy the desktop engine once. Add studio style tuning only if you want it<span class="red-sq"></span></h2>
          </div>
          <div class="seg-switch" role="group" aria-label="Kinomat currency">
            <button class="seg-btn" type="button" data-price-region="inr" aria-pressed="true">India (₹)</button>
            <button class="seg-btn" type="button" data-price-region="usd" aria-pressed="false">Global / UAE ($)</button>
          </div>
        </div>

        <div class="pricing-grid" style="margin-top:38px;">
          <article class="p-card">
            <div>
              <span class="pill pill-soft">Single Brand License</span>
              <h3 class="h-sub" style="margin-top:14px;">Kinomat Brand Key</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹39,000" data-usd="$499">₹39,000</span>
                <span class="p-unit">one-time key</span>
              </div>
              <div class="p-subnote">1 Brand Workspace · macOS or Windows · Year-1 updates included</div>
              <ul class="p-list">
                <li><span>Full local desktop app unlocked via Activation Key</span></li>
                <li><span>2x Retina automated web-app recorder</span></li>
                <li><span>Local Resource Vault asset indexing &amp; recall</span></li>
                <li><span>Built-in studio edit styles + BYO AI API keys</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Reserve Brand Key →</button>
            </div>
          </article>

          <article class="p-card featured">
            <div>
              <span class="pill pill-dark">Built For Agencies &amp; Studios</span>
              <h3 class="h-sub" style="margin-top:14px;">Kinomat Multi-Account</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹75,000" data-usd="$999">₹75,000</span>
                <span class="p-unit">one-time key</span>
              </div>
              <div class="p-subnote">Up to 15 Isolated Client Workspaces · Commercial Client Rights</div>
              <ul class="p-list">
                <li><span>Instant account switcher across 15 client brand kits</span></li>
                <li><span>Separate asset vaults, avatars &amp; voice profiles per client</span></li>
                <li><span>Commercial client delivery &amp; white-label export rights</span></li>
                <li><span>Replaces $3,600 to $6,600/yr of cloud video SaaS seats</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Reserve Agency Key →</button>
            </div>
          </article>

          <article class="p-card" style="background:#FAF9F5;">
            <div>
              <span class="pill pill-teal">Optional Done-For-You Add-On</span>
              <h3 class="h-sub" style="margin-top:14px;">Output Style Optimization</h3>
              <div class="p-price-row">
                <span class="p-price" data-inr="₹35,000" data-usd="$699">₹35,000</span>
                <span class="p-unit">optional setup</span>
              </div>
              <div class="p-subnote" data-inr="Single Brand ₹35k · Agency Multi-Style Tuning ₹65,000" data-usd="Single Brand $699 · Agency Multi-Style Tuning $1,299">Single Brand ₹35k · Agency Multi-Style Tuning ₹65,000</div>
              <ul class="p-list">
                <li><span>100% optional if your team prefers tuning prompts yourself</span></li>
                <li><span>Our editors build custom visual skills for your exact brand</span></li>
                <li><span>Configure editors, prompts &amp; close visual quality gaps</span></li>
                <li><span>Signed off only after 3 production videos pass studio QA</span></li>
              </ul>
            </div>
            <div class="p-actions">
              <button class="btn btn-outline" type="button" data-open-drawer="brief-drawer">Add Style Tuning →</button>
            </div>
          </article>
        </div>
      </div>
    </section>

    {faq_section_html(
        "Kinomat Desktop FAQ",
        "Activation keys, API bills & local requirements",
        [
            ("Is there any cloud SaaS version or mandatory monthly fee?", "No. Kinomat is strictly a desktop application unlocked via your Activation Key. Your third-party AI API usage (Claude, Gemini, ChatGPT, ElevenLabs, HeyGen) stays direct between you and your own provider accounts with zero markup from us. Optional Year-2 major version updates are ₹12k ($149) Brand or ₹20k ($249) Agency."),
            ("Do we have to buy Output Style Optimization to use Kinomat?", "Not at all. Kinomat ships ready to use with built-in editing styles so technical founders and in-house editors can set it up themselves. Output Style Optimization is strictly for teams that want Sumit and Abhijeet custom-engineering bespoke motion skills for their brand.")
        ],
        band_cls="band band-paper"
    )}
'''

render_page(
    "lab/kinomat.html",
    "Kinomat Native Desktop AI Video App",
    "Kinomat is our 100% local macOS and Windows AI video production engine. One-time Activation Key, 2x Retina live app capture, local asset vault memory, and 15-brand agency switching.",
    KINOMAT_BODY,
    active_nav="lab"
)


# ==================== 2. NINE STANDALONE 3-COLUMN GTM PLAYBOOK PAGES (blogs/gtm-*.html) ====================
GTM_PAGES = [
    {
        "slug": "gtm-postman",
        "brand": "Postman",
        "region_tag": "INDIA SAAS · GLOBAL PLG BENCHMARK",
        "headline": "Postman GTM Playbook: Turning a free Chrome API utility into global enterprise standard",
        "tldr": [
            "<strong>Zero-permission wedge:</strong> Entered organisations through individual backend developers installing a free API testing client in 60 seconds.",
            "<strong>Collaboration expansion loop:</strong> Shared API collections turned 1 solo user into 8 teammates before procurement ever got a call.",
            "<strong>Enterprise monetization bridge:</strong> Charged cleanly for governance, SSO, audit logs, and shared workspace scale rather than crippling the free utility."
        ],
        "receipt": [
            "Category .......................... Developer Tools & API Platform",
            "Origin Corridor ................... Bengaluru -> San Francisco Global",
            "Primary Entry Motion .............. Bottom-Up Product-Led Growth (PLG)",
            "Core Viral Artifact ............... Shareable 'Run in Postman' Collection Button",
            "Enterprise Upgrade Trigger ........ Team Workspace Governance & Security"
        ],
        "wedge": "Early API tools tried selling six-figure top-down licenses to CIOs with 40-page PDF brochures. Postman solved the daily Tuesday headache of an individual developer tired of pasting cURL commands into terminal windows. Because installation required zero manager sign-off or credit card, adoption spread horizontally inside engineering teams before competitors even knew an evaluation was happening.",
        "pricing": "Postman kept single-player debugging generous and friction-free, drawing the paywall strictly where multi-developer coordination begins: shared team history, role-based permissions, mock servers, and enterprise API governance. That prevents free-tier resentment while aligning revenue directly with team headcount.",
        "loop": "Every public API documentation page embedding a 'Run in Postman' button acted as a free, high-intent acquisition billboard. Developers onboarding onto Stripe, Twilio, or internal microservices installed Postman simply to run the docs, creating a self-reinforcing distribution moat paid ads alone could never buy.",
        "steal": "Ask whether your SaaS can ship one un-gated single-player workflow or shareable artifact (an embeddable interactive sandbox, audit receipt, or template link) that spreads peer-to-peer inside buyer Slack channels before your paid retargeting ads close the team plan.",
        "next1": ("gtm-storylane.html", "Storylane GTM Playbook: Winning B2B buyers with 2-minute interactive sandboxes"),
        "next2": ("gtm-cursor.html", "Cursor GTM Playbook: Eliminating IDE switching friction in 30 seconds")
    },
    {
        "slug": "gtm-storylane",
        "brand": "Storylane",
        "region_tag": "INDIA SAAS · INTERACTIVE DEMO PLG",
        "headline": "Storylane GTM Playbook: Replacing dead 'Book a Demo' forms with 2-minute guided sandboxes",
        "tldr": [
            "<strong>Killed B2B buyer friction:</strong> Let software buyers click through real UI flows in 120 seconds instead of waiting 4 days for an SDR qualification call.",
            "<strong>Every customer becomes a billboard:</strong> Embedded interactive tours on customer homepages naturally introduce Storylane to visiting SaaS marketers.",
            "<strong>SEO + BOFU capture:</strong> Paired product-led templates with high-intent interactive demo comparison pages."
        ],
        "receipt": [
            "Category .......................... Interactive Demo & Sales Enablement",
            "Origin Corridor ................... India -> US Mid-Market B2B SaaS",
            "Primary Entry Motion .............. Self-Serve PLG + Sales-Assisted Scale",
            "Core Viral Artifact ............... Embedded Homepage Interactive Product Tour",
            "Paid Ad Lesson .................... Let paid clicks touch the UI on Frame 1"
        ],
        "wedge": "B2B buyers hate filling out seven-field 'Request a Demo' forms just to see what a product looks like. Storylane positioned directly around buyer impatience: capture your live web app in minutes and publish an un-gated guided tour right on your landing page.",
        "pricing": "Published transparent self-serve starter pricing so solo product marketers could ship one live tour the same afternoon, then expanded naturally into multi-rep sales presales hubs, custom CRM integrations, and personalized prospect sandboxes.",
        "loop": "Whenever a fast-growing SaaS company embeds an interactive tour on its homepage, curious heads of marketing inspecting how that tour was built discover Storylane firsthand. Product usage directly generates buyer awareness.",
        "steal": "On your own Meta and Google paid landing pages, replace cold calendar-booking gates with a 60-to-90 second clickable product walkthrough. In our studio builds, letting buyers touch the workflow immediately lifts click-to-signup conversion toward 15% to 25%.",
        "next1": ("gtm-mailmodo.html", "Mailmodo GTM Playbook: Eliminating landing-page drop-off inside Gmail"),
        "next2": ("gtm-attio.html", "Attio GTM Playbook: Design-forward product reels dominating B2B social")
    },
    {
        "slug": "gtm-mailmodo",
        "brand": "Mailmodo",
        "region_tag": "INDIA SAAS · CONVERSION WEDGE",
        "headline": "Mailmodo GTM Playbook: Turning static emails into interactive in-inbox conversion apps",
        "tldr": [
            "<strong>Crystal-clear outcome wedge:</strong> Framed the entire product around eliminating the 70% drop-off between email click and external landing page load.",
            "<strong>Proof-first marketing:</strong> Led every case study and ad with concrete before-vs-after response rate multiples (2x to 3x).",
            "<strong>Template-led onboarding:</strong> Pre-built interactive surveys, booking widgets, and cart recovery blocks cut time-to-first-campaign under 20 minutes."
        ],
        "receipt": [
            "Category .......................... Interactive AMP Email Marketing",
            "Origin Corridor ................... Bengaluru -> Global Growth Teams",
            "Primary Entry Motion .............. Outcome-Led Content + Self-Serve Trial",
            "Core Hook ......................... 'Complete the form without leaving Gmail'",
            "Conversion Lesson ................. Show the 2-second magic moment immediately"
        ],
        "wedge": "Email marketing is one of the most crowded software categories on earth. Mailmodo avoided fighting Mailchimp or Klaviyo on generic newsletter checklists by owning one unmistakable mechanism: interactive forms, calendars, and calculators completed right inside the inbox.",
        "pricing": "Kept entry pricing accessible for lifecycle marketers running a single conversion experiment, scaling cleanly on contact volume and advanced automation workflows once the lift was proven.",
        "loop": "Every recipient who interacts with an in-email Demo Booking or NPS widget experiences a genuine 'wait, how did they do that inside Gmail?' moment, turning outbound customer emails into organic product discovery.",
        "steal": "Never open a B2B video ad with your logo or a broad category claim. Open at 0:00 on the single visual action your software performs that makes a skeptical operator pause and replay.",
        "next1": ("gtm-postman.html", "Postman GTM Playbook: Bottom-up developer utility to enterprise standard"),
        "next2": ("gtm-storylane.html", "Storylane GTM Playbook: Interactive sandboxes replacing cold demo gates")
    },
    {
        "slug": "gtm-alaan",
        "brand": "Alaan",
        "region_tag": "UAE / MENA · FINOPS LEADER",
        "headline": "Alaan GTM Playbook: Winning GCC corporate spend through localized UAE VAT & compliance depth",
        "tldr": [
            "<strong>Hyper-localized regulatory wedge:</strong> Solved UAE corporate tax, VAT receipt matching, and multi-currency GCC spend rules global US cards ignored.",
            "<strong>Zero-friction card entry:</strong> Removed traditional bank paperwork delays with fast digital onboarding for modern finance teams.",
            "<strong>CFO time-saved proof:</strong> Anchored messaging around shaving days off month-end close rather than generic fintech buzzwords."
        ],
        "receipt": [
            "Category .......................... Corporate Cards & Spend Management",
            "Origin Corridor ................... Dubai, UAE -> Broader GCC",
            "Primary Entry Motion .............. Sales-Led + High-Intent Search & CFO Proof",
            "Core Differentiator ............... Native UAE VAT & Arabic/English Receipt AI",
            "Market Opportunity ................ MENA B2B YouTube & Paid Social Blue Ocean"
        ],
        "wedge": "Global US spend platforms often treat MENA compliance, local accounting integrations, and UAE VAT receipt rules as an afterthought. Alaan built specifically around the daily reality of a Dubai CFO reconciling multi-employee expenses under UAE corporate tax rules.",
        "pricing": "Lowered entry friction on core card issuance while monetizing cleanly across deeper spend controls, multi-entity workflows, and automated ERP reconciliation.",
        "loop": "Finance leaders in Dubai and Riyadh talk constantly in tight operator circles; pairing crisp month-end close ROI proof with high-intent regional search capture turned early adopters into vocal finance references.",
        "steal": "If you sell into UAE or India, stop running recycled US ad copy. Naming the exact regional compliance rule, currency headache, or local workflow friction in the first line makes buyers feel instantly understood.",
        "next1": ("gtm-pemo.html", "Pemo GTM Playbook: Killing petty-cash spreadsheets across GCC teams"),
        "next2": ("gtm-qashio.html", "Qashio GTM Playbook: Reward-backed spend control for MENA enterprises")
    },
    {
        "slug": "gtm-pemo",
        "brand": "Pemo",
        "region_tag": "UAE / MENA · SPEND AUTOMATION",
        "headline": "Pemo GTM Playbook: Replacing messy petty-cash WhatsApp threads with instant smart cards",
        "tldr": [
            "<strong>Visceral everyday enemy:</strong> Attacked shared company cards, lost paper receipts, and Friday WhatsApp reimbursement chaos.",
            "<strong>Fast self-serve clarity:</strong> Clear workspace tiers let 20-to-200 person SMBs calculate savings immediately.",
            "<strong>High-intent search + visual contrast:</strong> Contrasted manual Excel reconciliation against automated receipt capture."
        ],
        "receipt": [
            "Category .......................... SMB & Mid-Market Spend Management",
            "Origin Corridor ................... Dubai, UAE & GCC",
            "Primary Entry Motion .............. High-Intent Search + Founder/Finance Direct",
            "Enemy Framed ...................... Petty-cash envelopes & lost paper receipts",
            "Creative Lesson ................... Dramatize the messy 'Before' workflow"
        ],
        "wedge": "Instead of pitching abstract 'financial transformation', Pemo pointed straight at an everyday embarrassment every growing GCC founder recognizes: five team members sharing one company card OTP over WhatsApp while finance chases missing receipts at month-end.",
        "pricing": "Structured straightforward per-company tiers so growing operations leads could issue virtual and physical cards without enterprise procurement marathons.",
        "loop": "Combined regional search capture with founder-led educational content and accounting-firm partnerships across the UAE.",
        "steal": "Build a 50/50 split static ad: put the exact WhatsApp/Excel mess your buyer hates on the left, and your 1-click automated state on the right. Zero paragraphs required.",
        "next1": ("gtm-alaan.html", "Alaan GTM Playbook: Localized UAE VAT & corporate card distribution"),
        "next2": ("gtm-qashio.html", "Qashio GTM Playbook: Executive partnerships & enterprise card rewards")
    },
    {
        "slug": "gtm-qashio",
        "brand": "Qashio",
        "region_tag": "UAE / MENA · ENTERPRISE SPEND",
        "headline": "Qashio GTM Playbook: Reframing corporate expense control into measurable company rewards",
        "tldr": [
            "<strong>Upside + Control framing:</strong> Combined CFO budget enforcement with tangible air-mile and cashback rewards founders actually care about.",
            "<strong>Partner & ecosystem presence:</strong> Visible airline, hospitality, and ERP alliances built instant enterprise trust across the UAE.",
            "<strong>Category comparison defense:</strong> Owned bottom-of-funnel regional evaluation searches."
        ],
        "receipt": [
            "Category .......................... Corporate Spend & Rewards Platform",
            "Origin Corridor ................... Dubai, UAE -> MENA & Europe",
            "Primary Entry Motion .............. Account-Based Executive + Search Capture",
            "Psychological Hook ................ Turn sunk B2B ad/cloud spend into rewards",
            "Trust Lever ....................... Recognizable regional co-brand partners"
        ],
        "wedge": "Expense software usually feels like punishment and policing. Qashio paired real-time spend limits and accounting automation with recognizable reward upside on unavoidable company ad and vendor spend, giving both the CEO and the Finance Director a reason to say yes.",
        "pricing": "Tiered platform packages aligned with card volume, multi-approval hierarchies, and enterprise ERP integrations.",
        "loop": "High-visibility regional partner announcements, executive roundtables, and bottom-of-funnel comparison pages reinforced brand authority whenever mid-market teams evaluated corporate cards.",
        "steal": "When selling compliance or cost-control software, pair the defensive CFO benefit (zero leakage) with an offensive founder benefit (cashback, speed, or unlocked growth).",
        "next1": ("gtm-alaan.html", "Alaan GTM Playbook: Winning GCC finance teams with VAT automation"),
        "next2": ("gtm-pemo.html", "Pemo GTM Playbook: Eliminating petty-cash chaos for GCC SMBs")
    },
    {
        "slug": "gtm-attio",
        "brand": "Attio",
        "region_tag": "US & GLOBAL · AI-NATIVE CRM",
        "headline": "Attio GTM Playbook: Taking on legacy CRM giants with design craft and self-building data",
        "tldr": [
            "<strong>Design as a trust signal:</strong> Treated every product Reel, changelog, and landing page like a flagship industrial-design film.",
            "<strong>Attacked manual data entry:</strong> Positioned against stale Salesforce/HubSpot records by syncing live email and calendar streams automatically.",
            "<strong>PLG to Enterprise bridge:</strong> Let startups start free/pro in minutes while scaling custom objects for larger revenue orgs."
        ],
        "receipt": [
            "Category .......................... AI-Native B2B CRM",
            "Origin Corridor ................... Global B2B SaaS",
            "Primary Entry Motion .............. Design-Led Social Video + PLG Trial",
            "Core Hook ......................... 'A CRM that builds itself while you sell'",
            "Creative Benchmark ................ Kinetic UI choreography at 60fps"
        ],
        "wedge": "Everyone hates updating CRM fields manually. Attio entered one of software's most entrenched categories by demonstrating real-time relationship graphs populated automatically from workspace email and calendar activity inside the first 60 seconds of signup.",
        "pricing": "Transparent per-seat tiers from free early-team exploration up to pro and enterprise data-model customization, removing the 'Talk to Sales to see pricing' wall.",
        "loop": "Crisp, monochrome-and-accent kinetic UI videos shared across X, LinkedIn, and Meta turned product design quality itself into a viral differentiator, pulling founders tired of clunky 2010 interfaces.",
        "steal": "In crowded SaaS categories, visual taste IS your first credibility filter. If your ad and landing page look sharper than the incumbent's product, buyers assume your engineering is sharper too.",
        "next1": ("gtm-cursor.html", "Cursor GTM Playbook: Zero-friction VS Code fork to runaway developer standard"),
        "next2": ("gtm-posthog.html", "PostHog GTM Playbook: Radical pricing honesty & anti-enterprise humor")
    },
    {
        "slug": "gtm-cursor",
        "brand": "Cursor",
        "region_tag": "US & GLOBAL · AI DEVTOOLS",
        "headline": "Cursor GTM Playbook: Eliminating migration fear to win millions of developers",
        "tldr": [
            "<strong>30-second migration wedge:</strong> Forking VS Code meant developers imported every keybinding, theme, and extension in one click.",
            "<strong>Undeniable speed proof:</strong> 20-second screen recordings of multi-file codebase edits outperformed every enterprise pitch deck.",
            "<strong>Frictionless individual-to-team pull:</strong> Engineers paid $20/mo out of pocket first, then pulled entire engineering orgs onto Business seats."
        ],
        "receipt": [
            "Category .......................... AI Code Editor",
            "Origin Corridor ................... Global Developer Tools",
            "Primary Entry Motion .............. Zero-Friction Migration + Organic Clips",
            "Switching Friction ................ < 30 seconds (1-click VS Code import)",
            "Ad Lesson ......................... Neutralize migration fear in Frame 2"
        ],
        "wedge": "Developers guard their editor setup fiercely. Instead of asking engineers to learn an unfamiliar IDE from scratch, Cursor made switching cost virtually zero: import your exact VS Code extensions and shortcuts in one click, then experience multi-file AI editing immediately.",
        "pricing": "Simple hobby free tier converting rapidly into $20/mo Pro and $40/mo Business team seats with zero sales-call requirement.",
        "loop": "Engineers posting raw 30-second screen captures of shipping full features in minutes created unstoppable peer FOMO across X, YouTube, and engineering Slack channels.",
        "steal": "Buyers rarely reject your SaaS because they doubt your features; they stall because migration sounds painful. Explicitly show your 1-click import or 7-day setup right inside your ad and landing page.",
        "next1": ("gtm-posthog.html", "PostHog GTM Playbook: Transparent pricing & honest competitor comparisons"),
        "next2": ("gtm-postman.html", "Postman GTM Playbook: Free single-player API client to enterprise standard")
    },
    {
        "slug": "gtm-posthog",
        "brand": "PostHog",
        "region_tag": "US & GLOBAL · PRODUCT ANALYTICS",
        "headline": "PostHog GTM Playbook: Winning technical buyers with radical honesty, humor, and open docs",
        "tldr": [
            "<strong>Anti-enterprise positioning:</strong> Published exact usage calculators, generous free monthly events, and zero forced sales calls.",
            "<strong>Brutally honest comparison pages:</strong> Wrote competitor pages that genuinely acknowledged where rivals excel and where PostHog wins.",
            "<strong>Bundled consolidation wedge:</strong> Combined analytics, session replay, feature flags, and surveys under one developer-friendly roof."
        ],
        "receipt": [
            "Category .......................... Product Analytics, Replay & Feature Flags",
            "Origin Corridor ................... Global Developer & Product Teams",
            "Primary Entry Motion .............. Developer Brand Personality + BOFU SEO",
            "Trust Superpower .................. Honest comparison tables & usage calculators",
            "Brand Mascot Lesson ............... Distinct mascot + dry wit beats corporate stock"
        ],
        "wedge": "Technical founders hate opaque enterprise analytics contracts that triple at renewal. PostHog led with a generous free tier, transparent per-event sliders, open-source roots, and dry developer comedy (complete with an unmistakable hedgehog mascot) that felt human in a sea of corporate blue websites.",
        "pricing": "Pay-as-you-scale usage pricing with free monthly allowances across every module so startups install PostHog on Day 1 and keep it through Series C.",
        "loop": "Deep engineering documentation, honest competitor comparison articles (which now dominate both Google Search and ChatGPT citations), and memorable visual branding compounded organic word-of-mouth globally.",
        "steal": "Publish comparison pages that tell the truth. Admitting who should NOT buy your product makes skeptical B2B buyers trust every single claim you make about why they SHOULD.",
        "next1": ("gtm-attio.html", "Attio GTM Playbook: Design-forward product video & self-building CRM"),
        "next2": ("gtm-storylane.html", "Storylane GTM Playbook: Replacing demo gates with 2-minute sandboxes")
    }
]

for gp in GTM_PAGES:
    tldr_items = "".join([f"<li>{item}</li>" for item in gp["tldr"]])
    receipt_lines = "<br>\n              ".join(gp["receipt"])
    body = f'''
    <article class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:860px;margin-bottom:36px;">
          <div class="crumb"><a href="../index.html">Home</a> / <a href="./index.html#gtm">520+ GTM Playbooks</a> / <span>{gp["brand"]}</span></div>
          <span class="pill">{gp["region_tag"]}</span>
          <h1 class="h-editorial" style="margin-top:16px;font-weight:600;font-size:clamp(2.2rem,4vw,3.3rem);line-height:1.08;">
            {gp["headline"]}
          </h1>
          <div class="mono muted" style="font-size:12.5px;margin-top:16px;">
            You Are Noticed GTM Intelligence Vault · 100% Open Access · Zero Paywall
          </div>
        </div>

        <div class="blog-3col">
          <aside class="blog-sidebar" aria-label="Table of contents">
            <div class="toc-box">
              <div class="mono" style="font-size:11px;font-weight:700;letter-spacing:0.06em;color:#52525E;">ON THIS PLAYBOOK</div>
              <ul class="toc-list">
                <li><a href="#tldr" class="is-active">TL;DR Snapshot</a></li>
                <li><a href="#sec-wedge">1. Entry Wedge &amp; Positioning</a></li>
                <li><a href="#sec-pricing">2. Pricing &amp; Packaging</a></li>
                <li><a href="#sec-loop">3. Primary Distribution Loop</a></li>
                <li><a href="#sec-steal">4. What You Can Steal Tomorrow</a></li>
              </ul>
            </div>
            <div class="toc-box" style="background:#FFFFFF;">
              <div class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">520+ OPEN PLAYBOOKS</div>
              <strong style="display:block;font-size:14.5px;margin-top:6px;">Browse All SaaS Teardowns</strong>
              <p class="muted" style="font-size:12.5px;margin:6px 0 12px;">Filter India (71), UAE (17), and US/Global (432) GTM studies openly.</p>
              <a class="btn btn-outline" style="width:100%;padding:9px 14px;font-size:12.5px;" href="./index.html#gtm">All GTM Playbooks →</a>
            </div>
          </aside>

          <div class="article-prose">
            <div id="tldr" class="tldr-card">
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#0E0D14;letter-spacing:0.05em;">TL;DR · {gp["brand"].upper()} GTM SNAPSHOT</div>
              <ul>{tldr_items}</ul>
            </div>

            <div class="data-receipt">
              GTM ARCHITECTURE RECEIPT · {gp["brand"].upper()}<br>
              ----------------------------------------------<br>
              {receipt_lines}
            </div>

            <h2 id="sec-wedge">1. Entry wedge &amp; category positioning</h2>
            <p>{gp["wedge"]}</p>

            <h2 id="sec-pricing">2. Pricing &amp; packaging architecture</h2>
            <p>{gp["pricing"]}</p>

            <div class="inline-monster-cta">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <span class="mono" style="font-size:11px;color:#FFD400;font-weight:700;">APPLY THIS WEDGE TO YOUR SAAS</span>
                <div style="font-family:var(--font-campaign);font-weight:800;font-size:21px;line-height:1.15;margin-top:4px;">Want our studio to engineer your conversion lander, 25 ads, and 6 AI comparison pages in 60 days?</div>
                <div class="cta-row" style="margin-top:14px;">
                  <button class="btn btn-yellow" style="padding:9px 18px;font-size:13px;" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
                  <a class="text-cta on-dark" href="../services/growth-foundation.html">See 60-Day Foundation →</a>
                </div>
              </div>
            </div>

            <h2 id="sec-loop">3. Primary distribution &amp; compounding loop</h2>
            <p>{gp["loop"]}</p>

            <h2 id="sec-steal">4. Exact play your SaaS can steal tomorrow</h2>
            <p>{gp["steal"]}</p>
          </div>

          <aside class="blog-sidebar" aria-label="Newsletter and ad vault">
            <div class="newsletter-box">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
                <div style="width:36px;height:36px;flex-shrink:0;">{MINI_EYE}</div>
                <span class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">WEEKLY GTM &amp; AD BREAKDOWNS</span>
              </div>
              <h3 class="h-card" style="font-size:18px;">Get 1 real SaaS GTM &amp; ad teardown every Tuesday</h3>
              <p class="muted" style="font-size:13px;margin:6px 0 14px;">Read by SaaS founders &amp; creative directors across India, UAE and the US.</p>
              <form data-newsletter-form style="display:grid;gap:8px;">
                <input type="email" required placeholder="you@company.com" style="padding:11px 14px;border:1.5px solid rgba(15,20,28,0.18);border-radius:10px;font-size:13.5px;">
                <button class="btn btn-ink" type="submit" style="width:100%;">Subscribe Free →</button>
                <p data-newsletter-msg hidden style="margin:6px 0 0;padding:10px;background:#FFF4B8;border-radius:8px;font-size:12px;font-weight:600;"></p>
              </form>
            </div>
            <div class="newsletter-box" style="background:linear-gradient(145deg,#130F1E 0%,#211636 100%);color:#FFFFFF;border-color:transparent;">
              <span class="pill" style="font-size:11px;">13,000+ Ads Free</span>
              <h3 class="h-card" style="font-size:18px;color:#FFFFFF;margin-top:10px;">Inspect real Meta &amp; ChatGPT ads</h3>
              <p class="muted-dark" style="font-size:13px;margin:6px 0 16px;">Pair this GTM teardown with 5,500+ Meta winners and 5,500+ ChatGPT sponsored cards.</p>
              <a class="btn btn-yellow" style="width:100%;" href="../lab/ad-library.html">Open Ad Library →</a>
            </div>
          </aside>
        </div>

        <div style="margin-top:52px;padding-top:34px;border-top:1px solid rgba(15,20,28,0.1);">
          <span class="mono" style="font-size:11.5px;font-weight:700;color:#52525E;">MORE OPEN GTM PLAYBOOKS</span>
          <div class="bespoke-row" style="margin-top:14px;">
            <a class="glass-light" style="padding:22px;display:block;" href="./{gp["next1"][0]}">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">NEXT GTM TEARDOWN</span>
              <h3 class="h-card" style="margin-top:8px;">{gp["next1"][1]} →</h3>
            </a>
            <a class="glass-light" style="padding:22px;display:block;" href="./{gp["next2"][0]}">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">NEXT GTM TEARDOWN</span>
              <h3 class="h-card" style="margin-top:8px;">{gp["next2"][1]} →</h3>
            </a>
          </div>
        </div>
      </div>
    </article>
'''
    render_page(
        f"blogs/{gp['slug']}.html",
        f"{gp['brand']} GTM Playbook",
        f"Open SaaS GTM Playbook for {gp['brand']}: entry wedge, pricing architecture, primary distribution loop, and stealable ad strategy.",
        body,
        active_nav="blogs"
    )

print("Part 4 complete: Dedicated Kinomat Desktop page + 9 standalone 3-column GTM Playbook pages built.")
