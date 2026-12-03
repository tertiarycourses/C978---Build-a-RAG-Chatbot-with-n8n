"""Screenshot the course website (docs/, the GitHub Pages copy of the Quorvia ERP Portal) for the deck:
assets/shots/quorvia-erp-portal-hero.png, -chat.png (Lab 3), -po-ask.png (Lab 6: a PO row's Ask button) and
-setup.png (the Setup panel). The chat reply is mocked (no n8n call).

    python3 build/capture_portal_shots.py
"""
import functools, http.server, json, os, socketserver, threading
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "assets", "shots")
HOOK = "https://your-workspace.app.n8n.cloud/webhook/quorvia-erp-assistant"
SET = {"chatWebhook": HOOK, "escalationEmail": "trainer@example.com"}
REPLY = {"reply": "A S$12,000 purchase (before GST) needs the Head of Department: it is above S$5,000 "
                  "and up to and including S$50,000."}
RAG = {"reply": "That is PO-2026-00047: freight forwarding of finished goods to Ho Chi Minh City for the Q3 rollout. "
                "Supplier: Cobalt Reef Logistics Pte Ltd. Total including GST: S$66,838.80. Approved by Ms Evelyn Quah (CFO). "
                "Required delivery: 26 Jun 2026. Status: partially received."}


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=os.path.join(REPO, "docs")))
port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    pg.add_init_script(f"localStorage.setItem('quorviaErpPortal.settings', {json.dumps(json.dumps(SET))});")
    pg.route(HOOK, lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(REPLY),
                                       headers={"Access-Control-Allow-Origin": "*"}))
    pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(600)
    pg.screenshot(path=os.path.join(OUT, "quorvia-erp-portal-hero.png")); print("saved assets/shots/quorvia-erp-portal-hero.png")
    pg.click("#chatToggle"); pg.wait_for_timeout(500)
    pg.fill("#chatInput", "Who must approve a S$12,000 purchase?"); pg.click("#chatSend")
    pg.wait_for_function("document.querySelector('#chatHistory').innerText.includes('Head of Department')", timeout=15000)
    pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(OUT, "quorvia-erp-portal-chat.png")); print("saved assets/shots/quorvia-erp-portal-chat.png")
    # Lab 6: the Ask button on a PO row asks about the PO's purpose; mocked RAG reply from po_index.csv
    pg2 = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    pg2.add_init_script(f"localStorage.setItem('quorviaErpPortal.settings', {json.dumps(json.dumps(SET))});")
    pg2.route(HOOK, lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(RAG), headers={"Access-Control-Allow-Origin": "*"}))
    pg2.goto(f"http://127.0.0.1:{port}/index.html"); pg2.wait_for_load_state("networkidle")
    pg2.fill("#poSearch", "PO-2026-00047"); pg2.wait_for_timeout(400)
    pg2.locator("#poBody button").first.scroll_into_view_if_needed(); pg2.locator("#poBody button").first.click()
    pg2.wait_for_function("document.querySelector('#chatHistory').innerText.includes('Evelyn Quah')", timeout=15000)
    pg2.evaluate("const sec = document.querySelector('#poSearch').closest('section'); sec.scrollIntoView(); window.scrollBy(0, -90);")
    pg2.wait_for_timeout(500)
    pg2.screenshot(path=os.path.join(OUT, "quorvia-erp-portal-po-ask.png")); print("saved assets/shots/quorvia-erp-portal-po-ask.png")
    # the Setup panel (no approver field since v3.0: Lab 7's escalation email)
    pg3 = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    pg3.add_init_script(f"localStorage.setItem('quorviaErpPortal.settings', {json.dumps(json.dumps(SET))});")
    pg3.goto(f"http://127.0.0.1:{port}/index.html"); pg3.wait_for_load_state("networkidle")
    pg3.click("#setupToggle") if pg3.locator("#setupToggle").count() else None
    pg3.wait_for_timeout(500)
    pg3.screenshot(path=os.path.join(OUT, "quorvia-erp-portal-setup.png")); print("saved assets/shots/quorvia-erp-portal-setup.png")
    b.close()
srv.shutdown()
