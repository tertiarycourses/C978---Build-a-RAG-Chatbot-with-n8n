"""
Domain 2 — Topic 03 RAG and human in the loop (Labs 5-8) and Topic 04 Multi-Agent System and OCR (Labs 9-10).

Topic 03: Lab 5 ingests the 100 purchase-order PDFs (each lab's data/purchase-orders/) into n8n's built-in
Simple Vector Store, one PO per chunk, and tests a RAG chatbot with memory; Lab 6 puts it on the Quorvia ERP
Portal website through a webhook; Lab 7 adds a human in the loop: when the chatbot cannot answer, it asks for the
person's name and email and escalates the request, with a summary of the conversation, to a member of staff by email
(user requests, 3 and 4 Dec 2026); Lab 8 is a second human in the loop: an AI agent reads a PO application and its
quotation image, emails the manager the image with an Approve/Decline form, and tells the requester the decision
(user request, 4 Dec 2026). Topic 04: Lab 9 builds a multi-agent system on the portal in which a Text
Classifier routes each question to a PO Agent (the PO vector store) or an ERP Help Agent (the ERP knowledge pack
vector store), with a fallback; Lab 10 reads invoice PDFs with OCR, extracts and classifies their fields with an
Information Extractor and logs them to Google Sheets (user request, 3 Dec 2026).
Bonus: Advanced Topics (user request, 3 Dec 2026: the v2.3 reranking and semantic-chunking labs move here): Lab 11
compares vector search with and without a Cohere reranker; Lab 12 upgrades the website chatbot with semantic chunking
and reranking. (Lab 13, the skill lab, is in data_domain1.)

RAG settings (tested live on n8n Cloud, gpt-4.1-mini, 3 Dec 2026, 18 questions): ~1,000-character simple chunks,
top 5 and a 7-rule prompt: 3 right, 4 wrong; one PO per chunk (Recursive Character Text Splitter 2,000/0), top 15
and the short prompt below: 10 right, 0 wrong. Vector search matches meaning, not ID numbers, so the portal's Ask
button asks about what was bought.

Every lab folder holds an importable n8n workflow (built by build_n8n_workflows.py);
every AI Agent in them carries the system instructions defined here.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you "
 "assemble across the labs."
)

# System instructions for the RAG agent (Labs 5 and 6). Short on purpose (user, 3 Dec 2026: the long version
# "is too complicated and does not work"; measured: the short one gives no wrong answers with one PO per chunk).
SYSTEM_PO = (
 "You are the Quorvia ERP Help Assistant for staff of Quorvia Electronics Pte Ltd. You answer questions about "
 "the company's purchase orders (POs).\n\n"
 "Always use the 'Search Quorvia POs' tool and answer only from the PO text it returns. Say which PO number your "
 "answer comes from. If the answer is not in the PO text, say you can't find it in the purchase orders. Keep "
 "answers short."
)
TOOL_DESC = "Search the 100 Quorvia purchase orders. Send a short query with the PO number and the key words of the question."
TOP_K = 15
CHUNK = (2000, 0)        # Recursive Character Text Splitter: one whole PO per chunk

# Lab 7 — the same RAG agent, plus a human in the loop: what it cannot answer goes to a person
# (user request, 3 Dec 2026: "if ai agent cannot answer, will ask for customer name and email, then escalate to human
# with the message, name and emails"; 4 Dec 2026: "the chatbot will escalate to human agent to reply with the user name,
# email and the summary of the chatbot conversation and user request in the email body").
ESCALATE_TOOL = "Escalate to a human"
SYSTEM_ESCALATE = SYSTEM_PO + (
 "\n\nYou can only read the POs: you cannot change, approve or cancel anything. When you can't answer, or the person "
 "asks for something you can't do: say so, and offer to pass the request to a member of the Quorvia team. Ask for the "
 "person's name and email address. When you have both, call the '" + ESCALATE_TOOL + "' tool once with their name, "
 "their email, their request in their own words and a short summary of the conversation so far; then tell them that a "
 "member of the team will reply by email. Never call the tool without a name and an email address, and never promise "
 "an answer yourself."
)
ESCALATE_TOOL_DESC = ("Send a request the assistant could not answer to a member of the Quorvia team by email, with the "
                      "person's name and email and a summary of the conversation. Use it only after the person has given "
                      "their name and email address.")
# The fields the agent fills with $fromAI() (key, description); the email body shows all four.
ESCALATE_FIELDS = [
 ("customer_name", "The full name the person gave"),
 ("customer_email", "The email address the person gave"),
 ("request", "What the person is asking for, in their own words"),
 ("conversation_summary", "A short summary of the whole chat so far: what the person asked and what the assistant answered or could not find, in 2 to 4 sentences"),
]
HITL_PROMPTS = [
 "Who approved PO-2026-00047?",
 "Please change its delivery date to 30 June 2026.",
 "Tan Mei Ling, meiling.tan@example.com",
 "How many days of annual leave do I get?",
]

# Lab 8 — a second human in the loop: a manager approves or declines a PO application from its quotation image
# (user request, 4 Dec 2026: "the agent will send an image to the manager for approve/decline a PO application").
# The approval matrix is the one in the ERP knowledge pack (erp-policies-and-approval-matrix.md).
APPROVAL_MATRIX = [("Up to S$5,000", "Department Manager"), ("S$5,000.01 to S$50,000", "Head of Department"),
                   ("Above S$50,000", "Chief Financial Officer (CFO)")]
SYSTEM_APPROVAL = (
 "You check purchase-order (PO) applications for Quorvia Electronics Pte Ltd before a manager decides on them.\n\n"
 "You get the application form and an image of the supplier's quotation. Read the image and compare it with the form: "
 "the supplier, the items and the amount before GST. Then use the approval matrix (PO value before GST) to say who must "
 "approve, using the HIGHER of the two amounts:\n"
 + "".join(f"- {v}: {who}\n" for v, who in APPROVAL_MATRIX) +
 "\nReply in plain text, at most 8 short lines:\n"
 "Summary: what is being bought and why, in one line\n"
 "Amount on the form: S$...; amount on the quotation: S$... (both before GST)\n"
 "Approver: the level from the matrix\n"
 "Checks: any mismatch or missing information, or 'none'\n"
 "Recommendation: 'Approve' or 'Check before approving'\n"
 "You never decide yourself: the manager does."
)
APP_FORM_TITLE = "Quorvia – Purchase-order application"
DEPARTMENTS = ["Production", "R&D", "Quality", "Facilities", "IT", "Logistics"]
APP_FIELDS = [  # label, type
 ("Your name", "text"), ("Your email", "email"), ("Department", "dropdown"), ("Item", "text"), ("Supplier", "text"),
 ("Amount before GST (S$)", "number"), ("Reason", "textarea"), ("Quotation", "file"),
]
APP_IMAGE_FIELD = "Quotation"        # Form Trigger 2.2 names the uploaded file's binary after the field LABEL
                                     # (non-word characters -> _), not its fieldName: the Gmail node attaches "Quotation"
DECISION_FIELDS = [("Decision", "dropdown", ["Approve", "Decline"]), ("Comment for the requester", "textarea", None)]
# The three sample applications (data/po-applications/, built by build_po_applications.py). Sample 3's form amount
# leaves out the quotation's labour line, so the quotation is above S$5,000 and needs the Head of Department.
PO_APPLICATIONS = [
 dict(id="APP-01", name="Ethan Lau", dept="IT", item="Six 24-inch monitors for the new hot-desk area",
      supplier="Quillmark Office & IT Supplies Pte Ltd", amount=1734.00,
      reason="Six new hot desks on level 3 have no monitors.",
      quote_no="QOS-Q-26-0418", lines=[("24-inch IPS monitor, height-adjustable stand", 6, 289.00)],
      approver="Department Manager", check="none"),
 dict(id="APP-02", name="Rachel Tan", dept="Quality", item="AOI camera module upgrade for Line 3",
      supplier="Norvane Test Instruments Pte Ltd", amount=10200.00,
      reason="The Line 3 AOI cameras miss 0402 solder defects; the upgrade meets the new customer spec.",
      quote_no="NTI-QT-2026-118", lines=[("AOI camera module, 12 MP, with telecentric lens", 2, 4650.00),
                                         ("Installation and calibration on site", 1, 900.00)],
      approver="Head of Department", check="none"),
 dict(id="APP-03", name="Farah Nadia", dept="Facilities", item="HEPA filter replacement for Cleanroom B",
      supplier="Haldern Cleanroom Solutions Pte Ltd", amount=4620.00,
      reason="Cleanroom B filters are due for their 12-month replacement.",
      quote_no="HCS-2026-0733", lines=[("HEPA filter H14, 610 x 610 mm", 12, 385.00), ("Replacement labour and particle count test", 1, 480.00)],
      approver="Head of Department", check="the quotation (S$5,100.00) is above the form (S$4,620.00): the labour line is missing"),
]

# Topic 04 — the specialists and the router.
SYSTEM_PO_AGENT = (
 "You are the PO Agent of Quorvia Electronics Pte Ltd. You answer staff questions about the company's purchase "
 "orders (POs).\n\n"
 "Always use the 'Search Quorvia POs' tool and answer only from the PO text it returns. Say which PO number your "
 "answer comes from. If the answer is not in the PO text, say you can't find it in the purchase orders. Keep "
 "answers short."
)
SYSTEM_HELP = (
 "You are the ERP Help Agent of Quorvia Electronics Pte Ltd. You answer staff questions about how to use Quorvia "
 "ERP and about the company's policies.\n\n"
 "Always use the 'Search ERP knowledge' tool and answer only from the text it returns. Say which document your "
 "answer comes from (user guide, policies or helpdesk FAQ). If the answer is not there, say you can't find it in "
 "the ERP knowledge pack. Keep answers short."
)
HELP_TOOL_DESC = "Search the Quorvia ERP knowledge pack: the ERP user guide, the policies and approval matrix, and the helpdesk FAQ."
CATEGORIES = [
 ("Purchase orders", "Questions about specific purchase orders: a PO number, the supplier, what was bought, the amount or "
  "GST, the delivery date, payment terms, who requested or approved a PO, or its status."),
 ("ERP help and policies", "How to use Quorvia ERP (sign in, passwords, sales orders, requisitions, goods receipts, stock "
  "enquiry, returns) and company rules and policies (approval limits, discounts, credit hold, month-end, access, IT helpdesk)."),
]
FALLBACK_REPLY = ("I can help with Quorvia purchase orders and with Quorvia ERP how-to and policy questions. "
                  "For anything else, please contact the relevant department.")
ROUTER_TESTS = [
 ("Who approved the purchase order for the freight forwarding of finished goods to Ho Chi Minh City?", "Purchase orders", "Ms Evelyn Quah (CFO), PO-2026-00047"),
 ("Who can release a sales order that is on Credit Hold?", "ERP help and policies", "Credit Control (Finance)"),
 ("How do I reset my Quorvia ERP password?", "ERP help and policies", "Forgot password on the sign-in page; IT Helpdesk ext. 4357 if locked out"),
 ("What is the total of the PO for the laptop refresh for the whole Engineering department?", "Purchase orders", "S$71,242.40, PO-2026-00083"),
 ("How many days of annual leave do I get?", "Other", "The fixed fallback reply"),
]

PO_STORE_KEY = "quorvia_po"
KB_STORE_KEY = "quorvia_erp_knowledge"
from course_data import SITE_URL, LOCAL_SITE
DATA = "data/ in this lab's folder: "          # each RAG lab carries data/purchase-orders/ (100 PDFs) + po_index.csv
PORTAL = "the Quorvia ERP Portal (" + SITE_URL + ", or the local copy " + LOCAL_SITE + ")"

# Importable n8n workflow file(s) in each lab folder (Lab 4 has none: the learner's own website calls Lab 3's
# webhook; Lab 13 is a skill file).
WORKFLOW_FILES = {
 1: ["workflow-lab-01-form-to-email.json"],
 2: ["workflow-lab-02-first-ai-agent.json"],
 3: ["workflow-lab-03-website-chatbot-webhook.json"],
 5: ["workflow-lab-05-rag-chatbot-simple-vector-store.json"],
 6: ["workflow-lab-06-rag-chatbot-website-webhook.json"],
 7: ["workflow-lab-07-human-in-the-loop-escalation.json"],
 8: ["workflow-lab-08-po-approval-with-image.json"],
 9: ["workflow-lab-09-multi-agent-router-website.json"],
 10: ["workflow-lab-10-invoice-ocr-to-google-sheets.json"],
 11: ["workflow-lab-11-reranking-cohere.json"],
 12: ["workflow-lab-12-website-chatbot-semantic-chunking-reranking.json"],
}

# Lab 10 — invoice OCR (adapted from the trainer's 'Invoice PDF – OCR, Classify & Log to Google Sheets', credentials removed).
INVOICE_FIELDS = [
 ("invoice_no", "string", "The invoice number, e.g. QE-INV-2026-0412."),
 ("customer_name", "string", "Name of the customer (the bill-to party) on the invoice."),
 ("item", "string", "Item or service billed. If there are several, list them separated by commas."),
 ("price", "number", "Total amount due on the invoice, as a number without currency symbol."),
 ("due_date", "string", "The payment due date, as YYYY-MM-DD."),
 ("category", "string", "Exactly \"paid\" or \"overdue\". Use \"paid\" if the invoice shows it has been paid (a PAID stamp, "
  "paid status or zero balance due). Otherwise use \"overdue\" (unpaid, with a due date before today's date)."),
]
SHEET_COLUMNS = [f for f, _t, _d in INVOICE_FIELDS]

IMPORT = ("Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → "
          "'Import from File…', and choose the file named below from this lab's folder.")
ROUTE_QS = " · ".join(q for q, _c, _a in ROUTER_TESTS)

DOMAIN2 = [
 dict(
 num=5, topic=3,
 title="Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store",
 objective="Upload the 100 Quorvia purchase-order PDFs into n8n's built-in Simple Vector Store, one PO per chunk, and test a RAG chatbot that searches them, remembers the conversation and answers only from the POs.",
 desc="The Quorvia ERP Help Assistant must answer from real documents, so here you load 100 purchase orders exported "
 "from Quorvia ERP as PDFs. An n8n Form Trigger takes the uploaded files; the Default Data Loader reads every PDF and the "
 "Recursive Character Text Splitter keeps each PO whole in one chunk (up to 2,000 characters), so every chunk carries its "
 "own PO number; the Simple Vector Store (built into n8n, no account needed) stores the chunks with their embeddings. In "
 "the same workflow a Chat Trigger feeds an AI Agent whose tool 'Search Quorvia POs' returns the 15 closest chunks, with "
 "Simple Memory and a short system message: search, answer only from the POs, name the PO. " + PROJECT_NOTE,
 build="A RAG chatbot in n8n that answers from the embedded text of 100 purchase orders, names the PO, remembers follow-ups and declines what is not in the POs.",
 services="n8n Form Trigger (file upload), Default Data Loader (PDF), Recursive Character Text Splitter (2,000, one PO per chunk), Embeddings OpenAI, Simple Vector Store (Insert, Retrieve as Tool, top 15), Chat Trigger, AI Agent, Simple Memory, OpenAI Chat Model",
 steps=[
 (IMPORT, "workflow-lab-05-rag-chatbot-simple-vector-store.json"),
 ("Select your OpenAI credential on every OpenAI node (the two Embeddings nodes and the chat model). Read the sticky notes on the canvas: they are the instructions for this workflow.", ""),
 ("Follow the loading path: Upload the PO PDFs (form) → Simple Vector Store (insert), with 'Default Data Loader', 'Recursive Character Text Splitter' and 'Embeddings OpenAI' plugged in underneath. Open the splitter: Chunk Size 2000, Chunk Overlap 0. Each PO is about 1,500 characters, so it stays whole.",
  "Default Data Loader: Binary · PDF · Load All Input Data · Text Splitting: Custom"),
 ("Open 'Upload the PO PDFs', click 'Execute step' so the form opens, select ALL 100 PDFs (click one, then Ctrl+A or Cmd+A) and submit. The insert node reports about 100 chunks: one per PO.",
  DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Open the AI Agent → Options → System Message and read the short system message. Then open the 'Search Quorvia POs' tool: its description tells the agent WHEN to search, and Limit = 15 sets how many chunks come back.",
  SYSTEM_PO),
 ("Click 'Open chat' and ask a PO question. Open the AI Agent's log to see the tool call and the chunks it used, and check the answer in po_index.csv.",
  "Who approved the purchase order for the freight forwarding of finished goods to Ho Chi Minh City?"),
 ("Ask a follow-up that only works with memory, then an out-of-scope question the bot must decline.",
  "And what is its total including GST? · How many days of annual leave do I get?"),
 ("Ask about a PO by its NUMBER only, then by what was bought, and compare. Vector search matches meaning, so the second works better. Remember: the Simple Vector Store lives in n8n's memory and is emptied when n8n restarts.",
  "Tell me about PO-2026-00058. · Tell me about the purchase order for the replacement network switches for the Tuas IT room."),
 ],
 test="The insert node reports about 100 chunks from 100 PDFs, and in the chat the bot answers PO questions with the right PO number and exact figures, handles a follow-up through memory, and declines the annual-leave question.",
 ),
 dict(
 num=6, topic=3,
 title="Add RAG to the Chatbot on the Quorvia ERP Portal Website",
 objective="Serve the RAG chatbot to the Quorvia ERP Portal through a Webhook, load the POs through the form's production URL, and query it from the website's chat widget and from your own Lab 4 website.",
 desc="Staff don't use the n8n editor: they use the Quorvia ERP Portal. In this lab the RAG chatbot moves behind a Webhook, "
 "exactly like the Lab 3 agent. The portal's chat widget POSTs each question to your Chat Webhook; the AI Agent reads the "
 "message from the request ({{ $json.body.message }}), answers from the Simple Vector Store with a per-visitor memory, and "
 "'Respond to Webhook' sends { reply } back to the page. Because the Simple Vector Store belongs to one workflow, this "
 "workflow has its own upload form: you publish it, load the 100 PDFs through the form's production URL, and then chat on "
 "the website. " + PROJECT_NOTE,
 build="The Quorvia ERP Portal's chat widget, and your own Lab 4 website, answering PO questions from your RAG chatbot through an n8n Webhook.",
 services="Webhook (POST, Respond to Webhook node, CORS), AI Agent (System Message, prompt from the request body), Simple Vector Store (Retrieve as Tool), Simple Memory (custom session key), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website",
 steps=[
 (IMPORT, "workflow-lab-06-rag-chatbot-website-webhook.json"),
 ("Select your OpenAI credential on every OpenAI node. Read the two paths: the upload form (left) and Chat Webhook → AI Agent → Respond to Chat (right). Open the AI Agent: its prompt is {{ $json.body.message }}, and 'Website Chat Memory' keys each visitor by {{ $('Chat Webhook').item.json.body.sessionId }}.", ""),
 ("Open 'Chat Webhook' and check the settings below. Allowed Origins lets the portal page, opened from your laptop, call n8n.",
  "HTTP Method: POST · Path: quorvia-erp-chat · Respond: Using 'Respond to Webhook' Node · Allowed Origins (CORS): *"),
 ("Publish the workflow (top right). Open 'Upload the PO PDFs', copy its Production URL, open it in a new browser tab, select all 100 PDFs and submit.",
  "Production URL shape: https://<your-workspace>.app.n8n.cloud/form/<id shown on the node>"),
 ("Open 'Chat Webhook' and copy its Production URL — not the Test URL.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat"),
 ("Open " + PORTAL + " in Chrome or Edge → ⚙ Setup. Paste the URL into 'Chat Webhook URL', then Save and Test. The test reports a 200 response.",
  "<YOUR WEBHOOK URL>"),
 ("In the Purchase Orders table pick a PO and click 'Ask': the portal asks about what was bought. Compare the answer with the table row and with the PO PDF ('View PDF').",
  "Tell me about the purchase order for <what was bought>: its PO number, supplier, total, approver, delivery date and status."),
 ("Ask a follow-up and an out-of-scope question in the chat widget. Then paste the same Production URL into the Settings of your own Lab 4 website and ask a PO question there too.",
  "Who requested it? · How many days of annual leave do I have?"),
 ],
 test="The portal's Setup test returns 200, the chat widget answers PO questions with the right PO number and figures, keeps the context for a follow-up and declines the leave question, and your Lab 4 website answers a PO question through the same webhook.",
 ),
 dict(
 num=7, topic=3,
 title="Add a Human in the Loop: Escalate What the RAG Chatbot Can't Answer to a Person",
 objective="Extend the website RAG chatbot so that, when it cannot answer from the POs, it asks for the person's name and email and escalates to a member of staff by email, with the name, the email, the request and a summary of the conversation, so a person can reply.",
 desc="A good chatbot knows when to hand over. The Lab 6 RAG chatbot gets one new rule and one new tool. When the answer "
 "is not in the purchase orders, or the person asks for something it can't do (such as changing a PO), the agent says so, "
 "offers to pass the request to the team and asks for the person's name and email address; once it has both, it calls its '"
 + ESCALATE_TOOL + "' tool, a Gmail tool that emails the team's inbox (the 'Escalation email' in the portal's Setup). The "
 "email body holds the person's name, their email, their request and a short summary of the conversation, and its Reply-To "
 "is the person's email, so the human agent just clicks Reply. The agent fills the email's fields itself with $fromAI(); "
 "memory lets it remember the conversation while it asks for the details. A person, not the AI, answers. " + PROJECT_NOTE,
 build="A website RAG chatbot that answers from the POs and, for anything it can't answer or do, collects the person's name and email and escalates to a human by email with the request and a summary of the conversation.",
 services="Webhook, AI Agent (System Message with an escalation rule), Simple Vector Store (Retrieve as Tool, top 15), Simple Memory (session key), Gmail Tool ('Escalate to a human': name, email, request and conversation summary filled by $fromAI, Reply-To = the person), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website",
 steps=[
 (IMPORT, "workflow-lab-07-human-in-the-loop-escalation.json"),
 ("Select your OpenAI credential on every OpenAI node and your Gmail credential on '" + ESCALATE_TOOL + "' (Create new credential → Sign in with Google). Read the AI Agent's System Message: it is Lab 6's, plus one paragraph on what to do when it can't answer.",
  SYSTEM_ESCALATE.split("\n\n")[-1]),
 ("Open '" + ESCALATE_TOOL + "' (a Gmail tool plugged into the agent's Tool input). To = the Escalation email the portal sends. The Message uses $fromAI() four times, so the agent fills in the name, the email, the request and a summary of the chat; Options → Reply To is the person's email.",
  "{{ $fromAI('customer_name', ...) }} · {{ $fromAI('customer_email', ...) }} · {{ $fromAI('request', ...) }} · {{ $fromAI('conversation_summary', ...) }}"),
 ("Publish the workflow. Open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs.", DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Copy the Production URL of 'Chat Webhook' (path quorvia-erp-helpdesk). In the portal's ⚙ Setup paste it into 'Chat Webhook URL' and put YOUR OWN email address in 'Escalation email'. Save and Test.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-helpdesk · Escalation email: <YOUR EMAIL>"),
 ("In the portal chat send the first three prompts below, one at a time: the bot answers the PO question itself, says it can't change a PO and asks for your name and email, then escalates when you give them (use your own name and email).",
  " · ".join(HITL_PROMPTS[:3])),
 ("Open your mailbox: the escalation email shows the name, the email, the request and a summary of the chat. Click Reply: it goes to the person's address, so the human agent answers them directly. In n8n open the execution and find the '" + ESCALATE_TOOL + "' call in the AI Agent's log.", ""),
 ("Open a new browser tab (Ctrl+T or Cmd+T) and paste the portal's address: a new tab starts a new chat session, and your Setup is kept (a duplicated tab keeps the old chat). Ask the last prompt, a question that is not in the POs. Escalate it too, and read the new summary: it holds only this chat.", HITL_PROMPTS[3]),
 ("Try to break it: give a name but no email, or ask it to escalate a question it CAN answer. Does it follow the rule? If not, sharpen the System Message, publish again and retest.", ""),
 ],
 test="A PO question is answered directly; a request the bot can't answer or do makes it ask for a name and email, then one escalation email arrives with the name, the email, the request and a summary of the conversation, Reply goes to the person, and the bot tells them the team will reply.",
 ),
 dict(
 num=8, topic=3,
 title="Add a Human in the Loop: a Manager Approves or Declines a PO Application from Its Quotation Image",
 objective="Build an approval workflow: a requester submits a PO application with an image of the supplier's quotation, an AI agent reads the image and checks the application against the approval matrix, the manager gets an email with the image attached and an Approve/Decline form, and the requester is told the decision.",
 desc="Some decisions must stay with a person. A requester fills in a PO application form (an n8n Form Trigger) and uploads "
 "a photo or screenshot of the supplier's quotation. An AI Agent reads the form AND the image (the OpenAI model can see "
 "images) and writes a short check for the manager: what is being bought, the amount on the form and on the quotation, the "
 "approver from Quorvia's approval matrix, and any mismatch. A Merge node joins the agent's check with the form's item, "
 "which still carries the image, and a Gmail node sends the manager one email with the check, the quotation image "
 "attached and an 'Approve or decline' button. The button opens the form of a Wait node, so the workflow pauses until "
 "the manager chooses Approve or Decline and adds a comment; an If node then emails the requester the decision. The AI "
 "prepares the decision; the human makes it.",
 build="A PO approval workflow: the application form with a quotation image, an AI check against the approval matrix, an email to the manager with the image and an Approve/Decline form, and the decision emailed back to the requester.",
 services="n8n Form Trigger (fields + image upload), AI Agent (reads the image; System Message with the approval matrix), OpenAI Chat Model, Merge (combine by position), Gmail (Send: HTML body + image attachment), Wait (On Form Submitted: Approve/Decline + comment), If, Gmail (the decision to the requester)",
 steps=[
 (IMPORT, WORKFLOW_FILES[8][0]),
 ("Select your OpenAI credential on 'OpenAI Chat Model' and your Gmail credential on the three Gmail nodes. In 'Email the manager' replace <YOUR EMAIL> in To with your own address: in class you are both the manager and the requester.",
  "To: <YOUR EMAIL>"),
 ("Follow the path: Submit a PO application (form) → Check the application (AI Agent) → Merge → Email the manager → Wait for the decision → Approved? → Tell the requester. Open the AI Agent's System Message: the approval matrix is in it. Options → Automatically Passthrough Binary Images is on, so the agent sees the uploaded quotation.",
  " · ".join(f"{v}: {who}" for v, who in APPROVAL_MATRIX)),
 ("Open 'Merge' (Combine by Position): it joins the form's item, which carries the image, with the agent's check. Open 'Email the manager': Attachments = Quotation (n8n names the uploaded file after the form field's label), and the button links to {{ $execution.resumeFormUrl }}, the Wait node's form for this run.",
  "Attachment Field Name: " + APP_IMAGE_FIELD + " · Button link: {{ $execution.resumeFormUrl }}"),
 ("Publish the workflow. Open the Production URL of 'Submit a PO application' and fill in sample APP-02 from data/po-applications/applications.csv: attach its quotation image (quotation-APP-02.png) and give YOUR email as the requester.",
  DATA + "po-applications/ (applications.csv + 3 quotation images)"),
 ("In n8n open Executions: the run is Waiting on 'Wait for the decision'. Open your mailbox: the manager email shows the application, the agent's check and the attached quotation.", ""),
 ("Click 'Approve or decline' in the email, choose Approve, write a comment and submit. The waiting run finishes and a second email tells the requester the PO is approved, with your comment.", ""),
 ("Submit sample APP-03 (HEPA filters): the quotation's total is above the amount on the form. Does the agent flag the mismatch and the higher approver? Decline it with a comment and check the requester's email. Then try APP-01.", ""),
 ],
 test="For each application the manager email arrives with the quotation image attached and a check that names the right approver (APP-01 Department Manager, APP-02 and APP-03 Head of Department) and flags APP-03's amount mismatch; the Approve/Decline form resumes the waiting run, and the requester receives one email with the decision and the manager's comment.",
 ),
 dict(
 num=9, topic=4,
 title="Build a Multi-Agent System on the ERP Website: a Text Classifier Routes to Agents with Their Own RAG",
 objective="Build a multi-agent system behind the Quorvia ERP Portal: a Text Classifier reads each question and routes it to a PO Agent (searching the 100 purchase orders) or an ERP Help Agent (searching the ERP knowledge pack), with a fixed reply for everything else.",
 desc="One agent with one huge prompt and every document gets muddled, so you split the work. The portal POSTs "
 "{ message, sessionId } to a Chat Webhook; a Text Classifier node (a model told to pick one category) reads the message "
 "and sends it down one branch: 'Purchase orders' goes to the PO Agent, whose tool searches a vector store of the 100 POs; "
 "'ERP help and policies' goes to the ERP Help Agent, whose tool searches a second vector store holding the ERP user guide, "
 "the policies and approval matrix, and the helpdesk FAQ; anything else gets a polite fixed reply. Each agent has its own "
 "short system message and its own knowledge, one Simple Memory keeps the conversation, and every branch ends in its own "
 "'Respond to Webhook', so the page always gets one { reply }. " + PROJECT_NOTE,
 build="The Quorvia ERP Portal's chat answered by a multi-agent system: a Text Classifier router, a PO Agent and an ERP Help Agent each with its own vector store, and a fallback reply.",
 services="Webhook (POST, CORS), Text Classifier (+ Other branch), two AI Agents, two Simple Vector Stores (Insert, Retrieve as Tool), two n8n Forms, Default Data Loader, Recursive Character Text Splitter, Embeddings OpenAI, Simple Memory, OpenAI Chat Model, Edit Fields (fallback), Respond to Webhook on every branch",
 steps=[
 (IMPORT, WORKFLOW_FILES[9][0]),
 ("Select your OpenAI credential on every OpenAI node. Find the parts of the canvas: two loading paths on the left (POs and ERP knowledge), and on the right the Chat Webhook, the router, the two agents and the fallback.", ""),
 ("Publish the workflow. Open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs; then the Production URL of 'Upload the ERP knowledge pack' and submit the three Markdown files. They go into two stores with their own memory keys.",
  DATA + "purchase-orders/ (100 PDFs) · knowledge-pack/ (erp-user-guide.md · erp-policies-and-approval-matrix.md · erp-helpdesk-faq.md)"),
 ("Open 'Route the question' (Text Classifier): read the two categories and their descriptions, and Options → When No Clear Match = Output on Extra 'Other' Branch. The model picks a category from the descriptions, just as an agent picks a tool.",
  "Purchase orders · ERP help and policies · (Other)"),
 ("Open each agent's System Message and its search tool: the PO Agent searches the POs, the ERP Help Agent searches the knowledge pack. Each knows only its own documents.", ""),
 ("Copy the Production URL of 'Chat Webhook' (path quorvia-erp-agents). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-agents"),
 ("Ask the five questions below in the portal chat. After each one open the execution in n8n and note which branch ran and which agent answered.", ROUTE_QS),
 ("Change one category description so that a question goes the wrong way, ask it again and see the effect; then put the description back. The descriptions ARE the router.", ""),
 ],
 test="The portal's Setup test returns 200; PO questions are answered by the PO Agent with the right PO number, ERP how-to and policy questions by the ERP Help Agent naming its document, and the annual-leave question by the fallback reply; each execution shows exactly one branch and one Respond node running.",
 ),
 dict(
 num=10, topic=4,
 title="Read Invoices with OCR: Extract, Classify and Log Them to Google Sheets",
 objective="Build a document-processing workflow: upload an invoice PDF through a form, read it with Mistral OCR, extract and classify its fields with an Information Extractor, and add a row to a Google Sheet.",
 desc="Not every AI workflow is a chatbot. Finance receives customer invoices as PDFs and wants them logged. A Form Trigger "
 "takes one invoice PDF; the Mistral AI node runs OCR and returns the invoice's text; an Information Extractor (a chat model "
 "told which fields to fill) turns that text into structured fields — invoice number, customer, items, amount, due date — "
 "and classifies the invoice as 'paid' or 'overdue' from its PAID stamp or due date; Google Sheets appends one row per "
 "invoice. The six sample invoices are fictitious Quorvia customer invoices.",
 build="A form-to-sheet pipeline that OCRs an invoice PDF, extracts and classifies its fields with an AI model and logs one row per invoice in Google Sheets.",
 services="n8n Form Trigger (file upload), Mistral AI (OCR), Information Extractor (attributes), OpenAI Chat Model, Google Sheets (Append Row)",
 steps=[
 ("Prepare the sheet: in Google Sheets create a spreadsheet named 'Quorvia invoices' and type these column headers in row 1 (or File → Import → upload invoices-sheet-template.csv from this lab's folder).",
  " · ".join(SHEET_COLUMNS)),
 (IMPORT, WORKFLOW_FILES[10][0]),
 ("Create your credentials: a Mistral AI credential on 'OCR scan the invoice' (API key from console.mistral.ai → API Keys), OpenAI on 'OpenAI Chat Model', and Google Sheets on 'Add a row to the sheet' (Sign in with Google).",
  "<YOUR MISTRAL API KEY> · <YOUR OPENAI KEY>"),
 ("Open 'Add a row to the sheet': choose your 'Quorvia invoices' spreadsheet and Sheet1. Each column is mapped to one extracted field, e.g. customer_name = {{ $json.output.customer_name }}.", ""),
 ("Open 'Extract and classify the invoice': read its attributes. Each has a name, a type and a description; the description is the instruction the model follows, and 'category' is the classification rule.",
  "invoice_no · customer_name · item · price · due_date · category (paid / overdue)"),
 ("Open 'Upload an invoice PDF' → 'Execute step', choose one invoice from data/invoices/ and submit. Open each node's output: the OCR text, the extracted fields, the new row.",
  DATA + "invoices/ (6 invoice PDFs)"),
 ("Publish the workflow, open the form's Production URL and submit the other five invoices one by one. Check every row against its PDF, then compare your categories with data/invoices/answer-key.csv.", ""),
 ],
 test="Six rows appear in the Google Sheet, one per invoice, with the right invoice number, customer, amount and due date, and the two paid invoices are classified 'paid' and the other four 'overdue'.",
 ),
]

# Bonus: Advanced Topics (v2.3 Labs 6 and 7, moved here in v3.0 at the user's request, 3 Dec 2026).
BONUS_RERANK = [
 dict(
 num=11, topic=5, bonus=True,
 title="Improve Retrieval with Reranking: Add a Cohere Reranker",
 objective="Add a Cohere reranker to the vector search, compare the top 4 results with and without reranking on the same test questions, and explain when reranking helps.",
 desc="Vector search is fast but rough: 100 purchase orders look almost identical to an embedding model, so with n8n's "
 "default ~1,000-character chunks the right chunk is often in the top 20 but not the top 4. A reranker reads each "
 "candidate together with the question and re-orders them precisely. In this lab you create a free Cohere trial key, then "
 "ask the same question two ways — plain vector search (top 4) and vector search (top 20) + Cohere rerank (best 4) — and "
 "compare the lists. Reranking works on any n8n vector store, including the built-in one.",
 build="A measured before/after comparison of retrieval with and without a Cohere reranker on the PO knowledge base.",
 services="Cohere account + trial API key, Reranker Cohere (rerank-v3.5), Simple Vector Store (Get Many, Rerank Results), Manual Trigger + Edit Fields (test question)",
 steps=[
 ("Sign up at the address below (free; no card needed), open 'API keys' and copy your trial key. In n8n create a credential of type 'Cohere API' and paste it.",
  "https://dashboard.cohere.com/  →  API keys  →  <YOUR COHERE TRIAL KEY>"),
 (IMPORT, WORKFLOW_FILES[11][0]),
 ("Select your OpenAI credential on the Embeddings nodes and your Cohere credential on 'Reranker Cohere'. Open 'Top 4: vector search + Cohere rerank': 'Rerank Results' is on, Limit = 20, and the reranker keeps Top N = 4.", ""),
 ("Run 'Upload the PO PDFs' and submit all 100 PDFs. This lab uses n8n's default chunking (about 1,000 characters), not one PO per chunk, so the difference shows.", DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Put Q08 into 'Test question' and click 'Execute workflow' on 'Test a question'. Compare the two result lists: where is PO-2026-00007 in each?",
  "Q08 Which supplier is purchase order PO-2026-00007 placed with?"),
 ("Repeat with Q09, Q11 and Q01 and tick HIT or MISS for each list. Questions that name a PO number are where the reranker helps most. (A Cohere trial key allows 10 rerank calls a minute: one question per run is fine.)",
  "Q09 · Q11 · Q01"),
 ("Open the reranked node's output and read the relevance scores the reranker gave each chunk.", ""),
 ("Write one sentence on the trade-off: when is a reranker worth its extra call?", "more accurate top results  vs  extra latency, an extra API call and its cost"),
 ],
 test="The workflow runs with your Cohere key, you have HIT/MISS results with and without reranking for 4 questions, and you can point to at least one PO-number question where reranking put the right PO on top.",
 ),
 dict(
 num=12, topic=5, bonus=True,
 title="Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking",
 objective="Rebuild the website chatbot with semantic chunking at ingestion and a Cohere reranker on its search tool, compare fixed-size and semantic chunks, and compare its answers on the portal with Lab 6's.",
 desc="Lab 11 measured reranking; now you ship it with semantic chunking. Semantic (structure-aware) chunking cuts where the meaning "
 "changes (the Recursive Character Text Splitter cuts at blank lines, then line ends, so at 2,000 characters each PO "
 "stays whole) instead of every N characters. This workflow is the Lab 6 website chatbot with one change: the "
 "'Search Quorvia POs' tool fetches 20 candidates that the Cohere reranker cuts to the best "
 "5; loading keeps Lab 6's section-break splitter. You publish it, load the 100 PDFs, point the portal at its new Chat Webhook, then try a fixed-size 300-character "
 "chunk to see what breaks.",
 build="An advanced website RAG chatbot: semantic chunks, top-20 search and Cohere reranking, answering on the Quorvia ERP Portal.",
 services="n8n Form Trigger, Default Data Loader + Recursive Character Text Splitter (section breaks), Simple Vector Store (Insert, Retrieve as Tool with Rerank Results), Reranker Cohere, Webhook, AI Agent, Simple Memory, Respond to Webhook",
 steps=[
 (IMPORT, WORKFLOW_FILES[12][0]),
 ("Select your OpenAI credential on every OpenAI node and your Cohere credential on 'Reranker Cohere'.", ""),
 ("Compare with Lab 6: 'Search Quorvia POs' now has Limit 20 + 'Rerank Results' on, with Cohere Top N 5. The splitter is Lab 6's (Recursive, 2000, no overlap): it cuts at section breaks, so each PO stays whole. That is the semantic cut here; embedding-based splitting is the advanced form.",
  "Lab 6: one PO per chunk, top 15  →  Lab 12: one PO per chunk, top 20 → Cohere rerank → best 5"),
 ("Publish the workflow. Open the Production URL of 'Upload the PO PDFs' in a new tab and submit all 100 PDFs.",
  "Use this workflow's own Production URL: each workflow has its own Simple Vector Store"),
 ("Copy the Production URL of 'Chat Webhook' (path quorvia-erp-chat-v2). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat-v2"),
 ("Ask the questions below and compare the answers with Lab 6. Open one execution and find the reranker's input (20 chunks) and output (5 chunks).",
  "What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?"),
 ("Fixed-size chunking: set the splitter's Chunk Size to 300, publish, upload the PDFs again and ask the same questions. Read the chunks the reranker kept: a PO cut into pieces loses its number or its total. Set it back to 2000.", ""),
 ("Write one sentence on what each improvement costs: bigger chunks to read, one rerank call per question.", ""),
 ],
 test="The portal answers through the Lab 12 webhook, the execution shows 20 candidates reranked to 5, and with 300-character chunks at least one answer loses its PO number or total.",
 ),
]
DOMAIN2 = DOMAIN2 + BONUS_RERANK
