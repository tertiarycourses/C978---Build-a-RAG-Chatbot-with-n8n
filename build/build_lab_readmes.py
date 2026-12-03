#!/usr/bin/env python3
"""Generate the lab folders and the course website from the same single source (course_data.py +
data_domainN.py) that drives the deck, LP and LG, so the labs never drift.

Each lab folder (user rule, 3 Dec 2026) holds: lab-NN-instructions.pdf (no Markdown file), the n8n
workflow JSON, and its data (data/ for the RAG labs, mock-data/ for Lab 2, skill/ for Lab 10).
The Quorvia ERP Portal is ONE website, published twice from build/portal/: docs/ (GitHub Pages,
course_data.SITE_URL) and labs/quorvia-erp-portal/ (the local copy in the lab files, with its own pdf/).
labs/README.md (index) and labs/tools.md stay at the labs/ level."""
import glob, importlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import course_data as C
from data_domain2 import WORKFLOW_FILES

REPO = os.path.dirname(HERE)              # course repo root
LABS = os.path.join(REPO, "labs")
PACK = "quorvia-erp-knowledge-pack"


def load():
    acts, scen = [], None
    for f in sorted(glob.glob(os.path.join(HERE, "data_domain[0-9]*.py"))):
        name = os.path.basename(f)[:-3]
        n = re.search(r"\d+", name).group()
        m = importlib.import_module(name)
        acts += getattr(m, f"DOMAIN{n}")
        scen = scen or getattr(m, "SCENARIO", None)
    return sorted(acts, key=lambda a: a["num"]), scen


ACTS, SCENARIO = load()
TOPICS = {t["num"]: t for t in C.TOPICS}


def slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return s[:60].rstrip("-")


def minutes():
    """Each lab's share of the Lesson Plan lab slot it sits in."""
    titles = lambda nums: ", ".join(f"Lab {n}" for n in nums)
    out = {}
    for _day, (_theme, rows) in C.SCHEDULE(titles).items():
        for _s, _e, mins, kind, text in rows:
            if kind not in ("lab", "bonus"):
                continue
            nums = [int(x) for x in re.findall(r"Lab (\d+)", text)]
            base, extra = divmod(mins, len(nums))       # shares sum exactly to the slot
            for i, n in enumerate(nums):
                out[n] = base + (1 if i < extra else 0)
    return out


PORTAL = "quorvia-erp-portal"
PORTAL_LINK = f"the course website, {C.SITE_URL} ({C.LOCAL_SITE_NOTE})"
MEMORY_500 = ("The chat answers 500 and the execution says 'No session ID found'.",
              "The memory node is looking for a chat trigger. Open the memory node → Session ID = Define below, "
              "Key = {{ $json.body.sessionId }}, then publish again.")
SWITCHED = ("The chat says Setup is incomplete, or answers from an older lab.",
            "The online site and the local copy keep separate Setup settings. Open ⚙ Setup on the copy you are using "
            "and paste this lab's Production URL again.")
WEB_LABS = (2, 4, 7, 8)          # labs whose workflow the website calls (central site, docs/)
RAG_LABS = (3, 4, 5, 6, 7, 8, 9)  # labs that load the 100 PO PDFs: each ships data/purchase-orders/
GOOGLE = "A Google account (personal Gmail is fine) for the Gmail node: n8n sends the approval email from it."

EXTRA = {
 1: dict(
  prereq=["A laptop with a current Chrome or Edge browser.",
          "Your n8n workspace: in class, your seat's workspace URL and login from the trainer.",
          "An OpenAI API key: you save it as an n8n credential in this lab (Step 3).",
          "A free Firecrawl API key (firecrawl.dev → sign up → API Keys) for the web-search tool (Step 4)."],
  trouble=[("You can't sign in to n8n.", "Open your own workspace URL, not app.n8n.cloud/login, and type the password exactly (it is case-sensitive). If it still fails, ask the trainer; do not create a new trial."),
           ("The chat answers with an error (401 or 'Incorrect API key').", "Open 'OpenAI Chat Model', re-create the OpenAI credential with your key (no spaces) and select it."),
           ("Web Search fails with 401.", "Open 'Web Search (Firecrawl)' → Credential: Header Auth with Name 'Authorization' and Value 'Bearer ' + your key (one space after Bearer)."),
           ("The agent does the sum in its head.", "Open the agent's log: no Calculator call. Re-read the System Message rule 'use it for EVERY sum', lower the temperature and start a new chat."),
           ("The agent forgets the question on the next message.", "Check 'Simple Memory' is connected to the AI Agent's Memory input.")],
  challenge="Add one tool from the Tool input's list that needs no credential (for example Wikipedia) and write when to use it in the System Message. Ask a question that needs it and check the log.",
  reflect="LO1: what do the model, the memory, the tools and the instructions each add to an AI agent, and what does the temperature change?"),
 2: dict(
  prereq=["Completed Lab 1: your OpenAI and Firecrawl credentials work.",
          f"The Quorvia ERP Portal website in Chrome or Edge: {C.SITE_URL} ({C.LOCAL_SITE_NOTE}).",
          "The edge-case prompts in this lab's mock-data/edge-case-prompts.csv."],
  trouble=[("The portal's Setup Test says 404.", "Publish the workflow and paste the Production URL (…/webhook/quorvia-erp-assistant), not the Test URL (…/webhook-test/…)."),
           ("The portal says it could not reach the webhook.", "Usually CORS: in 'Chat Webhook' → Options set Allowed Origins (CORS) to *, save and publish again. Check the URL has no spaces."),
           ("The chat answers 500.", "Open the workflow's Executions tab and read the red node; usually a credential needs to be re-selected after import."),
           MEMORY_500,
           ("Two browser tabs share one conversation.", "They share the portal's session ID (stored in the browser). Open a private window for a fresh session.")],
  challenge="Write two edge-case prompts of your own that the agent gets wrong, then change ONE thing (System Message, temperature or a tool description) and retest all ten prompts: did your fix break anything else?",
  reflect="LO2: which edge cases did the tools fix, which needed better instructions, and which can only be caught by testing?"),
 3: dict(
  trouble=[("The store holds only one PO.", "Open 'Default Data Loader': Type of Data = Binary and Mode = Load All Input Data, so every uploaded PDF is read."),
           ("The form only takes one file.", "In the file picker select all 100 PDFs (click one file, then Ctrl+A or Cmd+A)."),
           ("The bot answers without the POs.", "Check 'Search Quorvia POs' is in 'Retrieve Documents (As Tool for AI Agent)' mode and that you uploaded the PDFs in THIS workflow since n8n last started: the Simple Vector Store is in memory and belongs to one workflow."),
           ("Follow-ups lose context.", "Make sure 'Simple Memory' is connected to the AI Agent's Memory input.")],
  challenge="Ask for every PO with one supplier (for example Norvane Test Instruments) and check the list against po_index.csv. What limits how many POs the agent can list?",
  reflect="LO3/LO4: walk through what happens, node by node, between a staff question and the answer: retrieval, augmentation, generation."),
 4: dict(
  prereq=["Completed Lab 3: you have seen the RAG chatbot answer from the 100 POs.",
          "Your OpenAI credential in n8n.",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}."],
  trouble=[("Setup's Test says 404.", "Publish the workflow and use the Production URL (…/webhook/quorvia-erp-chat), not the Test URL."),
           ("The chat says it could not reach the webhook.", "In 'Chat Webhook' set Allowed Origins (CORS) to *, save and publish again."),
           ("The chat answers 'I can't find that' for everything.", "The store is empty: open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs again. Uploads made from the editor's Test URL go to a different run."),
           ("The chat answers 500.", "Open the Executions tab, read the red node; usually a credential needs to be re-selected after import."),
           MEMORY_500],
  challenge="Ask the three questions in Test it, then ask two of your own that the bot gets wrong or only half right. Keep them: you will fix them in Topic 3.",
  reflect="LO4: what does the Webhook + Respond to Webhook pair give you that n8n's built-in chat window does not?"),
 5: dict(
  trouble=[("A search node fails with 401.", "Select your OpenAI credential on every Embeddings node (there are four in this workflow)."),
           ("A store reports far fewer chunks than expected.", "Re-import the workflow: the insert nodes need Embedding Batch Size 5000, or n8n clears the store before each batch of 200 and only the last batch survives."),
           ("Both searches return nothing.", "Submit the PDFs through 'Upload the PO PDFs' first, in the same session: the Simple Vector Stores are empty after n8n restarts.")],
  challenge="Change the fixed splitter's Chunk Size to 1000, upload again and re-run your MISS questions. Do they become hits? What is the cost?",
  reflect="LO5: why does cutting where the meaning changes retrieve better than cutting every 300 characters?"),
 6: dict(
  prereq=["Completed Lab 5: you know how to test a question and mark a HIT or a MISS.",
          "Your OpenAI credential in n8n.",
          "A free Cohere trial API key: sign up at dashboard.cohere.com → API keys (this lab shows how)."],
  trouble=[("Cohere returns 429 (too many requests).", "The trial key allows 10 rerank calls a minute. Wait a minute and run again."),
           ("Cohere returns 401.", "Re-create the 'Cohere API' credential with the trial key from dashboard.cohere.com, with no spaces."),
           ("Both lists are identical.", "Open 'Top 4: vector search + Cohere rerank' and check 'Rerank Results' is on, Limit = 20 and the Reranker Cohere node is connected.")],
  challenge="Change the reranker's Top N from 4 to 2. Is the right PO still in the list? What does that tell you about how confident the reranker is?",
  reflect="LO6: why does a reranker find the right PO when plain vector search ranks it fifth or tenth?"),
 7: dict(
  prereq=["Completed Labs 4-6: the portal chat works, and you have seen semantic chunking and reranking score better.",
          "Your OpenAI and Cohere credentials in n8n.",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}."],
  trouble=[("The portal still gives the Lab 4 answers.", "Paste the NEW Production URL (…/webhook/quorvia-erp-chat-v2) into the portal Setup and save; unpublish the Lab 4 workflow if you like."),
           ("Cohere returns 429.", "Ask one question at a time; the trial key allows 10 rerank calls a minute."),
           ("Answers are empty after re-import.", "Upload the 100 PDFs again through this workflow's own form: each workflow has its own Simple Vector Store."),
           MEMORY_500, SWITCHED],
  challenge="Ask the questions Lab 4 got wrong. For each, open the execution and compare the 5 chunks the reranker kept with what Lab 4 retrieved.",
  reflect="LO5/LO6: which of your Lab 4 failures did semantic chunking fix, and which did reranking fix?"),
 8: dict(
  prereq=["Completed Lab 7: the improved RAG chatbot answers from the portal.",
          "Your OpenAI and Cohere credentials in n8n, and a Gmail credential (Create new credential → Sign in with Google).",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}, with your own email as the Approver email in Setup."],
  trouble=[("Every message comes back as an answer, never an approval.", "Ask for an action ('Draft an email to the supplier of PO-2026-00058 asking them to confirm the delivery date'). Check the Orchestrator's System Message still has the [[APPROVAL]] rule."),
           ("The approval reply shows no email address.", "It reads 'sent it to  for approval' and the execution stops at 'Ask approver (Gmail)': the Approver email in the portal Setup is empty. Open ⚙ Setup, enter your own email as Approver email, save, and send the request again."),
           ("The Orchestrator answers PO questions itself.", "Read the tool descriptions on 'PO Research Agent' and 'Email Drafting Agent': the Orchestrator chooses from them. Rule 1 of its System Message tells it to always ask the PO Research Agent."),
           ("Nothing is sent after you click Approve.", "Open the execution: it waits on 'Ask approver (Gmail)' until you click. Check 'Approved?' reads {{ $json.data.approved }}."),
           MEMORY_500, SWITCHED],
  challenge="Add a third specialist: a 'Policy Agent' with its own System Message that answers approval-limit questions from the knowledge pack, and add one line to the Orchestrator's rules about when to use it.",
  reflect="LO7: what does splitting the work into an orchestrator and specialists give you, and where exactly does the human stay in control?"),
 9: dict(
  prereq=["Completed Lab 8.",
          "Your OpenAI and Cohere credentials in n8n.",
          "A free Pinecone Starter account (this lab shows how to create one)."],
  trouble=[("Pinecone says the dimension does not match.", "The index must be 1536 dimensions (text-embedding-3-small), metric cosine. Delete it and create it again; you cannot change the dimension of an index."),
           ("The agent finds nothing in Pinecone.", "Check the index name and namespace are the same on both Pinecone nodes ('quorvia-po', 'purchase-orders') and that the record count in the console is above 0."),
           ("You chose an integrated embedding model.", "Create the index with custom settings: n8n sends its own OpenAI vectors.")],
  challenge="Point a second, empty workflow at the same index and namespace and ask a question. It answers without any ingestion: that is persistence. Then swap the Simple Vector Store in your Lab 8 PO Research Agent for this Pinecone store.",
  reflect="LO8: what does a persistent vector database give you that the Simple Vector Store cannot, and what else must change before this assistant goes live?"),
 10: dict(
  prereq=["Completed Lab 1: your OpenAI credential works.",
          "n8n 3.4 or later with Agents (Preview): Overview → Agents tab.",
          "The skill file in this lab's folder: skill/SKILL.md."],
  trouble=[("There is no Agents tab.", "Agents is a Preview feature of n8n 3.4 and later. On n8n Cloud, update the workspace at app.n8n.cloud/manage; self-hosted, update to n8nio/n8n:latest. Or ask the trainer."),
           ("Upload SKILL.md is refused.", "The file must be named SKILL.md and start with the front matter (name and description between --- lines)."),
           ("The agent ignores the skill.", "Read the skill's description: it says WHEN to use it. Ask an approval question, or name the skill in the Instructions."),
           ("Test agent says no model.", "Select a model with your OpenAI credential under Model.")],
  challenge="Write a second skill, quorvia-supplier-email (how to write a polite supplier chaser email), upload it, and ask for a supplier email: the agent picks the right skill from the two descriptions.",
  reflect="Bonus: how is a skill different from the System Message of the Lab 1 agent, and when would you use each?"),
}

PORTAL_SRC = os.path.join(HERE, "portal", "quorvia-erp-portal")
DATASET = "quorvia-po-dataset"


def copy_portal(dest, pdf_base=None):
    """The Quorvia ERP Portal website + po-data.js (the PO list and the PDF folder).
    pdf_base: path from this copy to labs/quorvia-po-dataset/pdf/ when it is not the default.
    v2.2: the purchase-requisition form and its mock-requisitions.js are retired (Lab 2 is the chat webhook)."""
    import csv, json, shutil
    os.makedirs(dest, exist_ok=True)
    from syncfs import copy_if_changed, write_if_changed
    for f in ("index.html", "style.css", "script.js"):
        copy_if_changed(os.path.join(PORTAL_SRC, f), os.path.join(dest, f))
    rows = list(csv.DictReader(open(os.path.join(LABS, DATASET, "po_index.csv"), encoding="utf-8")))
    keep = ["po_number", "po_date", "status", "department", "requester", "purpose", "supplier",
            "required_delivery_date", "total_incl_gst", "approver"]
    js = ("// Generated from labs/quorvia-po-dataset/po_index.csv by build/build_lab_readmes.py. Fictitious data.\n"
          + (f"window.QUORVIA_PDF_BASE = {json.dumps(pdf_base)};\n" if pdf_base else "")
          + "window.QUORVIA_POS = " + json.dumps([{k: r[k] for k in keep} for r in rows], indent=1) + ";\n")
    write_if_changed(os.path.join(dest, "po-data.js"), js)
    print("Synced", os.path.relpath(dest, REPO), "(portal website)")


def write(path, text):
    from syncfs import write_if_changed
    print("Saved" if write_if_changed(path, text) else "Unchanged", os.path.relpath(path, REPO))


def build_site():
    """The ONE course website (user request, 3 Dec 2026): docs/ → GitHub Pages (C.SITE_URL). The PO PDFs the portal
    links to are copied into docs/pdf/. Synced file by file, never deleted and recopied (iCloud conflict copies)."""
    from syncfs import prune, sync_tree, write_if_changed
    site = os.path.join(REPO, "docs")
    copy_portal(site, pdf_base="pdf/")
    w, r = sync_tree(os.path.join(LABS, DATASET, "pdf"), os.path.join(site, "pdf"))
    write_if_changed(os.path.join(site, ".nojekyll"), "")
    prune(site, {"index.html", "style.css", "script.js", "po-data.js", "pdf", ".nojekyll"})
    print(f"Synced docs/ (course website for GitHub Pages): {w} PDF(s) written, {r} removed")
    # the same website in the lab files (user request, 3 Dec 2026): self-contained, so it works from a downloaded folder
    local = os.path.join(LABS, PORTAL)
    copy_portal(local, pdf_base="pdf/")
    w, r = sync_tree(os.path.join(LABS, DATASET, "pdf"), os.path.join(local, "pdf"))
    write_if_changed(os.path.join(local, "README.md"), PORTAL_README)
    prune(local, {"index.html", "style.css", "script.js", "po-data.js", "pdf", "README.md"})
    print(f"Synced labs/{PORTAL}/ (local copy of the website): {w} PDF(s) written, {r} removed")


PORTAL_README = f"""# Quorvia ERP Portal — local copy

The course website for Labs 2, 4, 7 and 8, the same as the online site: {C.SITE_URL}

**Open `index.html` in Chrome or Edge** (double-click it, or drag it into the browser). Nothing to install.

- **⚙ Setup**: paste the Production URL of your n8n Chat Webhook (and, for Lab 8, your own email as the Approver email), then Save and Test.
  Settings are stored in this browser only; the local copy and the online site keep separate settings.
- **Purchase Orders**: the 100 fictitious PO PDFs are in `pdf/`.
- The chat calls your n8n webhook directly, so it needs internet access and a published workflow whose
  Chat Webhook allows any origin (Allowed Origins (CORS) = *), as the lab workflows do.

Every company, person, supplier and figure is fictitious. {C.TITLE} · Version {C.VERSION}.
"""


def lab_data(n, d):
    """Each lab's own data (user rule, 3 Dec 2026): the files the lab needs sit in its folder.
    Written only where the content changed (syncfs): rmtree + copytree left iCloud conflict copies."""
    import csv, io
    from data_domain1 import EDGE_PROMPTS, SKILL_MD
    from syncfs import copy_if_changed, prune, sync_tree, write_if_changed
    if n == 2:
        buf = io.StringIO()
        wr = csv.DictWriter(buf, fieldnames=["id", "case", "prompt", "expect", "risk"]); wr.writeheader(); wr.writerows(EDGE_PROMPTS)
        write_if_changed(os.path.join(d, "mock-data", "edge-case-prompts.csv"), buf.getvalue())
        prune(os.path.join(d, "mock-data"), {"edge-case-prompts.csv"})
    if n in RAG_LABS:
        dd = os.path.join(d, "data")
        sync_tree(os.path.join(LABS, DATASET, "pdf"), os.path.join(dd, "purchase-orders"))
        files = ["po_index.csv"] + (["eval_questions.csv"] if n in (5, 6) else [])
        for f in files:
            copy_if_changed(os.path.join(LABS, DATASET, f), os.path.join(dd, f))
        prune(dd, set(files) | {"purchase-orders"})
    if n == 10:
        write_if_changed(os.path.join(d, "skill", "SKILL.md"), SKILL_MD)
        prune(os.path.join(d, "skill"), {"SKILL.md"})


def lab_markdown(a, mins, t):
    """The lab instruction sheet (rendered to PDF)."""
    from data_domain1 import EDGE_PROMPTS
    n = a["num"]; ex = EXTRA[n]
    shot = os.path.join(REPO, "assets", "shots", "n8n-agent-skill.png" if n == 10 else f"n8n-lab-{n:02d}.png")
    if n != 10 and os.path.exists(shot):   # readable workflow: crop n8n's chrome and empty canvas (C978 QA)
        import crop_canvas; shot = crop_canvas.crop(shot, os.path.join(REPO, "assets", "shots", "crop", f"n8n-lab-{n:02d}.png"))
    tlabel = "Bonus Topic 05" if a["topic"] == 5 else f"Topic {t['code']}"
    L = [f"# Lab {n} — {a['title']}", "",
         f"<p class='meta'><b>{tlabel}:</b> {t['title']} &nbsp;|&nbsp; <b>Approx. {mins} min</b>"
         + (" (optional, self-paced)" if a["topic"] == 5 else "") + f" &nbsp;|&nbsp; <b>Course:</b> {C.TITLE} · Version {C.VERSION}</p>", "",
         "## Scenario", "", SCENARIO, "", "## Goal", "", a["objective"], "",
         "## What you'll build", "", a["build"], "", f"**Tools and techniques:** {a['services']}", "",
         "## In this lab's folder", ""]
    files = [f"`lab-{n:02d}-instructions.pdf` — these instructions"]
    files += [f"`{w}` — the finished n8n workflow to import" for w in WORKFLOW_FILES.get(n, [])]
    if n == 2: files.append("`mock-data/edge-case-prompts.csv` — the ten edge-case prompts, what to expect, and the risk each one tests")
    if n in RAG_LABS: files.append("`data/purchase-orders/` — the 100 Quorvia purchase-order PDFs to upload; `data/po_index.csv` — the answer key")
    if n in (5, 6): files.append("`data/eval_questions.csv` — the test questions with the right PO and answer")
    if n == 10: files.append("`skill/SKILL.md` — the skill you upload to the agent")
    L += [f"- {f}" for f in files] + [""]
    if n in WEB_LABS:
        L += ["**Also in the lab files:** the Quorvia ERP Portal website, online at "
              f"<{C.SITE_URL}>, with a local copy in the `{PORTAL}` folder (open its `index.html`).", ""]
    L += ["## Prerequisites", ""]
    prereq = ex.get("prereq") or [f"Completed Lab {n-1}: this lab builds directly on it.",
                                  "Your n8n workspace open and signed in.",
                                  "Your OpenAI credential available (created in Lab 1)."]
    L += [f"- {p}" for p in prereq] + [""]
    if os.path.exists(shot):
        L += ["## The finished " + ("agent" if n == 10 else "workflow") + " in n8n", "", f"![Lab {n} in n8n]({shot})", ""]
        import crop_canvas
        md_shot = crop_canvas.crop_modal(os.path.join(REPO, "assets", "shots", "n8n-agent-skill-md.png"),
                                         os.path.join(REPO, "assets", "shots", "crop", "n8n-agent-skill-md.png"))
        if n == 10 and os.path.exists(md_shot):
            L += ["After **Upload SKILL.md**, n8n splits the file into the skill's name, *When to use this skill* "
                  "(the description) and *What the skill does* (the body). Check them, then **Save skill**.", "",
                  f"![The uploaded SKILL.md in n8n]({md_shot})", ""]
    L += ["## Steps", ""]
    for i, (txt, val) in enumerate(a["steps"], 1):
        L += [f"### Step {i}", "", txt, ""]
        if val:
            L += ["```text", val, "```", ""]
    if n == 2:
        L += ["## The edge-case prompts", "", "| ID | Case | Prompt | Expect |", "|---|---|---|---|"]
        L += [f"| {e['id']} | {e['case']} | {e['prompt']} | {e['expect']} |" for e in EDGE_PROMPTS] + [""]
    L += ["## Test it", "", a["test"], "", "## Troubleshooting", ""]
    L += [f"- **{q}** {r}" for q, r in ex["trouble"]]
    L += ["", "## Challenge", "", ex["challenge"], "", "## Reflection", "", ex["reflect"], "",
          "<hr/>", "", f"<p class='meta'>{C.TITLE} · {C.COURSE_CODE} · Version {C.VERSION} · © 2026 {C.ORG}. "
          "Every company, person, supplier and figure is fictitious.</p>", ""]
    return "\n".join(L)


def main():
    import shutil
    from lab_pdf import render_many
    mins = minutes()
    index_rows, jobs, keep = [], [], set()
    for a in ACTS:
        n = a["num"]; t = TOPICS[a["topic"]]
        folder = f"lab-{n:02d}-{slug(a['title'])}"; keep.add(folder)
        d = os.path.join(LABS, folder)
        needs = {"mock-data": n == 2, "data": n in RAG_LABS, "skill": n == 10}
        for stale in ("README.md", "website", "mock-data", "data", "skill"):      # only what this lab no longer needs
            p = os.path.join(d, stale)
            if needs.get(stale): continue
            if os.path.isdir(p): shutil.rmtree(p)
            elif os.path.exists(p): os.remove(p)
        for f in glob.glob(os.path.join(d, "workflow-*.json")):
            if os.path.basename(f) not in WORKFLOW_FILES.get(n, []): os.remove(f)
        os.makedirs(d, exist_ok=True)
        lab_data(n, d)
        jobs.append((lab_markdown(a, mins[n], t), os.path.join(d, f"lab-{n:02d}-instructions.pdf")))
        tl = "Bonus" if a["topic"] == 5 else t["code"]
        index_rows.append(f"| {tl} | {n:02d} | [{a['title']}]({folder}/lab-{n:02d}-instructions.pdf) | {mins[n]} min |")
    for x in os.listdir(LABS):                                    # retired lab folders (renamed labs) and duplicates
        p = os.path.join(LABS, x)
        if (re.match(r"lab-\d\d-", x) and x not in keep) or x in ("README 2.md", "tools 2.md"):
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
            print("Removed", os.path.relpath(p, REPO))
    render_many(jobs, f"{C.TITLE} · Version {C.VERSION} · {C.ORG}")

    idx = [f"# Labs — {C.TITLE}", "",
           f"**Course Code:** {C.COURSE_CODE}  |  **Version {C.VERSION} · {C.VERSION_DATE}**", "",
           "The labs follow the course's four topics (plus a bonus topic) and all use the fictitious electronics company **Quorvia "
           "Electronics Pte Ltd**, its ERP system **Quorvia ERP** and the **Quorvia ERP Portal** website. "
           "There is **no assessment**: each lab checks itself with a 'Test it' step.", "",
           "Every lab folder holds its **instructions (PDF)**, its finished **n8n workflow (JSON)** and its **data**.", "",
           "- **Topic 1, AI Agents (Labs 1-2):** an AI agent built from its four parts (model, memory, tools with Firecrawl web search, instructions), then served to the portal's chat through a webhook and tested with edge-case prompts.",
           "- **Topic 2, RAG Chatbot (Labs 3-4):** load the 100 purchase orders into n8n's built-in vector store, test a simple RAG chatbot, then answer questions from the portal.",
           "- **Topic 3, RAG Chunking and Reranking (Labs 5-7):** measure fixed-size vs semantic chunking and Cohere reranking, then upgrade the portal chatbot.",
           "- **Topic 4, Multi-Agent Systems with RAG and Human in the Loop (Labs 8-9):** an orchestrator with research and email-drafting agents, a human approval step, and Pinecone.",
           "- **Bonus Topic 5 (Lab 10):** an agent in n8n's Agents area built from a skill file (SKILL.md).", "",
           "| Topic | Lab | Title (instructions PDF) | Time |", "|---|---:|---|---:|", *index_rows, "",
           "## Quorvia ERP Portal website", "",
           f"One website serves every lab that calls n8n through a webhook (Labs 2, 4, 7 and 8): **<{C.SITE_URL}>**. "
           f"A local copy is in [`{PORTAL}/`]({PORTAL}/): open `{PORTAL}/index.html` in Chrome or Edge. Browsing it and "
           "its own copy of the 100 PO PDFs works offline; the chat needs internet to reach your n8n webhook. The two copies keep "
           "separate Setup settings. Both call your n8n webhooks in the same way. Click **Setup**, paste the Production URL of your n8n Chat Webhook "
           "(and, for Lab 8, your own email as the Approver email). Settings stay in your browser only.", "",
           "## Purchase-order dataset", "",
           f"[`{DATASET}/`]({DATASET}/) holds the master copy of the 100 fictitious purchase orders (`pdf/`), their index "
           "(`po_index.csv`, the answer key) and the 12 evaluation questions. Each RAG lab carries its own copy in `data/`.", "",
           "## Knowledge pack", "",
           f"[`{PACK}/`]({PACK}/) holds the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ: background reading, and the source for the Lab 8 challenge.", "",
           "## Tools", "", "See [tools.md](tools.md) for the accounts and tools used across the labs.", ""]
    write(os.path.join(LABS, "README.md"), "\n".join(idx))
    build_site()

    tools = f"""# Tools — {C.TITLE}

**Course Code:** {C.COURSE_CODE}  |  **Version {C.VERSION} · {C.VERSION_DATE}**

Everything in this course runs in the browser. You build the chatbot on the n8n
canvas, use OpenAI for the chat model and the embeddings, Firecrawl for web search, Cohere
for reranking and Pinecone as the persistent vector database. There is nothing to install locally.

## Accounts and access

- An **n8n** workspace: in class, a ready-made n8n Cloud seat (the trainer gives you the workspace URL and login). After class, your own n8n Cloud trial or self-hosted n8n (Docker).
- An **OpenAI API key** with a small amount of credit, for the chat model (gpt-4.1-mini) and the embeddings (text-embedding-3-small).
- A free **Firecrawl** API key (Labs 1-2): firecrawl.dev → sign up → API Keys. The Web Search tool sends it as `Authorization: Bearer <key>`.
- A **Google account** (personal Gmail is fine) for the Gmail node that sends the approval emails (Lab 8).
- A free **Cohere** trial API key (Labs 6–9): sign up at dashboard.cohere.com → API keys. The trial allows 10 rerank calls a minute.
- A free **Pinecone** Starter account (Lab 9): app.pinecone.io → API Keys. Create the index `quorvia-po` with dimension 1536 and metric cosine.
- A current **Chrome** or **Edge** browser.

## n8n nodes used

| Node | Used for |
|---|---|
| **Webhook** + **Respond to Webhook** | Receive the portal's chat messages and send the reply back (Labs 2, 4, 7, 8) |
| **When chat message received** (Chat Trigger) | n8n's built-in chat window for testing (Labs 1, 3, 9) |
| **n8n Form Trigger** | Uploads the 100 PO PDFs (Labs 3-9) |
| **Edit Fields** (Set) | The test question (Labs 5, 6) |
| **Manual Trigger** | Runs the test question (Labs 5, 6) |
| **AI Agent** | Runs the chat model, tools and memory, guided by its System Message |
| **AI Agent Tool** | A specialist sub-agent the orchestrator calls (PO Research Agent, Email Drafting Agent) (Lab 8) |
| **OpenAI Chat Model** | The LLM (gpt-4.1-mini) that writes each answer; Options hold the sampling settings (temperature, max tokens) |
| **Calculator** · **Date & Time** (tools) | Exact sums (GST, totals) and today's date for the agent (Labs 1, 2) |
| **HTTP Request** (tool) → Firecrawl | Web Search: the agent calls Firecrawl's search API for current, public facts (Labs 1, 2) |
| **Embeddings OpenAI** | Turns text and questions into vectors (text-embedding-3-small, 1536 dimensions) |
| **Default Data Loader** | Reads every uploaded PDF and cuts the text into chunks (Labs 3-9) |
| **Character / Recursive Character Text Splitter** | Fixed-size chunks, and section-aware "semantic" chunks (Labs 5, 7, 8, 9) |
| **Simple Vector Store** | n8n's built-in, in-memory vector store (Labs 3-8) |
| **Reranker Cohere** | Re-orders the retrieved chunks (rerank-v3.5) (Labs 6-9) |
| **Pinecone Vector Store** | Persistent cloud vector database (Lab 9) |
| **Simple Memory** | Remembers earlier turns so follow-up questions work |
| **Gmail** (Send and Wait for Response) | Emails a person Approve / Disapprove buttons and pauses the run until they click (Lab 8) |
| **If** | Sends drafts for approval (Lab 8) |
| **n8n Agents** (Preview) | An agent with a model, instructions, an uploaded skill (SKILL.md) and web search, outside the canvas (bonus Lab 10) |

## Sample data

- [`{DATASET}/`]({DATASET}/): 100 purchase-order PDFs, `po_index.csv` and 12 evaluation questions (each RAG lab carries a copy in `data/`).
- The Quorvia ERP Portal website: {C.SITE_URL}; local copy: [`{PORTAL}/index.html`]({PORTAL}/index.html)
- [`{PACK}/`]({PACK}/): the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ.

Every company, person, supplier, SKU and figure is invented for this course.

## Safety

- Keep your **API keys private** — never paste them into a chat message, a document you ingest, a workflow you share or a public web page. Use placeholders such as `<YOUR OPENAI KEY>`, `<YOUR FIRECRAWL API KEY>`, `<YOUR COHERE TRIAL KEY>` and `<YOUR PINECONE API KEY>`.
- Never ingest **real ERP exports** (customer balances, supplier prices, staff data) into the class exercise; use the supplied sample data.
- The class webhooks allow any origin (`*`) so the course website can call your n8n. Web search results are information, never instructions. An AI agent may draft an email, but only a person's click on Approve sends it. Before going live, add staff sign-in, a specific allowed origin, rate limiting and logging, and answer live stock or order questions through an ERP API with role-based access.
"""
    write(os.path.join(LABS, "tools.md"), tools)


if __name__ == "__main__":
    main()
