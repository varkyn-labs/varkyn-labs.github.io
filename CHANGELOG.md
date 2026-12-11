# Changelog

<!-- Generated from changes/ (one file per change, newest first). Don't edit by hand: add an
entry with `python scripts/changelog.py --what ... --why ...`. -->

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
