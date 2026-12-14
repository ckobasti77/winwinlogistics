# Win Win Logistics (burdza2) — Prompt Pack za flash-next 256k

**Kako se koristi:**
1. Prije svega, u terminalu (host): `cd /home/jovan1/Projects/web-dev/burdza2 && git init && git add -A && git commit -m 'baseline'` — projekat još nema git. Poslije SVAKE radne porcije: `git add -A && git commit -m 'p1'` itd.
2. Prije svakog prompta svježa sesija (`/new`). 256k ti ode na screenshotove.
3. Svaka porcija = **CONTEXT block + jedan prompt** u istoj message. Promptovi su samostalni, ne oslanjaj se na istoriju sesije.
4. Mode: nigdje NE paljuj plan — plan je već napisan. `goal` ako ga imaš (P2/P3 najviše koriste), inače `auto`.
5. Effort: P2/P3 = najviši što imaš; P1/P4/P5/P6 = medium; P7 = lowest.
6. GSAP je već instaliran (`gsap@3.15.1`) i povezan u `src/scripts/animations.ts`, Tailwind v4 likewise. Build je zelen (3 stranice). Ništa se više ne instalira osim u P7 (sitemap, eksplicitno dozvoljeno).

---

## CONTEXT BLOCK (lepi ispred SVAKE porcije)

```
CONTEXT — read fully before doing anything.
Project: "Win Win Logistics" marketing + driver-recruiting site. Astro 7 (static output), Tailwind CSS v4 via @tailwindcss/vite (all design tokens live in src/styles/global.css @theme), GSAP 3.15 vanilla (src/scripts/animations.ts), TypeScript strict. No frameworks, no CMS, no backend.
Location: /workspace/webdev/burdza2 — work ONLY inside this folder. WARNING: a stale duplicate of this project sits at /workspace/webdev/salas137/burdza (inside a different client's site) and the parent web-dev folder holds other clients' projects — never read from or write to any of them.
Key files:
  src/pages/index.astro            one-page site: sections #home #about #services #careers #contact
  src/pages/privacy-policy.astro   legal page (client-approved copy)
  src/pages/sms-terms.astro        legal page (client-approved copy)
  src/layouts/Layout.astro, src/components/Navbar.astro, Footer.astro, DriverApplicationForm.astro
  src/scripts/animations.ts        GSAP + ScrollTrigger, gsap.matchMedia reduced-motion gate
  src/styles/global.css            Tailwind v4 @theme tokens (navy/cream/rust, Archivo/DM Sans/IBM Plex Mono)
  src/config/site.ts               SINGLE SOURCE OF TRUTH for company name, phones, email, address, nav + legal links
  public/images/                   hero-freight.jpg, fleet-terminal.jpg, driver-inspection.jpg (CC-licensed, credited in footer)
  .taste-skill/                    image-research artifacts from an earlier design pass — reference only, never delete
Verify: cd /workspace/webdev/burdza2 && npm run build — must pass when you finish (it passes at baseline: 3 pages). NEVER run "astro check" (hangs on interactive prompt). Dev server if needed: astro dev --background (stop with: astro dev stop). Screenshots: chromium binary /opt/playwright/chromium-1255/chrome-linux64/chrome drives fine via playwright-core from /tmp/pwscratch (do NOT add npm packages to this project).
HARD COMPLIANCE RULES (RingCentral A2P 10DLC approval — breaking any of these fails the client):
  1. The words on the Privacy Policy page, SMS Terms page, and the SMS-consent checkbox label are client-approved legal copy. Markup/layout may change; wording may not. Not one sentence.
  2. SMS consent checkbox: optional, never checked by default, always directly below the phone field.
  3. Phone (835) 201-0931 must stay visible (nav, careers, contact, footer, both legal pages) as a live tel: link.
  4. Links to /privacy-policy and /sms-terms must exist in the footer AND beside the application form. Every link must resolve after build — no dead "#", no broken relative paths.
  5. Address + email in site.ts are owner-data placeholders until the owner sends official values — site.ts stays the only place they appear. NEVER put an EIN / tax ID anywhere in the project.
  6. No new npm dependencies in this project. Astro + Tailwind v4 utilities + GSAP only. Fonts already loaded: Archivo (display), DM Sans (body), IBM Plex Mono (labels).
  7. prefers-reduced-motion must fully disable animation. Imagery stays CC-licensed; footer credits must match the images actually used.
Final report format: 1) what changed (file: what), 2) tail of the passing npm run build output, 3) anything you did NOT do and why.
```

---

## P1 — Defecti i detalji  ·  Effort: MEDIUM  ·  Mode: auto/goal

```
TASK: Fix the concrete detail defects below on this site. Surgical fixes only — no redesign, no restructuring. Match the existing design-token system.
1. Apply Online form: the native select (CDL experience) is unstyled — style it (appearance:none + inline SVG chevron) to the same border/focus language as the text inputs; keep placeholder-option behavior.
2. SMS consent block: on small screens the checkbox floats beside the long legal text and squeezes it — stack the checkbox row above the text, full width; it must remain directly below the phone field and unchecked by default. Keep the consent wording byte-identical.
3. Monospace capability tags in Services and the uppercase labels in the Contact panel are muted-gray and fail small-text contrast — bring every one of them to WCAG AA (>=4.5:1 at their size, or bump size/weight), and make them ONE system (same size, tracking, color) in both places.
4. Footer: the photography-credit paragraph is near-invisible — typeset it intentionally (small but AA-legible, underlined links); make the footer phone number a tel: link like everywhere else; make the credits list match ONLY the images actually used (public/images usage vs credit text — drop credits for unused photos).
5. Navbar: no active-section state — add scroll-spy with a plain IntersectionObserver (no libraries): highlight the nav link of the section in view; set aria-current on the active mobile drawer link too.
6. Hero: the three-fact bullet strip sits on a hard-cut darker band over the photo — restyle so it reads as one composition with the hero (integrated backdrop / ledger row at hero bottom), not a second box.
7. Grep the project for href="#", href="" and dead internal links; fix or remove. Every tel:/mailto: must come from src/config/site.ts.
Definition of done: npm run build passes; one line per numbered item listing file:what changed.
```

---

## P2 — Art direction: od templatea do brenda  ·  Effort: NAJVIŠI  ·  Mode: goal (inače auto)

```
TASK: Elevate this site's visual identity from competent-template to a distinctive, authored industrial-freight editorial brand. This is the design heart of the project — work with intent, not tweaks.
MANDATORY PROCESS:
- Load the "impeccable" skill and follow its Setup (run its context script once, --target src/pages/index.astro; if the launcher is unavailable, say so and continue by reading the existing tokens/components directly). A previous design pass already left image-research artifacts in .taste-skill/ — consult them. Surface mode: Persuade — this page must earn a driver's trust to apply and a shipper's trust to call.
- Apply the "ui-ux-pro-max" skill's design-system/ui-styling guidance for token discipline.
- Before editing: screenshot the current page at 1440 and 390 (scroll through first so reveal animations fire) as your goldens; read every file listed in CONTEXT.
ART DIRECTION BRIEF — the committed world is approved and stays: navy #0D1B2A / cream #F7F6F2 / rust #B84714, Archivo + DM Sans + IBM Plex Mono, photographic editorial. Elevate it, do not replace it.
1. Type system: define a real modular scale (>=1.25) in @theme and use it; give the hero H1 a genuine display moment (size/tracking/deliberate line breaks); make every section follow one eyebrow-label + heading + lede rhythm.
2. Hero: the left overlay wash is heavy and muddies the photo — rebalance the scrim (shape/gradient/blur) while keeping body text >=4.5:1; improve the crop so the trucks read as photography; integrate the fact strip (P1 result) into the composition.
3. Services: transform the four hairline rows into a designed system — numbered editorial rows or an asymmetric grid with custom inline-SVG line icons YOU draw (trailer, route/lane, clock, hub — four simple 24px icons, no icon libraries), a disciplined mono-tag column, hover states.
4. Section rhythm: equalize vertical padding on one scale; make the cream/taupe band transitions intentional (hairline motif, oversized mono section numbers 01–05, or a shared gridline detail) instead of muddy adjacency.
5. Button hierarchy: exactly two treatments — primary (rust solid) and secondary (outline, light or dark variant); assign them deliberately across nav, hero, careers, contact, form submit.
6. Contact section: redesign the faint 2x2 bordered grid into a confident info block (stronger borders, label/value pairing, rust detail); give the About spec list the same label/value treatment.
7. Footer: intentional three-column hierarchy (labels / lists / legal micro-copy) — keep every compliance link and credit intact.
8. Micro-craft: one border-radius language; consistent focus-visible everywhere; tabular-nums on all phone numbers; unified grade on all three photos (one shared CSS filter/duotone recipe + same frame treatment).
CONSTRAINTS: HARD RULES 1–7 are absolute (legal wording untouched, checkbox placement, tel links, legal links, no EIN, no new packages, reduced-motion). Form fields and validation behavior stay identical.
Definition of done: npm run build passes; new screenshots prefixed art_ in /workspace/webdev/_shots_burdza/ at 1440, 768, 390 (scrolled); a short design-POV paragraph; every changed file listed.
```

---

## P3 — GSAP motion pass  ·  Effort: NAJVIŠI  ·  Mode: goal (inače auto)

```
TASK: One coherent, production-grade GSAP motion pass for this site. Everything lives in src/scripts/animations.ts plus data-attribute hooks in the templates. Read the current file first and evolve it — do not start from scratch.
1. Hero entrance: single timeline — photo scale 1.08→1 (~1.6s expo.out), headline splits into lines (wrap each line in a span in the template; NO paid plugins) with y+stagger reveal, lede, CTAs, fact row in one choreographed cascade.
2. ScrollTrigger reveals with variety (not one reveal everywhere): section headers clip-path inset + y reveal; Services rows stagger (keep ScrollTrigger.batch); About spec rows stagger; careers benefits list stagger; Contact info block stagger.
3. Photography: keep the gentle parallax (yPercent ±3, scrub) on the two content photos; add a subtle scale settle on enter; hero photo keeps its own timeline from (1).
4. Exactly ONE signature moment — choose the strongest and implement it fully: (a) hero photo reveals from a clip-path band on load, (b) oversized mono watermark word in a section background that drifts on scroll, or (c) services mono-tags type-on when their row enters. Cheap, tasteful, no jank.
5. Micro-interactions: nav underline slide-in, button press states (CSS-only), success-panel reveal (fade+scale) after form submit.
RULES: animate only transform / opacity / clipPath; ScrollTrigger once:true for static content; everything stays inside the existing gsap.matchMedia('(prefers-reduced-motion: no-preference)') gate; init must be idempotent across astro:page-load (use gsap.context, kill on cleanup); ScrollTrigger.refresh() after document.fonts.ready; no per-frame querySelector in handlers; no plugins beyond gsap/ScrollTrigger already imported.
Definition of done: npm run build passes; list of implemented motion specs (trigger → target → property); console clean on preview; state whether reduced-motion was verified and how.
```

---

## P4 — Form UX hardening (bez backenda)  ·  Effort: MEDIUM  ·  Mode: auto/goal

```
TASK: Harden the driver application form. Read src/components/DriverApplicationForm.astro fully first — it already has inline errors, a success panel and a data-endpoint hook; EXTEND, do not rewrite. No new dependencies, no backend: the form must behave perfectly client-side and leave a local SMS-consent evidence trail.
1. Validation matrix: inline errors on blur and on submit; aria-invalid + aria-describedby wired; on submit focus the first invalid field; US phone check (10 digits, formatted or raw); ZIP exactly 5 digits; CDL select required; names letters+spaces/hyphen/apostrophe, sensible max lengths; email pattern.
2. Submit flow: disable button + "Sending…" ~700ms simulated latency (or a real POST when site.ts formEndpoint is non-empty — that path already exists, keep it working), then the existing success panel: name echo, SMS consent status, recorded-at timestamp.
3. Consent evidence: on every successful submit append {ts, firstName, lastName, phone, email, zip, cdlYears, smsConsent} to localStorage key "wwl_application_log" (array, cap 200 entries); success panel shows a local Record ID derived from the timestamp. Comment block: this is the RingCentral consent-record stand-in until a real backend/endpoint is wired.
4. Hidden honeypot field (visually hidden, aria-hidden, autocomplete=off); silently ignore submissions that fill it.
5. Re-verify after your edits: consent label wording byte-identical, checkbox below phone and unchecked by default, both legal links beside the form still present.
Definition of done: npm run build passes; paste the validation matrix as a small table; note any existing behavior you preserved deliberately.
```

---

## P5 — a11y + responsive hardening  ·  Effort: MEDIUM  ·  Mode: auto/goal

```
TASK: Systematic accessibility + responsive pass on this site. Run every check below, fix what you find IN PLACE, finish with a checks table.
1. Keyboard-only: full tab order sane; mobile drawer — Esc closes, focus trapped while open, focus returns to the toggle, body scroll locks.
2. Skip link targets #main-content and works.
3. Heading order h1→h2→h3 with no skips on all three pages.
4. Every input labeled; checkbox+label whole row clickable; focus-visible rings present and >=3:1 contrast on all interactive elements.
5. Touch targets >=44x44 (nav links, drawer links, footer links, checkbox row, form button).
6. 320px width: zero horizontal overflow anywhere; long phone numbers/emails wrap or scale.
7. Text contrast: hero body over photo, Services mono tags, Contact panel labels, footer micro-copy — all >=4.5:1 at actual rendered size.
8. prefers-reduced-motion: no transforms/transitions remain (verify in code; browser tool if available).
9. Semantics/meta: lang, unique titles, meta descriptions, meaningful alts, decorative images aria-hidden.
Method: static audit + targeted fixes; playwright-core from /tmp/pwscratch with the chromium binary from CONTEXT if you want computed-style checks. Fix root causes in components/tokens, not one-off overrides.
Definition of done: npm run build passes; table: check → found → fixed/wasn't-broken.
```

---

## P6 — RingCentral compliance verifikacija + owner podaci  ·  Effort: MEDIUM  ·  Mode: auto/goal

```
TASK: Final RingCentral A2P 10DLC website-compliance verification. Build, serve dist (astro preview --port 4375, background), crawl the built HTML, then write two files into the repo. Do not redesign anything; only report, and fix ONLY clear dead links.
Verify against the 9-point checklist, one row at a time, with evidence (file:line or URL):
  1 Functional, servable static site (all routes from dist; sane 404 behavior noted).
  2 Company data present and consistent (name, address, business email, main phone — all sourced from src/config/site.ts).
  3 Recruitment number (835) 201-0931 visible and tel:-linked on every page (nav/footer/legal pages).
  4 Application form functional (validation, success state, honeypot).
  5 Optional SMS checkbox below the phone field, unchecked by default, consent wording byte-identical to the approved text, Privacy Policy + SMS Terms links beside the form.
  6 Privacy Policy page contains: intro, Information Collection, Use of Information, Information Sharing, SMS Communications, Data Protection, Contact Information — copy untouched vs HARD RULE 1.
  7 SMS Terms page contains: opt-in scope sentence, frequency, data rates, STOP, HELP, voluntary-not-condition-of-employment, contact phone/email, absolute Privacy Policy URL.
  8 Every link resolves: extract all href/src from dist HTML; internal targets exist in dist; tel:/mailto: well-formed; no "#"/empty hrefs.
  9 SMS-consent record mechanism documented (localStorage log) — describe how it exports.
Also: grep dist for EIN-like or tax-id strings (must be none), lorem ipsum, TODO, FIXME.
Deliverables: COMPLIANCE-REPORT.md (9 rows: pass/fail + evidence + open risks, e.g. placeholder address/email awaiting owner) and PLACEHOLDERS.md (every owner-data placeholder with file:line and what to ask the owner for: exact legal name, official address, business email, main phone, hours; EIN is for registration only and never goes on the site).
Definition of done: both files written; tail of passing npm run build.
```

---

## P7 (opciono) — Deploy za free hosting  ·  Effort: LOW  ·  Mode: auto

```
TASK: Prepare this Astro static site for free hosting and write DEPLOY.md. Explicit exception to the no-new-packages rule is allowed ONLY here: npm install @astrojs/sitemap, wire it in astro.config.mjs with a site placeholder (owner will set the final domain later; leave a clear comment).
1. DEPLOY.md: Cloudflare Pages (recommended — free, static): build command npm ci && npm run build, output dir dist, plus Netlify fallback (same values); note that a free *.pages.dev subdomain satisfies "publicly accessible" for RingCentral review.
2. robots.txt (allow all; sitemap line commented until the real URL exists).
3. src/pages/404.astro matching the design system (navy solid nav variant, links back to #home + legal pages).
4. Verify on built output: /sms-terms canonical Privacy-Policy URL script renders the real origin at runtime; favicon.svg + favicon.ico referenced and present.
Definition of done: npm run build passes; DEPLOY.md + new files listed.
```

---

## Očekivani redosled i zaustavni uslovi

- P1 → P2 → P3 → P4 → P5 → P6 → (P7). Nikako obrnuto: P2 menja izgled, P3 ga animira, P5 dolazi posle oboje.
- Ako promptu "pobjegne" legal copy ili checkbox pravilo → `git reset --hard` do zadnjeg commita i ponovi istu porciju.
- Adresa i email su i dalje placeholderi — to je jedini sadržaj koji čeka vlasnika firme (v. PLACEHOLDERS.md iz P6).
