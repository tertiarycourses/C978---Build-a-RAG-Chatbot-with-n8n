"""Screenshot the n8n Agents builder (n8n 3.4+, Preview) with the Lab 10 SKILL.md uploaded, for the bonus topic.

    python3 build/capture_n8n_agent_shot.py      # needs the throwaway c978-shot instance (capture_n8n_workflow_shots.py)

Saves assets/shots/n8n-agent-upload.png (the Add skill dialog), n8n-agent-skill-md.png (the parsed SKILL.md:
name, 'When to use this skill', 'What the skill does') and assets/shots/n8n-agent-skill.png (the agent's
Build tab with name, instructions and the skill). Path that works on n8n 3.4.2: Overview -> Agents tab ->
Create agent -> Skills: Add skill -> Create skill -> Upload SKILL.md. No model credential is selected, so nothing secret shows.
"""
import glob, os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PW = open(os.path.join(ROOT, "build", ".n8n_shot_state", "pw.txt")).read()
SKILL = glob.glob(os.path.join(ROOT, "labs", "lab-10*", "skill", "SKILL.md"))[0]
OUT = os.path.join(ROOT, "assets", "shots")
B = "http://localhost:5679"
import sys; sys.path.insert(0, os.path.join(ROOT, "build"))
from data_domain1 import AGENT_NAME, AGENT_INSTRUCTIONS

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2).new_page()
    pg.goto(B + "/signin"); pg.fill("input[type=email]", "trainer@example.com"); pg.fill("input[type=password]", PW)
    pg.keyboard.press("Enter"); pg.wait_for_url("**/home/**", timeout=30000)
    pg.goto(B + "/home/agents"); pg.wait_for_timeout(1500)
    pg.get_by_role("button", name="Create agent").first.click(); pg.wait_for_timeout(2500)
    # name: the big "Untitled" heading is an inline edit
    try:
        pg.get_by_text("Untitled", exact=True).last.click(); pg.wait_for_timeout(400)
        pg.keyboard.press("Meta+A"); pg.keyboard.type(AGENT_NAME); pg.keyboard.press("Enter"); pg.wait_for_timeout(800)
    except Exception as e:
        print("name not set:", e)
    # Instructions is an editor, not a <textarea>: click into the box under "What this agent should do" and type
    pg.get_by_text("What this agent should do").click(); pg.mouse.click(820, 490); pg.wait_for_timeout(300)
    pg.keyboard.type(AGENT_INSTRUCTIONS, delay=2); pg.wait_for_timeout(600)
    pg.mouse.click(100, 500); pg.wait_for_timeout(500)
    pg.get_by_text("Add skill").click(); pg.wait_for_timeout(1000)
    pg.get_by_text("Create skill").click(); pg.wait_for_timeout(1200)
    pg.screenshot(path=os.path.join(OUT, "n8n-agent-upload.png")); print("saved assets/shots/n8n-agent-upload.png")
    with pg.expect_file_chooser() as fc:
        pg.get_by_text("Upload SKILL.md").click()
    fc.value.set_files(SKILL); pg.wait_for_timeout(2500)
    pg.screenshot(path=os.path.join(OUT, "n8n-agent-skill-md.png")); print("saved assets/shots/n8n-agent-skill-md.png")
    pg.get_by_role("button", name="Save skill").click(); pg.wait_for_timeout(2000)
    for _ in range(2):                       # back to the agent: close any dialog still open
        x = pg.locator("[role=dialog] button[aria-label*=lose], [role=dialog] [data-testid*=close]")
        if x.count() and x.first.is_visible(): x.first.click(); pg.wait_for_timeout(800)
    pg.mouse.wheel(0, 0); pg.wait_for_timeout(800)
    pg.screenshot(path=os.path.join(OUT, "n8n-agent-skill.png")); print("saved assets/shots/n8n-agent-skill.png")
    b.close()
