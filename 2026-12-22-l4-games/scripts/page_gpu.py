"""Part C of PASS-CRITERIA.md in a real browser, then pictures and a screen recording of the page. Not part of any PR.

  page_gpu.py URL OUT     writes OUT/page.json, OUT/page/*.png and OUT/page/*.webm
"""
import json, statistics, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
url, out = sys.argv[1], Path(sys.argv[2]); pics = out / "page"; pics.mkdir(parents=True, exist_ok=True)
READY = "document.querySelector('#list')?.dataset.shown"
# click, then wait until the new list has been drawn: the time a person would see
CLICK = """async i => { const list = document.querySelector('#list'), b = document.querySelectorAll('#history li > button')[i];
  const start = performance.now(); b.click();
  while (!list.dataset.shown) await new Promise(done => { const o = new MutationObserver(() => { o.disconnect(); done(); }); o.observe(list, {attributes: true}); });
  await new Promise(requestAnimationFrame); return performance.now() - start; }"""
DOT = """() => { const d = document.createElement('div');
  d.style.cssText = 'position:fixed;width:26px;height:26px;border-radius:50%;background:#1c6b6644;border:2px solid #1c6b66;left:-50px;top:-50px;z-index:9;pointer-events:none;transform:translate(-50%,-50%);transition:transform .15s';
  document.body.append(d); addEventListener('mousemove', e => { d.style.left = e.clientX + 'px'; d.style.top = e.clientY + 'px'; });
  addEventListener('mousedown', () => d.style.transform = 'translate(-50%,-50%) scale(.6)'); addEventListener('mouseup', () => d.style.transform = 'translate(-50%,-50%)'); }"""
# a caption bar at the foot of the recording, in the page's own colours
CAPTION = """text => { let c = document.querySelector('#caption');
  if (!c) { c = document.createElement('div'); c.id = 'caption'; c.style.cssText = 'position:fixed;left:0;right:0;bottom:0;padding:18px 24px;background:#1d2a29;color:#fff;font:600 21px/1.35 Inter,system-ui,sans-serif;text-align:center;z-index:8;pointer-events:none'; document.body.append(c); document.body.style.paddingBottom = '90px'; }
  c.textContent = text; }"""
errors, ms = [], []
with sync_playwright() as p:
    browser = p.chromium.launch()
    def tab(**kw):
        ctx = browser.new_context(**kw); page = ctx.new_page()
        page.on("pageerror", lambda e: errors.append(str(e))); page.on("console", lambda m: m.type == "error" and errors.append(m.text))
        page.goto(url); page.wait_for_function(READY); return ctx, page
    ctx, page = tab(viewport={"width": 1280, "height": 900})
    shoppers = page.evaluate("fetch('api/store').then(r => r.json()).then(s => s.examples.length)")
    for _ in range(shoppers):
        page.click("#another"); page.wait_for_function(READY)
        n = page.locator("#history li").count() - 1
        for i in range(n if n > 1 else 0):
            for _ in range(2): ms.append(page.evaluate(CLICK, i))  # leave it out, put it back
    ctx.close()
    for name, kw in {"wide": {"viewport": {"width": 1280, "height": 900}}, "dark": {"viewport": {"width": 1280, "height": 900}, "color_scheme": "dark"}, "phone": {"viewport": {"width": 390, "height": 844}}}.items():
        ctx, page = tab(device_scale_factor=2, **kw); page.wait_for_timeout(700); page.screenshot(path=pics / f"{name}.png")
        if name == "wide":
            page.locator(".place").nth(1).click(); page.wait_for_function("![...document.querySelectorAll('.open strong')].some(e => e.textContent === '\\u2026')")
            page.wait_for_timeout(500); page.screenshot(path=pics / "open.png")
        ctx.close()
    size = {"width": 1100, "height": 800}
    ctx, page = tab(viewport=size, record_video_dir=str(pics), record_video_size=size); page.evaluate(DOT); page.mouse.move(900, 300)
    def tap(target, wait):
        target.scroll_into_view_if_needed(); b = target.bounding_box(); page.mouse.move(b["x"] + min(b["width"] / 2, 260), b["y"] + b["height"] / 2, steps=28)
        page.wait_for_timeout(250); page.mouse.down(); page.wait_for_timeout(120); page.mouse.up(); page.wait_for_timeout(wait)
    def say(text, wait=1700): page.evaluate(CAPTION, text); page.wait_for_timeout(wait)
    say("What a shopper bought, and what the model would show next", 2800); item = page.locator("#history li > button").nth(1)
    say("Leave out one purchase, and the list changes"); tap(item, 2600); tap(item, 1500)
    row = page.locator(".place").nth(1); say("Open a product to see its place without each purchase"); tap(row, 3200); tap(row, 500)
    if page.locator("#rule").is_visible():
        say("Without vLLM-GR's Constraint Table, the model can write things that are not products", 2200); tap(page.locator("#table"), 3000); tap(page.locator("#table"), 1200)
    say("Another shopper, another list", 1200); tap(page.locator("#another"), 2200)
    say("Your own model is one Python file away", 2600); ctx.close(); page.video.save_as(pics / "demo.webm"); page.video.delete(); browser.close()
res = {"clicks": len(ms), "click to new list, median ms": round(statistics.median(ms), 1), "p95 ms": round(sorted(ms)[int(.95 * len(ms))], 1), "slowest ms": round(max(ms), 1), "errors in the browser": errors}
res["pass"] = not errors  # PASS-CRITERIA-L4.md: the time is reported without a bar
(out / "page.json").write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res)); sys.exit(not res["pass"])
