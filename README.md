# You Are Noticed — Web Platform, Design System & Strategy Repo

Complete production front-end (**29 static HTML pages**), design token system, brand identity assets, page-generator scripts, and strategic positioning playbooks for **You Are Noticed** (`You Are Noticed Studio` + `You Are Noticed Lab` + `Kinomat Desktop`).

**Co-Founders:** Arup Chatterjee · Sumit Chakraborty · Abhijeet Chatterjee

---

## 1. Quick Start (Local Preview)

The production front-end inside [`site/`](./site) has **zero runtime dependencies** (pure semantic HTML5, modern CSS, and vanilla ES6 JavaScript with relative asset paths).

```bash
# Serve the 29-page site locally on http://localhost:8080
python3 -m http.server 8080 --directory site
```

Open **`http://localhost:8080`** in your browser.

### Rebuilding Shared Layouts Across All 29 Pages

Shared global components (top mega-navigation, mobile drawer, 6-question Direct Studio Brief drawer, Honest Auction Math calculator, Agency Margin Simulator, platform partner strip, and footer) are generated via Python in [`scripts/`](./scripts):

```bash
# Regenerate all 29 HTML files inside site/ from scripts/
python3 scripts/build_all.py
```

> If you migrate [`site/`](./site) into Next.js / Astro / Cloudflare Workers, lift the shared components from [`scripts/shared_components.py`](./scripts/shared_components.py), styles from [`site/assets/css/site.css`](./site/assets/css/site.css), and client interactions from [`site/assets/js/site.js`](./site/assets/js/site.js).

---

## 2. Repository Structure

```text
.
├── site/                                         # Complete 29-page production website
│   ├── index.html                                # Homepage (3D Hero, Auction Math, Bento, Vault, Pricing)
│   ├── 404.html                                  # Branded 404 route
│   ├── assets/
│   │   ├── css/site.css                          # Complete design system & component CSS
│   │   ├── js/site.js                            # Calculators, drawers, filters, ROI engine, 3D motion
│   │   └── img/                                  # 15 custom 3D & editorial artworks + favicon.svg
│   ├── services/                                 # 5 Studio Service Pages
│   │   ├── growth-foundation.html                # Step 1: 60-Day Growth Foundation (₹3.5L / ₹4.25L)
│   │   ├── launch-amplifier.html                 # Step 2: 30-Day Launch & Amplifier (₹2.25L + Hall of Fame)
│   │   ├── growth-team.html                      # Step 3: Monthly 4-Seat Growth Team (₹2.25L–₹3.5L/mo)
│   │   ├── ai-ad-films.html                      # Flagship Commercial AI Ad Films (14–21 days)
│   │   └── agency-partner.html                   # White-Label SaaS Creative Pod for Agencies (₹1.1L/mo)
│   ├── solutions/                                # 3 Buyer-Persona Solution Pages
│   │   ├── established-saas.html                 # Scaling & Funded SaaS
│   │   ├── early-builders.html                   # Early-Stage Builders & Bootstrappers
│   │   └── agencies.html                         # Modern Performance & Creative Agencies
│   ├── lab/                                      # You Are Noticed Lab & Products
│   │   ├── index.html                            # Lab Catalog (Free Vaults, AI Agents, QA Packs)
│   │   ├── ad-library.html                       # 13,000+ Ad Intelligence Library (Filterable + Email Gate)
│   │   └── kinomat.html                          # Dedicated Kinomat Desktop App Page + 12-Month ROI Calc
│   ├── work/index.html                           # Case Studies & Creative Ad Specs
│   ├── pricing/index.html                        # Full India (₹) / Global ($) Pricing & Comparison Matrix
│   ├── about/index.html                          # Studio Vision, Principles & Co-Founder Bios
│   └── blogs/                                    # 520+ Open GTM Playbooks Hub + 12 Standalone Articles
│       ├── index.html                            # GTM Playbooks & Research Hub (Region Filterable)
│       ├── meta-ads-saas-math.html               # Essay: Auction Math & 50-Signups/Week Learning Floor
│       ├── chatgpt-sponsored-ads-study.html      # Essay: Inside 5,500+ ChatGPT Sponsored Cards
│       ├── junk-trial-pixel-capi-fix.html        # Essay: Fixing Duplicate Meta Pixels & CAPI in 7 Days
│       └── gtm-{postman,storylane,mailmodo,alaan,pemo,qashio,attio,cursor,posthog}.html
├── scripts/                                      # Portable Python static-page generator scripts
│   ├── build_all.py                              # One-command build for all 29 HTML pages
│   ├── shared_components.py                      # Shared Header, Mega-Menus, Footer, Drawers, Calculators
│   └── build_pages_part{1,2,3,4}.py              # Page templates & content definitions
├── DESIGN.md                                     # Locked Design System specification (Typography, Tokens, Rules)
├── design-system/                                # Brand Guide PDF, Monster Eye SVGs, CSS/JSON Tokens, Type Lab
├── You_Are_Noticed_Team_Master_Plan_2027.html    # Internal Co-Founder Master Plan & Offer Economics
├── 01_You_Are_Noticed_Positioning_Playbook_v3.md # Brand Positioning & Offer Architecture Playbook
└── 02_You_Are_Noticed_Writing_and_Content_Persona_Playbook_v3.md
```

---

## 3. Design System & Typography Summary

Full specification lives in [`DESIGN.md`](./DESIGN.md) and [`design-system/tokens/`](./design-system/tokens):

- **Display / Poster Headlines (`--font-campaign`):** `Bricolage Grotesque` (700/800, tight `-0.035em` to `-0.04em` tracking) paired with the signature red square period (`.red-sq` — `#EF001D`, used strictly on declarative headlines, never after `?`).
- **Editorial Authority Headlines (`--font-editorial`):** `Newsreader` (500/600).
- **UI & Body Copy (`--font-heading` / `--font-body`):** `Geist` (400–800).
- **Metrics, Receipts & Prices (`--font-mono`):** `JetBrains Mono` (500/700).
- **Core Palette:**
  - Notice Yellow: `#FFD400` / `#FFD302`
  - Velvet Obsidian-Amethyst Dark Surfaces: `#0B0A10` -> `#151022` (with subtle violet/gold radial highlights — zero muddy navy blue)
  - Light Pearl-Champagne Surfaces: `#FAF9F5` / `#FDFCF9` -> `#F5F2FA`
  - Signal Red Accent: `#EF001D`
- **Strict Copy & UI Rules:**
  - **Zero em-dashes** anywhere in copy, CSS, or JS.
  - **Zero vertically stacked double-pill buttons:** always pair 1 primary pill button (`.btn`) with 1 inline side link (`.text-cta` inside `.cta-row` / `.p-actions`).

---

## 4. Interactive Front-End Modules & Backend Wiring Checklist

All front-end interactivity lives in [`site/assets/js/site.js`](./site/assets/js/site.js) via clean `data-*` attributes so backend endpoints can be attached without rewriting markup:

| Feature | Selector / Hook in `site.js` | Production Backend Task for Developer |
| :--- | :--- | :--- |
| **6-Question Direct Studio Brief** | `#brief-drawer`, `[data-brief-form]` | Wire `submit` POST to Supabase / Cloudflare Worker + Slack webhook notification (`#inbound-leads`). |
| **13,000+ Ad Library Email Gate** | `#email-gate-drawer`, `[data-email-gate-form]` | Connect passwordless email capture to ESP/Resend + unlock full Ad Library pagination API. |
| **Blog / GTM Weekly Newsletter** | `[data-newsletter-form]` | Connect email input to Listmonk / Resend / ConvertKit audience list. |
| **13,000+ Ad Vault Live Data** | `[data-ad-filter]`, `[data-ad-card]` in `lab/ad-library.html` | Connect internal ad breakdown database (Meta + ChatGPT + E-commerce + SaaS) via server-rendered pagination or API endpoint. |
| **520+ Open GTM Playbooks** | `[data-gtm-filter]`, `blogs/gtm-*.html` | Generate remaining programmatic GTM pages from internal GTM dataset (keep 100% open with zero login gate for SEO/AEO). |
| **Honest Auction Math Calculator** | `[data-auction-calc]` | Fully functional client-side (USD & INR modes, Meta `-35%` CPC rule, `50 signups/wk` 7-day learning floor). |
| **Kinomat 12-Month ROI Calculator** | `[data-kinomat-roi]` in `lab/kinomat.html` | Fully functional client-side (Single Brand `₹39k/$499` vs Agency `₹75k/$999`, INR & USD). Wire `Reserve Activation Key` to Stripe / Razorpay checkout or Feb 2027 waitlist table. |
| **Agency Margin Simulator** | `[data-agency-sim]` | Fully functional client-side (`₹1.1L/mo` / `$2,000/mo` pod cost vs agency client retainers + 20% film margin). |
| **India (`₹`) vs Global (`$`) Pricing** | `[data-currency-toggle]` | Fully functional client-side across Homepage, Pricing, and Service ledgers. Optional: auto-default via `CF-IPCountry` header (`IN` -> `inr`, else `usd`). |
