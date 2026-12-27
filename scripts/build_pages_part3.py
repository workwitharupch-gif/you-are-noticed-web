import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared_components import render_page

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

# ==================== 1. FULL 3-COLUMN BLOG: CHATGPT SPONSORED ADS STUDY ====================
CHATGPT_ARTICLE = f'''
    <article class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:860px;margin-bottom:36px;">
          <div class="crumb"><a href="../index.html">Home</a> / <a href="./index.html">GTM Playbooks &amp; Blogs</a> / <span>AI Search &amp; Citations</span></div>
          <span class="pill">AI Search Research · 6 Min Read</span>
          <h1 class="h-editorial" style="margin-top:16px;font-weight:600;font-size:clamp(2.3rem,4.1vw,3.4rem);line-height:1.08;">
            Inside 5,500+ ChatGPT sponsored cards across 1,824 brands: who is buying AI search?
          </h1>
          <div class="mono muted" style="font-size:12.5px;margin-top:16px;">
            By Arup Chatterjee · Co-Founder, You Are Noticed · Q1 2027 Intelligence Note
          </div>
        </div>

        <div class="blog-3col">
          <aside class="blog-sidebar" aria-label="Table of contents">
            <div class="toc-box">
              <div class="mono" style="font-size:11px;font-weight:700;letter-spacing:0.06em;color:#525866;">ON THIS PAGE</div>
              <ul class="toc-list">
                <li><a href="#tldr" class="is-active">TL;DR Summary</a></li>
                <li><a href="#sec-prompts">1. Which Prompts Trigger Sponsored Cards</a></li>
                <li><a href="#sec-copy">2. Why Ad Copy Looks Nothing Like Google</a></li>
                <li><a href="#sec-organic">3. Winning Organic AI Citations Free</a></li>
              </ul>
            </div>
            <div class="toc-box" style="background:#FFFFFF;">
              <div class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">LIVE DATASET</div>
              <strong style="display:block;font-size:14.5px;margin-top:6px;">Browse 5,500+ ChatGPT Ads</strong>
              <p class="muted" style="font-size:12.5px;margin:6px 0 12px;">Filter live AI-search cards from Postman, Attio, Cursor, and Asana inside our Lab.</p>
              <a class="btn btn-outline" style="width:100%;padding:9px 14px;font-size:12.5px;" href="../lab/ad-library.html">Open Ad Library →</a>
            </div>
          </aside>

          <div class="article-prose">
            <div id="tldr" class="tldr-card">
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#0F141C;letter-spacing:0.05em;">TL;DR · EXECUTIVE TAKEAWAYS</div>
              <ul>
                <li><strong>High-intent evaluation owns the inventory:</strong> Over 68% of SaaS sponsored cards in our 5,500+ capture set trigger on workflow-comparison and migration prompts, not broad top-of-funnel keywords.</li>
                <li><strong>Zero hype copy wins:</strong> Cards written like calm engineering or financial documentation outperform exclamation-heavy search headlines.</li>
                <li><strong>Organic citations protect your CAC:</strong> Even without buying AI search ads, 6 server-rendered comparison pages + verified directory citations get challenger SaaS shortlisted inside organic answers.</li>
              </ul>
            </div>

            <p>
              Before a modern B2B buyer clicks a Google Search ad or books a sales call, they open ChatGPT or Perplexity and ask a remarkably specific question: <em>"Compare 3 billing platforms for an Indian SaaS selling in USD and AED with Stripe webhooks."</em>
            </p>
            <p>
              To understand how software brands are capturing that moment, our team indexed <strong>5,500+ live ChatGPT sponsored cards across 1,824 advertisers</strong> inside our Ad Intelligence Library. Here is what separates the winners from brands wasting budget.
            </p>

            <h2 id="sec-prompts">1. Which prompts trigger SaaS sponsored cards</h2>
            <p>
              Unlike traditional keyword bidding where advertisers fight over two-word phrases like <code>crm software</code>, AI-search placements trigger mid-conversation after the buyer has already revealed their team size, tech stack, and frustration.
            </p>

            <div class="data-receipt">
              VAULT SNAPSHOT · 5,500+ CHATGPT SPONSORED CARDS<br>
              -----------------------------------------------<br>
              Total Unique Advertisers Indexed .... 1,824 brands<br>
              Prompt Trigger #1 (41%) ............. "Best alternative to [Legacy Tool] for [Stack]"<br>
              Prompt Trigger #2 (27%) ............. "How to automate [Workflow] without [Pain]"<br>
              Prompt Trigger #3 (19%) ............. Pricing &amp; seat-cost comparison queries<br>
              Dominant Visual Format .............. Crisp monochrome UI + 1-line proof hook
            </div>

            <div class="inline-monster-cta">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <span class="mono" style="font-size:11px;color:#FFD400;font-weight:700;">INSPECT THE REAL CARDS</span>
                <div style="font-family:var(--font-campaign);font-weight:800;font-size:21px;line-height:1.15;margin-top:4px;">Search all 5,500+ ChatGPT cards and 5,500+ Meta winners free inside our Lab.</div>
                <div class="cta-row" style="margin-top:14px;">
                  <a class="btn btn-yellow" style="padding:9px 18px;font-size:13px;" href="../lab/ad-library.html">Open 13,000+ Ad Library →</a>
                  <button class="text-cta on-dark" type="button" data-open-drawer="brief-drawer">Audit Our AI Search Presence →</button>
                </div>
              </div>
            </div>

            <h2 id="sec-copy">2. Why winning AI-search copy looks nothing like Google Ads</h2>
            <p>
              Inside an AI answer thread, shouting <em>"#1 Rated Enterprise Platform, Book Demo Today!"</em> triggers immediate buyer distrust. Look at cards run by developer and PLG leaders like Postman, Cursor, and Attio: every word reads like a helpful technical peer naming the exact integration, setup time, and free sandbox path.
            </p>

            <h2 id="sec-organic">3. How challenger SaaS brands win organic AI citations without ad spend</h2>
            <p>
              You do not need an enterprise media budget to appear inside AI shortlists. Every 60-Day Growth Foundation we build ships <strong>6 server-rendered bottom-of-funnel comparison pages</strong> paired with clean pricing tables, honest trade-offs, and paced niche directory citations so ChatGPT, Perplexity, and Google AI Overviews can parse and cite your product accurately.
            </p>

            <div class="inline-monster-cta" style="background:linear-gradient(135deg,#FFE24A 0%,#FFD400 100%);color:#0F141C;">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <strong style="font-family:var(--font-campaign);font-size:22px;display:block;line-height:1.12;">Want 6 AI-citation comparison pages built inside 30 days?</strong>
                <p style="font-family:var(--font-body);font-size:14.5px;margin:6px 0 14px;color:#1E2430;">Included inside our 60-Day Growth Foundation, or run it yourself with our ₹4,999 ($99) Connected AI SEO Plugin.</p>
                <div class="cta-row">
                  <a class="btn btn-ink" href="../services/growth-foundation.html">See 60-Day Foundation →</a>
                  <a class="text-cta" href="../lab/index.html#skills">See AI SEO Plugin →</a>
                </div>
              </div>
            </div>
          </div>

          <aside class="blog-sidebar" aria-label="Newsletter and vault">
            <div class="newsletter-box">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
                <div style="width:36px;height:36px;flex-shrink:0;">{MINI_EYE}</div>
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
              <span class="pill" style="font-size:11px;">520 Open Playbooks</span>
              <h3 class="h-card" style="font-size:18px;color:#FFFFFF;margin-top:10px;">Read 520 SaaS GTM teardowns free</h3>
              <p class="muted-dark" style="font-size:13px;margin:6px 0 16px;">Zero login, zero paywall. Inspect India, UAE, and US positioning wedges.</p>
              <a class="btn btn-yellow" style="width:100%;" href="./index.html#gtm">Explore GTM Playbooks →</a>
            </div>
          </aside>
        </div>

        <div style="margin-top:52px;padding-top:34px;border-top:1px solid rgba(15,20,28,0.1);">
          <span class="mono" style="font-size:11.5px;font-weight:700;color:#525866;">CONTINUE READING</span>
          <div class="bespoke-row" style="margin-top:14px;">
            <a class="glass-light" style="padding:22px;display:block;" href="./meta-ads-saas-math.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">PAID ACQUISITION</span>
              <h3 class="h-card" style="margin-top:8px;">Why a $50/day Meta budget cannot fight a $13 Google keyword →</h3>
            </a>
            <a class="glass-light" style="padding:22px;display:block;" href="./junk-trial-pixel-capi-fix.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">ATTRIBUTION QA</span>
              <h3 class="h-card" style="margin-top:8px;">The junk-trial trap: fixing duplicate Meta pixels in 7 days →</h3>
            </a>
          </div>
        </div>
      </div>
    </article>
'''

render_page(
    "blogs/chatgpt-sponsored-ads-study.html",
    "Inside 5,500+ ChatGPT Sponsored Cards Across 1,824 Brands",
    "What 5,500+ captured ChatGPT sponsored cards reveal about AI search ad hooks, high-intent B2B prompts, and winning organic citations.",
    CHATGPT_ARTICLE,
    active_nav="blogs"
)


# ==================== 2. FULL 3-COLUMN BLOG: JUNK-TRIAL PIXEL & DAY-7 CAPI FIX ====================
CAPI_ARTICLE = f'''
    <article class="band band-white b-bot">
      <div class="wrap">
        <div style="max-width:860px;margin-bottom:36px;">
          <div class="crumb"><a href="../index.html">Home</a> / <a href="./index.html">GTM Playbooks &amp; Blogs</a> / <span>Attribution Engineering</span></div>
          <span class="pill">Attribution QA · 6 Min Read</span>
          <h1 class="h-editorial" style="margin-top:16px;font-weight:600;font-size:clamp(2.3rem,4.1vw,3.4rem);line-height:1.08;">
            The junk-trial trap: how duplicate pixels train Meta to hunt broke clicks
          </h1>
          <div class="mono muted" style="font-size:12.5px;margin-top:16px;">
            By Arup Chatterjee · Co-Founder, You Are Noticed · Q1 2027 Engineering Note
          </div>
        </div>

        <div class="blog-3col">
          <aside class="blog-sidebar" aria-label="Table of contents">
            <div class="toc-box">
              <div class="mono" style="font-size:11px;font-weight:700;letter-spacing:0.06em;color:#525866;">ON THIS PAGE</div>
              <ul class="toc-list">
                <li><a href="#tldr" class="is-active">TL;DR Summary</a></li>
                <li><a href="#sec-poison">1. How Pixel Poisoning Happens</a></li>
                <li><a href="#sec-day7">2. Our 7-Day CAPI + PostHog Stack</a></li>
                <li><a href="#sec-qa">3. 4 Checks You Can Run Today</a></li>
              </ul>
            </div>
            <div class="toc-box" style="background:#FFFFFF;">
              <div class="mono" style="font-size:11px;font-weight:700;color:var(--yan-red);">SELF-SERVE PACK</div>
              <strong style="display:block;font-size:14.5px;margin-top:6px;">128-Scenario Tracking QA</strong>
              <p class="muted" style="font-size:12.5px;margin:6px 0 12px;">Run our exact 128-point attribution checklist yourself for ₹299 ($9).</p>
              <a class="btn btn-outline" style="width:100%;padding:9px 14px;font-size:12.5px;" href="../lab/index.html#skills">Get QA Pack →</a>
            </div>
          </aside>

          <div class="article-prose">
            <div id="tldr" class="tldr-card">
              <div class="mono" style="font-size:11.5px;font-weight:700;color:#0F141C;letter-spacing:0.05em;">TL;DR · EXECUTIVE TAKEAWAYS</div>
              <ul>
                <li><strong>Algorithms obey whatever event you feed them:</strong> If your browser pixel fires on unverified form clicks or double-counts reloads, Meta actively hunts low-intent clickers who never pay.</li>
                <li><strong>Deduplication is mandatory:</strong> Pairing browser Pixel + server-side CAPI without identical <code>event_id</code> keys inflates reported trials by 30% to 110%.</li>
                <li><strong>7 days to clean truth:</strong> Syncing deduplicated server CAPI, Google Enhanced Conversions, GA4, and PostHog to Stripe gives every ad campaign a clean revenue compass before Wave 1 creatives launch.</li>
              </ul>
            </div>

            <p>
              Walk into almost any struggling SaaS ad account and you will witness the exact same Monday standup argument: Ads Manager celebrates 94 new trials at $24 each, while Stripe shows MRR barely moved.
            </p>
            <p>
              Founders usually blame creative fatigue or audience targeting first. Yet in over 70% of accounts we audit, the true culprit sits underneath the creative: <strong>broken conversion feedback training the ad algorithm to hunt the wrong humans.</strong>
            </p>

            <h2 id="sec-poison">1. How junk-trial pixel poisoning happens</h2>
            <p>
              Modern ad platforms are ruthless pattern-matching machines. When you optimize a campaign for a browser <code>CompleteRegistration</code> event that fires whenever someone enters a disposable email or refreshes an onboarding URL twice, Meta concludes that bots and freebie-hunters are your ideal customer profile and bids aggressively to find thousands more like them.
            </p>

            <div class="data-receipt">
              COMMON SAAS TRACKING BREAKS (128-SCENARIO AUDIT)<br>
              ------------------------------------------------<br>
              01. Missing event_id deduplication ... Browser + Server counted twice<br>
              02. iOS / Safari ITP cookie drop ..... 28% to 38% of real trials lost<br>
              03. Premature button-click trigger ... Fires on validation error<br>
              04. OAuth redirect attribution break . Google/GitHub login strips UTMs<br>
              05. Zero Stripe-to-PostHog feedback .. Ad platform blind to paid upgrades
            </div>

            <div class="inline-monster-cta">
              <div>{MONSTER_EYE_BADGE}</div>
              <div>
                <span class="mono" style="font-size:11px;color:#FFD400;font-weight:700;">DAY-7 ATTRIBUTION REPAIR</span>
                <div style="font-family:var(--font-campaign);font-weight:800;font-size:21px;line-height:1.15;margin-top:4px;">Stop scaling ads on polluted conversion signals. We wire server CAPI + PostHog in 7 days.</div>
                <div class="cta-row" style="margin-top:14px;">
                  <button class="btn btn-yellow" style="padding:9px 18px;font-size:13px;" type="button" data-open-drawer="brief-drawer">Book a Tracking &amp; Creative Audit →</button>
                  <a class="text-cta on-dark" href="../services/growth-foundation.html">See 60-Day Foundation →</a>
                </div>
              </div>
            </div>

            <h2 id="sec-day7">2. Our 7-day server-side CAPI + PostHog architecture</h2>
            <p>
              In Chapter 02 of every 60-Day Growth Foundation, our systems lead strips out fragile button-click triggers and wires server-side events straight from your authenticated backend. Every real workspace creation generates one deterministic <code>event_id</code> shared across browser and server CAPI, lifting Meta Event Match Quality above 8.5/10 while preserving original UTMs across Google and GitHub OAuth redirects.
            </p>

            <h2 id="sec-qa">3. Four checks your engineering lead can run this afternoon</h2>
            <p>
              Compare your last 14 days of Meta + Google reported signups against verified database user rows. Test a signup using Google OAuth in an incognito Safari tab and verify whether original <code>utm_source</code> and <code>fbclid</code> parameters survive into PostHog and Stripe metadata. If the numbers diverge by more than 8%, fix the pipe before spending another dollar scaling creative.
            </p>
          </div>

          <aside class="blog-sidebar" aria-label="Newsletter and vault">
            <div class="newsletter-box">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
                <div style="width:36px;height:36px;flex-shrink:0;">{MINI_EYE}</div>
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
              <span class="pill" style="font-size:11px;">₹299 · $9 QA Pack</span>
              <h3 class="h-card" style="font-size:18px;color:#FFFFFF;margin-top:10px;">128 Tracking QA Scenarios</h3>
              <p class="muted-dark" style="font-size:13px;margin:6px 0 16px;">Audit duplicate CAPI fires, OAuth UTM drops, and PostHog syncs yourself.</p>
              <a class="btn btn-yellow" style="width:100%;" href="../lab/index.html#skills">Inspect QA Pack →</a>
            </div>
          </aside>
        </div>

        <div style="margin-top:52px;padding-top:34px;border-top:1px solid rgba(15,20,28,0.1);">
          <span class="mono" style="font-size:11.5px;font-weight:700;color:#525866;">CONTINUE READING</span>
          <div class="bespoke-row" style="margin-top:14px;">
            <a class="glass-light" style="padding:22px;display:block;" href="./meta-ads-saas-math.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">PAID ACQUISITION</span>
              <h3 class="h-card" style="margin-top:8px;">Why a $50/day Meta budget cannot fight a $13 Google keyword →</h3>
            </a>
            <a class="glass-light" style="padding:22px;display:block;" href="./chatgpt-sponsored-ads-study.html">
              <span class="mono" style="font-size:11px;color:var(--yan-red);font-weight:700;">AI SEARCH</span>
              <h3 class="h-card" style="margin-top:8px;">Inside 5,500+ ChatGPT sponsored cards across 1,824 brands →</h3>
            </a>
          </div>
        </div>
      </div>
    </article>
'''

render_page(
    "blogs/junk-trial-pixel-capi-fix.html",
    "The Junk-Trial Trap: Fixing Duplicate Meta Pixels & CAPI in 7 Days",
    "How duplicate browser pixels and OAuth UTM drops poison B2B SaaS ad accounts, and how our 7-day server-side CAPI and PostHog architecture fixes it.",
    CAPI_ARTICLE,
    active_nav="blogs"
)


# ==================== 3. CUSTOM BRANDED 404 PAGE (404.html) ====================
NOT_FOUND_BODY = '''
    <section class="sub-hero dark">
      <div class="wrap split-2">
        <div>
          <span class="pill pill-red">404 · Route Missing</span>
          <h1 class="h-poster" style="margin-top:16px;color:#FFFFFF;">Even our monster eye could not find this URL<span class="red-sq"></span></h1>
          <p class="lead-serif muted-dark" style="margin-top:16px;">
            Either someone moved the link or an attribution parameter went rogue. Jump straight into our live vaults or studio packages below.
          </p>
          <div class="cta-row" style="margin-top:26px;">
            <a class="btn btn-yellow btn-lg" href="./index.html">Back to Homepage →</a>
            <a class="text-cta on-dark" href="./lab/ad-library.html">13,000+ Ad Library →</a>
            <a class="text-cta on-dark" href="./blogs/index.html#gtm">520 Open GTM Playbooks →</a>
          </div>
        </div>
        <div class="vault-art-frame">
          <img src="./assets/img/lab_burglar_v3.jpg" alt="Editorial studio burglar lifting a creative hook" width="1280" height="720">
        </div>
      </div>
    </section>
'''

render_page(
    "404.html",
    "404 · Page Not Found",
    "This URL moved or does not exist. Explore You Are Noticed Studio, our 13,000+ Ad Library, and 520 Open SaaS GTM Playbooks.",
    NOT_FOUND_BODY,
    include_platforms=False
)

print("Part 3 complete: 2 full 3-column research essays + custom 404 page built.")
