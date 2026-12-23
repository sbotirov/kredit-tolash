# Deploy — Telegram Serverless

Source of truth: https://core.telegram.org/bots/serverless.md (re-read it; the platform is new).
Steps below were written 2026-12-10 from that page. Items marked ⚠️ were not verified hands-on.

## One-time setup (macOS)
Requires Node.js 18+ (`node -v`; install with `brew install node` if missing).

1. **Bot:** create with @BotFather (`/newbot`) or use an existing one.
2. **Enable Serverless:** @BotFather → your bot → Serverless. If not available, use "Get access to Serverless".
   Then **CLI Access → Access token** (this is a separate token, not the bot token).
3. **The Serverless project is already in this repo** (merged from `npm create @tgcloud/bot`, CLI 0.3.x):
   `package.json` (CLI as devDependency), `tgcloud.jsonc` with `"static": { "source": "dist" }`,
   `tgcloud/` (`schema.js` empty, `handlers/message.js` answers `/start` with an Ochish button, `lib/app.js` holds the app URL, `tasks/setupMenu.js` sets the menu button; nothing is stored).
   `.tgcloud/` (CLI state + credentials) is git-ignored — never commit it.
4. **Install and link the bot** (once per machine; `login` needs an interactive terminal):
   ```bash
   cd ~/Projects/MVP/kredit-tolash
   npm install
   npx tgcloud login          # paste the CLI access token (app<id>:<secret>)
   ```
   For CI use the `TGCLOUD_TOKEN` env var instead (never written to disk).
5. Check what will be deployed: `npx tgcloud status`. Do **not** add `X-Frame-Options`.

## Every deploy
```bash
python3 tests/ux_test.py      # must print ALL PASSED
npx tgcloud push              # modules + dist/; or: npx tgcloud push dist/  (static only)
# shortcut: npm run deploy     (test, then push)
```
`push` prints the site address: `https://app<app_id>.tgcloud.ai/`.
Live since 2026-12-23: **https://app9107607820.tgcloud.ai/** (app9107607820).

## Connect the Mini App to the bot (first deploy only)
@BotFather → your bot → **Settings → Mini Apps → Main App** → set the URL printed by `push`.
- **Launch Mode: Fullsize** (not Fullscreen): `dist/index.html` has no top safe-area padding, so in
  Fullscreen the header can end up under Telegram's buttons / the status bar.
- Save. Then in Telegram: open the bot → **Open App** → app loads.

**Bot buttons (set by code, not BotFather):**
- `/start` reply carries an inline **Ochish** button that opens the Mini App (`tgcloud/handlers/message.js`).
- The menu button (bottom left, next to the message field) is set for all chats by a one-off task:
  `npx tgcloud run tasks/setupMenu` (uses `setChatMenuButton`; run again if `APP_URL` in `tgcloud/lib/app.js` changes).

Current setup (2026-12-23): bot **@kredit_tolash_bot**, Main App URL `https://app9107607820.tgcloud.ai/`.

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
