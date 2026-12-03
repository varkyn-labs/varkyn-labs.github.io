# Changelog

<!-- Generated from changes/ (one file per change, newest first). Don't edit by hand: add an
entry with `python scripts/changelog.py --what ... --why ...`. -->

### 2026-12-03 15:38 PKT
- **What changed:** Joined the Varkyn delivery chain's review and change-log rules: the engine's reviewer agent (.github/workflows/agent-reviewer.yml, checks a,b,c,d,f,g,h,l) on agent/ pull requests; change entries in changes/ with scripts/changelog.py, the changelog check on every PR and the bot's signed CHANGELOG.md compile PR (copied from varkyn-offline-starter-lite); _config.yml keeps changes/, scripts/ and CHANGELOG.md out of the published Pages site
- **Why:** Owner request 2026-12-03: the site had no reviewer, so agent PRs here were never reviewed. Check l needs a change entry in changes/ on a work item's build PR, and the Builder logs with product/scripts/changelog.py, which did not exist here: a site work item's build run would have failed at its logging step
- **Files:** `.github/workflows/agent-reviewer.yml`, `.github/workflows/changelog-check.yml`, `.github/workflows/changelog-compile.yml`, `scripts/changelog.py`, `_config.yml`, `CHANGELOG.md`
- **Triggered by:** owner request 2026-12-03; varkyn-labs/varkyn#142
- **Model used:** claude-code
