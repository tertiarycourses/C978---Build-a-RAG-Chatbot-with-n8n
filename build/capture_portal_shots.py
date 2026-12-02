"""Screenshot the course website (docs/, the GitHub Pages copy of the Quorvia ERP Portal) for the deck:
assets/shots/quorvia-erp-portal-hero.png and quorvia-erp-portal-chat.png. The chat reply is mocked (no n8n call).

    python3 build/capture_portal_shots.py
"""
import functools, http.server, json, os, socketserver, threading
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "assets", "shots")
HOOK = "https://your-workspace.app.n8n.cloud/webhook/quorvia-erp-assistant"
SET = {"chatWebhook": HOOK, "approverEmail": "approver@example.com"}
REPLY = {"reply": "A S$12,000 purchase (before GST) needs the Head of Department: it is above S$5,000 "
                  "and up to and including S$50,000."}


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
    b.close()
srv.shutdown()
