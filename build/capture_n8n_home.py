#!/usr/bin/env python3
"""Screenshot the n8n.io homepage and its logo for the deck's "Meet n8n" slide:
assets/shots/n8n-home.png (hero, 1440x810 @2x) and assets/shots/n8n-logo.png (the header logo mark + wordmark).
The cookie banner is hidden before the shot (non-wsq-courseware-build: no cookie or promo banner on a vendor shot).
Re-run whenever n8n.io changes its homepage or logo (n8n 3.x rebrand, Dec 2026)."""
import os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(os.path.dirname(HERE), "assets", "shots")
HIDE = r"""() => {
  document.querySelectorAll('[class*=cookiescript], #cookiescript_injected, #cookiescript_injected_wrapper').forEach(e => e.remove());
  [...document.querySelectorAll('body *')].forEach(e => {
    const s = getComputedStyle(e);
    if ((s.position === 'fixed' || s.position === 'sticky') && /cookie/i.test(e.innerText || '')) e.remove();
  });
  // the hero canvas's pink "CLICK HERE" tag would read as an instruction on a slide (C978 v3.2 QA).
  // An animation rewrites the tag's own inline visibility and its class is shared with the page's real buttons,
  // so match it by its text, hide its (unanimated) parent, and repeat every 50 ms until the shot.
  const tag = () => [...document.querySelectorAll('body *')].filter(e => /^\s*click\s+here\s*$/i.test(e.textContent || '')
      && ![...e.children].some(c => /click\s+here/i.test(c.textContent || '')))
    .forEach(e => (e.parentElement || e).style.setProperty('visibility', 'hidden', 'important'));   // the page animates the tag's own style
  tag(); if (!window.__c978tag) window.__c978tag = setInterval(tag, 50);
}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 810}, device_scale_factor=2)
    pg.goto("https://n8n.io/", wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(4000); pg.evaluate(HIDE); pg.wait_for_timeout(800)
    hero = pg.inner_text("h1").replace("\n", " ")
    assert "cookie" not in pg.evaluate("document.elementFromPoint(150, 300).innerText || ''").lower(), "cookie banner still shown"
    pg.evaluate(HIDE)   # again: the tag can appear after the first pass
    pg.screenshot(path=os.path.join(SHOTS, "n8n-home.png"))
    logo = pg.locator("header a.logo").first
    bb = logo.bounding_box(); pad = 10
    pg.screenshot(path=os.path.join(SHOTS, "n8n-logo.png"),
                  clip={"x": bb["x"] - pad, "y": bb["y"] - pad, "width": bb["width"] + 2 * pad, "height": bb["height"] + 2 * pad})
    b.close()
# The header pill is light grey: key it out so the logo sits on any slide background (dark ink -> alpha by darkness).
from PIL import Image
lp = os.path.join(SHOTS, "n8n-logo.png"); im = Image.open(lp).convert("RGB")
bg = max(sum(im.getpixel((x, y))) / 3 for x, y in [(1, 1), (im.width - 2, 1), (1, im.height - 2), (im.width - 2, im.height - 2)])
out = Image.new("RGBA", im.size)
out.putdata([(20, 20, 20, max(0, min(255, int(255 * (bg - sum(px) / 3) / max(bg - 20, 1))))) for px in im.getdata()])
out.crop(out.getbbox()).save(lp)
print("saved assets/shots/n8n-home.png and n8n-logo.png  ·  hero:", hero)
