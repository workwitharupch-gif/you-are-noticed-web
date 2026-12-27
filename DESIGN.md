# DESIGN.md — You Are Noticed Design Language Constitution (v3.2 — LOCKED)

> **For every developer, designer, and AI coding agent working on `youarenoticed.com`, `lab.youarenoticed.com`, blog/GTM teardowns, or `Kinomat` marketing pages:** Read this file before writing a single line of CSS or HTML. This is the founder-locked v3.2 production constitution overriding all default AI templates.

---

## 1. Visual World & Aesthetic Direction

**World Name:** **Creative Rebellion × Ogilvy Editorial Precision** *(Wieden+Kennedy + Mother London + Stripe Press + Vercel/JetBrains engineering rigor).*

**Two Harmonious Modes of ONE System:**
1. **`You Are Noticed Studio` (`youarenoticed.com` — Persuade & Experience Mode):**
   * Alternating flat architectural color-block bands (`#FFFFFF` Gallery White · `#FFD400` Signal Yellow · `#080808` Ink Black · `#EF001D` Alert Red) with zero muddy gradients.
   * **Beat 1 (Above the Fold):** Unapologetic photorealistic × 3D satire (*Peeping-Laptop Founder Hero*) + sculptural `Bricolage Grotesque ExtraBold` headline ending with the signature **Alert Red square period (`■`)**.
   * **Beat 2 (One Scroll Down):** Quiet Ogilvy authority — crisp `Geist` structural headings, `Newsreader` editorial essays & teardowns, `JetBrains Mono` proof receipts, interactive 12-second Velvet Rope Qualifier, and live **Burn Test** math.
2. **`You Are Noticed Lab` (`lab.youarenoticed.com` — Operate & Read Mode):**
   * Dramatic Alert Red doorway (*"Leave the Ad. Steal the Question."* using `lab_burglar_v3.jpg`) opening into a calm Warm Paper (`#F6F4EF`) + Crisp White (`#FFFFFF`) + Ink Black (`#080808`) utility workbench.
   * Instant search, crisp filter tabs, high-density `Geist` + `JetBrains Mono` spec cards, and `Newsreader` serif reserved cleanly for long-form 520 SaaS GTM breakdowns & blog articles.

---

## 2. Color System (Exact 5-Color Discipline)

| Token | Hex | Role & Strict Rule |
|---|---|---|
| `--yan-ink` | `#080808` | Primary dark canvas, monster fur, display headlines, primary buttons, strong structural rules. |
| `--yan-white` | `#FFFFFF` | Quiet gallery reading surfaces, Studio masthead, blog article canvas, crane campaign plate. |
| `--yan-paper` | `#F6F4EF` | Warm editorial surface for Lab workbenches, qualifier panels, pull-quotes, subtle card separation. |
| `--yan-yellow` | `#FFD400` | Signature attention field (Hero stage, monster iris & app badge, active focus). **RULE: NEVER set yellow text on white or paper.** Always pair `#FFD400` with `#080808` ink. |
| `--yan-red` | `#EF001D` | Signature **square period (`■`)**, monster pupil, Zone-1 warnings, and the dramatic Lab Doorway band (`lab_burglar_v3.jpg`). |

---

## 3. Logo System — The Peeping Cyclops Monster-Eye Identity (LOCKED)

* **Retired:** Slanted 2004 arcade `UR Noticed` sticker (v01) AND sterile geometric CCTV square eye (v3.0 — killed as too safe/corporate).
* **Locked Flagship Identity (13 Pure Outlined Vector SVGs in `design-system/logos/`):**
  * **Monster Marks:** `yan-mark-color.svg` (Signal Yellow badge), `yan-mark-dark.svg` (Ink badge with white-furred cyclops), `yan-monster-cutout.svg` (transparent perchable mascot), `yan-mark-mono-black.svg`, `yan-mark-mono-white.svg`.
  * **Stacked Hero Lockups:** `yan-stacked-peeping-light.svg` / `yan-stacked-peeping-dark.svg` (Peeping Cyclops perched directly atop bespoke outlined `YOU ARE / NOTICED■`).
  * **Horizontal Navbar & Two-Door Sub-Brand Lockups:** `yan-wordmark-light.svg`, `yan-wordmark-dark.svg`, `yan-lockup-studio.svg` (+ `-dark`), `yan-lockup-lab.svg` (+ `-dark`).
  * **Interactive Web Signature:** Inline the masthead Peeping Cyclops SVG so `.yan-eye-pupil` smoothly tracks the visitor's pointer clamped to `±7px` (disabled under `prefers-reduced-motion: reduce`).
* **Curated Campaign / Merch Universe (`design-system/logo-concepts/`):** `02_staring_wordmark.jpg`, `03_keep_watch_fanged.jpg`, and `04_avant_garde_punk_eye.jpg` approved for YouTube bumpers, pitch covers, hoodies, and stickers.

---

## 4. Typography System — System A: The New-Age Ogilvy Press (LOCKED)

All four typefaces carry **100% free commercial SIL Open Font License (OFL)** via Google Fonts — ready across web, blogs, decks, Figma, Canva, HyperFrames, and Kinomat.

| Role | Typeface | Weight & Tracking | Usage Rules |
|---|---|---|---|
| **Campaign Poster Display** | `Bricolage Grotesque` *(optical 12..96)* | `800` · `-0.035em` · LH `0.94` | Sculptural Studio heroes (`YOU ARE / NOTICED■`), poster slams (`JUST ONE SMALL CHANGE■`), YouTube thumbnails. Quirky ink-trap character matching the Peeping Cyclops. Always ends with Alert Red `■`. Never italicize one word inside it. |
| **Long-Form Blogs & Editorial** | `Newsreader` *(optical-size variable serif)* | `400 / 500 / 600 / 700` + Italic · LH `1.74` | **Dedicated editorial voice** for 2,000–4,000 word SaaS GTM teardowns, Ogilvy blog titles, pull-quotes, and long-form essays (`64–68ch` measure, `19–20px` body). Delivers Stripe Press × Ogilvy authority. |
| **UI, Structural Headings & Lab** | `Geist` *(Vercel Swiss Sans)* | `400 / 500 / 600 / 700 / 800` · Heads `-0.035em` · Body `0em` | All website navigation, structural H1–H3, buttons, short marketing copy, forms, and Lab workbench cards. Sentence-case untracked labels — zero tracked ALL-CAPS eyebrows. |
| **Data, Receipts & Code** | `JetBrains Mono` | `400 / 500 / 700` · `tabular-nums` | Signature technical anchor for **The Burn Test** CPC math, inline blog proof receipts (`$13.00`), API bills, SKU prices, and code/prompt snippets. |

---

## 5. Chrome-Free Photography & Art Direction Plates (`design-system/examples/`)

All legacy plates containing baked-in old navbars are archived in `design-system/archive/`. Deploy only our 4 clean 16:9 studio plates:
1. **`hero_saas_peeping_v3.jpg`** — Studio Homepage Hero (`#FFD400` left 40% type zone + Indian SaaS founder + 3D peeping characters).
2. **`eavesdrop_engine_plate.jpg`** — S1 / Kinomat Systems deadpan tactile studio still-life.
3. **`agency_crane_v3.jpg`** — Agency Craft Obsession pure white sweep (`JUST ONE SMALL CHANGE■` + tiny hardhat art director pinching `"2 px left."`).
4. **`lab_burglar_v3.jpg`** — Lab Doorway dramatic Alert Red sweep (`LEAVE THE AD. STEAL THE QUESTION.` + upside-down burglar stealing a 3D yellow `?`).
5. **`philosopher.png`** — Mascot allowed on YouTube/Reels/Lab covers; kept offstage in Studio pricing and checkout flows.

---

## 6. Anti-Slop Hard Floor (Non-Waivable Pre-Ship Rules)

1. Zero purple/cyan/indigo dark gradients, zero glassmorphism blur-cards, zero neon glows.
2. Zero tracked ALL-CAPS eyebrow kickers above headings, zero middle-dot meta strings, zero pulsing status dots, zero emoji icons, zero `card-inside-a-card` nesting, zero buzzword copy (*"world-class"*, *"unlock"*, *"seamless"*).
3. All colors, typography, and 4px spacing steps flow strictly from `design-system/tokens/tokens.css`. Never `transition: all`. Always `overflow-x: clip`, `:focus-visible`, `:disabled`, and `prefers-reduced-motion: reduce`.
4. Zero fabricated metrics, testimonials, or fake logo walls. Never mention internal database tool names publicly (always *"in our system"*). Always represent `Kinomat` accurately as **100% native desktop app only (no cloud)** with an **Activation Key**.
5. Mandatory pre-ship CLI audit: `node ~/.agents/skills/hallmark/scripts/sloplint.mjs <file.html> --genre editorial --render` must return **0 FAIL**.
