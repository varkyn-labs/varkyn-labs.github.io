# Changelog

<!-- Generated from changes/ (one file per change, newest first). Don't edit by hand: add an
entry with `python scripts/changelog.py --what ... --why ...`. -->

### 2026-12-24 16:09 PKT
- **What changed:** Removed the hidden 'Draft for the owner's review' HTML notes from the contact, privacy, refunds, terms and standards pages
- **Why:** The owner approved the five pages by merging site PR #18 on 2026-12-24, so they are no longer drafts
- **Files:** `contact/index.html`, `privacy/index.html`, `refunds/index.html`, `terms/index.html`, `standards/index.html`
- **Triggered by:** owner request 2026-12-24 after merging #18
- **Model used:** claude-code

### 2026-12-24 13:00 PKT
- **What changed:** Site privacy page names Varkyn, Pakistan as responsible and keeps emails up to 2 years; footer Offlist links renamed to Offlist privacy and Offlist account deletion
- **Why:** Owner answers on site PR #18, 2026-12-24: controller without a personal name (22 Dec platform-identity decision), a fixed email retention period, and footer labels that tell the Offlist pages apart from the site privacy page
- **Files:** `privacy/index.html`, `index.html`, `about/index.html`, `work/index.html`, `kit/index.html`
- **Triggered by:** owner answers on site PR #18
- **Model used:** claude-code

### 2026-12-24 11:54 PKT
- **What changed:** Added contact, site privacy, refund policy, terms and standards pages (plain-language drafts for the owner's review) with a brand-token stylesheet, linked them from every main page's footer and added them to the sitemap
- **Why:** Window plan A5 (owner 2026-12-22; the March website RFC's contact, legal and standards scope pulled forward, kept for this week on 2026-12-24): buyers and clients need a contact page, a site privacy policy, a refund policy consistent with the Pro license, terms, and the standards behind our checks
- **Files:** `contact/index.html`, `privacy/index.html`, `refunds/index.html`, `terms/index.html`, `standards/index.html`, `assets/pages.css`, `index.html`, `about/index.html`, `work/index.html`, `kit/index.html`, `sitemap.xml`
- **Triggered by:** window plan A5
- **Model used:** claude-code

### 2026-12-24 11:47 PKT
- **What changed:** Kit page: added a 'what's in the zip' section matching v1.0.3 (with what's new in 1.0.3), an 11-question FAQ, and a commented-out slot for the owner's Offlist demo video; the buy section is now 05
- **Why:** Window plan A3 (owner 2026-12-22, kept for this week on 2026-12-24): the FAQ uses only RFC #182's verified claims and the Pro license, so the page answers buyers' questions without promising more than the kit does
- **Files:** `kit/index.html`
- **Triggered by:** window plan A3
- **Model used:** claude-code

### 2026-12-22 13:34 PKT
- **What changed:** SEO and sharing: Open Graph image tags and Twitter large-image cards on every page, two generated share cards (assets/share.png, assets/share-kit.png) with their template and generator in scripts/, canonical and Open Graph tags on the two Offlist pages, Organization JSON-LD on Home, Product JSON-LD on the kit page (the decided 49 USD and the Gumroad URL), sitemap.xml and robots.txt
- **Why:** Window plan A2 (owner request, 22 Dec): links shared on X, dev.to and in email show a branded card; search engines get canonical URLs, a sitemap and structured data
- **Files:** `index.html`, `work/index.html`, `kit/index.html`, `about/index.html`, `offlist/privacy.html`, `offlist/delete-account.html`, `assets/share.png`, `assets/share-kit.png`, `scripts/make_share_images.py`, `scripts/share/card.html`, `sitemap.xml`, `robots.txt`
- **Triggered by:** owner window plan A2
- **Model used:** claude-code

### 2026-12-22 13:30 PKT
- **What changed:** Department count 16 to 20 on Home (hero sentence, stats number) and About (meta and og descriptions, intro, heading, Delivery card: Architecture, Desktop Engineering, AI Engineering and DevOps & Cloud added, count 8 to 12)
- **Why:** Window plan A1 (owner request, 22 Dec): engine PR varkyn-labs/varkyn#243 added four departments, each with layer: delivery in its charter
- **Files:** `index.html`, `about/index.html`
- **Triggered by:** owner window plan A1
- **Model used:** claude-code

### 2026-12-21 09:35 PKT
- **What changed:** Offlist privacy policy and account deletion page: contact support@varkyn.dev instead of varkyn.dev@gmail.com (mail links, visible text, deletion request subject kept); privacy policy 'Last updated' set to 21 December 2026
- **Why:** Owner decision 2026-12-21: Offlist's contact is support@varkyn.dev (email routing on varkyn.dev is live)
- **Files:** `offlist/privacy.html`, `offlist/delete-account.html`

### 2026-12-21 09:22 PKT
- **What changed:** Contact address support@varkyn.dev on home, about and kit (mailto and visible text); Work's 'Email a brief' goes to hello@varkyn.dev; README's old varkyn-dev.github.io URLs now https://varkyn.dev
- **Why:** Owner request 2026-12-21: email routing on varkyn.dev is live (support@ and hello@, tested)
- **Files:** `index.html`, `about/index.html`, `kit/index.html`, `work/index.html`, `README.md`

### 2026-12-21 00:13 PKT
- **What changed:** Home title and og:title now 'Varkyn — Flutter apps and developer products'; Work meta and og:description list sign-in and account deletion instead of AI features
- **Why:** Owner request on site #11 (21 Dec), following the 2026-12-20 decision that AI services aren't offered publicly yet
- **Files:** `index.html`, `work/index.html`

### 2026-12-21 00:07 PKT
- **What changed:** Removed AI features from the public site: home hero, meta description and Client services card; the AI FEATURES tech-stack card on home and About; the S-03 'AI features in apps' service card on Work
- **Why:** Owner decision 2026-12-20 (engine company/decisions/2026-12-20-224020): services from the new full-service departments, AI included, are not offered publicly until each has shipped real work
- **Files:** `index.html`, `work/index.html`, `about/index.html`

### 2026-12-20 22:39 PKT
- **What changed:** About page organisation cards: Analytics & Finance moved from the Platform card to the Go-to-market card (Platform 3 to 2, Go-to-market 2 to 3)
- **Why:** Owner request 2026-12-20 on site PR #10: the engine's departments/analytics-finance/CHARTER.md puts it in the go-to-market layer
- **Files:** `about/index.html`
- **Triggered by:** owner request on site PR #10
- **Model used:** claude-code

### 2026-12-20 21:31 PKT
- **What changed:** Department count updated from fifteen to sixteen: home hero sentence and stats number; About meta descriptions, intro sentence, organisation heading; Workshop added to the Delivery card (7 to 8)
- **Why:** Owner request 2026-12-20: engine PR #242 added the Workshop department (charter layer: delivery), so departments/ now has 16
- **Files:** `index.html`, `about/index.html`
- **Triggered by:** owner request after varkyn#242
- **Model used:** claude-code

### 2026-12-20 20:11 PKT
- **What changed:** Home tech stack chip renamed to In-app purchases; footer column heading on every page renamed from Offlist to Legal (same Privacy policy and Delete your account links); About support email wraps at narrow widths; at 480px and narrower the About contact card and the kit price card use smaller padding so nothing is cut off at 320px; the Work page's varkyn_sync_status heading wraps and the home page's stat numbers shrink on narrow screens
- **Why:** Owner's final requests for site PR #9 (2026-12-20): chip wording, Legal footer heading, support email wrapping with no overflow at 320px; the 320-480px overflow check also found the kit price card's buy button and support line, the varkyn_sync_status heading and the 1,000+ stat cut off at narrow widths
- **Files:** `index.html`, `work/index.html`, `kit/index.html`, `about/index.html`
- **Triggered by:** site PR #9 owner review
- **Model used:** claude-code

### 2026-12-20 01:47 PKT
- **What changed:** Work page Offlist proof now reads 'Tested by real users in closed testing on Google Play.'; About tech stack chip 'Google Play Billing' renamed 'In-app purchases'; at 480px and narrower the header keeps one row (wordmark 21px tall, smaller button)
- **Why:** Owner's final fixes on site PR #9 (20 Dec 2026): the old proof line was pre-launch wording; the header wrapped to two rows at 390px
- **Files:** `work/index.html`, `about/index.html`, `index.html`, `kit/index.html`
- **Triggered by:** owner decisions on PR #9
- **Model used:** claude-code

### 2026-12-20 01:31 PKT
- **What changed:** Owner decisions on the new site: kit shown as on sale with a Buy on Gumroad button and the live site's Offlist wording; support address on every page; dark cards on dark sections as 4-6% white, divider colours no longer used for text, the About counts at 3:1 or more; wordmark logo in header and footer; the four fonts self-hosted in assets/fonts with their OFL licences instead of Google Fonts; the unused lockup file removed
- **Why:** Owner decisions on site PR #9 (20 Dec 2026): the kit launched 19 Dec at https://varkyn.gumroad.com/l/offline-starter; varkyn.support@gmail.com is the support contact; brand rules (dividers decorative, contrast); the README promises no external fonts
- **Files:** `index.html`, `work/index.html`, `kit/index.html`, `about/index.html`, `assets/varkyn-wordmark-white.svg`, `assets/varkyn-logo-white.svg`, `assets/fonts/`
- **Triggered by:** owner decisions on PR #9
- **Model used:** claude-code

### 2026-12-20 01:12 PKT
- **What changed:** Replaced the home page and added the work, kit and about pages from the owner's new design; added the logo, wolf mark and favicon files from the engine's company/brand/logo/; mapped every off-token colour in the pages to the nearest company/brand/tokens.json colour (alpha kept) and added favicon links
- **Why:** Owner request (20 Dec 2026): rebuild the site at varkyn.dev with the four final pages; the logo files are the owner's own (BRAND.md), the site had no favicon, and the owner asked for brand-token colours only
- **Files:** `index.html`, `work/index.html`, `kit/index.html`, `about/index.html`, `assets/varkyn-logo-white.svg`, `assets/varkyn-mark.svg`, `assets/favicon.svg`, `assets/apple-touch-icon.png`, `favicon.ico`
- **Triggered by:** owner request
- **Model used:** claude-code

### 2026-12-20 00:50 PKT
- **What changed:** Added a CNAME file at the repo root containing varkyn.dev
- **Why:** Owner request (20 Dec 2026): serve the site at the custom domain varkyn.dev; its DNS already points at GitHub Pages
- **Files:** `CNAME`
- **Triggered by:** owner request
- **Model used:** claude-code

### 2026-12-19 18:51 PKT
- **What changed:** Kit section: a 'Buy on Gumroad' link to https://varkyn.gumroad.com/l/offline-starter after the price, and 'Support: varkyn.support@gmail.com'; the Contact line now gives varkyn.support@gmail.com; aria-labelledby removed from the comparison <table> (the scroll region keeps its label)
- **Why:** Owner launch-day edits, 2026-12-19: the buy link goes live with the published Gumroad listing (RFC #182 buy-button rule: no buy link until the listing is published; the owner merges this after publishing); varkyn.support@gmail.com is the customer support contact (owner decision 2026-12-18); the section name was announced three times by screen readers (engine post-launch list, Batch 1 item 6)
- **Files:** `index.html`
- **Triggered by:** owner launch-day edits 2026-12-19
- **Model used:** claude-code

### 2026-12-10 17:26 PKT
- **What changed:** Added the kit section to index.html (three-way comparison, 12 claims, limit, Offlist proof with 2 screenshots, price, license, not-affiliated line) and its table and screenshot styles in style.css; no buy link, no analytics
- **Why:** Work item #185 (RFC 2026-12-07-supabase-offline-sync-gap, accepted on #183): criteria 1-10 and 12 done; 11 met by omission (no buy link until the listing is published); not tested in browsers (no screenshots at 360 or 1280 px)
- **Files:** `index.html`, `style.css`
- **Triggered by:** varkyn-labs/varkyn#185
- **Model used:** claude-code

### 2026-12-10 16:30 PKT
- **What changed:** Added Offlist's Google Play screenshots 3 (task list, synced) and 6 (offline, changes waiting) as img/offlist/3.png and img/offlist/6.png, byte for byte from varkyn-labs/offlist store/screenshots/play/ at 49203e9 (1080 x 1920)
- **Why:** Owner request 2026-12-10 for work item varkyn-labs/varkyn#185 (the site's kit section): the design spec shows these two as the Offlist proof; screenshot 5 is left out because it shows the company's sign-in email
- **Files:** `img/offlist/3.png`, `img/offlist/6.png`
- **Triggered by:** varkyn-labs/varkyn#185
- **Model used:** claude-code

### 2026-12-07 09:12 PKT
- **What changed:** Reviewer agent (.github/workflows/agent-reviewer.yml) now runs on every pull request to main from this repo, not only agent/ branches, and on reopen; agent/ PRs to other bases are still reviewed; fork PRs still skip (no secrets to check out the engine)
- **Why:** Owner request 2026-12-07 after engine PR varkyn-labs/varkyn#176 found the engine's reviewer skipped every non-agent PR; this repo had the same 'agent/ only' trigger, so PRs #1, #2 were never reviewed
- **Files:** `.github/workflows/agent-reviewer.yml`
- **Triggered by:** owner request 2026-12-07; varkyn-labs/varkyn#176
- **Model used:** claude-code

### 2026-12-03 15:38 PKT
- **What changed:** Joined the Varkyn delivery chain's review and change-log rules: the engine's reviewer agent (.github/workflows/agent-reviewer.yml, checks a,b,c,d,f,g,h,l) on agent/ pull requests; change entries in changes/ with scripts/changelog.py, the changelog check on every PR and the bot's signed CHANGELOG.md compile PR (copied from varkyn-offline-starter-lite); _config.yml keeps changes/, scripts/ and CHANGELOG.md out of the published Pages site
- **Why:** Owner request 2026-12-03: the site had no reviewer, so agent PRs here were never reviewed. Check l needs a change entry in changes/ on a work item's build PR, and the Builder logs with product/scripts/changelog.py, which did not exist here: a site work item's build run would have failed at its logging step
- **Files:** `.github/workflows/agent-reviewer.yml`, `.github/workflows/changelog-check.yml`, `.github/workflows/changelog-compile.yml`, `scripts/changelog.py`, `_config.yml`, `CHANGELOG.md`
- **Triggered by:** owner request 2026-12-03; varkyn-labs/varkyn#142
- **Model used:** claude-code
