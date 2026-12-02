#!/usr/bin/env python3
"""Generate the importable n8n workflow files for every hands-on lab (C978 v2.x).

Each file is written into its lab folder, labs/lab-NN-<slug>/, next to the README.
Every AI Agent carries its system message (system instructions) and every workflow
carries a sticky note telling the learner how to run it. No credentials are stored:
after importing, the learner selects their own OpenAI / Cohere / Pinecone credential
on each node that shows a warning.

Node versions are pinned to versions that n8n Cloud and the current self-hosted
release (n8n 3.4.x) both accept. Tested on the local n8n Docker install with
build/test_n8n_workflows.py."""
import csv, json, os, sys, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_lab_readmes import ACTS, LABS, slug          # same folder names as the READMEs
from data_domain1 import SYSTEM_LAB1, FIRECRAWL_URL
from data_domain2 import SYSTEM_PO, SYSTEM_ORCH, SYSTEM_RESEARCH, SYSTEM_DRAFT, WORKFLOW_FILES, PO_STORE_KEY, PINECONE_INDEX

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

def form_upload(w, pos, title):
    """Form Trigger: one submission carries all 100 PDFs as one item."""
    return w.node("Upload the PO PDFs", B + "formTrigger", 2.2, dict(
        formTitle=title,
        formDescription="Select ALL 100 files in labs/quorvia-po-dataset/pdf (click one file, then Ctrl+A / Cmd+A) and submit.",
        formFields=dict(values=[dict(fieldLabel="PO PDF files", fieldType="file", multipleFiles=True,
                                     acceptFileTypes=".pdf", requiredField=True)]),
        options={}), pos, webhookId=str(uuid.uuid5(NS, f"{w.name}/form")))


def embeddings(w, name, pos):
    return w.node(name, LC + "embeddingsOpenAi", 1.2, dict(model=EMBED, options={}), pos)


def pdf_loader(w, name, pos, splitter=None):
    """Default Data Loader reading every uploaded PDF. splitter=None -> n8n's built-in simple splitting."""
    p = dict(dataType="binary", binaryMode="allInputData", loader="pdfLoader",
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


def pinecone(w, name, mode, pos, **p):
    params = dict(mode=mode, pineconeIndex={"__rl": True, "value": PINECONE_INDEX, "mode": "list",
                                            "cachedResultName": PINECONE_INDEX})
    if mode == "insert":
        params["embeddingBatchSize"] = BIG_BATCH
    params.update(p)
    return w.node(name, LC + "vectorStorePinecone", 1.3, params, pos)


def load_pos(w, key, x, y, title, chunk=None, store="Simple Vector Store (insert)"):
    """Form -> Simple Vector Store (insert) <- Default Data Loader (PDF) [+ splitter] <- Embeddings."""
    f = form_upload(w, (x, y), title)
    ins = mem_store(w, store, "insert", key, (x + 300, y), clearStore=True)
    sp = recursive_splitter(w, "Recursive Character Text Splitter", (x + 520, y + 420), *chunk) if chunk else None
    ld = pdf_loader(w, "Default Data Loader", (x + 440, y + 220), sp)
    e = embeddings(w, "Embeddings OpenAI", (x + 260, y + 220))
    w.link(f, ins); w.link(ld, ins, "ai_document"); w.link(e, ins, "ai_embedding")
    return ins


def chat_model(w, name, pos, temperature=0.2):
    return w.node(name, LC + "lmChatOpenAi", 1.2, dict(
        model={"__rl": True, "value": MODEL, "mode": "list", "cachedResultName": MODEL},
        options=dict(temperature=temperature)), pos)


def chat_agent(w, x, y, system):
    """Chat Trigger -> AI Agent (+ OpenAI model + Simple Memory). Returns the agent's name."""
    t = w.node("When chat message received", LC + "chatTrigger", 1.3, dict(options={}), (x, y),
               webhookId=str(uuid.uuid5(NS, f"{w.name}/chat")))
    a = w.node("AI Agent", LC + "agent", 2.2, dict(options=dict(systemMessage=system)), (x + 260, y))
    m = chat_model(w, "OpenAI Chat Model", (x + 160, y + 220))
    mm = w.node("Simple Memory", LC + "memoryBufferWindow", 1.3, dict(contextWindowLength=8), (x + 340, y + 220))
    w.link(t, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    return a


TOOL_DESC = ("Search the 100 Quorvia Electronics purchase orders (PDFs exported from Quorvia ERP). Use it for any "
             "question about a PO number, supplier, item, amount, GST, delivery date or warehouse, payment terms, "
             "requester, department, approver, approval level, status or special instructions. Pass a short search "
             "query that includes the PO number or the distinctive words of the question.")


def search_tool(w, key, pos, rerank=False, pine=False):
    """The agent's 'Search Quorvia POs' tool (+ query embeddings, + Cohere reranker when rerank=True)."""
    kw = dict(toolDescription=TOOL_DESC, topK=20 if rerank else 5, includeDocumentMetadata=False)
    if rerank:
        kw["useReranker"] = True
    if pine:
        t = pinecone(w, "Search Quorvia POs", "retrieve-as-tool", pos, options=dict(pineconeNamespace="purchase-orders"), **kw)
    else:
        t = mem_store(w, "Search Quorvia POs", "retrieve-as-tool", key, pos, **kw)
    e = embeddings(w, "Embeddings OpenAI (search)", (pos[0], pos[1] + 220))
    w.link(e, t, "ai_embedding")
    if rerank:
        rr = w.node("Reranker Cohere", LC + "rerankerCohere", 1, dict(modelName="rerank-v3.5", topN=5),
                    (pos[0] + 200, pos[1] + 220))
        w.link(rr, t, "ai_reranker")
    return t


def webhook(w, name, path, pos):
    return w.node(name, B + "webhook", 2.1, dict(httpMethod="POST", path=path, responseMode="responseNode",
                                                  options=dict(allowedOrigins="*")), pos,
                  webhookId=str(uuid.uuid5(NS, f"{w.name}/{path}")))


def respond(w, name, body_expr, pos):
    return w.node(name, B + "respondToWebhook", 1.5, dict(respondWith="json", responseBody=body_expr, options={}), pos)


def website_agent(w, x, y, path, system, name="AI Agent"):
    """Chat Webhook -> AI Agent (+ model, per-visitor memory) -> Respond to Webhook { reply }."""
    h = webhook(w, "Chat Webhook", path, (x, y))
    a = w.node(name, LC + "agent", 2.2, dict(promptType="define", text="={{ $json.body.message }}",
                                             options=dict(systemMessage=system)), (x + 260, y))
    m = chat_model(w, "OpenAI Chat Model" if name == "AI Agent" else f"{name} model", (x + 160, y + 220))
    mm = w.node("Website Chat Memory", LC + "memoryBufferWindow", 1.3,
                dict(sessionIdType="customKey", sessionKey="={{ $json.body.sessionId }}", contextWindowLength=8),
                (x + 340, y + 220))
    w.link(h, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    return a


def if_true(w, name, expr, pos):
    """If node (v2.2): output 0 when the boolean expression is true, output 1 otherwise."""
    return w.node(name, B + "if", 2.2, dict(
        conditions=dict(options=dict(caseSensitive=True, leftValue="", typeValidation="loose", version=2),
                        conditions=[dict(id=str(uuid.uuid5(NS, f"{w.name}/{name}/c")), leftValue=expr, rightValue="",
                                         operator=dict(type="boolean", operation="true", singleValue=True))],
                        combinator="and"),
        looseTypeValidation=True, options={}), pos)


def gmail_send(w, name, to, subject, message, pos):
    return w.node(name, B + "gmail", 2.1, dict(sendTo=to, subject=subject, emailType="text", message=message,
                                                options=dict(appendAttribution=False)), pos,
                  webhookId=str(uuid.uuid5(NS, f"{w.name}/{name}")))


def gmail_approval(w, name, to, subject, message, pos):
    """Human in the loop: emails Approve / Disapprove buttons and PAUSES the run until a person clicks."""
    return w.node(name, B + "gmail", 2.1, dict(operation="sendAndWait", sendTo=to, subject=subject, message=message,
                                                responseType="approval",
                                                approvalOptions=dict(values=dict(approvalType="double")),
                                                options={}), pos,
                  webhookId=str(uuid.uuid5(NS, f"{w.name}/{name}")))


def test_question(w, x, y, qid="Q02"):
    """Manual Trigger -> Edit Fields 'Test question' (the learner types a question and re-runs).
    The default is the lab's first question (eval_questions.csv), so step 1 of the README just runs it."""
    t = w.node("Test a question", B + "manualTrigger", 1, {}, (x, y))
    q = w.node("Test question", B + "set", 3.4, dict(assignments=dict(assignments=[
        dict(id=str(uuid.uuid5(NS, f"{w.name}/q")), name="question", value=EVAL_Q[qid], type="string")]), options={}),
        (x + 220, y))
    w.link(t, q)
    return q


EVAL_Q = {r["id"]: r["question"] for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "labs",
          "quorvia-po-dataset", "eval_questions.csv"), encoding="utf-8"))}
FIRST_Q = "Who approved the purchase order for the freight forwarding of finished goods to Ho Chi Minh City for the Q3 rollout?"


# ----------------------------------------------------------------- the lab workflows
def agent_tools(w, x, y):
    """The three Lab 1-2 tools: Calculator, Date & Time and Web Search (Firecrawl, through the HTTP Request tool:
    there is no built-in Firecrawl node; user request 3 Dec 2026). Returns their names."""
    c = w.node("Calculator", LC + "toolCalculator", 1, {}, (x, y))
    d = w.node("Date & Time", B + "dateTimeTool", 2, dict(
        toolDescription="Get today's date and the current time in Singapore. Use it for any question that depends on today's date.",
        operation="getCurrentDate", includeTime=True, outputFieldName="currentDate",
        options=dict(timezone="Asia/Singapore")), (x + 160, y))
    f = w.node("Web Search (Firecrawl)", B + "httpRequestTool", 4.2, dict(
        toolDescription="Search the web with Firecrawl for current, public information (news, exchange rates, public "
                        "regulations). Input: a short search query. Returns the top results with their URLs.",
        method="POST", url=FIRECRAWL_URL, authentication="genericCredentialType", genericAuthType="httpHeaderAuth",
        sendBody=True, specifyBody="json",
        jsonBody="={\n  \"query\": \"{{ $fromAI('query', 'A short web search query', 'string') }}\",\n  \"limit\": 3\n}",
        options={}), (x + 320, y))
    return c, d, f


def lab01():
    w = WF("Quorvia ERP – Lab 1 my first AI agent", 1)
    t = w.node("When chat message received", LC + "chatTrigger", 1.3, dict(options={}), (0, 0),
               webhookId=str(uuid.uuid5(NS, f"{w.name}/chat")))
    a = w.node("AI Agent", LC + "agent", 2.2, dict(options=dict(systemMessage=SYSTEM_LAB1)), (300, 0))
    m = chat_model(w, "OpenAI Chat Model", (120, 260), temperature=0.3)
    mm = w.node("Simple Memory", LC + "memoryBufferWindow", 1.3, dict(contextWindowLength=8), (300, 260))
    w.link(t, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    for n in agent_tools(w, 480, 260): w.link(n, a, "ai_tool")
    w.note("## Lab 1 — the four parts of an AI agent\n**Model** = OpenAI Chat Model (Options → Sampling Temperature 0.3) · **Memory** = Simple Memory · "
           "**Tools** = Calculator, Date & Time, Web Search (Firecrawl) · **Instructions** = AI Agent → Options → System Message.\n"
           "1. Create your **OpenAI** credential on the model, and a **Header Auth** credential on Web Search (Name `Authorization`, Value `Bearer <YOUR FIRECRAWL API KEY>`).\n"
           "2. **Open chat** and ask: *Who must approve a S$12,000 purchase?* · *What is S$12,000 plus 9% GST?* · *What is today's date?* · *What is the latest news about n8n?*\n"
           "3. Open the agent's log: which tool did it call for each question?",
           (-60, -280), 980, 220)
    return w


def lab02():
    w = WF("Quorvia ERP – Lab 2 website chatbot through a webhook", 2)
    h = webhook(w, "Chat Webhook", "quorvia-erp-assistant", (0, 0))
    a = w.node("AI Agent", LC + "agent", 2.2, dict(promptType="define", text="={{ $json.body.message }}",
                                                 options=dict(systemMessage=SYSTEM_LAB1)), (300, 0))
    m = chat_model(w, "OpenAI Chat Model", (120, 260), temperature=0.3)
    mm = w.node("Website Chat Memory", LC + "memoryBufferWindow", 1.3,
                dict(sessionIdType="customKey", sessionKey="={{ $json.body.sessionId }}", contextWindowLength=8), (300, 260))
    w.link(h, a); w.link(m, a, "ai_languageModel"); w.link(mm, a, "ai_memory")
    for n in agent_tools(w, 480, 260): w.link(n, a, "ai_tool")
    r = respond(w, "Respond to Webhook", "={{ { reply: $json.output } }}", (700, 0))
    w.link(a, r)
    w.note("## Lab 2 — the agent behind the website chatbot\n**Chat Webhook** (POST, Allowed Origins *) receives `{ message, sessionId }` from the portal's chat; "
           "**AI Agent** = the Lab 1 agent (memory keyed on the sessionId); **Respond to Webhook** sends back `{ reply }`.\n"
           "1. Select your **OpenAI** and **Firecrawl** credentials. **Publish**.\n"
           "2. Copy the **Production URL** of Chat Webhook (…/webhook/quorvia-erp-assistant) into the portal's ⚙ **Setup** → Chat Webhook URL → Save → Test.\n"
           "3. Ask the ten edge-case prompts in mock-data/edge-case-prompts.csv and mark each answer RIGHT or WRONG.",
           (-60, -270), 980, 210)
    return w


def side_by_side(w, dx=900):
    """Put the second section (its 'Step 2' note at y >= 400 and every node at y >= 600) to the RIGHT of the
    load-the-POs section, top-aligned with the Step 1 note: a 16:9 canvas then shows both at a readable zoom and
    the text splitter no longer sits under the Step 2 note (3 Dec 2026)."""
    note = lambda n: n["type"] == B + "stickyNote"
    second = [n for n in w.nodes if (note(n) and n["position"][1] >= 400) or (not note(n) and n["position"][1] >= 600)]
    first_note_y = min(n["position"][1] for n in w.nodes if note(n))
    top = min(n["position"][1] for n in second if note(n))
    for n in second:
        n["position"] = [n["position"][0] + dx, n["position"][1] + first_note_y - top]
    return w


def lab03():
    w = WF("Quorvia ERP Help Assistant – Lab 3 RAG chatbot (built-in vector store)", 3)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 3 – Load the Quorvia purchase orders")
    a = chat_agent(w, 0, 700, SYSTEM_PO)
    t = search_tool(w, PO_STORE_KEY, (560, 920))
    w.link(t, a, "ai_tool")
    w.note("## Step 1 — load the POs\nSelect your **OpenAI** credential on every OpenAI node. Open **Upload the PO PDFs** → *Execute step* → submit all 100 PDFs.\n**Default Data Loader** reads the PDFs and cuts them into chunks; **Embeddings** turns each chunk into numbers.",
           (-60, -280), 560, 240)
    w.note("## Step 2 — chat\n**Open chat** and try:\n- *Who approved PO-2026-00047, and why that level?*\n- *And what is its total?* (memory)\n- *How many days of annual leave do I get?* (must say it can't find it)",
           (-60, 420), 560, 230, color=5)
    side_by_side(w)
    return w


def lab04():
    w = WF("Quorvia ERP Help Assistant – Lab 4 RAG chatbot on the ERP portal (webhook)", 4)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 4 – Load the Quorvia purchase orders")
    a = website_agent(w, 0, 700, "quorvia-erp-chat", SYSTEM_PO)
    t = search_tool(w, PO_STORE_KEY, (560, 920))
    r = respond(w, "Respond to Chat", "={{ { reply: $json.output } }}", (600, 700))
    w.link(t, a, "ai_tool"); w.link(a, r)
    w.note("## Step 1 — publish, then load the POs\nSelect your **OpenAI** credential on every OpenAI node. **Publish**, open **Upload the PO PDFs** → copy its **Production URL** → open it in a new tab → submit all 100 PDFs.",
           (-60, -280), 600, 230)
    w.note("## Step 2 — connect the portal\nCopy the **Production URL** of **Chat Webhook** (…/webhook/quorvia-erp-chat) into the portal's ⚙ **Setup** → Save → Test. Then chat on the portal.\nThe portal sends `{ message, sessionId }`; **Respond to Chat** sends back `{ reply }`.",
           (-60, 420), 700, 230, color=5)
    side_by_side(w)
    return w


def lab05():
    w = WF("Quorvia ERP – Lab 5 chunking strategies (fixed vs semantic)", 5)
    f = form_upload(w, (0, 0), "Lab 5 – Load the POs with two chunking strategies")
    # A: fixed size
    sa = mem_store(w, "Store A: fixed-size chunks", "insert", "po_fixed", (300, -120), clearStore=True)
    spa = w.node("Fixed-size splitter (300 characters)", LC + "textSplitterCharacterTextSplitter", 1,
                 dict(separator="", chunkSize=300, chunkOverlap=0), (520, 420))
    lda = pdf_loader(w, "Loader A", (440, 220), spa)
    ea = embeddings(w, "Embeddings A", (260, 220))
    # B: semantic (structure-aware) — beside A, not below it, so the canvas is wide enough to read on a slide (C978 QA 4)
    sb = mem_store(w, "Store B: semantic chunks", "insert", "po_semantic", (860, 40), clearStore=True)
    spb = recursive_splitter(w, "Semantic splitter (sections, 2000)", (1080, 460), 2000, 0)
    ldb = pdf_loader(w, "Loader B", (1000, 260), spb)
    eb = embeddings(w, "Embeddings B", (820, 260))
    w.link(f, sa); w.link(f, sb)
    for st, ld, e in ((sa, lda, ea), (sb, ldb, eb)):
        w.link(ld, st, "ai_document"); w.link(e, st, "ai_embedding")
    # test
    q = test_question(w, 1500, 0, "Q01")
    ga = mem_store(w, "Search store A (top 4)", "load", "po_fixed", (1980, -120), prompt="={{ $json.question }}", topK=4)
    gb = mem_store(w, "Search store B (top 4)", "load", "po_semantic", (2380, 120), prompt="={{ $json.question }}", topK=4)
    w.link(q, ga); w.link(q, gb)
    w.link(embeddings(w, "Query embeddings A", (1980, 100)), ga, "ai_embedding")
    w.link(embeddings(w, "Query embeddings B", (2380, 340)), gb, "ai_embedding")
    w.note("## Step 1 — load the POs twice\nSelect your **OpenAI** credential on every Embeddings node. Run **Upload the PO PDFs** and submit all 100 PDFs.\n**A** cuts every 300 characters, even mid-word.\n**B** cuts only at section and line breaks, so a chunk keeps whole sections: usually one complete PO.\nCompare how many chunks each store got.",
           (-60, -460), 1300, 260)
    w.note("## Step 2 — ask both stores the same question\nOpen **Test question**, paste a question from data/eval_questions.csv (Q01 is filled in), then **Execute workflow** on *Test a question*.\nOpen both search nodes: is the right PO in the top 4, and does that chunk contain the answer? Tick HIT or MISS.",
           (1440, -460), 1100, 260, color=5)
    return w


def lab06():
    w = WF("Quorvia ERP – Lab 6 reranking with Cohere", 6)
    load_pos(w, PO_STORE_KEY, 0, 0, "Lab 6 – Load the Quorvia purchase orders")
    q = test_question(w, 1000, 0, "Q08")
    g1 = mem_store(w, "Top 4: vector search only", "load", PO_STORE_KEY, (1480, -100), prompt="={{ $json.question }}", topK=4)
    g2 = mem_store(w, "Top 4: vector search + Cohere rerank", "load", PO_STORE_KEY, (1480, 300),
                   prompt="={{ $json.question }}", topK=20, useReranker=True)
    rr = w.node("Reranker Cohere", LC + "rerankerCohere", 1, dict(modelName="rerank-v3.5", topN=4), (1680, 520))
    w.link(q, g1); w.link(q, g2); w.link(rr, g2, "ai_reranker")
    w.link(embeddings(w, "Query embeddings 1", (1480, 120)), g1, "ai_embedding")
    w.link(embeddings(w, "Query embeddings 2", (1480, 520)), g2, "ai_embedding")
    w.note("## Step 1 — load the POs\nSelect your **OpenAI** credential on every Embeddings node and your **Cohere** credential on **Reranker Cohere**. Run **Upload the PO PDFs** with all 100 PDFs.",
           (-60, -280), 560, 230)
    w.note("## Step 2 — with and without the reranker\nPut a question in **Test question** and **Execute workflow** on *Test a question*.\n1 · plain vector search returns its top 4.\n2 · vector search fetches 20, **Cohere** reads each with the question and keeps the best 4.\nCompare the two lists: PO-number questions (Q08–Q12) gain most.",
           (940, -380), 620, 300, color=5)
    return w


def lab07():
    w = WF("Quorvia ERP Help Assistant – Lab 7 website chatbot with semantic chunking + reranking", 7)
    load_pos(w, "quorvia_po_v2", 0, 0, "Lab 7 – Load the POs with semantic chunking", chunk=(2000, 0))
    a = website_agent(w, 0, 800, "quorvia-erp-chat-v2", SYSTEM_PO)
    t = search_tool(w, "quorvia_po_v2", (560, 1020), rerank=True)
    r = respond(w, "Respond to Chat", "={{ { reply: $json.output } }}", (600, 800))
    w.link(t, a, "ai_tool"); w.link(a, r)
    w.note("## Step 1 — publish, then load the POs\nSelect **OpenAI** on every OpenAI node and **Cohere** on **Reranker Cohere**. **Publish**, open the Production URL of **Upload the PO PDFs**, submit all 100 PDFs.\nThe splitter now cuts at section breaks, 2000 characters (Lab 5's store B).",
           (-60, -300), 620, 260)
    w.note("## Step 2 — point the portal here\nCopy the **Production URL** of **Chat Webhook** (…/webhook/quorvia-erp-chat-v2) into the portal's ⚙ Setup.\n**Search Quorvia POs** fetches 20 chunks; **Reranker Cohere** keeps the best 5 (Lab 6). Ask the questions Lab 4 missed.",
           (-60, 520), 700, 240, color=5)
    side_by_side(w)
    return w


def lab08():
    w = WF("Quorvia ERP Help Assistant – Lab 8 multi-agent with human in the loop", 8)
    load_pos(w, "quorvia_po_agents", 0, 0, "Lab 8 – Load the POs for the PO Research Agent", chunk=(2000, 0))
    o = website_agent(w, 0, 800, "quorvia-erp-agents", SYSTEM_ORCH, name="Orchestrator")
    # specialist 1: PO Research Agent (RAG + rerank)
    ra = w.node("PO Research Agent", LC + "agentTool", 2.2, dict(
        toolDescription="Finds facts in the 100 Quorvia purchase orders. Send it ONE clear question about a PO, supplier, amount, delivery, approver or status; it replies with facts and PO numbers, or NOT FOUND.",
        text="={{ $fromAI('request', `The question to research in the purchase orders`, 'string') }}",
        options=dict(systemMessage=SYSTEM_RESEARCH)), (520, 1020))
    w.link(chat_model(w, "Research model", (420, 1240), temperature=0), ra, "ai_languageModel")
    w.link(search_tool(w, "quorvia_po_agents", (620, 1240), rerank=True), ra, "ai_tool")
    w.link(ra, o, "ai_tool")
    # specialist 2: Email Drafting Agent
    da = w.node("Email Drafting Agent", LC + "agentTool", 2.2, dict(
        toolDescription="Drafts a short business email. Send it the request (what the email must ask for) and every PO fact it needs; it returns 'Subject: …' and the body. It never sends anything.",
        text="={{ $fromAI('request', `The email request and the PO facts to use`, 'string') }}",
        options=dict(systemMessage=SYSTEM_DRAFT)), (960, 1020))
    w.link(chat_model(w, "Drafting model", (960, 1240), temperature=0.3), da, "ai_languageModel")
    w.link(da, o, "ai_tool")
    # route: answer now, or a person approves first
    D = "$('Orchestrator').item.json.output.replace('[[APPROVAL]]', '').trim()"
    A = "$('Chat Webhook').item.json.body.approverEmail"
    na = if_true(w, "Needs approval?", "={{ $json.output.includes('[[APPROVAL]]') }}", (600, 800))
    ra1 = respond(w, "Respond: sent for approval",
                  "={{ { reply: 'I drafted this email and sent it to ' + " + A + " + ' for approval. Nothing is sent until a person approves it.\\n\\n' + " + D + " } }}",
                  (840, 700))
    ra2 = respond(w, "Respond: answer", "={{ { reply: $json.output } }}", (840, 900))
    ask = gmail_approval(w, "Ask approver (Gmail)", "={{ " + A + " }}",
                         "Approve this email from the Quorvia ERP Help Assistant?",
                         "={{ 'The assistant drafted this email. Approve to send it; Disapprove to discard it.\\n\\n' + " + D + " }}",
                         (1060, 700))
    ok = if_true(w, "Approved?", "={{ $json.data.approved }}", (1280, 700))
    snd = gmail_send(w, "Send approved email", "={{ " + A + " }}", "SENT (class demo): the approved email",
                     "={{ " + D + " + '\\n\\n— In class this goes to the approver address instead of the real supplier.' }}",
                     (1500, 640))
    w.link(o, na); w.link(na, ra1, out=0); w.link(na, ra2, out=1)
    w.link(ra1, ask); w.link(ask, ok); w.link(ok, snd, out=0)
    w.note("## Step 1 — credentials, publish, load the POs\nSelect **OpenAI** (every OpenAI node), **Cohere** (*Reranker Cohere*) and **Gmail** (both Gmail nodes).\n**Publish**, open the Production URL of **Upload the PO PDFs** and submit all 100 PDFs.",
           (-60, -300), 620, 240)
    w.note("## Step 2 — one orchestrator, two specialists, one human\n**Orchestrator** answers the portal; it calls **PO Research Agent** for facts and **Email Drafting Agent** for emails.\nA draft starts with `[[APPROVAL]]` → **Needs approval?** → **Ask approver** pauses until a person clicks → **Send approved email**. Questions → **Respond: answer**.\nPortal ⚙ Setup: Chat Webhook URL = …/webhook/quorvia-erp-agents, Approver email = yours.",
           (-60, 480), 900, 280, color=5)
    side_by_side(w)
    return w


def lab09():
    w = WF("Quorvia ERP Help Assistant – Lab 9 Pinecone", 9)
    f = form_upload(w, (0, 0), "Lab 9 – Load the Quorvia purchase orders into Pinecone")
    ins = pinecone(w, "Pinecone Vector Store (insert)", "insert", (300, 0),
                   options=dict(pineconeNamespace="purchase-orders", clearNamespace=True))
    sp = recursive_splitter(w, "Recursive Character Text Splitter", (520, 420), 2000, 0)
    ld = pdf_loader(w, "Default Data Loader", (440, 220), sp)
    e = embeddings(w, "Embeddings OpenAI", (260, 220))
    w.link(f, ins); w.link(ld, ins, "ai_document"); w.link(e, ins, "ai_embedding")
    a = chat_agent(w, 0, 700, SYSTEM_PO)
    t = search_tool(w, None, (560, 920), rerank=True, pine=True)
    w.link(t, a, "ai_tool")
    w.note(f"## Step 1 — create the Pinecone index (once)\nIn Pinecone: **Create index** → name `{PINECONE_INDEX}` · dimension **1536** · metric **cosine** · serverless (AWS us-east-1), custom settings (NOT an integrated embedding model).\nSelect your **OpenAI**, **Pinecone** and **Cohere** credentials, then run **Upload the PO PDFs** with all 100 PDFs.",
           (-60, -330), 620, 290)
    w.note("## Step 2 — chat\nThe POs now live in Pinecone: they survive restarts and any workflow can use them.\nTry: *Which POs are with Norvane Test Instruments?* · *Who approved PO-2026-00076?*",
           (-60, 420), 620, 230, color=5)
    side_by_side(w)
    return w


BUILDERS = {1: [lab01], 2: [lab02], 3: [lab03], 4: [lab04], 5: [lab05], 6: [lab06], 7: [lab07], 8: [lab08], 9: [lab09]}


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
