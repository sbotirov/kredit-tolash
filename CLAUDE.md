# CLAUDE.md — Kredit to'lash Mini App

## Who you work with
- Owner: **Saparboy** (address him by name). Always reply in the language he writes in — usually **Uzbek (Latin)**, sometimes Russian.
- He works on **macOS** (10+ years). Give macOS/zsh commands, not Windows.
- Work autonomously: do the task end to end, don't ask permission for every step. But **verify before you claim** — run the test, read the docs, check the output. Never state something about Telegram Serverless or a bank site as fact without checking.

## What this project is
A Telegram Mini App, hosted on **Telegram Serverless**, that shows a grid of Uzbek banks that have an **official public loan-repayment web page** (example: https://payloan.kapitalbank.uz/). Tapping a bank opens that bank's own page in Telegram's in-app browser. That is the whole product for the MVP.

Read before any non-trivial change:
- `docs/PROJECT-CONTEXT.md` — why, decisions, research (legal, market, bank list status)
- `docs/UX-SPEC.md` — required behaviours (acceptance criteria). **Do not regress these.**
- `docs/DEPLOY.md` — how to deploy to Telegram Serverless and connect to @BotFather

## Hard rules (product principles — do not break)
1. **No money, no cards, no personal data.** The app never asks for or handles card numbers, loan codes, names, phone numbers. No backend storage of user data. The only state is the "recently used" list, kept **on the user's device** (Telegram `DeviceStorage`, fallback `localStorage`).
2. **Only official bank domains.** A bank goes into `BANKS` only after its page is verified: bank's own domain, no login, works with any bank's card (or clearly states otherwise). Unverified candidates live in `BANKS-CANDIDATES.md`, not in the app.
3. **Open with `Telegram.WebApp.openLink(url)`**, never iframe a bank page (banks block it, and it looks like phishing). Always show the domain in the confirm sheet before opening.
4. **No bank logos or brand imitation** without the bank's permission. Avatars are initials + a neutral palette colour.
5. Don't add analytics/trackers or third-party scripts. The only external script is `https://telegram.org/js/telegram-web-app.js`.
6. Keep the footer message about responsible borrowing (Uzbek text in `index.html`). Don't replace it with marketing.

## Code layout
```
dist/index.html          the whole app: HTML + CSS + JS in one file, no build step
tests/ux_test.py         Playwright UX regression test (run after every UI change)
docs/                    context, UX spec, deploy guide
BANKS-CANDIDATES.md      banks to verify manually
README.md                short human-facing overview
```
- No framework, no bundler. Keep it a single static file unless Saparboy asks otherwise. If it grows, a Vite build into `dist/` is acceptable — then update `docs/DEPLOY.md`.
- Bank list = the `BANKS` array at the top of the `<script>`. Fields: `id` (latin, unique, stable — it's the storage key), `name`, `url`, `note` (optional).
- UI language: Uzbek (Latin). Use the apostrophe style already in the file (`to'lash`, `So'nggi`).
- Theme only through Telegram CSS variables (`--tg-theme-*`) with fallbacks; must look right in light and dark.

## Commands
```bash
# local preview (outside Telegram the app falls back to window.open)
cd dist && python3 -m http.server 8765      # open http://localhost:8765

# UX regression test (first time: pip3 install playwright && python3 -m playwright install chromium)
python3 tests/ux_test.py

# deploy (see docs/DEPLOY.md for the one-time setup)
npx tgcloud push
```
After changing `dist/index.html`: run `python3 tests/ux_test.py` and make sure it prints `ALL PASSED`. Add a test case when you add a behaviour.

## Telegram Serverless — what is known vs. unknown
Known (from https://core.telegram.org/bots/serverless.md, checked 2026-12-10):
- Static hosting via `"static": { "source": "dist" }` in `tgcloud.jsonc`; served at `https://app<app_id>.tgcloud.ai/`.
- `npx tgcloud push` deploys code + static; `npx tgcloud push dist/` deploys static only.
- Don't set `X-Frame-Options` / restrictive `frame-ancestors` (Telegram Web loads Mini Apps in an iframe). `/api/` path is reserved for endpoints.
- Runtime: JS ES modules in a V8 isolate, **no npm packages** (only `sdk` + own modules). SQLite DB, `kv`, `cache`, cron (UTC), `tasks.enqueue` (at most once, **no retries**), outbound `fetch`.
Unknown / verify before relying on it:
- Exact `tgcloud.jsonc` file layout and handler/module syntax → read the scaffold from `npm create @tgcloud/bot` and the doc page. Don't invent SDK APIs.
- Whether a project with **no handlers** (static only) is fine for a full `push` → check `npx tgcloud status`.
- Pricing, limits, data region → not documented yet. Don't promise anything about them.
Before using any Serverless feature, re-fetch the doc page; it is new (public Dec 2026) and changing.

## When Saparboy asks to add a bank
1. He sends a URL (or bank name). Check that the domain belongs to the bank (official site links to it).
2. If you can't open it (many `.uz` bank sites block non-UZ traffic), say so and ask him to confirm from his phone: opens without login? asks for loan code/contract number? accepts other banks' cards?
3. Add to `BANKS`, move it out of "candidates" in `BANKS-CANDIDATES.md`, run the test, deploy if asked.

## Out of scope for the MVP (needs a separate decision with Saparboy)
- Taking payments inside the app (needs a licensed payment partner — ATMOS/Multicard/Paynet — and a legal entity; see PROJECT-CONTEXT).
- Storing loans, reminders before due dates (stores personal financial data → consent, privacy policy).
- Scraping bank internal APIs. Never.
