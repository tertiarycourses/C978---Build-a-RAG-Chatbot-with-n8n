#!/usr/bin/env python3
"""Generate the importable n8n workflow files for every hands-on lab (C978 v3.1).

Each file is written into its lab folder, labs/lab-NN-<slug>/, next to the README.
Every AI Agent carries its system message (system instructions) and every workflow
carries a sticky note telling the learner how to run it. No credentials are stored:
after importing, the learner selects their own OpenAI / Gmail / Mistral / Google Sheets
credential on each node that shows a warning. The Firecrawl MCP node uses n8n Cloud's managed
connection (no key; the node exists on n8n Cloud only).

Node versions are pinned to versions that n8n Cloud and the current self-hosted
release (n8n 3.4.x) both accept. Tested on the local n8n Docker install with
build/test_n8n_workflows.py."""
import csv, json, os, sys, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_lab_readmes import ACTS, LABS, slug          # same folder names as the READMEs
from data_domain1 import SYSTEM_LAB1, FIRECRAWL_MCP, FORM_TITLE, FORM_FIELDS
from data_domain2 import (SYSTEM_PO, TOOL_DESC, TOP_K, CHUNK, WORKFLOW_FILES, PO_STORE_KEY, KB_STORE_KEY,
                          SYSTEM_ESCALATE, ESCALATE_TOOL, ESCALATE_TOOL_DESC, SYSTEM_PO_AGENT, SYSTEM_HELP,
                          HELP_TOOL_DESC, CATEGORIES, FALLBACK_REPLY, INVOICE_FIELDS, ESCALATE_FIELDS,
                          SYSTEM_APPROVAL, APP_FORM_TITLE, APP_FIELDS, APP_IMAGE_FIELD, DEPARTMENTS, DECISION_FIELDS)

LC = "@n8n/n8n-nodes-langchain."
B = "n8n-nodes-base."
MODEL = "gpt-4.1-mini"
EMBED = "text-embedding-3-small"
NS = uuid.UUID("6f0b6c2e-0c78-4a8e-9a3e-c978c978c978")


class WF:
    def __init__(self, name, lab):
        self.name, self.lab, self.nodes, self.conn = name, lab, [], {}

    def node(self, name, typ, ver, params, pos, **extra):
        n = dict(parameters=params, id=str(uuid.uuid5(NS, f"{self.name}/{name}")), name=name, type=typ,
                 typeVersion=ver, position=list(pos))
        n.update(extra)
        self.nodes.append(n)
        return name

    def link(self, src, dst, kind="main", out=0, inp=0):
        lst = self.conn.setdefault(src, {}).setdefault(kind, [])
        while len(lst) <= out:
            lst.append([])
        lst[out].append(dict(node=dst, type=kind, index=inp))

    def note(self, text, pos, w=420, h=300, color=7):
        self.node(f"Note {len(self.nodes)}", B + "stickyNote", 1, dict(content=text, width=w, height=h, color=color), pos)

    def json(self):
        return dict(name=self.name, nodes=self.nodes, connections=self.conn, pinData={},
                    settings=dict(executionOrder="v1"), active=False,
                    meta=dict(templateCredsSetupCompleted=False),
                    tags=[])


# ----------------------------------------------------------------- reusable node groups
# Design rule (user, 3 Dec 2026): NO Code nodes in a learner workflow. Every step is a built-in
# node a beginner can open and read: Form Trigger, Default Data Loader (reads the PDFs itself),
# text splitters, Edit Fields, If, Respond to Webhook, Gmail.

def form_upload(w, pos, title, name="Upload the PO PDFs", label="PO PDF files", accept=".pdf",
                desc="Select ALL 100 files in this lab's data/purchase-orders/ folder (click one file, then Ctrl+A / Cmd+A) and submit."):
    """Form Trigger: one submission carries all the uploaded files as one item."""
    return w.node(name, B + "formTrigger", 2.2, dict(
        formTitle=title, formDescription=desc,
        formFields=dict(values=[dict(fieldLabel=label, fieldType="file", multipleFiles=True,
                                     acceptFileTypes=accept, requiredField=True)]),
        options={}), pos, webhookId=str(uuid.uuid5(NS, f"{w.name}/{name}")))


def embeddings(w, name, pos):
    return w.node(name, LC + "embeddingsOpenAi", 1.2, dict(model=EMBED, options={}), pos)


def pdf_loader(w, name, pos, splitter=None, loader="pdfLoader"):
    """Default Data Loader reading every uploaded file (PDF, or text/Markdown with loader='textLoader').
    splitter=None -> n8n's built-in simple splitting."""
    p = dict(dataType="binary", binaryMode="allInputData", loader=loader,
             textSplittingMode="custom" if splitter else "simple", options={})
    ld = w.node(name, LC + "documentDefaultDataLoader", 1.1, p, pos)
    if splitter:
        w.link(splitter, ld, "ai_textSplitter")
    return ld


def recursive_splitter(w, name, pos, size, overlap):
    return w.node(name, LC + "textSplitterRecursiveCharacterTextSplitter", 1,
                  dict(chunkSize=size, chunkOverlap=overlap, options={}), pos)


# n8n embeds an insert in batches of `embeddingBatchSize` (default 200) and "Clear Store" /
# "Clear Namespace" runs before EVERY batch, so with 500+ chunks only the last batch would
# survive. One big batch per run keeps the whole upload (tested on n8n 3.4.2).
BIG_BATCH = 5000


def mem_store(w, name, mode, key, pos, **p):
    params = dict(mode=mode, memoryKey={"__rl": True, "value": key, "mode": "list", "cachedResultName": key})
    if mode == "insert":
        params["embeddingBatchSize"] = BIG_BATCH
    params.update(p)
    return w.node(name, LC + "vectorStoreInMemory", 1.3, params, pos)


def load_pos(w, key, x, y, title, chunk=CHUNK, store="Simple Vector Store (insert)", sfx="", form=None, loader="pdfLoader"):
    """Form -> Simple Vector Store (insert) <- Default Data Loader [+ Recursive splitter] <- Embeddings.
    v3.0: one whole PO per chunk (Recursive Character Text Splitter 2,000/0), measured best on 3 Dec 2026."""
    f = form or form_upload(w, (x, y), title)
    ins = mem_store(w, store, "insert", key, (x + 300, y), clearStore=True)
    sp = recursive_splitter(w, "Recursive Character Text Splitter" + sfx, (x + 520, y + 420), *chunk) if chunk else None
    ld = pdf_loader(w, "Default Data Loader" + sfx, (x + 440, y + 220), sp, loader)
    e = embeddings(w, "Embeddings OpenAI" + sfx, (x + 260, y + 220))
    w.link(f, ins); w.link(ld, ins, "ai_document"); w.link(e, ins, "ai_embedding")
    return ins


def chat_model(w, name, pos, temperature=0.2):
    return w.node(name, LC + "lmChatOpenAi", 1.2, dict(
        model={"__rl": True, "value": MODEL, "mode": "list", "cachedResultName": MODEL},
        options=dict(temperature=temperature)), pos)


def chat_agent(w, x, y, system, temperature=0.2):
    """Chat Trigger -> AI Agent (+ OpenAI model + Simple Memory). Returns the agent's name."""
    t = w.node("When chat message received", LC + "chatTrigger", 1.3, dict(options={}), (x, y),
               webhookId=str(uuid.uuid5(NS, f"{w.name}/chat")))
    a = w.node("AI Agent", LC + "agent", 2.2, dict(options=dict(systemMessage=system)), (x + 260, y))
    m = chat_model(w, "OpenAI Chat Model", (x + 160, y + 220), temperature)
    mm = w.node("Simple Memory", LC + "memoryBufferWindow", 1.3, dict(contextWindowLength=8), (x + 340, y + 220))
    w.link(t, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    return a


def search_tool(w, key, pos, name="Search Quorvia POs", desc=TOOL_DESC, sfx=" (search)"):
    """The agent's vector-store search tool: the closest TOP_K chunks (v3.0: top 15, one PO per chunk)."""
    t = mem_store(w, name, "retrieve-as-tool", key, pos, toolDescription=desc, topK=TOP_K, includeDocumentMetadata=False)
    e = embeddings(w, "Embeddings OpenAI" + sfx, (pos[0], pos[1] + 220))
    w.link(e, t, "ai_embedding")
    return t


def webhook(w, name, path, pos):
    return w.node(name, B + "webhook", 2.1, dict(httpMethod="POST", path=path, responseMode="responseNode",
                                                  options=dict(allowedOrigins="*")), pos,
                  webhookId=str(uuid.uuid5(NS, f"{w.name}/{path}")))


def respond(w, name, body_expr, pos):
    return w.node(name, B + "respondToWebhook", 1.5, dict(respondWith="json", responseBody=body_expr, options={}), pos)


REPLY = "={{ { reply: $json.output } }}"
MSG = "={{ $('Chat Webhook').item.json.body.message }}"
SESSION = "={{ $('Chat Webhook').item.json.body.sessionId }}"


def web_memory(w, pos, name="Website Chat Memory"):
    """Simple Memory keyed on the website's sessionId: a Webhook has no chat trigger (check_n8n_labs rule 9)."""
    return w.node(name, LC + "memoryBufferWindow", 1.3,
                  dict(sessionIdType="customKey", sessionKey=SESSION, contextWindowLength=8), pos)


def website_agent(w, x, y, path, system, temperature=0.2):
    """Chat Webhook -> AI Agent (+ model, per-visitor memory) -> Respond to Webhook { reply }."""
    h = webhook(w, "Chat Webhook", path, (x, y))
    a = w.node("AI Agent", LC + "agent", 2.2, dict(promptType="define", text=MSG,
                                                 options=dict(systemMessage=system)), (x + 260, y))
    m = chat_model(w, "OpenAI Chat Model", (x + 160, y + 220), temperature)
    mm = web_memory(w, (x + 340, y + 220))
    w.link(h, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    return a


# ----------------------------------------------------------------- the lab workflows
def agent_tools(w, x, y):
    """Calculator, Date & Time and the Firecrawl MCP server (v3.0, user request 3 Dec 2026: 'add firecrawl MCP to the
    ai agent'). The MCP node uses n8n Cloud's managed Firecrawl connection: no API key, Cloud only."""
    c = w.node("Calculator", LC + "toolCalculator", 1, {}, (x, y))
    d = w.node("Date & Time", B + "dateTimeTool", 2, dict(
        toolDescription="Get today's date and the current time in Singapore. Use it for any question that depends on today's date.",
        operation="getCurrentDate", includeTime=True, outputFieldName="currentDate",
        options=dict(timezone="Asia/Singapore")), (x + 160, y))
    f = w.node(FIRECRAWL_MCP, "@n8n/mcp-registry.n8nConnectFirecrawl", 1.1, dict(options={}), (x + 320, y),
               credentials={"n8nConnectFirecrawlMcpAiGatewayApi": {"id": None, "name": "", "__aiGatewayManaged": True}})
    return c, d, f


def lab01():
    """Form -> Gmail (the trainer's 'My workflow', 3 Dec 2026, with the personal address replaced by <YOUR EMAIL>)."""
    w = WF("Quorvia – Lab 1 enquiry form to email", 1)
    f = w.node("Enquiry Form", B + "formTrigger", 2.2, dict(
        formTitle=FORM_TITLE, formDescription="Send us your enquiry and we will reply within one working day.",
        formFields=dict(values=[dict(fieldLabel=l, fieldType=t, requiredField=(l != "Phone"))
                                for l, t in FORM_FIELDS]),
        options=dict(respondWithOptions=dict(values=dict(formSubmittedText="Thank you! We have received your enquiry.")))),
        (0, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/form")))
    g = w.node("Send the enquiry by email", B + "gmail", 2.1, dict(
        sendTo="<YOUR EMAIL>", subject="=New enquiry from {{ $json.Name }}", emailType="text",
        message="=New enquiry from the Quorvia enquiry form\n\nName: {{ $json.Name }}\nEmail: {{ $json.Email }}\n"
                "Phone: {{ $json.Phone }}\n\nMessage:\n{{ $json.Message }}",
        options=dict(appendAttribution=False)), (260, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/gmail")))
    w.link(f, g)
    w.note("## Lab 1 — a form that emails you\n**Enquiry Form** (Form Trigger) → **Send the enquiry by email** (Gmail).\n"
           "1. On the Gmail node: create your **Gmail** credential (Sign in with Google) and replace `<YOUR EMAIL>` with your address.\n"
           "2. **Execute workflow**, fill in the test form, check your inbox.\n"
           "3. **Publish**, copy the form's **Production URL**, and ask ChatGPT for a QR code poster of it. Scan it with your phone.",
           (-60, -330), 720, 280)
    return w


def lab02():
    w = WF("Quorvia ERP – Lab 2 my first AI agent (Firecrawl MCP)", 2)
    a = chat_agent(w, 0, 0, SYSTEM_LAB1, temperature=0.3)
    for n in agent_tools(w, 480, 220): w.link(n, a, "ai_tool")
    w.note("## Lab 2 — the four parts of an AI agent\n**Model** = OpenAI Chat Model (Options → Sampling Temperature 0.3) · **Memory** = Simple Memory · "
           "**Tools** = Calculator, Date & Time, **Firecrawl MCP** · **Instructions** = AI Agent → Options → System Message.\n"
           "1. Create your **OpenAI** credential on the model. Firecrawl MCP uses n8n's managed connection (no key).\n"
           "2. **Open chat** and ask: *Who must approve a S$12,000 purchase?* · *What is S$12,000 plus 9% GST?* · *What is today's date?* · *What is the latest news about n8n?*\n"
           "3. Open the agent's log: which tool did it call for each question?",
           (-60, -300), 980, 240)
    return w


def lab03():
    w = WF("Quorvia ERP – Lab 3 website chatbot through a webhook", 3)
    a = website_agent(w, 0, 0, "quorvia-erp-assistant", SYSTEM_LAB1, temperature=0.3)
    for n in agent_tools(w, 480, 220): w.link(n, a, "ai_tool")
    r = respond(w, "Respond to Webhook", REPLY, (700, 0))
    w.link(a, r)
    w.note("## Lab 3 — the agent behind the website chatbot\n**Chat Webhook** (POST, Allowed Origins *) receives `{ message, sessionId }` from the portal's chat; "
           "**AI Agent** = the Lab 2 agent (memory keyed on the sessionId); **Respond to Webhook** sends back `{ reply }`.\n"
           "1. Select your **OpenAI** credential. **Publish**.\n"
           "2. Copy the **Production URL** of Chat Webhook (…/webhook/quorvia-erp-assistant) into the portal's ⚙ **Setup** → Chat Webhook URL → Save → Test.\n"
           "3. Ask the ten edge-case prompts in mock-data/edge-case-prompts.csv and mark each answer RIGHT or WRONG.",
           (-60, -290), 980, 230)
    return w


def side_by_side(w, dx=900):
    """Put the second section (its 'Step 2' note at y >= 400 and every node at y >= 600) to the RIGHT of the
    load-the-POs section, top-aligned with the Step 1 note, so a 16:9 canvas shows both at a readable zoom."""
    note = lambda n: n["type"] == B + "stickyNote"
    second = [n for n in w.nodes if (note(n) and n["position"][1] >= 400) or (not note(n) and n["position"][1] >= 600)]
    first_note_y = min(n["position"][1] for n in w.nodes if note(n))
    top = min(n["position"][1] for n in second if note(n))
    for n in second:
        n["position"] = [n["position"][0] + dx, n["position"][1] + first_note_y - top]
    return w


def lab05():
    w = WF("Quorvia ERP Help Assistant – Lab 5 RAG chatbot (built-in vector store)", 5)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 5 – Load the Quorvia purchase orders")
    a = chat_agent(w, 0, 700, SYSTEM_PO)
    t = search_tool(w, PO_STORE_KEY, (560, 920))
    w.link(t, a, "ai_tool")
    w.note("## Step 1 — load the POs\nSelect your **OpenAI** credential on every OpenAI node. Open **Upload the PO PDFs** → *Execute step* → submit all 100 PDFs.\n"
           "**Recursive Character Text Splitter** (2000 / 0) keeps each PO whole: about 100 chunks.",
           (-60, -280), 560, 240)
    w.note("## Step 2 — chat\n**Open chat** and try:\n- *Who approved the PO for the freight forwarding of finished goods to Ho Chi Minh City?*\n- *And what is its total including GST?* (memory)\n- *How many days of annual leave do I get?* (must say it can't find it)",
           (-60, 420), 620, 250, color=5)
    side_by_side(w)
    return w


def lab06():
    w = WF("Quorvia ERP Help Assistant – Lab 6 RAG chatbot on the ERP portal (webhook)", 6)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 6 – Load the Quorvia purchase orders")
    a = website_agent(w, 0, 700, "quorvia-erp-chat", SYSTEM_PO)
    t = search_tool(w, PO_STORE_KEY, (560, 920))
    r = respond(w, "Respond to Chat", REPLY, (600, 700))
    w.link(t, a, "ai_tool"); w.link(a, r)
    w.note("## Step 1 — publish, then load the POs\nSelect your **OpenAI** credential on every OpenAI node. **Publish**, open **Upload the PO PDFs** → copy its **Production URL** → open it in a new tab → submit all 100 PDFs.",
           (-60, -280), 600, 230)
    w.note("## Step 2 — connect the portal\nCopy the **Production URL** of **Chat Webhook** (…/webhook/quorvia-erp-chat) into the portal's ⚙ **Setup** → Save → Test. Then click **Ask** on a PO row.\nThe portal sends `{ message, sessionId }`; **Respond to Chat** sends back `{ reply }`.",
           (-60, 420), 700, 240, color=5)
    side_by_side(w)
    return w


def lab07():
    """Human in the loop (user request, 3 Dec 2026): what the RAG chatbot can't answer -> ask name + email ->
    a Gmail tool escalates the message, name and email to a person."""
    w = WF("Quorvia ERP Help Assistant – Lab 7 human in the loop: escalate to a person", 7)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 7 – Load the Quorvia purchase orders")
    a = website_agent(w, 0, 700, "quorvia-erp-helpdesk", SYSTEM_ESCALATE)
    t = search_tool(w, PO_STORE_KEY, (560, 920))
    ai = {k: "{{ $fromAI('" + k + "', '" + d + "', 'string') }}" for k, d in ESCALATE_FIELDS}
    g = w.node(ESCALATE_TOOL, B + "gmailTool", 2.1, dict(
        descriptionType="manual", toolDescription=ESCALATE_TOOL_DESC,
        sendTo="={{ $('Chat Webhook').item.json.body.escalationEmail }}",
        subject="=Quorvia ERP Help: a request for the team from " + ai["customer_name"],
        emailType="text",
        message="=The Quorvia ERP Help Assistant could not answer this request. Please reply to the person: "
                "Reply goes to their email address.\n\n"
                "Name: " + ai["customer_name"] + "\n"
                "Email: " + ai["customer_email"] + "\n\n"
                "Request: " + ai["request"] + "\n\n"
                "Summary of the conversation:\n" + ai["conversation_summary"],
        options=dict(appendAttribution=False, replyTo="=" + ai["customer_email"])), (900, 920))
    r = respond(w, "Respond to Chat", REPLY, (600, 700))
    w.link(t, a, "ai_tool"); w.link(g, a, "ai_tool"); w.link(a, r)
    w.note("## Step 1 — credentials, publish, load the POs\nSelect **OpenAI** on every OpenAI node and **Gmail** on **Escalate to a human**. **Publish**, open the Production URL of **Upload the PO PDFs** and submit all 100 PDFs.",
           (-60, -280), 600, 230)
    w.note("## Step 2 — a human in the loop\nThe agent answers from the POs. When it **can't**, it asks for the person's **name and email**, then calls **Escalate to a human** (Gmail tool): the email holds the name, email, **request** and a **summary of the chat**; Reply goes to the person.\n"
           "Portal ⚙ Setup: Chat Webhook URL = …/webhook/quorvia-erp-helpdesk, **Escalation email** = yours.\n"
           "Try: *Who approved PO-2026-00047?* → *Please change its delivery date to 30 June 2026.* → your name and email.",
           (-60, 420), 860, 270, color=5)
    side_by_side(w)
    return w


def form_field(label, typ, options=None):
    """One Form Trigger / Wait-form field. A file field gets no fieldName: in Form Trigger 2.2 the binary property is the
    LABEL with non-word characters replaced by _ (check_n8n_labs rule 12), so the label is the name later nodes use."""
    f = dict(fieldLabel=label, fieldType=typ, requiredField=typ != "textarea" or label == "Reason")
    if typ == "dropdown":
        f["fieldOptions"] = dict(values=[dict(option=o) for o in options])
    if typ == "file":
        f.update(multipleFiles=False, acceptFileTypes=".png,.jpg,.jpeg")
    if typ == "textarea" and label != "Reason":
        f["requiredField"] = False
    return f


APP = "$('Submit a PO application').first().json"


def lab08():
    """Human in the loop 2 (user request, 4 Dec 2026): a PO application with a quotation image -> an AI agent reads the
    image and checks the approval matrix -> the manager gets the image + an Approve/Decline form (Wait node) -> If ->
    the requester gets the decision. Gmail's own 'Send and Wait' cannot attach an image, so a Gmail Send carries the image
    and a Wait node (On Form Submitted) holds the decision."""
    w = WF("Quorvia Purchasing – Lab 8 human in the loop: PO approval with a quotation image", 8)
    f = w.node("Submit a PO application", B + "formTrigger", 2.2, dict(
        formTitle=APP_FORM_TITLE,
        formDescription="Apply for a purchase order. Upload a photo or screenshot of the supplier's quotation; your manager decides.",
        formFields=dict(values=[form_field(l, t, DEPARTMENTS if t == "dropdown" else None) for l, t in APP_FIELDS]),
        options=dict(respondWithOptions=dict(values=dict(
            formSubmittedText="Thank you. Your application has gone to your manager; you will get an email with the decision.")))),
        (0, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/form")))
    a = w.node("Check the application", LC + "agent", 2.2, dict(promptType="define", text=(
        "=PO application\nRequester: {{ $json['Your name'] }} ({{ $json['Your email'] }})\nDepartment: {{ $json.Department }}\n"
        "Item: {{ $json.Item }}\nSupplier: {{ $json.Supplier }}\nAmount before GST (S$): {{ $json['Amount before GST (S$)'] }}\n"
        "Reason: {{ $json.Reason }}\n\nThe supplier's quotation is the attached image."),
        options=dict(systemMessage=SYSTEM_APPROVAL, passthroughBinaryImages=True)), (260, 160))
    m = chat_model(w, "OpenAI Chat Model", (240, 380), 0)
    mg = w.node("Merge", B + "merge", 3.2, dict(mode="combine", combineBy="combineByPosition", options={}), (600, 0))
    btn = ("<p><a href=\"{{ $execution.resumeFormUrl }}\" style=\"background:#C8643B;color:#ffffff;padding:10px 18px;"
           "border-radius:6px;text-decoration:none;font-weight:bold\">Approve or decline</a></p>")
    em = w.node("Email the manager", B + "gmail", 2.1, dict(
        sendTo="<YOUR EMAIL>",
        subject="=PO application: {{ $json.Item }} – S${{ $json['Amount before GST (S$)'] }} from {{ $json['Your name'] }}",
        emailType="html",
        message=("=<p>A purchase-order application needs your decision.</p>"
                 "<p><b>Requester:</b> {{ $json['Your name'] }} ({{ $json['Your email'] }}), {{ $json.Department }}<br>"
                 "<b>Item:</b> {{ $json.Item }}<br><b>Supplier:</b> {{ $json.Supplier }}<br>"
                 "<b>Amount before GST:</b> S${{ $json['Amount before GST (S$)'] }}<br><b>Reason:</b> {{ $json.Reason }}</p>"
                 "<p><b>AI check</b> (the quotation image is attached):<br>{{ $json.output.replace(/\\n/g, '<br>') }}</p>" + btn),
        options=dict(appendAttribution=False, attachmentsUi=dict(attachmentsBinary=[dict(property=APP_IMAGE_FIELD)]))),
        (840, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/email")))
    wt = w.node("Wait for the decision", B + "wait", 1.1, dict(
        resume="form", formTitle="Quorvia – PO approval",
        formDescription="Approve or decline this purchase-order application. Your comment is sent to the requester.",
        formFields=dict(values=[form_field(l, t, o) for l, t, o in DECISION_FIELDS]),
        options=dict(respondWithOptions=dict(values=dict(
            formSubmittedText="Thank you. Your decision has been emailed to the requester.")))),
        (1080, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/wait")))
    i = w.node("Approved?", B + "if", 2.2, dict(conditions=dict(
        options=dict(caseSensitive=True, leftValue="", typeValidation="strict", version=2),
        conditions=[dict(id=str(uuid.uuid5(NS, f"{w.name}/if")), leftValue="={{ $json.Decision }}", rightValue="Approve",
                         operator=dict(type="string", operation="equals"))], combinator="and"), options={}), (1320, 0))
    def tell(name, word, pos):
        return w.node(name, B + "gmail", 2.1, dict(
            sendTo="={{ " + APP + "['Your email'] }}",
            subject="=Your PO application was " + word + ": {{ " + APP + ".Item }}",
            emailType="text",
            message=("=Dear {{ " + APP + "['Your name'] }},\n\nYour purchase-order application for {{ " + APP + ".Item }} "
                     "(S${{ " + APP + "['Amount before GST (S$)'] }} before GST) was " + word + " by your manager.\n\n"
                     "Comment: {{ $('Wait for the decision').first().json['Comment for the requester'] || 'none' }}\n\nQuorvia Purchasing"),
            options=dict(appendAttribution=False)), pos, webhookId=str(uuid.uuid5(NS, f"{w.name}/{name}")))
    y = tell("Tell the requester: approved", "APPROVED", (1560, -120))
    n = tell("Tell the requester: declined", "DECLINED", (1560, 120))
    w.link(f, a); w.link(f, mg); w.link(a, mg, inp=1); w.link(m, a, "ai_languageModel")
    w.link(mg, em); w.link(em, wt); w.link(wt, i); w.link(i, y, out=0); w.link(i, n, out=1)
    w.note("## Lab 8 — a manager approves a PO from its quotation image\n"
           "1. Credentials: **OpenAI** on the model, **Gmail** on the three Gmail nodes. In **Email the manager** put **your** email in *To*.\n"
           "2. **Publish**, open the form's **Production URL**, submit an application from data/po-applications/ with its quotation image.\n"
           "3. The run **waits** at *Wait for the decision*. In the manager email click **Approve or decline**; the requester gets the decision.",
           (-60, -230), 1100, 175)
    w.note("The agent **sees the image** (Options → Automatically Passthrough Binary Images). **Merge** joins its check with the form item, which still carries the image, so **Email the manager** can attach it.",
           (-60, 545), 900, 100, color=5)
    return w


def lab09():
    """Multi-agent system on the portal: Text Classifier -> PO Agent (PO RAG) | ERP Help Agent (knowledge-pack RAG) | fallback."""
    w = WF("Quorvia ERP Help Assistant – Lab 9 multi-agent router on the ERP portal", 9)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 9 – Load the Quorvia purchase orders", store="PO store (insert)")
    kf = form_upload(w, (0, 700), "Lab 9 – Load the Quorvia ERP knowledge pack", name="Upload the ERP knowledge pack",
                     label="Knowledge pack files", accept=".md,.txt",
                     desc="Select the three Markdown files in this lab's data/knowledge-pack/ folder and submit.")
    load_pos(w, KB_STORE_KEY, 0, 700, None, store="ERP knowledge store (insert)", sfx=" (knowledge)", form=kf, loader="textLoader")
    # the router (right-hand side)
    X, Y = 1100, -100
    h = webhook(w, "Chat Webhook", "quorvia-erp-agents", (X, Y + 420))
    c = w.node("Route the question", LC + "textClassifier", 1.1, dict(
        inputText=MSG,
        categories=dict(categories=[dict(category=k, description=d) for k, d in CATEGORIES]),
        options=dict(fallback="other")), (X + 240, Y + 420))
    m = chat_model(w, "OpenAI Chat Model", (X + 260, Y + 720), 0)
    mem = web_memory(w, (X + 460, Y + 860), "Simple Memory")
    po = w.node("PO Agent", LC + "agent", 2.2, dict(promptType="define", text=MSG, options=dict(systemMessage=SYSTEM_PO_AGENT)), (X + 640, Y))
    hp = w.node("ERP Help Agent", LC + "agent", 2.2, dict(promptType="define", text=MSG, options=dict(systemMessage=SYSTEM_HELP)), (X + 640, Y + 420))
    fb = w.node("Fallback reply", B + "set", 3.4, dict(assignments=dict(assignments=[
        dict(id=str(uuid.uuid5(NS, f"{w.name}/fb")), name="output", value=FALLBACK_REPLY, type="string")]), options={}), (X + 640, Y + 900))
    w.link(h, c); w.link(c, po, out=0); w.link(c, hp, out=1); w.link(c, fb, out=2)
    for ag in (c, po, hp): w.link(m, ag, "ai_languageModel")
    for ag in (po, hp): w.link(mem, ag, "ai_memory")
    w.link(search_tool(w, PO_STORE_KEY, (X + 1080, Y + 180)), po, "ai_tool")
    w.link(search_tool(w, KB_STORE_KEY, (X + 1080, Y + 600), name="Search ERP knowledge", desc=HELP_TOOL_DESC,
                       sfx=" (knowledge search)"), hp, "ai_tool")
    for i, (src, nm) in enumerate(((po, "Respond: PO Agent"), (hp, "Respond: ERP Help Agent"), (fb, "Respond: fallback"))):
        w.link(src, respond(w, nm, REPLY, (X + 1420, Y + (0, 420, 900)[i])))
    w.note("## Step 1 — publish, then load BOTH knowledge bases\nSelect **OpenAI** on every OpenAI node. **Publish**. Open the Production URL of **Upload the PO PDFs** (100 PDFs), then of **Upload the ERP knowledge pack** (3 .md files).",
           (-60, -300), 700, 240)
    w.note("## Step 2 — the router and the specialists\n**Route the question** (Text Classifier) picks a branch from the category descriptions: **PO Agent** (searches the POs), **ERP Help Agent** (searches the knowledge pack) or **Fallback reply**. Every branch has its own Respond node.\n"
           "Portal ⚙ Setup: Chat Webhook URL = …/webhook/quorvia-erp-agents.",
           (X - 60, Y - 320), 1660, 240, color=5)
    return w


def lab10():
    """Invoice OCR (adapted from the trainer's 'Invoice PDF – OCR, Classify & Log to Google Sheets', 3 Dec 2026;
    credentials and the trainer's sheet removed)."""
    w = WF("Quorvia Finance – Lab 10 invoice OCR to Google Sheets", 10)
    f = w.node("Upload an invoice PDF", B + "formTrigger", 2.2, dict(
        formTitle="Quorvia Finance – Log an invoice",
        formDescription="Upload one invoice PDF (from this lab's data/invoices/) to scan it and log it to the invoice sheet.",
        formFields=dict(values=[dict(fieldLabel="Invoice", fieldType="file", multipleFiles=False,
                                     acceptFileTypes=".pdf", requiredField=True)]),
        options=dict(respondWithOptions=dict(values=dict(formSubmittedText="Thanks! The invoice is being scanned and logged.")))),
        (0, 0), webhookId=str(uuid.uuid5(NS, f"{w.name}/form")))
    o = w.node("OCR scan the invoice", B + "mistralAi", 1, dict(binaryProperty="Invoice", options={}), (240, 0))
    x = w.node("Extract and classify the invoice", LC + "informationExtractor", 1.2, dict(
        text="=Today's date is {{ $now.toFormat('yyyy-MM-dd') }}.\n\nInvoice text (from OCR):\n{{ $json.extractedText }}",
        attributes=dict(attributes=[dict(name=n, type=t, description=d, required=True) for n, t, d in INVOICE_FIELDS]),
        options={}), (480, 0))
    m = chat_model(w, "OpenAI Chat Model", (480, 220), 0)
    cols = [n for n, _t, _d in INVOICE_FIELDS]
    sh = w.node("Add a row to the sheet", B + "googleSheets", 4.5, dict(
        operation="append",
        documentId={"__rl": True, "value": "", "mode": "list", "cachedResultName": "Quorvia invoices"},
        sheetName={"__rl": True, "value": "gid=0", "mode": "list", "cachedResultName": "Sheet1"},
        columns=dict(mappingMode="defineBelow",
                     value={c: "={{ $json.output." + c + " }}" for c in cols},
                     matchingColumns=[],
                     schema=[dict(id=c, displayName=c, required=False, defaultMatch=False, display=True,
                                  type="number" if c == "price" else "string", canBeUsedToMatch=True) for c in cols]),
        options={}), (820, 0))
    w.link(f, o); w.link(o, x); w.link(m, x, "ai_languageModel"); w.link(x, sh)
    w.note("## Lab 10 — read invoices with OCR\n**Upload an invoice PDF** (form) → **OCR scan the invoice** (Mistral AI) → **Extract and classify the invoice** (Information Extractor) → **Add a row to the sheet** (Google Sheets).\n"
           "1. Credentials: **Mistral AI** (API key), **OpenAI**, **Google Sheets** (Sign in with Google). On the sheet node choose your *Quorvia invoices* sheet.\n"
           "2. *Execute step* on the form, upload one invoice from data/invoices/, then check each node's output and the new row.",
           (-60, -320), 1000, 270)
    return w


def test_question(w, x, y, qid="Q08"):
    """Manual Trigger -> Edit Fields 'Test question' (the learner types a question and re-runs)."""
    t = w.node("Test a question", B + "manualTrigger", 1, {}, (x, y))
    q = w.node("Test question", B + "set", 3.4, dict(assignments=dict(assignments=[
        dict(id=str(uuid.uuid5(NS, f"{w.name}/q")), name="question", value=EVAL_Q[qid], type="string")]), options={}),
        (x + 220, y))
    w.link(t, q)
    return q


EVAL_Q = {r["id"]: r["question"] for r in csv.DictReader(open(os.path.join(HERE, "..", "labs", "quorvia-po-dataset",
          "eval_questions.csv"), encoding="utf-8"))}


def lab11():
    """Bonus (v2.3 Lab 6, moved by the user 3 Dec 2026): top 4 with and without the Cohere reranker, n8n's default chunks."""
    w = WF("Quorvia ERP – Lab 11 (bonus) reranking with Cohere", 11)
    load_pos(w, "quorvia_po_default_chunks", 0, 0, "Lab 11 – Load the Quorvia purchase orders", chunk=None)
    q = test_question(w, 1000, 0, "Q08")
    g1 = mem_store(w, "Top 4: vector search only", "load", "quorvia_po_default_chunks", (1480, -100), prompt="={{ $json.question }}", topK=4)
    g2 = mem_store(w, "Top 4: vector search + Cohere rerank", "load", "quorvia_po_default_chunks", (1480, 300),
                   prompt="={{ $json.question }}", topK=20, useReranker=True)
    rr = w.node("Reranker Cohere", LC + "rerankerCohere", 1, dict(modelName="rerank-v3.5", topN=4), (1680, 520))
    w.link(q, g1); w.link(q, g2); w.link(rr, g2, "ai_reranker")
    w.link(embeddings(w, "Query embeddings 1", (1480, 120)), g1, "ai_embedding")
    w.link(embeddings(w, "Query embeddings 2", (1480, 520)), g2, "ai_embedding")
    w.note("## Step 1 — load the POs\nSelect your **OpenAI** credential on every Embeddings node and your **Cohere** credential on **Reranker Cohere**. Run **Upload the PO PDFs** with all 100 PDFs (n8n's default ~1,000-character chunks).",
           (-60, -300), 600, 250)
    w.note("## Step 2 — with and without the reranker\nPut a question in **Test question** and **Execute workflow** on *Test a question*.\n1 · plain vector search returns its top 4.\n2 · vector search fetches 20, **Cohere** reads each with the question and keeps the best 4.\nCompare the two lists: PO-number questions (Q08–Q12) gain most.",
           (940, -380), 620, 300, color=5)
    return w


def lab12():
    """Bonus (v2.3 Lab 7, moved by the user 3 Dec 2026): the website chatbot with semantic chunks + top 20 -> Cohere best 5."""
    w = WF("Quorvia ERP Help Assistant – Lab 12 (bonus) website chatbot with semantic chunking + reranking", 12)
    load_pos(w, "quorvia_po_v2", 0, 0, "Lab 12 – Load the POs with semantic chunking")
    a = website_agent(w, 0, 800, "quorvia-erp-chat-v2", SYSTEM_PO)
    t = mem_store(w, "Search Quorvia POs", "retrieve-as-tool", "quorvia_po_v2", (560, 1020), toolDescription=TOOL_DESC,
                  topK=20, useReranker=True, includeDocumentMetadata=False)
    w.link(embeddings(w, "Embeddings OpenAI (search)", (560, 1240)), t, "ai_embedding")
    w.link(w.node("Reranker Cohere", LC + "rerankerCohere", 1, dict(modelName="rerank-v3.5", topN=5), (760, 1240)), t, "ai_reranker")
    r = respond(w, "Respond to Chat", REPLY, (600, 800))
    w.link(t, a, "ai_tool"); w.link(a, r)
    w.note("## Step 1 — publish, then load the POs\nSelect **OpenAI** on every OpenAI node and **Cohere** on **Reranker Cohere**. **Publish**, open the Production URL of **Upload the PO PDFs**, submit all 100 PDFs.\nThe splitter cuts at section breaks, 2000 characters: one PO per chunk.",
           (-60, -300), 620, 260)
    w.note("## Step 2 — point the portal here\nCopy the **Production URL** of **Chat Webhook** (…/webhook/quorvia-erp-chat-v2) into the portal's ⚙ Setup.\n**Search Quorvia POs** fetches 20 chunks; **Reranker Cohere** keeps the best 5. Then try Chunk Size 300 and compare.",
           (-60, 520), 700, 240, color=5)
    side_by_side(w)
    return w


BUILDERS = {1: [lab01], 2: [lab02], 3: [lab03], 5: [lab05], 6: [lab06], 7: [lab07], 8: [lab08], 9: [lab09], 10: [lab10],
            11: [lab11], 12: [lab12]}


def folder(num):
    a = next(a for a in ACTS if a["num"] == num)
    return os.path.join(LABS, f"lab-{num:02d}-{slug(a['title'])}")


def build_all():
    out = {}
    for num, fns in BUILDERS.items():
        names = WORKFLOW_FILES[num]
        for fn, fname in zip(fns, names):
            w = fn()
            path = os.path.join(folder(num), fname)
            from syncfs import write_if_changed
            write_if_changed(path, json.dumps(w.json(), indent=2, ensure_ascii=False))
            agents = [n for n in w.nodes if n["type"] in (LC + "agent", LC + "agentTool")]
            assert not [n for n in w.nodes if n["type"] in (B + "code", B + "httpRequest")], f"{fname}: Code/HTTP node in a learner workflow"
            assert all(n["parameters"]["options"].get("systemMessage") for n in agents), f"{fname}: agent without system message"
            names = [n["name"] for n in w.nodes]
            assert len(names) == len(set(names)), f"{fname}: duplicate node names"
            for src, kinds in w.conn.items():
                assert src in names, f"{fname}: link from missing node {src}"
                for outs in kinds.values():
                    for o in outs:
                        for c in o:
                            assert c["node"] in names, f"{fname}: link to missing node {c['node']}"
            print("Saved", os.path.relpath(path, os.path.dirname(LABS)), f"({len(w.nodes)} nodes, {len(agents)} agent)")
            out[num] = path
    return out


if __name__ == "__main__":
    build_all()
