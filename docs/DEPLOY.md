# Deploy — Telegram Serverless

Source of truth: https://core.telegram.org/bots/serverless.md (re-read it; the platform is new).
Steps below were written 2026-12-10 from that page. Items marked ⚠️ were not verified hands-on.

## One-time setup (macOS)
Requires Node.js 18+ (`node -v`; install with `brew install node` if missing).

1. **Bot:** create with @BotFather (`/newbot`) or use an existing one.
2. **Enable Serverless:** @BotFather → your bot → Serverless. If not available, use "Get access to Serverless".
   Then **CLI Access → Access token** (this is a separate token, not the bot token).
3. **Scaffold the Serverless project** next to this repo (or merge into it):
   ```bash
   npm create @tgcloud/bot
   cd <created-folder>
   npx tgcloud login          # paste the CLI access token
   ```
4. **Bring the front-end in:** copy this repo's `dist/` into the scaffold root (next to the `tgcloud/` folder),
   or move the scaffold files into this repo. Keep one git repo.
5. **Enable static hosting** in `tgcloud.jsonc`:
   ```jsonc
   "static": { "source": "dist" }
   ```
   Optional: `"spa": false` (single page, not needed). Do **not** add `X-Frame-Options`.
6. ⚠️ **Handlers:** the scaffold may include a sample bot handler. Keep it if it answers `/start`;
   otherwise a static-only project should work (`npx tgcloud push dist/`). Check with `npx tgcloud status`.
   A full `push` mirrors the folder — if you delete module files, deployed modules are removed.

## Every deploy
```bash
python3 tests/ux_test.py      # must print ALL PASSED
npx tgcloud push              # or: npx tgcloud push dist/   (static only)
```
`push` prints the site address: `https://app<app_id>.tgcloud.ai/`.

## Connect the Mini App to the bot (first deploy only)
@BotFather → bot → **Bot Settings → Configure Mini App / Main Mini App** → set the URL printed by `push`.
Optionally also set the **Menu Button** to open the same URL.
Then in Telegram: open the bot → "Open" / menu button → app loads.

## Post-deploy check (on a real phone, iOS + Android if possible)
- [ ] App opens, light/dark theme correct
- [ ] First open: no "So'nggi ishlatilgan" block
- [ ] Scroll down, open a bank, come back → same place, tile highlighted, recents strip appears
- [ ] Bank page opens in Telegram's in-app browser and works (enter a real loan code only if you own it)
- [ ] Telegram Back button closes the confirm sheet
- [ ] Swiping down on the grid scrolls, doesn't close the app
- [ ] Close and reopen the app → starts at top, recents kept

## Rollback
Keep the previous `dist/index.html` in git; `git checkout <commit> -- dist/index.html && npx tgcloud push dist/`.
