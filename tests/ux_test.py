#!/usr/bin/env python3
"""
UX regression test for dist/index.html (see docs/UX-SPEC.md).

Setup (once):  pip3 install playwright && python3 -m playwright install chromium
Run:           python3 tests/ux_test.py
Exit code 0 and "ALL PASSED" = OK.

The test copies dist/index.html into a temp folder, swaps the BANKS array for
29 fake banks (so scrolling is possible), serves it locally and drives Chromium
at a phone-sized viewport. No network access is needed: telegram-web-app.js is
blocked (the app must work without it) and bank URLs are stubbed.
"""
import asyncio, functools, http.server, json, re, sys, tempfile, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "dist" / "index.html").read_text(encoding="utf-8")

NAMES = ["Agrobank","Aloqabank","Anorbank","Asakabank","AVO bank","Davr bank","Garant bank","Hamkorbank",
         "Hayot bank","InfinBank","Ipak Yo'li Banki","Ipoteka bank","Kapitalbank","Madad Invest","Mikrokreditbank",
         "NBU","Octobank","Orient Finans","Poytaxt bank","SQB","Smartbank","TBC Bank","Tenge bank","Trastbank",
         "Turonbank","Universal bank","Uzum Bank","Xalq banki","Ziraat Bank"]
def bid(n): return re.sub(r"\W", "", n.lower())

failures = []
def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: failures.append(msg)

def serve(directory):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=directory)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

async def main():
    m = re.search(r"const BANKS = \[.*?\n\];", SRC, flags=re.S)
    if not m:
        print("FAIL: could not find `const BANKS = [ ... ];` block in dist/index.html"); sys.exit(1)
    fake = ",\n".join(json.dumps({"id": bid(n), "name": n, "url": f"https://bank.test/{bid(n)}"}) for n in NAMES)
    html = SRC[:m.start()] + "const BANKS = [\n" + fake + "\n];" + SRC[m.end():]
    tmp = tempfile.mkdtemp(); Path(tmp, "index.html").write_text(html, encoding="utf-8")
    srv = serve(tmp); base = f"http://127.0.0.1:{srv.server_address[1]}/index.html"

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        ctx = await browser.new_context(viewport={"width": 390, "height": 760})
        await ctx.route("**/telegram-web-app.js", lambda r: r.abort())
        await ctx.route("https://bank.test/**", lambda r: r.fulfill(body="bank page"))
        page = await ctx.new_page()
        errors = []; page.on("pageerror", lambda e: errors.append(str(e)))

        async def grid_names():
            return await page.eval_on_selector_all("#all .tile .name", "e=>e.map(x=>x.textContent)")
        async def tile_top(i):
            return await page.evaluate(f"document.querySelector('#all .tile[data-id=\"{i}\"]').getBoundingClientRect().top")
        async def open_and_return(i, scroll):
            await page.evaluate(f"window.scrollTo(0,{scroll})"); await page.wait_for_timeout(80)
            await page.click(f'#all .tile[data-id="{i}"]'); await page.wait_for_timeout(300)
            before = await tile_top(i)
            async with ctx.expect_page() as pi: await page.click("#openBtn")
            pop = await pi.value; await page.wait_for_timeout(200); await pop.close()
            await page.bring_to_front(); await page.evaluate("window.dispatchEvent(new Event('focus'))")
            await page.wait_for_timeout(300)
            return before, await tile_top(i)

        await page.goto(base); await page.wait_for_timeout(300)
        print("First open")
        check(not await page.is_visible("#recent"), "recents hidden on first open")
        check(not await page.is_visible("#allTitle"), "'Barcha banklar' title hidden on first open")
        got = await grid_names()
        check(got == sorted(NAMES, key=str.lower), "grid is alphabetical")

        print("Return from bank (scrolled, recents appear for the first time)")
        b, a = await open_and_return("ipotekabank", 900)
        check(abs(a - b) <= 2, f"tapped tile keeps viewport position ({b:.0f} -> {a:.0f})")
        check(await page.is_visible("#recent"), "recents strip visible after return")
        check(await grid_names() == got, "main grid order unchanged after use")

        print("Second return")
        b, a = await open_and_return("trastbank", 1500)
        check(abs(a - b) <= 2, f"tapped tile keeps viewport position ({b:.0f} -> {a:.0f})")
        chips = await page.eval_on_selector_all("#recentStrip .chip .name", "e=>e.map(x=>x.textContent)")
        check(chips[:2] == ["Trastbank", "Ipoteka bank"], f"recents most-recent first {chips}")

        print("At top")
        await open_and_return("agrobank", 0)
        check(await page.evaluate("scrollY") == 0, "stays at top when user was at top")

        print("Search")
        await page.fill("#q", "ban"); await page.wait_for_timeout(100)
        check(not await page.is_visible("#recent"), "recents hidden while searching")
        check((await page.inner_text("#allTitle")).lower() == "qidiruv natijalari", "title = Qidiruv natijalari")
        await page.fill("#q", "zzzz"); await page.wait_for_timeout(100)
        check("Hech narsa topilmadi" in await page.inner_text("#all"), "empty state shown")
        await page.fill("#q", ""); await page.wait_for_timeout(100)

        print("Webview reload while away")
        await page.evaluate("window.scrollTo(0,1200)"); await page.wait_for_timeout(80)
        await page.click('#all .tile[data-id="tbcbank"]'); await page.wait_for_timeout(300)
        b = await tile_top("tbcbank")
        async with ctx.expect_page() as pi: await page.click("#openBtn")
        await (await pi.value).close()
        await page.reload(); await page.wait_for_timeout(400)
        a = await tile_top("tbcbank")
        check(abs(a - b) <= 2, f"position restored after reload ({b:.0f} -> {a:.0f})")
        check(await page.is_visible("#recent"), "recents persisted across reload")
        await page.reload(); await page.wait_for_timeout(300)
        check(await page.evaluate("scrollY") == 0, "fresh load starts at top")

        print("Sheet")
        await page.click('#all .tile[data-id="kapitalbank"]'); await page.wait_for_timeout(250)
        check("bank.test" in await page.inner_text("#sheetUrl"), "sheet shows the domain")
        await page.keyboard.press("Escape"); await page.wait_for_timeout(250)
        check(not await page.evaluate("document.getElementById('sheetBg').classList.contains('on')"), "Esc closes sheet")

        check(not errors, f"no JS errors {errors}")
        await browser.close()
    srv.shutdown()
    print("\nALL PASSED" if not failures else f"\n{len(failures)} FAILED"); sys.exit(1 if failures else 0)

asyncio.run(main())
