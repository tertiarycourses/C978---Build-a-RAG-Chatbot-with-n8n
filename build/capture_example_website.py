#!/usr/bin/env python3
"""Screenshot the Lab 4 example website (build/example_website/index.html) for the deck: assets/shots/example-website.png.
Opened from file:// with no webhook saved, so the Settings panel shows the Webhook URL field the lab is about."""
import os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "shots", "example-website.png")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1100, "height": 720}, device_scale_factor=2)
    pg.goto("file://" + os.path.join(HERE, "example_website", "index.html"))
    pg.fill("#url", "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-assistant")
    pg.fill("#text", "Who must approve a S$12,000 purchase?")
    pg.screenshot(path=OUT); b.close()
print("saved", os.path.relpath(OUT, os.path.dirname(HERE)))
