"""Screenshot every lab workflow canvas in n8n for the deck: assets/shots/n8n-lab-NN.png.

    python3 build/capture_n8n_workflow_shots.py            # Labs 7, 8, 9, 11, 12 (the rest: assets/shots/user/)
    python3 build/capture_n8n_workflow_shots.py 2 8        # some labs
    python3 build/capture_n8n_workflow_shots.py --cleanup  # remove the throwaway container + volume

Uses a THROWAWAY n8n container (c978-shot, port 5679, owner trainer@example.com) so no real email or
credential ever shows in a screenshot. Credentials are placeholders, attached only so nodes draw without
red warnings. Workflows are re-imported from labs/ on every run (old copies deleted first).
Recipe that works on n8n 3.x: viewport 1600x900 @2x, click "Hide chat" (chat-triggered workflows open
the Chat + Logs panel), click empty canvas, press "1" = zoom to fit, then hide the floating
"Open chat"/"Execute workflow" button (it covers the labels of the bottom node row).
"""
import glob, json, os, secrets, subprocess, sys, time
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "build", ".n8n_shot_state")      # gitignored: holds the throwaway password
OUT = os.path.join(ROOT, "assets", "shots")
BASE, NAME, VOL, EMAIL = "http://localhost:5679", "c978-shot", "c978-shot-data", "trainer@example.com"
NEED = {"lmChatOpenAi": "openAiApi", "embeddingsOpenAi": "openAiApi", "rerankerCohere": "cohereApi",
        "vectorStorePinecone": "pineconeApi", "gmail": "gmailOAuth2",
        "httpRequestTool": "httpHeaderAuth", "gmailTool": "gmailOAuth2", "mistralAi": "mistralCloudApi",
        "googleSheets": "googleSheetsOAuth2Api"}
CREDS = {"openAiApi": ("OpenAI account", {"apiKey": "sk-placeholder"}),
         "cohereApi": ("Cohere account", {"apiKey": "placeholder"}),
         "pineconeApi": ("Pinecone account", {"apiKey": "placeholder"}),
         "gmailOAuth2": ("Gmail account", {"clientId": "placeholder", "clientSecret": "placeholder"}),
         "httpHeaderAuth": ("Firecrawl API key", {"name": "Authorization", "value": "Bearer placeholder"}),
         "mistralCloudApi": ("Mistral Cloud account", {"apiKey": "placeholder"}),
         "googleSheetsOAuth2Api": ("Google Sheets account", {"clientId": "placeholder", "clientSecret": "placeholder"})}

def sh(*a): return subprocess.run(a, capture_output=True, text=True)

if "--cleanup" in sys.argv:
    sh("docker", "rm", "-f", NAME); sh("docker", "volume", "rm", VOL)
    if os.path.exists(os.path.join(STATE, "pw.txt")): os.remove(os.path.join(STATE, "pw.txt"))
    print("removed", NAME, VOL); sys.exit(0)

labs = [int(x) for x in sys.argv[1:]] or [7, 8, 9, 11, 12]   # v3.1: Labs 1-3, 5, 6, 10 use the owner's own canvas shots (assets/shots/user/)
os.makedirs(STATE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
if NAME not in sh("docker", "ps", "--format", "{{.Names}}").stdout.split():
    if NAME in sh("docker", "ps", "-a", "--format", "{{.Names}}").stdout.split():
        sh("docker", "start", NAME)
    else:
        sh("docker", "run", "-d", "--name", NAME, "-p", "5679:5678", "-e", "N8N_SECURE_COOKIE=false",
           "-v", f"{VOL}:/home/node/.n8n", "n8nio/n8n:latest")
for _ in range(60):
    try:
        if requests.get(BASE + "/rest/credentials", timeout=2).status_code == 401: break   # REST routes are up (401 = needs login; /healthz and /rest/settings answer earlier)
    except Exception: pass
    time.sleep(2)

s = requests.Session(); s.headers["browser-id"] = "c978-shot-browser"
pwf = os.path.join(STATE, "pw.txt")
if not os.path.exists(pwf):
    pw = "Shot-" + secrets.token_hex(6) + "a1A"
    r = s.post(BASE + "/rest/owner/setup", json=dict(email=EMAIL, firstName="Quorvia", lastName="Trainer", password=pw))
    r.raise_for_status(); open(pwf, "w").write(pw)
PW = open(pwf).read()
s.post(BASE + "/rest/login", json=dict(emailOrLdapLoginId=EMAIL, password=PW)).raise_for_status()
s.post(BASE + "/rest/me/survey", json={"version": "v4"})   # a new owner gets the "Customize n8n to you" modal over every canvas

have = {c["type"]: {"id": c["id"], "name": c["name"]} for c in s.get(BASE + "/rest/credentials").json()["data"]}
for t, (name, data) in CREDS.items():
    if t not in have:
        d = s.post(BASE + "/rest/credentials", json=dict(name=name, type=t, data=data)).json()["data"]
        have[t] = {"id": d["id"], "name": name}

for w in s.get(BASE + "/rest/workflows").json()["data"]:          # fresh copies every run
    s.post(f"{BASE}/rest/workflows/{w['id']}/archive"); s.delete(f"{BASE}/rest/workflows/{w['id']}")
ids = {}
for f in sorted(glob.glob(os.path.join(ROOT, "labs", "lab-*", "workflow-*.json"))):
    n = int(os.path.basename(os.path.dirname(f))[4:6]); w = json.load(open(f, encoding="utf-8"))
    for node in w["nodes"]:
        t = NEED.get(node["type"].split(".")[-1])
        if t: node["credentials"] = {t: have[t]}
    r = s.post(BASE + "/rest/workflows", json={k: w[k] for k in ("name", "nodes", "connections", "settings") if k in w})
    r.raise_for_status(); ids[n] = r.json()["data"]["id"]

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2).new_page()
    pg.goto(BASE + "/signin"); pg.wait_for_load_state("networkidle")
    pg.fill("input[type=email]", EMAIL); pg.fill("input[type=password]", PW)
    pg.keyboard.press("Enter"); pg.wait_for_url("**/home/**", timeout=30000)
    for n in labs:
        pg.goto(f"{BASE}/workflow/{ids[n]}"); pg.wait_for_selector(".vue-flow__node", timeout=30000)
        pg.wait_for_timeout(1500)
        for sel in ["button:has-text('Skip')", "button:has-text('Get started')", "button:has-text('Got it')", "button:has-text('Dismiss')", "[data-test-id='close-button']", ".el-dialog__headerbtn"]:
            try:
                if pg.is_visible(sel): pg.click(sel)
            except Exception: pass
        for _ in range(2):
            try:
                if pg.is_visible("button:has-text('Hide chat')"): pg.click("button:has-text('Hide chat')"); pg.wait_for_timeout(600)
            except Exception: pass
        pg.mouse.click(1500, 860); pg.keyboard.press("1"); pg.wait_for_timeout(1200)
        # fit puts the bottom row's labels under the Logs bar: zoom out one step (crop_canvas trims the margin)
        pg.keyboard.press("-"); pg.wait_for_timeout(800)
        # the floating "Open chat" / "Execute workflow" button sits over the bottom row's labels: hide it
        pg.evaluate("""() => document.querySelectorAll('button').forEach(b => {
            const t = (b.innerText || '').trim();
            if (/^(Open chat|Execute( workflow)?|Hide chat)$/.test(t)) b.style.visibility = 'hidden'; })""")
        pg.wait_for_timeout(300)
        # n8n 3.x: shoot the canvas element only, with its floating panels hidden (the sidebar width and the
        # control positions move between releases, so fixed crop boxes left chrome in the v3.0 shots)
        pg.add_style_tag(content=".vue-flow__panel, .vue-flow__controls, [class*='canvasControls'], [class*='CanvasControls'],"
                                 " [data-test-id='canvas-controls'], [data-test-id*='logs'] { visibility: hidden !important; }")
        pg.wait_for_timeout(300)
        out = os.path.join(OUT, f"n8n-lab-{n:02d}.png"); pg.locator(".vue-flow").first.screenshot(path=out)
        print("saved", os.path.relpath(out, ROOT))
    b.close()
