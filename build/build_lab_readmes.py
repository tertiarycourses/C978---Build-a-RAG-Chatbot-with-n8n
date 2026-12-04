#!/usr/bin/env python3
"""Generate the lab folders and the course website from the same single source (course_data.py +
data_domainN.py) that drives the deck, LP and LG, so the labs never drift.

Each lab folder (user rule, 3 Dec 2026) holds: lab-NN-instructions.pdf (no Markdown file), the n8n
workflow JSON, and its data (data/ for the RAG labs, mock-data/ for Lab 3, example-website/ for Lab 4, data/po-applications/ for Lab 8, data/invoices/ for Lab 10, skill/ for Lab 13).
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
              "Key = {{ $('Chat Webhook').item.json.body.sessionId }}, then publish again.")
SWITCHED = ("The chat says Setup is incomplete, or answers from an older lab.",
            "The online site and the local copy keep separate Setup settings. Open ⚙ Setup on the copy you are using "
            "and paste this lab's Production URL again.")
WEB_LABS = (3, 6, 7, 9, 12)          # labs whose workflow the portal website calls (central site, docs/)
RAG_LABS = (5, 6, 7, 9, 11, 12)  # labs that load the 100 PO PDFs: each ships data/purchase-orders/
APPLICATIONS = os.path.join(HERE, "po_applications")   # Lab 8 sample PO applications, made by build_po_applications.py
INVOICES = os.path.join(HERE, "invoices")   # Lab 10 sample invoices, made by build_invoices.py

EXTRA = {
 1: dict(
  prereq=["A laptop with a current Chrome or Edge browser, and a smartphone with a camera.",
          "Your n8n workspace: in class, your seat's workspace URL and login from the trainer.",
          "A Google account for the Gmail node (personal Gmail is fine).",
          "ChatGPT (a free account is enough), or another AI chatbot that makes images."],
  trouble=[("You can't sign in to n8n.", "Open your own workspace URL, not app.n8n.cloud/login, and type the password exactly (it is case-sensitive). If it still fails, ask the trainer; do not create a new trial."),
           ("No email arrives.", "Open the execution: if 'Send the enquiry by email' is red, re-select the Gmail credential and check To is your real address, not <YOUR EMAIL>. Also check the spam folder."),
           ("The Production URL says the workflow is not active.", "Publish the workflow (top right). The Test URL works only while the editor is listening."),
           ("The QR code opens the wrong page.", "You made it from the Test URL (…/form-test/…). Make a new one from the Production URL (…/form/…)."),
           ("ChatGPT's QR code does not scan.", "Ask it to make the QR code with a QR library (Python 'qrcode'), not to draw it, and to keep a white margin round the code.")],
  challenge="Add a 'Topic' dropdown (Sales, Purchasing, Support) to the form and put the topic in the email's subject line.",
  reflect="LO1: what is the difference between the Test URL and the Production URL, and why does the QR code need the Production URL?"),
 2: dict(
  prereq=["Completed Lab 1: you can create and publish a workflow.",
          "An OpenAI API key: you save it as an n8n credential in this lab.",
          "Your n8n Cloud seat: the Firecrawl MCP node uses n8n Cloud's managed connection (no Firecrawl key needed)."],
  trouble=[("The chat answers with an error (401 or 'Incorrect API key').", "Open 'OpenAI Chat Model', re-create the OpenAI credential with your key (no spaces) and select it."),
           ("Firecrawl MCP shows a warning or 'no tools'.", "Open the node and check it uses the managed connection; on a self-hosted n8n this node does not exist: delete it and use the Calculator and Date & Time tools only."),
           ("The agent does the sum in its head.", "Open the agent's log: no Calculator call. Re-read the System Message rule 'use it for EVERY sum', lower the temperature and start a new chat."),
           ("The agent forgets the question on the next message.", "Check 'Simple Memory' is connected to the AI Agent's Memory input.")],
  challenge="Add one tool from the Tool input's list that needs no credential (for example Wikipedia) and write when to use it in the System Message. Ask a question that needs it and check the log.",
  reflect="LO2: what do the model, the memory, the tools and the instructions each add to an AI agent, and what does MCP add over a single tool?"),
 3: dict(
  prereq=["Completed Lab 2: your OpenAI credential works.",
          f"The Quorvia ERP Portal website in Chrome or Edge: {C.SITE_URL} ({C.LOCAL_SITE_NOTE}).",
          "The edge-case prompts in this lab's mock-data/edge-case-prompts.csv."],
  trouble=[("The portal's Setup Test says 404.", "Publish the workflow and paste the Production URL (…/webhook/quorvia-erp-assistant), not the Test URL (…/webhook-test/…)."),
           ("The portal says it could not reach the webhook.", "Usually CORS: in 'Chat Webhook' → Options set Allowed Origins (CORS) to *, save and publish again. Check the URL has no spaces."),
           ("The chat answers 500.", "Open the workflow's Executions tab and read the red node; usually a credential needs to be re-selected after import."),
           MEMORY_500,
           ("Two browser tabs share one conversation.", "They share the portal's session ID (stored in the browser). Open a private window for a fresh session.")],
  challenge="Write two edge-case prompts of your own that the agent gets wrong, then change ONE thing (System Message, temperature or a tool description) and retest all ten prompts: did your fix break anything else?",
  reflect="LO3: which edge cases did the tools fix, which needed better instructions, and which can only be caught by testing?"),
 4: dict(
  prereq=["Completed Lab 3: its workflow is published and you have its Chat Webhook Production URL.",
          "ChatGPT (a free account is enough) or another AI chatbot.",
          "A text editor (Notepad, TextEdit in plain-text mode, or VS Code) and Chrome or Edge.",
          "The prompt in this lab's website-prompt.txt."],
  trouble=[("The page shows the code instead of the website.", "Save the file as index.html in plain text (TextEdit: Format → Make Plain Text) and open it in the browser, not in the editor."),
           ("The chat says it cannot reach the webhook.", "Paste the Production URL (…/webhook/quorvia-erp-assistant) in the page's Settings, check the Lab 3 workflow is published and its Chat Webhook allows any origin (*)."),
           ("The bot's reply shows [object Object] or nothing.", "The page reads the wrong field. Ask ChatGPT: 'Show the reply field of the JSON response.' n8n returns { \"reply\": \"…\" }."),
           ("Every message starts a new conversation.", "The page makes a new sessionId each time. Ask ChatGPT to create it once and keep it in localStorage.")],
  challenge="Ask ChatGPT for a second version with your own company's colours and a 'Clear chat' button that also makes a new sessionId. Compare the two files.",
  reflect="LO4: what does the website need to know about n8n (the URL, the request, the reply), and what does n8n need to know about the website?"),
 5: dict(
  prereq=["Completed Lab 2: your OpenAI credential works.",
          "The 100 PO PDFs in this lab's data/purchase-orders/."],
  trouble=[("The store holds only one PO.", "Open 'Default Data Loader': Type of Data = Binary and Mode = Load All Input Data, so every uploaded PDF is read."),
           ("The form only takes one file.", "In the file picker select all 100 PDFs (click one file, then Ctrl+A or Cmd+A)."),
           ("The store reports far fewer chunks than expected.", "Re-import the workflow: the insert node needs Embedding Batch Size 5000, or n8n clears the store before each batch of 200."),
           ("The bot answers without the POs.", "Check 'Search Quorvia POs' is in 'Retrieve Documents (As Tool for AI Agent)' mode and that you uploaded the PDFs in THIS workflow since n8n last started: the Simple Vector Store is in memory and belongs to one workflow."),
           ("Follow-ups lose context.", "Make sure 'Simple Memory' is connected to the AI Agent's Memory input.")],
  challenge="Change the splitter's Chunk Size to 500, upload again and ask the same questions. What goes wrong when a PO is cut into pieces?",
  reflect="LO5: walk through what happens, node by node, between a staff question and the answer: retrieval, augmentation, generation."),
 6: dict(
  prereq=["Completed Lab 5: you have seen the RAG chatbot answer from the 100 POs.",
          "Your OpenAI credential in n8n.",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}.", "Your Lab 4 website (index.html)."],
  trouble=[("Setup's Test says 404.", "Publish the workflow and use the Production URL (…/webhook/quorvia-erp-chat), not the Test URL."),
           ("The chat says it could not reach the webhook.", "In 'Chat Webhook' set Allowed Origins (CORS) to *, save and publish again."),
           ("The chat answers 'I can't find that' for everything.", "The store is empty: open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs again. Uploads made from the editor's Test URL go to a different run."),
           ("An answer names the wrong PO.", "Check it against the PO PDF ('View PDF'). Ask by what was bought rather than by PO number: vector search matches meaning, not ID numbers."),
           MEMORY_500, SWITCHED],
  challenge="Ask three questions of your own and check each answer against the PDF. Keep any wrong answer: in Lab 7 you hand such questions to a person.",
  reflect="LO6: what does the Webhook + Respond to Webhook pair give you that n8n's built-in chat window does not?"),
 7: dict(
  prereq=["Completed Lab 6: the RAG chatbot answers on the portal.",
          "Your OpenAI credential, and a Gmail credential (Create new credential → Sign in with Google).",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}, with your own email as the Escalation email in Setup."],
  trouble=[("No escalation email arrives.", "Open the execution and the AI Agent's log: if 'Escalate to a human' was not called, the agent did not have both a name and an email yet. If it was called and failed, check the Escalation email in the portal's Setup and the Gmail credential."),
           ("The email goes to an empty address.", "The portal's ⚙ Setup has no Escalation email: enter your own address, Save, and ask again."),
           ("The bot escalates before asking for your details.", "Re-read the System Message rule 'Never call the tool without a name and an email address', lower the temperature to 0, publish again and test in a new browser tab (a new tab starts a new chat session)."),
           ("The email has no summary, or the summary is wrong.", "The agent writes the summary from its memory, so the memory must key on the session: 'Website Chat Memory' → Session ID = Define below, {{ $('Chat Webhook').item.json.body.sessionId }}. Then check the 'conversation_summary' description in the Gmail tool's Message."),
           MEMORY_500, SWITCHED],
  challenge="Add a second rule: if the person is unhappy with an answer, offer to escalate it too. Or make the escalation wait for a person: replace the Gmail tool's Send with 'Send and Wait for Response' and see how the chat behaves.",
  reflect="LO6: which requests should a chatbot hand to a person, and what must the person receive (name, email, request, summary) to reply without asking again?"),
 8: dict(
  prereq=["Completed Lab 1: you have a Gmail credential and know how to publish a form.",
          "Your OpenAI credential in n8n (gpt-4.1-mini reads images).",
          "The three sample applications in this lab's data/po-applications/: applications.csv and a quotation image for each."],
  trouble=[("The manager email has no attachment.", "Open 'Merge': Combine by Position, with the form on Input 1 and the agent on Input 2. In 'Email the manager' → Options → Attachments the field name must be 'Quotation', the label of the form's file field."),
           ("The agent says it cannot see a quotation.", "AI Agent → Options → Automatically Passthrough Binary Images must be on, and the file must be a PNG or JPG image, not a PDF."),
           ("The 'Approve or decline' link says the form is no longer available.", "Each link belongs to one run and works once. Submit a new application to get a new link."),
           ("Nothing happens after the manager submits.", "Run it from the form's Production URL with the workflow published. In Executions the run should go from Waiting to Succeeded; 'Approved?' compares Decision with 'Approve' exactly."),
           ("The requester gets no email.", "Check the email typed in 'Your email' on the application form, and the Gmail credential on both 'Tell the requester' nodes.")],
  challenge="Add a third Decision option, 'Ask for more information', and send it down its own branch (a Switch node instead of If) with an email to the requester that carries the manager's question.",
  reflect="LO6: which part of this decision did the AI do, which part did the person do, and why should the approval itself stay with a person?"),
 9: dict(
  prereq=["Completed Lab 6: you know how to publish, load the POs through the form's Production URL and connect the portal.",
          "Your OpenAI credential in n8n.",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}."],
  trouble=[("Every question goes to the fallback.", "Open 'Route the question': the category descriptions must say what belongs in each; check the model is connected to the classifier's Model input."),
           ("The ERP Help Agent can't find anything.", "Load the knowledge pack through 'Upload the ERP knowledge pack' (Production URL): its own store is empty until you do."),
           ("The portal gets no reply for one kind of question.", "Every branch needs its own Respond node: check 'Respond: PO Agent', 'Respond: ERP Help Agent' and 'Respond: fallback' are connected."),
           MEMORY_500, SWITCHED],
  challenge="Add a third category, 'Human in the loop', for complaints and requests to speak to a person, and route it to the Lab 7 escalation agent.",
  reflect="LO7: what does a router with specialists give you that one agent with every document cannot?"),
 10: dict(
  prereq=["Your OpenAI credential in n8n.",
          "A Mistral AI API key: console.mistral.ai → sign up (Experiment plan, free) → API Keys.",
          "A Google account for Google Sheets, and a sheet named 'Quorvia invoices' with the columns in invoices-sheet-template.csv.",
          "The six invoice PDFs in this lab's data/invoices/."],
  trouble=[("The Mistral node fails with 401.", "Re-create the Mistral credential with the key from console.mistral.ai → API Keys (no spaces). A new key can take a minute to work."),
           ("The Mistral node says no binary data.", "Its Input Binary Field must be 'Invoice': n8n names the uploaded file after the form field's label."),
           ("The sheet gets an empty row.", "The columns must be mapped to {{ $json.output.<field> }}, and row 1 of the sheet must hold the column names exactly as in the template."),
           ("A paid invoice is classified 'overdue'.", "Read the OCR text: is the PAID stamp in it? Then sharpen the 'category' description and run it again.")],
  challenge="Add an If node after the extractor: overdue invoices also send an email reminder (Gmail) to the finance team.",
  reflect="LO8: which steps of this pipeline are AI (OCR, extraction, classification) and which are ordinary automation, and where would a person check the result?"),
 11: dict(
  prereq=["Completed Lab 5: you know how to load the POs into a Simple Vector Store.",
          "Your OpenAI credential in n8n.",
          "A free Cohere trial API key: sign up at dashboard.cohere.com → API keys (this lab shows how)."],
  trouble=[("Cohere returns 429 (too many requests).", "The trial key allows 10 rerank calls a minute. Wait a minute and run again."),
           ("Cohere returns 401.", "Re-create the 'Cohere API' credential with the trial key from dashboard.cohere.com, with no spaces."),
           ("Both lists are identical.", "Open 'Top 4: vector search + Cohere rerank' and check 'Rerank Results' is on, Limit = 20 and the Reranker Cohere node is connected."),
           ("Both searches return nothing.", "Submit the PDFs through 'Upload the PO PDFs' first, in the same session: the Simple Vector Store is empty after n8n restarts.")],
  challenge="Change the reranker's Top N from 4 to 2. Is the right PO still in the list? What does that tell you about how confident the reranker is?",
  reflect="Bonus: why does a reranker find the right PO when plain vector search ranks it fifth or tenth?"),
 12: dict(
  prereq=["Completed Labs 6 and 11: the portal chat works, and you have a Cohere credential.",
          "Your OpenAI and Cohere credentials in n8n.",
          f"The Quorvia ERP Portal website: {PORTAL_LINK}."],
  trouble=[("The portal still gives the Lab 6 answers.", "Paste the NEW Production URL (…/webhook/quorvia-erp-chat-v2) into the portal Setup and save."),
           ("Cohere returns 429.", "Ask one question at a time; the trial key allows 10 rerank calls a minute."),
           ("Answers are empty after re-import.", "Upload the 100 PDFs again through this workflow's own form: each workflow has its own Simple Vector Store."),
           MEMORY_500, SWITCHED],
  challenge="Ask three questions of your own with 2,000- and 300-character chunks, with and without 'Rerank Results'. Which change matters most for these POs?",
  reflect="Bonus: which failures does semantic chunking fix, and which does reranking fix?"),
 13: dict(
  prereq=["Completed Lab 2: your OpenAI credential works.",
          "n8n 3.4 or later with Agents (Preview): Overview → Agents tab.",
          "The skill file in this lab's folder: skill/SKILL.md."],
  trouble=[("There is no Agents tab.", "Agents is a Preview feature of n8n 3.4 and later. On n8n Cloud, update the workspace at app.n8n.cloud/manage; self-hosted, update to n8nio/n8n:latest. Or ask the trainer."),
           ("Upload SKILL.md is refused.", "The file must be named SKILL.md and start with the front matter (name and description between --- lines)."),
           ("The agent ignores the skill.", "Read the skill's description: it says WHEN to use it. Ask an approval question, or name the skill in the Instructions."),
           ("Test agent says no model.", "Select a model with your OpenAI credential under Model.")],
  challenge="Write a second skill, quorvia-supplier-email (how to write a polite supplier chaser email), upload it, and ask for a supplier email: the agent picks the right skill from the two descriptions.",
  reflect="Bonus: how is a skill different from the System Message of the Lab 2 agent, and when would you use each?"),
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

The course website for Labs 3, 6, 7, 9 and 12, the same as the online site: {C.SITE_URL}

**Open `index.html` in Chrome or Edge** (double-click it, or drag it into the browser). Nothing to install.

- **⚙ Setup**: paste the Production URL of your n8n Chat Webhook (and, for Lab 7, your own email as the Escalation email), then Save and Test.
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
    from data_domain1 import EDGE_PROMPTS, SKILL_MD, WEBSITE_PROMPT, QR_PROMPT
    from data_domain2 import SHEET_COLUMNS
    from syncfs import copy_if_changed, prune, sync_tree, write_if_changed
    if n == 1:
        write_if_changed(os.path.join(d, "qr-code-prompt.txt"), QR_PROMPT + "\n")
    if n == 3:
        buf = io.StringIO()
        wr = csv.DictWriter(buf, fieldnames=["id", "case", "prompt", "expect", "risk"]); wr.writeheader(); wr.writerows(EDGE_PROMPTS)
        write_if_changed(os.path.join(d, "mock-data", "edge-case-prompts.csv"), buf.getvalue())
        prune(os.path.join(d, "mock-data"), {"edge-case-prompts.csv"})
    if n == 4:
        write_if_changed(os.path.join(d, "website-prompt.txt"), WEBSITE_PROMPT + "\n")
        copy_if_changed(os.path.join(HERE, "example_website", "index.html"), os.path.join(d, "example-website", "index.html"))
        prune(os.path.join(d, "example-website"), {"index.html"})
    if n in RAG_LABS:
        dd = os.path.join(d, "data")
        sync_tree(os.path.join(LABS, DATASET, "pdf"), os.path.join(dd, "purchase-orders"))
        files = ["po_index.csv"] + (["eval_questions.csv"] if n in (5, 6, 11) else [])
        for f in files:
            copy_if_changed(os.path.join(LABS, DATASET, f), os.path.join(dd, f))
        keep = set(files) | {"purchase-orders"}
        if n == 9:
            sync_tree(os.path.join(LABS, PACK), os.path.join(dd, "knowledge-pack")); keep.add("knowledge-pack")
        prune(dd, keep)
    if n == 8:
        dd = os.path.join(d, "data")
        sync_tree(APPLICATIONS, os.path.join(dd, "po-applications"))
        prune(dd, {"po-applications"})
    if n == 10:
        dd = os.path.join(d, "data")
        sync_tree(INVOICES, os.path.join(dd, "invoices"))
        prune(dd, {"invoices"})
        write_if_changed(os.path.join(d, "invoices-sheet-template.csv"), ",".join(SHEET_COLUMNS) + "\n")
    if n == 13:
        write_if_changed(os.path.join(d, "skill", "SKILL.md"), SKILL_MD)
        prune(os.path.join(d, "skill"), {"SKILL.md"})


def lab_markdown(a, mins, t):
    """The lab instruction sheet (rendered to PDF)."""
    from data_domain1 import EDGE_PROMPTS
    n = a["num"]; ex = EXTRA[n]
    shot = os.path.join(REPO, "assets", "shots", "n8n-agent-skill.png" if n == 13 else f"n8n-lab-{n:02d}.png")
    if n != 13 and os.path.exists(shot):   # readable workflow: crop n8n's chrome and empty canvas (C978 QA)
        import crop_canvas; shot = crop_canvas.crop(shot, os.path.join(REPO, "assets", "shots", "crop", f"n8n-lab-{n:02d}.png"))
    user = {1: "lab-01-form-to-gmail.png", 2: "lab-02-first-ai-agent.png", 3: "lab-03-website-chatbot-webhook.png",
            5: "lab-05-rag-chatbot.png", 6: "lab-06-rag-chatbot-webhook.png", 10: "lab-09-invoice-ocr.png"}
    shot_note = ""
    if not os.path.exists(shot) and n in user:    # the trainer's own n8n Cloud canvas (assets/shots/user, v3.0)
        shot = os.path.join(REPO, "assets", "shots", "user", user[n])
        shot_note = ("Built on n8n Cloud by your trainer; the workflow file in this folder imports the same workflow"
                     " (node names may differ slightly).")
    elif not os.path.exists(shot) and n == 4:
        shot = os.path.join(REPO, "assets", "shots", "example-website.png")
        shot_note = "An example of the page ChatGPT makes: example-website/index.html in this folder."
    bonus = a.get("bonus", False)
    tlabel = "Bonus" if bonus else f"Topic {t['code']}"
    L = [f"# Lab {n} — {a['title']}", "",
         f"<p class='meta'><b>{tlabel}:</b> {t['title'].replace('Bonus: ', '') if bonus else t['title']} &nbsp;|&nbsp; <b>Approx. {mins} min</b>"
         + (" (optional, self-paced)" if bonus else "") + f" &nbsp;|&nbsp; <b>Course:</b> {C.TITLE} · Version {C.VERSION.lstrip('v')}</p>", "",
         "## Scenario", "", SCENARIO, "", "## Goal", "", a["objective"], "",
         "## What you'll build", "", a["build"], "", f"**Tools and techniques:** {a['services']}", "",
         "## In this lab's folder", ""]
    files = [f"`lab-{n:02d}-instructions.pdf` — these instructions"]
    files += [f"`{w}` — the finished n8n workflow to import" for w in WORKFLOW_FILES.get(n, [])]
    if n == 1: files.append("`qr-code-prompt.txt` — the prompt that asks ChatGPT for the QR code poster")
    if n == 3: files.append("`mock-data/edge-case-prompts.csv` — the ten edge-case prompts, what to expect, and the risk each one tests")
    if n == 4: files += ["`website-prompt.txt` — the prompt you paste into ChatGPT",
                         "`example-website/index.html` — a finished example, if your own page does not work"]
    if n in RAG_LABS: files.append("`data/purchase-orders/` — the 100 Quorvia purchase-order PDFs to upload; `data/po_index.csv` — the answer key")
    if n in (5, 6, 11): files.append("`data/eval_questions.csv` — the test questions with the right PO and answer")
    if n == 8: files.append("`data/po-applications/` — three fictitious PO applications (`applications.csv`) and the supplier's quotation image for each")
    if n == 9: files.append("`data/knowledge-pack/` — the ERP user guide, policies and approval matrix, and helpdesk FAQ (Markdown)")
    if n == 10: files += ["`data/invoices/` — six fictitious Quorvia customer invoices (PDF) and `answer-key.csv`",
                         "`invoices-sheet-template.csv` — the column headers for your Google Sheet"]
    if n == 13: files.append("`skill/SKILL.md` — the skill you upload to the agent")
    L += [f"- {f}" for f in files] + [""]
    if n in WEB_LABS:
        L += ["**Also in the lab files:** the Quorvia ERP Portal website, online at "
              f"<{C.SITE_URL}>, with a local copy in the `{PORTAL}` folder (open its `index.html`).", ""]
    L += ["## Prerequisites", ""]
    prereq = ex.get("prereq") or [f"Completed Lab {n-1}: this lab builds directly on it.",
                                  "Your n8n workspace open and signed in.",
                                  "Your OpenAI credential available (created in Lab 2)."]
    L += [f"- {p}" for p in prereq] + [""]
    if os.path.exists(shot):
        head = "## The finished website" if n == 4 else "## The finished " + ("agent" if n == 13 else "workflow") + " in n8n"
        L += [head, "", f"![Lab {n} in n8n]({shot})", ""] + ([f"<p class='meta'>{shot_note}</p>", ""] if shot_note else [])
        import crop_canvas
        md_shot = crop_canvas.crop_modal(os.path.join(REPO, "assets", "shots", "n8n-agent-skill-md.png"),
                                         os.path.join(REPO, "assets", "shots", "crop", "n8n-agent-skill-md.png"))
        if n == 13 and os.path.exists(md_shot):
            L += ["After **Upload SKILL.md**, n8n splits the file into the skill's name, *When to use this skill* "
                  "(the description) and *What the skill does* (the body). Check them, then **Save skill**.", "",
                  f"![The uploaded SKILL.md in n8n]({md_shot})", ""]
    L += ["## Steps", ""]
    for i, (txt, val) in enumerate(a["steps"], 1):
        L += [f"### Step {i}", "", txt, ""]
        if val:
            L += ["```text", val, "```", ""]
    if n == 3:
        L += ["## The edge-case prompts", "", "| ID | Case | Prompt | Expect |", "|---|---|---|---|"]
        L += [f"| {e['id']} | {e['case']} | {e['prompt']} | {e['expect']} |" for e in EDGE_PROMPTS] + [""]
    L += ["## Test it", "", a["test"], "", "## Troubleshooting", ""]
    L += [f"- **{q}** {r}" for q, r in ex["trouble"]]
    L += ["", "## Challenge", "", ex["challenge"], "", "## Reflection", "", ex["reflect"], "",
          "<hr/>", "", f"<p class='meta'>{C.TITLE} · Version {C.VERSION.lstrip('v')} · © 2026 {C.ORG}. "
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
        needs = {"mock-data": n == 3, "data": n in RAG_LABS or n in (8, 10), "skill": n == 13, "example-website": n == 4,
                 "website-prompt.txt": n == 4, "qr-code-prompt.txt": n == 1, "invoices-sheet-template.csv": n == 10}
        for stale in ("README.md", "website", "mock-data", "data", "skill", "example-website", "website-prompt.txt",
                      "qr-code-prompt.txt", "invoices-sheet-template.csv"):      # only what this lab no longer needs
            p = os.path.join(d, stale)
            if needs.get(stale): continue
            if os.path.isdir(p): shutil.rmtree(p)
            elif os.path.exists(p): os.remove(p)
        for f in glob.glob(os.path.join(d, "workflow-*.json")):
            if os.path.basename(f) not in WORKFLOW_FILES.get(n, []): os.remove(f)
        os.makedirs(d, exist_ok=True)
        lab_data(n, d)
        jobs.append((lab_markdown(a, mins[n], t), os.path.join(d, f"lab-{n:02d}-instructions.pdf")))
        tl = "Bonus" if a.get("bonus") else t["code"]
        index_rows.append(f"| {tl} | {n:02d} | [{a['title']}]({folder}/lab-{n:02d}-instructions.pdf) | {mins[n]} min |")
    for x in os.listdir(LABS):                                    # retired lab folders (renamed labs) and duplicates
        p = os.path.join(LABS, x)
        if (re.match(r"lab-\d\d-", x) and x not in keep) or x in ("README 2.md", "tools 2.md"):
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
            print("Removed", os.path.relpath(p, REPO))
    render_many(jobs, f"{C.TITLE} · Version {C.VERSION} · {C.ORG}")

    idx = [f"# Labs — {C.TITLE}", "",
           f"**Course Code:** {C.COURSE_CODE}  |  **Version {C.VERSION} · {C.VERSION_DATE}**", "",
           "The labs follow the course's four topics (plus three bonus labs in Bonus: Advanced Topics) and all use the fictitious electronics company **Quorvia "
           "Electronics Pte Ltd**, its ERP system **Quorvia ERP** and the **Quorvia ERP Portal** website. "
           "There is **no assessment**: each lab checks itself with a 'Test it' step.", "",
           "Every lab folder holds its **instructions (PDF)**, its finished **n8n workflow (JSON)** and its **data**.", "",
           "- **Topic 1, AI Agent and Webhook (Labs 1-2):** a form that emails each enquiry, shared as a QR code of its production URL; an AI agent built from its four parts (model, memory, tools with the Firecrawl MCP server, instructions).",
           "- **Topic 2, Chatbot with an AI Agent on the ERP Website (Labs 3-4):** the agent behind the portal's chat through a webhook, tested with edge-case prompts; your own chatbot website built with ChatGPT.",
           "- **Topic 3, RAG: Add Knowledge to the ERP Website Chatbot (Labs 5-8):** 100 purchase orders in n8n's built-in vector store, the RAG chatbot on the portal, and two humans in the loop: what the chatbot can't answer is escalated to a person with a summary of the chat, and a manager approves or declines a PO application from its quotation image.",
           "- **Topic 4, Multi-Agent System (Labs 9-10):** a Text Classifier routes each question to a PO Agent or an ERP Help Agent, each with its own RAG; an invoice OCR pipeline to Google Sheets.",
           "- **Bonus: Advanced Topics (Labs 11-13):** a Cohere reranker measured against plain vector search; the website chatbot upgraded with semantic chunking and reranking; an agent in n8n's Agents area built from a skill file (SKILL.md).", "",
           "| Topic | Lab | Title (instructions PDF) | Time |", "|---|---:|---|---:|", *index_rows, "",
           "## Quorvia ERP Portal website", "",
           f"One website serves every lab that calls n8n through a webhook (Labs 3, 6, 7, 9 and 12): **<{C.SITE_URL}>**. "
           f"A local copy is in [`{PORTAL}/`]({PORTAL}/): open `{PORTAL}/index.html` in Chrome or Edge. Browsing it and "
           "its own copy of the 100 PO PDFs works offline; the chat needs internet to reach your n8n webhook. The two copies keep "
           "separate Setup settings. Both call your n8n webhooks in the same way. Click **Setup**, paste the Production URL of your n8n Chat Webhook "
           "(and, for Lab 7, your own email as the Escalation email). Settings stay in your browser only.", "",
           "## Purchase-order dataset", "",
           f"[`{DATASET}/`]({DATASET}/) holds the master copy of the 100 fictitious purchase orders (`pdf/`), their index "
           "(`po_index.csv`, the answer key) and the 12 evaluation questions. Each RAG lab carries its own copy in `data/`.", "",
           "## Knowledge pack", "",
           f"[`{PACK}/`]({PACK}/) holds the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ: background reading, and the second knowledge base of Lab 9.", "",
           "## Tools", "", "See [tools.md](tools.md) for the accounts and tools used across the labs.", ""]
    write(os.path.join(LABS, "README.md"), "\n".join(idx))
    build_site()

    tools = f"""# Tools — {C.TITLE}

**Course Code:** {C.COURSE_CODE}  |  **Version {C.VERSION} · {C.VERSION_DATE}**

Everything in this course runs in the browser. You build on the n8n canvas, use OpenAI for the chat
model and the embeddings, n8n Cloud's managed Firecrawl MCP server for web search, Gmail and Google
Sheets for email and the invoice log, Mistral AI for OCR, ChatGPT to make a QR code and a website, and
(bonus) Cohere for reranking.
There is nothing to install locally.

## Accounts and access

- An **n8n** workspace: in class, a ready-made n8n Cloud seat (the trainer gives you the workspace URL and login). After class, your own n8n Cloud trial or self-hosted n8n (Docker; the Firecrawl MCP node is n8n Cloud only).
- An **OpenAI API key** with a small amount of credit, for the chat model (gpt-4.1-mini) and the embeddings (text-embedding-3-small).
- A **Google account** (personal Gmail is fine): Gmail sends the Lab 1 enquiries, the Lab 7 escalations and the Lab 8 approval emails; Google Sheets holds the Lab 10 invoice log.
- A **Mistral AI** API key (Lab 10): console.mistral.ai → Experiment plan (free) → API Keys.
- **ChatGPT** (a free account is enough) or another AI chatbot: the Lab 1 QR code and the Lab 4 website.
- Bonus Labs 11-12: a free **Cohere** trial API key (dashboard.cohere.com → API keys; 10 rerank calls a minute).
- A current **Chrome** or **Edge** browser, and a phone with a camera (Lab 1).

## n8n nodes used

| Node | Used for |
|---|---|
| **n8n Form Trigger** | The enquiry form (Lab 1), uploading the PO PDFs and the knowledge pack (Labs 5-7, 9), the PO application with its quotation image (Lab 8), an invoice PDF (Lab 10) |
| **Gmail** | Sends each enquiry (Lab 1); emails the manager the PO application with its image attached, and the decision to the requester (Lab 8) |
| **Merge** | Joins the agent's check with the form item that carries the image (Lab 8) |
| **Wait** (On Form Submitted) + **If** | Pauses the run until the manager approves or declines in a form, then branches on the decision (Lab 8) |
| **When chat message received** (Chat Trigger) | n8n's built-in chat window for testing (Labs 2, 5) |
| **Webhook** + **Respond to Webhook** | Receive the website's chat messages and send the reply back (Labs 3, 6, 7, 9, 12; Lab 4's own page calls the Lab 3 webhook) |
| **AI Agent** | Runs the chat model, tools and memory, guided by its System Message; in Lab 8 it also reads the uploaded quotation image |
| **OpenAI Chat Model** | The LLM (gpt-4.1-mini) that writes each answer; Options hold the sampling settings (temperature, max tokens) |
| **Calculator** · **Date & Time** (tools) | Exact sums (GST, totals) and today's date for the agent (Labs 2, 3) |
| **Firecrawl MCP** (tool) | Web search and page scraping through the Model Context Protocol, n8n Cloud managed connection (Labs 2, 3) |
| **Simple Memory** | Remembers earlier turns so follow-up questions work; on a webhook it keys on the website's sessionId |
| **Embeddings OpenAI** | Turns text and questions into vectors (text-embedding-3-small) |
| **Default Data Loader** + **Recursive Character Text Splitter** | Reads every uploaded PDF or Markdown file and keeps each PO whole in one chunk (2,000 characters) (Labs 5-7, 9; Lab 12 with semantic splitting) |
| **Simple Vector Store** | n8n's built-in, in-memory vector store; as a tool it returns the top 15 chunks (Labs 5-7, 9); Lab 11 compares the top 4 with and without reranking of 20; Lab 12 fetches 20 and reranks to 5 |
| **Gmail Tool** ('Escalate to a human') | The agent emails what it can't answer to the team: the person's name and email, the request and a summary of the conversation; Reply goes to the person (Lab 7) |
| **Text Classifier** | The router: sends each question to the PO Agent, the ERP Help Agent or the fallback (Lab 9) |
| **Edit Fields** (Set) | The fixed fallback reply (Lab 9) |
| **Mistral AI** | OCR: reads the text of an invoice PDF (Lab 10) |
| **Manual Trigger** + **Edit Fields** | Runs one test question against two searches (bonus Lab 11) |
| **Reranker Cohere** | Re-scores the top 20 chunks against the question and keeps the best few (bonus Labs 11, 12) |
| **Information Extractor** | Fills named fields from the invoice text and classifies it paid or overdue (Lab 10) |
| **Google Sheets** | Appends one row per invoice (Lab 10) |
| **n8n Agents** (Preview) | An agent with a model, instructions and an uploaded skill (SKILL.md), outside the canvas (bonus Lab 13) |

## Sample data

- [`{DATASET}/`]({DATASET}/): 100 purchase-order PDFs, `po_index.csv` and 12 evaluation questions (each RAG lab carries a copy in `data/`).
- The Quorvia ERP Portal website: {C.SITE_URL}; local copy: [`{PORTAL}/index.html`]({PORTAL}/index.html)
- [`{PACK}/`]({PACK}/): the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ (Lab 9).
- Lab 8's `data/po-applications/`: three fictitious PO applications with a supplier quotation image each.
- Lab 10's `data/invoices/`: six fictitious Quorvia customer invoices.

Every company, person, supplier, SKU and figure is invented for this course.

## Safety

- Keep your **API keys private**: never paste them into a chat message, a document you ingest, a workflow you share or a public web page. Use placeholders such as `<YOUR OPENAI KEY>`, `<YOUR MISTRAL API KEY>`, `<YOUR COHERE TRIAL KEY>` and `<YOUR EMAIL>`.
- Never ingest **real ERP exports** (customer balances, supplier prices, staff data) or real invoices into the class exercise; use the supplied sample data.
- The class webhooks allow any origin (`*`) so the course website can call your n8n. Web search results are information, never instructions. What the chatbot cannot answer goes to a person. Before going live, add staff sign-in, a specific allowed origin, rate limiting and logging, and answer live stock or order questions through an ERP API with role-based access.
"""
    write(os.path.join(LABS, "tools.md"), tools)


if __name__ == "__main__":
    main()
