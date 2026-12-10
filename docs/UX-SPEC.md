# UX spec — required behaviours

These are acceptance criteria agreed with Saparboy. `tests/ux_test.py` checks the ones marked 🧪.

## Layout
- Header: title "Kredit to'lash" + one-line explanation (card/loan code entered only on the bank page).
- Search field (bank name or domain).
- "So'nggi ishlatilgan" section: horizontal strip of compact chips, max 6, most recent first, constant height.
- "Barcha banklar" section: grid, 3 columns on phones, 4 columns ≥480px. Tile = initials avatar, name, 🔒 domain.
- Footer card: responsible-borrowing message (not a privacy blurb).

## Behaviour
1. 🧪 **First open:** recents section hidden, "Barcha banklar" title hidden — just the alphabetical grid.
2. 🧪 **Main grid is always the full alphabetical list** (`localeCompare(..., "uz")`). It never reorders; a used bank stays in place (it's *also* shown in recents).
3. Tap tile → bottom confirm sheet with bank name, domain (green lock), note, "Bekor qilish" / "Ochish".
   Telegram BackButton and Esc close the sheet; tapping the backdrop closes it.
4. "Ochish" → `Telegram.WebApp.openLink(url)` (outside Telegram: `window.open`). The screen is **not** re-rendered while leaving.
5. 🧪 **On return** (Telegram `activated`, `visibilitychange`, `focus`, `pageshow`, 2.5s fallback): re-render, recents appear/update.
6. 🧪 **Scroll position is preserved by element, not by pixels.** The tile the user tapped must be at the same viewport Y after return, even when the recents block appears above for the first time. If the tapped tile is off-screen, use the first visible tile as anchor.
7. 🧪 **If the user was at the very top** (scrollY < 8), stay at top so the new recents strip is visible.
8. The tile the user came back from gets a ~1.2s highlight ring (only if on screen).
9. 🧪 **Webview reload while away** (Android can kill it): anchor saved in `sessionStorage`, restored on load within 30 min, then cleared. A fresh launch starts at top.
10. 🧪 **Search:** filters grid, title becomes "Qidiruv natijalari", recents hidden while query is non-empty; "Hech narsa topilmadi" when empty. Enter closes the keyboard.
11. 🧪 Recents persist across reloads (DeviceStorage / localStorage); ids no longer in `BANKS` are dropped.
12. Telegram: `ready()`, `expand()`, header/background colour = `secondary_bg_color`, `disableVerticalSwipes()` so scrolling the grid doesn't close the app. Haptics: light impact on tap, success on open.
13. `prefers-reduced-motion` disables animations. Light and dark themes via `--tg-theme-*`.
