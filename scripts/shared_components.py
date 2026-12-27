import os

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))

HEAD_FONTS = '''  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Geist:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&display=swap" rel="stylesheet">'''

HEADER_EYE = '''<svg class="brand-eye" data-monster-eye viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <rect x="4" y="4" width="112" height="112" rx="22" fill="#080808"/>
          <path d="M22 62 C26 30, 50 18, 60 18 C70 18, 94 30, 98 62 C94 84, 76 96, 60 96 C44 96, 26 84, 22 62 Z" fill="#FFD400"/>
          <circle cx="60" cy="56" r="24" fill="#FFFFFF" stroke="#080808" stroke-width="4.5"/>
          <g class="yan-eye-pupil">
            <circle cx="60" cy="56" r="12" fill="#080808"/>
            <circle cx="65" cy="51" r="4.2" fill="#FFFFFF"/>
            <rect x="52" y="61" width="5" height="5" fill="#EF001D"/>
          </g>
          <path d="M18 96 L32 82 L44 96 M76 96 L88 82 L102 96" stroke="#FFD400" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
        </svg>'''

PERCH_EYE = '''<svg class="p-perch" data-monster-eye xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 148" fill="none" aria-hidden="true">
              <path d="M 71 21 C 86 6 115 4 133 15 C 136 17 134 23 129 21 C 114 14 89 16 76 26 C 72 28 68 24 71 21 Z" fill="#080808"/>
              <path d="M 44 132 C 41 122 41 112 45 103 Q 34 99 31 92 Q 40 90 47 86 Q 35 77 35 68 Q 45 69 54 67 Q 45 53 49 44 Q 59 50 67 51 Q 63 35 73 29 Q 81 39 88 43 Q 93 26 108 24 Q 106 37 111 41 Q 125 29 139 34 Q 133 46 135 52 Q 150 45 159 55 Q 149 64 148 70 Q 163 69 169 80 Q 157 86 154 91 Q 166 95 166 105 Q 155 106 152 109 C 156 116 157 124 156 132 Z" fill="#080808"/>
              <circle cx="100" cy="87" r="34" fill="#FFFFFF" stroke="#080808" stroke-width="5.5"/>
              <g class="yan-eye-pupil">
                <circle cx="106" cy="86" r="21.5" fill="#FFD400"/>
                <circle cx="108" cy="86" r="12" fill="#EF001D"/>
                <circle cx="108" cy="86" r="4.8" fill="#080808"/>
                <path d="M 106 86 L 128 70 A 26 26 0 0 1 131 85 Z" fill="#FFFFFF"/>
              </g>
              <path d="M 18 134 C 16 121 22 111 33 111 C 43 111 52 117 55 128 C 57 134 55 139 51 140 C 48 140 46 136 45 131 C 44 138 40 142 36 142 C 32 142 30 137 30 131 C 28 137 24 141 21 140 C 18 139 18 137 18 134 Z" fill="#080808" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round"/>
              <path d="M 182 134 C 184 121 178 111 167 111 C 157 111 148 117 145 128 C 143 134 145 139 149 140 C 152 140 154 136 155 131 C 156 138 160 142 164 142 C 168 142 170 137 170 131 C 172 137 176 141 179 140 C 182 139 182 137 182 134 Z" fill="#080808" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round"/>
            </svg>'''

def calc_widget_html(root=".", section_id="calculator", heading="Check if your ad budget clears the market floor", sub="Move three sliders to see real Meta and Google auction math in 20 seconds. Zero hype, zero guesswork."):
    return f'''
    <section class="band band-pearl-calc" id="{section_id}" data-calc-widget>
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div style="max-width:740px;">
            <span class="pill pill-dark">Honest Auction Math</span>
            <h2 class="h-editorial" style="margin-top:14px;color:#0E0D14;">{heading}<span class="red-sq"></span></h2>
            <p class="muted" style="margin:12px 0 0;font-size:16.5px;">{sub}</p>
          </div>
          <div class="seg-switch" role="group" aria-label="Calculator currency">
            <button class="seg-btn" type="button" data-calc-curr="USD" aria-pressed="true">USD ($)</button>
            <button class="seg-btn" type="button" data-calc-curr="INR" aria-pressed="false">INR (₹)</button>
          </div>
        </div>

        <div class="calc-grid">
          <div class="calc-card-light calc-panel">
            <div class="calc-explain">
              <strong>How this math works in plain English:</strong><br>
              1. Meta clicks typically cost about <strong>35% less</strong> than Google Search clicks in the same SaaS category.<br>
              2. Meta needs roughly <strong>50 signups per week</strong> to exit learning cleanly. Spend below that floor and algorithms guess.<br>
              3. Stronger creative and landing pages trim <strong>cost per signup by 15% to 25%</strong>. Free-to-paid conversion still depends on your app onboarding.
            </div>

            <div class="slider-block">
              <div class="slider-top">
                <label>1. What does one Google Search click cost in your category?</label>
                <output data-out-cpc>$8.00</output>
              </div>
              <input data-calc-cpc type="range" min="1" max="25" step="0.5" value="8" aria-label="Category Google Search CPC">
              <div class="slider-help">Competitive CRM or checkout software runs $10 to $18 per click. Niche B2B tools run $2 to $6 per click.</div>
            </div>

            <div class="slider-block">
              <div class="slider-top">
                <label>2. Monthly paid ad budget (media spend only)?</label>
                <output data-out-budget>$4,500</output>
              </div>
              <input data-calc-budget type="range" min="500" max="30000" step="250" value="4500" aria-label="Monthly ad spend">
              <div class="slider-help">Separate from studio fees. Competing head-on against giants like Shopify needs $150 to $200/day minimum.</div>
            </div>

            <div class="slider-block" style="margin-bottom:0;">
              <div class="slider-top">
                <label>3. Out of 100 landing-page visitors, how many sign up?</label>
                <output data-out-cvr>12%</output>
              </div>
              <input data-calc-cvr type="range" min="3" max="40" step="1" value="12" aria-label="Landing page signup rate">
              <div class="slider-help">Typical SaaS pages sit around 5% to 10%. Strong hooks and focused pages hit 15% to 25% (up to 40% on breakout free tools).</div>
            </div>
          </div>

          <div class="calc-card-readout calc-panel" style="display:flex;flex-direction:column;justify-content:space-between;">
            <div>
              <div class="mono" style="font-size:11.5px;color:#5B21B6;font-weight:700;letter-spacing:0.06em;margin-bottom:10px;">YOUR AUCTION READOUT</div>
              <span data-res-status class="pill pill-red">Too Early for Paid Ads: Start with You Are Noticed Lab</span>

              <div class="calc-kpi-grid">
                <div class="calc-kpi">
                  <div class="ck-lbl">Estimated Meta Click Cost</div>
                  <div class="ck-val" data-res-meta-cpc>$5.20</div>
                  <div class="ck-sub">35% below Search CPC</div>
                </div>
                <div class="calc-kpi">
                  <div class="ck-lbl">Estimated Cost Per Signup</div>
                  <div class="ck-val" data-res-cps>$43</div>
                  <div class="ck-sub">Before creative optimization</div>
                </div>
                <div class="calc-kpi">
                  <div class="ck-lbl">Expected Weekly Signups</div>
                  <div class="ck-val" data-res-wk>24 signups/wk</div>
                  <div class="ck-sub">Meta learns fastest at 50+/wk</div>
                </div>
                <div class="calc-kpi">
                  <div class="ck-lbl">7-Day Learning Floor</div>
                  <div class="ck-val" data-res-floor>$9,382/mo</div>
                  <div class="ck-sub">Exact 50 signups/week budget</div>
                </div>
              </div>

              <p data-res-note style="margin:0;font-size:15px;line-height:1.62;color:#262530;">At 24 signups per week, Meta cannot collect enough conversion signals to optimize (it needs roughly 50 per week). Hold off on paid ads and use our free 13,000+ Ad Library, SEO plugins, and organic video tools first.</p>
            </div>

            <div class="cta-row" style="margin-top:24px;">
              <a class="btn btn-ink" href="{root}/pricing/index.html">See What Working With Us Costs →</a>
              <button class="text-cta" type="button" data-open-drawer="brief-drawer">Request a 24h competitor audit</button>
            </div>
          </div>
        </div>
      </div>
    </section>'''

def faq_section_html(eyebrow, heading, items, band_cls="band band-paper b-top"):
    rows = []
    for idx, (q, a) in enumerate(items):
        open_attr = " open" if idx == 0 else ""
        rows.append(f'''
          <details class="faq-item"{open_attr}>
            <summary class="faq-q"><span>{q}</span><span class="faq-icon" aria-hidden="true">+</span></summary>
            <div class="faq-a">{a}</div>
          </details>''')
    return f'''
    <section class="{band_cls}">
      <div class="wrap faq-wrap">
        <div style="text-align:center;">
          <span class="pill pill-dark">{eyebrow}</span>
          <h2 class="h-editorial" style="margin-top:14px;">{heading}<span class="red-sq"></span></h2>
        </div>
        <div class="faq-list">
          {''.join(rows)}
        </div>
      </div>
    </section>'''

def testimonials_band_html(variant="saas", band_cls="band band-white b-bot"):
    if variant == "agency":
        eyebrow = "Agency Partner Stories"
        heading = "Why agency owners plug our pod behind their retainers"
        videos = [
            ("1:55 · AGENCY PARTNER", '"Scaled 4 B2B SaaS retainers without adding 3 full-time editors."', "Managing Partner · Performance Marketing Agency, Mumbai", "v3"),
            ("2:12 · WHITE-LABEL POD", '"48-hour video turnarounds cut our client churn to zero this year."', "Founder · Paid Media Boutique, Dubai", "v1"),
            ("1:48 · FILM MARGIN", '"Closed two Flagship Launch Films and netted 20% pure wholesale margin."', "Creative Director · B2B Growth Shop, Bengaluru", "v2"),
        ]
        quotes = [
            ('"Zero client poaching, clean unbranded project files, and hooks that actually beat our in-house baselines."', "Founder, Paid Acquisition Agency (Delhi NCR)"),
            ('"Pairing Kinomat Multi-Account with their 48-hour pod turned B2B video from our bottleneck into our best upsell."', "Co-Founder, SaaS Demand Agency (London / Bengaluru)"),
            ('"Our account managers drop a brief on Tuesday and present finished 9:16 and 1:1 masters by Thursday."', "Head of Delivery, Growth Agency (UAE)"),
        ]
    else:
        eyebrow = "Founder Proof"
        heading = "What founders say once attribution and creative click"
        videos = [
            ("1:42 · ANALYTICS SAAS", '"Rebuilt CAPI in week one, then trimmed qualified signup cost 22%."', "Co-Founder · B2B Analytics SaaS, Bengaluru", "v1"),
            ("2:08 · WORKFLOW SAAS", '"Turned weekly sales calls into 18 live video ads in 30 days."', "Founder · Workflow Automation SaaS, Dubai", "v2"),
            ("1:54 · FINOPS SAAS", '"Day-3 auction math saved us from burning ₹4L on an underfunded keyword war."', "CEO · FinOps Platform, Mumbai", "v3"),
        ]
        quotes = [
            ('"Day-7 server CAPI caught 38% of OAuth signups that our old browser pixel completely missed."', "CTO, Developer Tools SaaS"),
            ('"They read our support tickets and turned real buyer frustrations into our highest-converting Reels."', "Head of Growth, B2B Billing SaaS"),
            ('"Working directly with Arup, Sumit, and Abhijeet shaved weeks of telephone-game off our launch."', "Founder, Vertical AI SaaS"),
        ]

    v_html = "".join([f'''
          <article class="video-card">
            <button class="video-thumb" type="button" data-video-id="{vid}" aria-label="Play story">
              <div><div class="play-circle" aria-hidden="true">▶</div><div class="mono" style="font-size:11px;color:#FFD400;margin-top:12px;">{tag}</div></div>
            </button>
            <div class="video-caption"><strong style="font-size:15px;">{q}</strong><span class="muted-dark" style="font-size:12.5px;">{who}</span></div>
          </article>''' for tag, q, who, vid in videos])

    q_html = "".join([f'''
          <article class="love-card"><div><div class="love-stars">★★★★★</div><p class="quote-text" style="margin-top:8px;">{q}</p></div><div><strong style="display:block;font-size:13px;">{who}</strong></div></article>''' for q, who in quotes])

    return f'''
    <section class="{band_cls}">
      <div class="wrap">
        <span class="pill">{eyebrow}</span>
        <h2 class="h-editorial" style="margin-top:14px;">{heading}<span class="red-sq"></span></h2>
        <div class="video-grid">{v_html}</div>
        <div class="love-wall">{q_html}</div>
      </div>
    </section>'''

def agency_sim_html(section_id="agency-margin-sim"):
    return f'''
    <section class="band band-pearl-calc" id="{section_id}" data-agency-sim>
      <div class="wrap">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;">
          <div style="max-width:720px;">
            <span class="pill pill-dark">Interactive Agency Margin Simulator</span>
            <h2 class="h-editorial" style="color:#0E0D14;margin-top:14px;">Calculate your monthly creative payroll savings<span class="red-sq"></span></h2>
            <p class="muted" style="margin:10px 0 0;font-size:16px;">Slide your active SaaS client count and quarterly Flagship Film upsells to compare hiring in-house editors against our 48-hour white-label pod.</p>
          </div>
          <div class="seg-switch" role="group" aria-label="Agency currency">
            <button class="seg-btn" type="button" data-ag-curr="INR" aria-pressed="true">INR (₹)</button>
            <button class="seg-btn" type="button" data-ag-curr="USD" aria-pressed="false">USD ($)</button>
          </div>
        </div>

        <div class="calc-grid">
          <div class="calc-card-light calc-panel">
            <div class="slider-block">
              <div class="slider-top">
                <label>1. Active SaaS client accounts needing monthly ads?</label>
                <output data-ag-out-clients>3 SaaS clients (1 pod)</output>
              </div>
              <input data-ag-clients type="range" min="1" max="9" step="1" value="3" aria-label="Active SaaS client accounts">
              <div class="slider-help">Each Partner Pod covers up to 3 client brands (10 videos + 25 statics/month total on a 48-hour SLA).</div>
            </div>

            <div class="slider-block" style="margin-bottom:0;">
              <div class="slider-top">
                <label>2. Flagship Ad Film upsells closed per quarter?</label>
                <output data-ag-out-films>1 film / quarter</output>
              </div>
              <input data-ag-films type="range" min="0" max="4" step="1" value="1" aria-label="Quarterly flagship ad film upsells">
              <div class="slider-help">You keep a guaranteed 20% wholesale partner margin on every Flagship Commercial Film we produce under your banner.</div>
            </div>
          </div>

          <div class="calc-card-readout calc-panel">
            <div class="mono" style="font-size:11.5px;color:#5B21B6;font-weight:700;letter-spacing:0.06em;">YOUR AGENCY ECONOMICS</div>
            <div class="calc-kpi-grid">
              <div class="calc-kpi">
                <div class="ck-lbl">In-House Payroll Equivalent</div>
                <div class="ck-val" data-ag-inhouse>₹2,80,000/mo</div>
                <div class="ck-sub">Editors + CD oversight</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">White-Label Pod Rate</div>
                <div class="ck-val" data-ag-pod>₹1,10,000/mo</div>
                <div class="ck-sub">48h SLA · Signed NDA</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">Monthly Payroll Saved</div>
                <div class="ck-val" style="color:#0D8A4E;" data-ag-saved>₹1,70,000/mo</div>
                <div class="ck-sub">Zero recruiting overhead</div>
              </div>
              <div class="calc-kpi">
                <div class="ck-lbl">20% Film Upsell Profit</div>
                <div class="ck-val" style="color:#5B21B6;" data-ag-bonus>+₹50,000/qtr</div>
                <div class="ck-sub">Pure wholesale agency margin</div>
              </div>
            </div>
            <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer" style="width:100%;">Lock In Agency Partner Rates →</button>
          </div>
        </div>
      </div>
    </section>'''

def platforms_band_html():
    return '''
    <section class="platforms-band" aria-label="Platform ecosystem and measurement stack">
      <div class="wrap" style="text-align:center;">
        <div class="mono" style="font-size:11.5px;color:#52525E;font-weight:700;letter-spacing:0.08em;">PLATFORM ECOSYSTEM &amp; VERIFIED MEASUREMENT STACK</div>
        <div class="platform-logo-grid">
          <div class="platform-logo-card">
            <svg viewBox="0 0 120 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <path d="M18 11C13.5 11 10 15.2 10 20C10 24.4 12.8 27 16.2 27C19.1 27 21.3 24.9 24.4 20.3L26 17.9L27.6 20.3C30.7 24.9 32.9 27 35.8 27C39.2 27 42 24.4 42 20C42 15.2 38.5 11 34 11C30.8 11 28.4 13.1 26 16.5C23.6 13.1 21.2 11 18 11Z" stroke="#0081FB" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
              <text x="50" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">Meta</text>
            </svg>
            <span>Meta Business Partner</span>
          </div>

          <div class="platform-logo-card">
            <svg viewBox="0 0 132 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <path d="M30.6 18.3C30.6 17.4 30.5 16.6 30.3 15.8H19V20.5H25.5C25.2 22.1 24.3 23.4 23 24.3V27.4H26.9C29.2 25.3 30.6 22.1 30.6 18.3Z" fill="#4285F4"/>
              <path d="M19 30C22.3 30 25 28.9 26.9 27.1L23 24.1C21.9 24.8 20.6 25.3 19 25.3C15.9 25.3 13.3 23.2 12.3 20.4H8.3V23.5C10.3 27.4 14.3 30 19 30Z" fill="#34A853"/>
              <path d="M12.3 20.4C12 19.6 11.9 18.8 11.9 18C11.9 17.2 12 16.4 12.3 15.6V12.5H8.3C7.5 14.1 7 16 7 18C7 20 7.5 21.9 8.3 23.5L12.3 20.4Z" fill="#FBBC05"/>
              <path d="M19 10.7C20.8 10.7 22.4 11.3 23.6 12.5L27.1 9C25 7.1 22.3 6 19 6C14.3 6 10.3 8.6 8.3 12.5L12.3 15.6C13.3 12.8 15.9 10.7 19 10.7Z" fill="#EA4335"/>
              <text x="38" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">Google</text>
            </svg>
            <span>Google Partner</span>
          </div>

          <div class="platform-logo-card">
            <svg viewBox="0 0 128 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="19" cy="18" r="10" stroke="#34A853" stroke-width="3.2"/>
              <path d="M16 13.5L24 18L16 22.5V13.5Z" fill="#4285F4"/>
              <text x="36" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">DV360</text>
            </svg>
            <span>Display &amp; Video 360</span>
          </div>

          <div class="platform-logo-card">
            <svg viewBox="0 0 128 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <rect x="8" y="7" width="22" height="22" rx="6" fill="#0081FB"/>
              <path d="M14 18.5L17.5 22L24.5 14.5" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
              <text x="37" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">CAPI</text>
            </svg>
            <span>Meta Server-Side CAPI</span>
          </div>

          <div class="platform-logo-card">
            <svg viewBox="0 0 140 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <rect x="8" y="17" width="5" height="11" rx="1.5" fill="#F54E00"/>
              <rect x="16" y="12" width="5" height="16" rx="1.5" fill="#1D4AFF"/>
              <rect x="24" y="7" width="5" height="21" rx="1.5" fill="#F9BD2B"/>
              <text x="36" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">PostHog</text>
            </svg>
            <span>PostHog Certified Stack</span>
          </div>

          <div class="platform-logo-card">
            <svg viewBox="0 0 126 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <rect x="8" y="7" width="22" height="22" rx="6" fill="#635BFF"/>
              <path d="M15 21.5C15 22.7 16.4 23.4 18.4 23.4C20.5 23.4 22 22.4 22 20.8C22 17.6 15.4 18.5 15.4 15.3C15.4 13.7 16.9 12.7 19 12.7C20.8 12.7 22.2 13.3 22.7 14" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>
              <text x="37" y="23" font-family="Geist, sans-serif" font-weight="800" font-size="15" fill="#0E0D14">Stripe</text>
            </svg>
            <span>Stripe Revenue Sync</span>
          </div>
        </div>
      </div>
    </section>'''

def render_page(rel_path, title, desc, body_html, active_nav="", include_platforms=True, extra_drawers=""):
    is_root = "/" not in rel_path
    root = "." if is_root else ".."
    def curr(name):
        return ' aria-current="page"' if active_nav == name else ''

    plat_html = platforms_band_html() if include_platforms else ""

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} · You Are Noticed</title>
  <meta name="description" content="{desc}">
  <link rel="icon" type="image/svg+xml" href="{root}/assets/img/favicon.svg">
  <meta property="og:title" content="{title} · You Are Noticed">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{root}/assets/img/hero_saas_peeping_v3.jpg">
  <meta name="twitter:card" content="summary_large_image">
{HEAD_FONTS}
  <link rel="stylesheet" href="{root}/assets/css/tokens.css">
  <link rel="stylesheet" href="{root}/assets/css/site.css">
</head>
<body>

  <header class="site-nav">
    <div class="wrap nav-inner">
      <a href="{root}/index.html" class="brand-link" aria-label="You Are Noticed home">
        {HEADER_EYE}
        <span class="brand-name">You Are Noticed<span class="red-sq"></span></span>
      </a>

      <nav class="nav-menu" aria-label="Primary navigation">
        <div class="nav-item">
          <button class="nav-trigger" type="button" aria-haspopup="true">Services ▾</button>
          <div class="nav-dropdown">
            <a class="dd-link" href="{root}/services/growth-foundation.html">
              <strong>60-Day Growth Foundation</strong>
              <span>Tracking, ads, AI SEO, avatars and video pipelines built in 60 days.</span>
            </a>
            <a class="dd-link" href="{root}/services/launch-amplifier.html">
              <strong>30-Day Launch &amp; Amplifier</strong>
              <span>Hero launch film, creator wave and conversion push.</span>
            </a>
            <a class="dd-link" href="{root}/services/growth-team.html">
              <strong>Growth Team</strong>
              <span>Dedicated creative director, ads, SEO and 24h SLA.</span>
            </a>
            <a class="dd-link" href="{root}/services/ai-ad-films.html">
              <strong>Flagship Ad Films</strong>
              <span>Commercial-grade creative films with zero physical shoots.</span>
            </a>
            <a class="dd-link" href="{root}/services/agency-partner.html">
              <strong>Agency Partner Program</strong>
              <span>White-label SaaS creative pod built for modern agencies.</span>
            </a>
          </div>
        </div>

        <div class="nav-item">
          <button class="nav-trigger" type="button" aria-haspopup="true">Solutions ▾</button>
          <div class="nav-dropdown">
            <a class="dd-link" href="{root}/solutions/established-saas.html">
              <strong>Established SaaS</strong>
              <span>You have revenue. Fix attribution leaks and scale predictably.</span>
            </a>
            <a class="dd-link" href="{root}/solutions/early-builders.html">
              <strong>Early-Stage Founders</strong>
              <span>Build traction lean with free ad breakdowns, plugins and Kinomat.</span>
            </a>
            <a class="dd-link" href="{root}/solutions/agencies.html">
              <strong>Modern Agencies</strong>
              <span>Scale client creative volume without adding full-time payroll.</span>
            </a>
          </div>
        </div>

        <a class="nav-a" href="{root}/work/index.html"{curr('work')}>Work</a>

        <div class="nav-item">
          <button class="nav-trigger" type="button" aria-haspopup="true">Lab ▾</button>
          <div class="nav-dropdown">
            <a class="dd-link" href="{root}/lab/index.html">
              <strong>You Are Noticed Lab Hub</strong>
              <span>Internal Claude &amp; ChatGPT growth plugins, QA packs and tools.</span>
            </a>
            <a class="dd-link" href="{root}/lab/kinomat.html">
              <strong>Kinomat Desktop App</strong>
              <span>100% local Mac &amp; Windows AI video production machine.</span>
            </a>
            <a class="dd-link" href="{root}/lab/ad-library.html">
              <strong>13,000+ Ad Library</strong>
              <span>Meta, ChatGPT Sponsored Cards, E-commerce and SaaS ad vault.</span>
            </a>
          </div>
        </div>

        <a class="nav-a" href="{root}/pricing/index.html"{curr('pricing')}>Pricing</a>

        <div class="nav-item">
          <button class="nav-trigger" type="button" aria-haspopup="true">Resources ▾</button>
          <div class="nav-dropdown">
            <a class="dd-link" href="{root}/blogs/index.html#gtm">
              <strong>520+ GTM Playbooks</strong>
              <span>Steal exact pricing wedges and growth loops from 520+ real SaaS companies.</span>
            </a>
            <a class="dd-link" href="{root}/blogs/index.html">
              <strong>Blogs &amp; Research</strong>
              <span>Unfiltered teardowns on why ads stall, where budgets leak, and who owns AI search.</span>
            </a>
          </div>
        </div>

        <a class="nav-a" href="{root}/about/index.html"{curr('about')}>About</a>
      </nav>

      <div class="nav-right">
        <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer">Get My Product Noticed</button>
        <button id="mobile-nav-btn" class="mobile-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav-panel">Menu</button>
      </div>
    </div>

    <div id="mobile-nav-panel" class="mobile-nav-panel">
      <div class="mob-group">
        <h5>SERVICES</h5>
        <div class="mob-links">
          <a href="{root}/services/growth-foundation.html">60-Day Growth Foundation</a>
          <a href="{root}/services/launch-amplifier.html">30-Day Launch &amp; Amplifier</a>
          <a href="{root}/services/growth-team.html">Growth Team</a>
          <a href="{root}/services/ai-ad-films.html">Flagship Ad Films</a>
          <a href="{root}/services/agency-partner.html">Agency Partner Program</a>
        </div>
      </div>
      <div class="mob-group">
        <h5>SOLUTIONS, LAB &amp; RESOURCES</h5>
        <div class="mob-links">
          <a href="{root}/solutions/established-saas.html">For Established SaaS</a>
          <a href="{root}/solutions/early-builders.html">For Early-Stage Founders</a>
          <a href="{root}/solutions/agencies.html">For Modern Agencies</a>
          <a href="{root}/lab/index.html">Lab Plugins Hub</a>
          <a href="{root}/lab/kinomat.html">Kinomat Desktop App</a>
          <a href="{root}/lab/ad-library.html">13,000+ Ad Library</a>
          <a href="{root}/blogs/index.html#gtm">520+ GTM Playbooks</a>
          <a href="{root}/blogs/index.html">Blogs</a>
          <a href="{root}/pricing/index.html">Pricing</a>
          <a href="{root}/work/index.html">Case Studies &amp; Ads</a>
          <a href="{root}/about/index.html">About Our Studio</a>
        </div>
      </div>
      <button class="btn btn-ink" type="button" data-open-drawer="brief-drawer" style="width:100%;">Get My Product Noticed</button>
    </div>
  </header>

  <main>
{body_html}
{plat_html}
  </main>

  <section class="prefooter-aurora" aria-label="Get started">
    <div class="wrap" style="max-width:780px;">
      <span class="pill">24-Hour Honest Fit Check</span>
      <h2 class="h-editorial" style="color:#FFFFFF;margin-top:16px;">Ready to make your category stare?</h2>
      <p class="muted-dark" style="margin:14px auto 26px;max-width:54ch;font-size:16px;">Share your website URL and monthly media range. We reply inside 24 hours with real auction math, even if the smartest move is starting free in our Lab.</p>
      <div class="cta-row" style="justify-content:center;">
        <button class="btn btn-yellow btn-lg" type="button" data-open-drawer="brief-drawer">Get My Product Noticed →</button>
        <a class="text-cta on-dark" href="{root}/pricing/index.html">Compare all pricing →</a>
      </div>
    </div>
  </section>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-cols">
        <div class="f-col">
          <div style="display:flex;align-items:center;gap:10px;margin-bottom:14px;">
            {HEADER_EYE}
            <strong style="font-family:var(--font-campaign);font-size:17px;color:#0E0D14;">You Are Noticed<span class="red-sq"></span></strong>
          </div>
          <p class="muted" style="margin:0 0 12px;font-size:13.5px;line-height:1.6;">Creative distribution studio for SaaS companies and modern agencies across India, UAE and global markets.</p>
          <div class="mono" style="font-size:12px;color:#52525E;">Bengaluru · Dubai (Remote)</div>
        </div>

        <div class="f-col">
          <h4>Services</h4>
          <ul>
            <li><a href="{root}/services/growth-foundation.html">60-Day Growth Foundation</a></li>
            <li><a href="{root}/services/launch-amplifier.html">30-Day Launch &amp; Amplifier</a></li>
            <li><a href="{root}/services/growth-team.html">Growth Team</a></li>
            <li><a href="{root}/services/ai-ad-films.html">Flagship Ad Films</a></li>
            <li><a href="{root}/services/agency-partner.html">Agency Partner Program</a></li>
          </ul>
        </div>

        <div class="f-col">
          <h4>Solutions</h4>
          <ul>
            <li><a href="{root}/solutions/established-saas.html">Established SaaS</a></li>
            <li><a href="{root}/solutions/early-builders.html">Early-Stage Founders</a></li>
            <li><a href="{root}/solutions/agencies.html">Modern Agencies</a></li>
            <li><a href="{root}/pricing/index.html">Pricing</a></li>
          </ul>
        </div>

        <div class="f-col">
          <h4>Lab &amp; Software</h4>
          <ul>
            <li><a href="{root}/lab/kinomat.html">Kinomat Desktop App</a></li>
            <li><a href="{root}/lab/ad-library.html">13,000+ Ad Library</a></li>
            <li><a href="{root}/lab/index.html#skills">Growth Plugins</a></li>
            <li><a href="{root}/index.html#calculator">Ad Budget Calculator</a></li>
          </ul>
        </div>

        <div class="f-col">
          <h4>GTM &amp; Studio</h4>
          <ul>
            <li><a href="{root}/blogs/index.html#gtm">520+ GTM Playbooks</a></li>
            <li><a href="{root}/blogs/index.html">Blogs &amp; Research</a></li>
            <li><a href="{root}/work/index.html">Case Studies &amp; Ads</a></li>
            <li><a href="{root}/about/index.html">About Our Studio</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-legal">
        <span>© 2027 You Are Noticed. All rights reserved.</span>
        <span>Creative Studio for SaaS &amp; Modern Agencies</span>
      </div>
    </div>

    <div class="footer-giant-word" aria-hidden="true">you are noticed<span class="red-sq"></span></div>
  </footer>

  <!-- DIRECT STUDIO BRIEF DRAWER (EXACT 6 QUALIFICATION QUESTIONS) -->
  <div id="brief-drawer" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="brief-title">
    <div class="drawer-panel">
      <div class="drawer-top">
        <div>
          <span class="pill">Direct Studio Brief · 6 Quick Questions</span>
          <h3 id="brief-title" class="h-sub" style="margin-top:8px;">Get My Product Noticed</h3>
        </div>
        <button class="drawer-close" type="button" data-close-drawer>Close ✕</button>
      </div>
      <p class="muted" style="margin:0;font-size:14px;">Answer 6 quick questions so Arup, Sumit, and Abhijeet can review your category math before replying inside 24 hours.</p>
      <form id="brief-form">
        <div class="field-group">
          <label for="bf-name">1. Your Name &amp; Role</label>
          <input id="bf-name" type="text" required placeholder="e.g. Rohan Mehta, Founder">
        </div>
        <div class="field-group">
          <label for="bf-email">2. Work Email</label>
          <input id="bf-email" type="email" required placeholder="you@company.com">
        </div>
        <div class="field-group">
          <label for="bf-url">3. Product or Agency Website URL</label>
          <input id="bf-url" type="url" required placeholder="https://yourproduct.com">
        </div>
        <div class="field-group">
          <label for="bf-persona">4. Which best describes your team right now?</label>
          <select id="bf-persona">
            <option>Established SaaS (100+ paying users, ready to scale)</option>
            <option>New SaaS / Preparing a Major Product Launch</option>
            <option>Modern Agency (white-label creative pod or Kinomat)</option>
            <option>Early-Stage Builder (under 100 users, exploring Lab/Kinomat)</option>
          </select>
        </div>
        <div class="field-group">
          <label for="bf-spend">5. Monthly paid media budget (separate from studio fee)?</label>
          <select id="bf-spend">
            <option>$5,000 to $15,000 / mo (₹4L to ₹12.5L / mo)</option>
            <option>$15,000+ / mo (₹12.5L+ / mo)</option>
            <option>$2,000 to $5,000 / mo (₹1.6L to ₹4L / mo)</option>
            <option>Under $2,000 / mo (exploring Lab, Kinomat or Film only)</option>
          </select>
        </div>
        <div class="field-group">
          <label for="bf-notes">6. Which engagement are you exploring &amp; what is blocking growth?</label>
          <textarea id="bf-notes" rows="3" required placeholder="e.g. 60-Day Growth Foundation: Meta CPA climbed 40% and CAPI does not match Stripe..."></textarea>
        </div>
        <button class="btn btn-ink btn-lg" type="submit" style="width:100%;">Send My 6-Point Brief →</button>
        <p id="brief-status" hidden style="margin:14px 0 0;padding:12px 14px;background:var(--yan-yellow);border:1.5px solid var(--yan-ink);border-radius:12px;font-size:13.5px;font-weight:600;"></p>
      </form>
    </div>
  </div>

  <!-- PRICING BREAKDOWN DRAWER -->
  <div id="breakdown-drawer" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="bd-title">
    <div class="drawer-panel">
      <div class="drawer-top">
        <div>
          <span class="pill">Line-By-Line Deliverable Math</span>
          <h3 id="bd-title" class="h-card" style="margin-top:8px;">Package Breakdown</h3>
        </div>
        <button class="drawer-close" type="button" data-close-drawer>Close ✕</button>
      </div>
      <p id="bd-sub" class="muted" style="margin:0;font-size:14px;"></p>
      <table class="breakdown-table">
        <thead><tr><th>Deliverable</th><th>Normal Hrs</th><th>Market Cost</th></tr></thead>
        <tbody id="bd-rows"></tbody>
      </table>
      <div id="bd-foot" style="background:var(--yan-paper);border:1px solid rgba(8,8,8,0.14);border-radius:14px;padding:16px;"></div>
      <button class="btn btn-ink btn-lg" type="button" data-open-drawer="brief-drawer" style="width:100%;">Start With This Plan →</button>
    </div>
  </div>

  <!-- WORK / CASE ARCHITECTURE DETAIL DRAWER -->
  <div id="work-detail-drawer" class="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="wk-m-title">
    <div class="drawer-panel">
      <div class="drawer-top">
        <div>
          <span id="wk-m-tag" class="pill">Case Architecture</span>
          <h3 id="wk-m-title" class="h-sub" style="margin-top:8px;">Project Breakdown</h3>
        </div>
        <button class="drawer-close" type="button" data-close-drawer>Close ✕</button>
      </div>
      <div style="background:linear-gradient(145deg,#130F1E 0%,#201633 100%);color:#FFFFFF;border-radius:16px;padding:20px;">
        <div class="mono" style="font-size:11px;color:#FFD400;">OPENING HOOK / CORE BOTTLENECK</div>
        <p id="wk-m-hook" style="margin:8px 0 0;font-size:15px;line-height:1.55;color:#F8FAFC;"></p>
      </div>
      <div>
        <strong class="mono" style="font-size:11.5px;color:var(--yan-red);">EXECUTION &amp; CREATIVE ARCHITECTURE</strong>
        <p id="wk-m-arch" class="muted" style="margin:6px 0 0;font-size:14.5px;line-height:1.6;"></p>
      </div>
      <div style="background:#FFF9DB;border:1px solid rgba(15,20,28,0.14);border-radius:14px;padding:16px;">
        <strong class="mono" style="font-size:11.5px;color:#0E0D14;">MEASUREMENT &amp; TARGET OUTCOME</strong>
        <p id="wk-m-kpi" style="margin:6px 0 0;font-size:14px;font-weight:600;color:#1E2430;"></p>
      </div>
      <button class="btn btn-ink btn-lg" type="button" data-open-drawer="brief-drawer" style="width:100%;">Build Something Similar For My Brand →</button>
    </div>
  </div>
{extra_drawers}
  <script src="{root}/assets/js/site.js"></script>
</body>
</html>
'''
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("Wrote:", full_path)
