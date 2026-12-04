"""
SINGLE SOURCE OF TRUTH — C978 Build a RAG Chatbot with n8n (non-WSQ).
v2.x and v3.x (ERP edition): every demo, lab and example uses the ERP system of a
fictitious electronics company, Quorvia Electronics Pte Ltd ("Quorvia ERP"),
with 100 purchase-order PDFs as the main knowledge base. The v1.0 standard
edition (Summit Gear) is in git history and courseware/archive/.

A beginner, one-day, hands-on short course on building a Retrieval-Augmented
Generation (RAG) chatbot with n8n — no programming required. Learners understand
how RAG works, ingest documents into a vector store, connect an AI Agent to that
knowledge base with chat memory, tune answer accuracy, and deploy an embeddable
chatbot on a website. Every artifact (PPT, LP, LG, LG.md) and every lab is
generated from this module + data_domainN.py so they stay 100% aligned.

NON-WSQ RULES — the engine enforces these, do not reintroduce them here:
  * NO assessment of any kind (no WA/SAQ, no PP, no case study, no marking).
  * NO SSG / SkillsFuture / WSQ funding or subsidy content.
  * NO TRAQOM survey, NO digital attendance, NO 75% attendance rule.
  * NO TGS course reference — this course carries the plain code C978.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "Build a RAG Chatbot with n8n (C978)"
SHORT_TITLE  = "Build a RAG Chatbot with n8n (C978)"   # used in output filenames
COURSE_CODE  = "C978"                                  # non-WSQ code — never a TGS- ref
VERSION      = "v3.2"
VERSION_DATE = "4 December 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
SITE_URL     = "https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/"   # the Quorvia ERP Portal (GitHub Pages, docs/)
LOCAL_SITE   = "quorvia-erp-portal/index.html in the lab files"   # the same portal, offline copy in the lab files (user request, 3 Dec 2026)
LOCAL_SITE_NOTE = "a local copy is in the lab files: open quorvia-erp-portal/index.html"
REPO_URL     = "https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n"
DAYS         = 1
MODE         = "Instructor-led, hands-on practical labs"

DARK_THEME = False

# ------------------------------------------------------------------ class lab accounts
# n8n Cloud 14-day trial seats created for this class (2 Dec 2026). One seat per
# learner; build_deck.py renders them on the "Your n8n Cloud Login" admin slide.
try:                                    # the password and seat logins live in a gitignored local file
    from class_seats_local import SEAT_PASSWORD as _SEAT_PASSWORD, SEAT_ROWS as _SEAT_ROWS
except ImportError:
    _SEAT_PASSWORD, _SEAT_ROWS = "<ask your trainer>", []
LAB_ACCOUNTS = {
    "title":     "Your n8n Cloud Login",
    "kicker":    "LAB ACCESS · ONE SEAT PER LEARNER",
    "login_url": "your workspace URL (right column)",
    "password":  _SEAT_PASSWORD,
    "col3":      "YOUR n8n WORKSPACE (SIGN IN HERE)",
    "rows": _SEAT_ROWS,
}

# ------------------------------------------------------------------ outcomes
DAILY_TIMING = "9:00–18:00, optional bonus to 19:00"   # the bonus row is not class time (C978 QA)

LEARNING_OUTCOMES = [
    "LO1: Build an n8n workflow that starts from a trigger (a form) and acts (sends an email), publish it, and share its production URL as a QR code.",
    "LO2: Explain the four parts of an AI agent (the model and its sampling parameters, memory, tools and instructions) and build an AI agent with tools, including the Firecrawl MCP server, in n8n.",
    "LO3: Connect an AI agent to a website chatbot through a webhook and test it with edge-case prompts that reveal wrong answers.",
    "LO4: Use an AI chatbot (ChatGPT) to build a chatbot website and connect it to an n8n webhook through its production URL.",
    "LO5: Explain how Retrieval-Augmented Generation works (tokens, embeddings, chunking, vector stores and retrieval) and build a RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store.",
    "LO6: Add the RAG chatbot to the ERP website and put a human in the loop: escalate what the chatbot cannot answer to a person, with the asker's name and email, the request and a summary of the conversation, and have a manager approve or decline a PO application from its quotation image.",
    "LO7: Build a multi-agent system on the ERP website in which a text classifier routes each question to a specialist AI agent with its own RAG knowledge base.",
    "LO8: Build a document-processing workflow that reads invoices with OCR, extracts and classifies their fields with an AI model and logs them to Google Sheets.",
]
LO_TITLES = [
    "Trigger + production URL",
    "AI agent parts",
    "Webhook chatbot",
    "Your own chatbot website",
    "RAG chatbot",
    "RAG + human in the loop",
    "Classifier + agents",
    "OCR invoice pipeline",
]

# ------------------------------------------------------------------ topics
# `concepts` are plain strings ("Title — explanation.") so they render cleanly
# as both slide tiles and Learner-Guide bullets. `weighting` = share of course time.
TOPICS = [
    dict(num=1, code="01",
         title="AI Agent and Webhook",
         subtitle="Workflows, triggers and actions · Form to email · Production URLs and QR codes · From LLM to AI agent · The model and its sampling parameters · Memory · Tools and MCP (Firecrawl) · Instructions",
         weighting="20%",
         concepts=[
            "Workflow — a chain of nodes in n8n: a trigger starts it (a form, a chat message, a webhook call) and action nodes do the work (send an email, call a model).",
            "Form Trigger and production URL — n8n hosts the form; the Test URL works only while you listen in the editor, the Production URL works whenever the workflow is published. A QR code of the Production URL opens the form on any phone.",
            "Large language model (LLM) — predicts the next token from everything before it; tokens, the context window, the maximum output and the knowledge cut-off describe any model.",
            "Sampling parameters — temperature, top-p and the maximum number of tokens decide how the model picks each next token: low temperature for repeatable answers, higher for creative wording.",
            "AI agent — a model that reads a request, follows its instructions and decides which tools to call; in n8n the AI Agent node wires the model, memory, tools and instructions together.",
            "Memory — the model remembers nothing between calls; Simple Memory resends the last few turns of the conversation so follow-up questions work.",
            "Tools and MCP — functions the agent may call, each with a description that tells the model when to use it: a Calculator, Date & Time, and the Firecrawl MCP server, which gives the agent web search and page scraping through the Model Context Protocol.",
            "Instructions — the System Message gives the agent its identity, what it knows, when to use each tool and what it must refuse.",
         ]),
    dict(num=2, code="02",
         title="Chatbot with an AI Agent on the ERP Website",
         subtitle="Webhooks: a website calls n8n · Respond to Webhook · CORS and session IDs · Edge cases · Building a chatbot website with ChatGPT · The production URL in the website's settings",
         weighting="30%",
         concepts=[
            "Webhook — a URL that starts a workflow when another system, such as a website's chat widget, sends it data; with a 'Respond to Webhook' node the workflow sends its answer back to the page.",
            "The chat contract — the website POSTs { message, sessionId } and shows the { reply } it gets back; memory is keyed on the sessionId so each visitor has their own conversation.",
            "Allowed origins (CORS) — a browser only lets a page call n8n if the webhook allows the page's origin; the class webhooks allow any origin (*).",
            "Edge cases — boundary values, GST, arithmetic, made-up facts, rule evasion and prompt injection show where an agent can be wrong; test them before anyone relies on it.",
            "Building a website with an AI chatbot — describe the page you want to ChatGPT (layout, chat box, settings panel, the request and the reply), save its answer as index.html and open it in the browser.",
            "The webhook setting — the website stores the n8n Production URL in its settings (in the browser), so the same page can talk to any of your agents.",
         ]),
    dict(num=3, code="03",
         title="RAG: Add Knowledge to the ERP Website Chatbot",
         subtitle="Why chatbots need RAG · Tokens and embeddings · Chunking: one PO per chunk · Vector stores and retrieval · Ingesting 100 PO PDFs · A RAG chatbot with memory · RAG on the ERP website · Human in the loop: escalation and approval",
         weighting="30%",
         concepts=[
            "Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.",
            "Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from current, private, authoritative content.",
            "Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together.",
            "Chunking — documents are cut into chunks before they are embedded; the labs keep each purchase order whole in one chunk (Recursive Character Text Splitter, 2,000 characters), so every chunk carries its own PO number.",
            "Vector store — a database that holds the vectors and finds the closest matches to a query; n8n's built-in Simple Vector Store keeps them in memory.",
            "Vector store as a tool — the AI Agent calls the store in retrieve mode ('Search Quorvia POs'), reads the returned chunks (top 15) and answers from them; vector search matches meaning, so ask about what was bought, not only a PO number.",
            "Chat memory and the website — Simple Memory keeps each visitor's conversation, and the same webhook pattern as Topic 2 puts the RAG chatbot on the Quorvia ERP Portal.",
            "Check the answers — a RAG answer can still name the wrong PO or invent a count; compare it with the source document before anyone relies on it.",
            "Human in the loop: escalation — a chatbot should hand over what it can't answer or do: the agent asks for the person's name and email, then a Gmail tool ('Escalate to a human') emails the team the name, the email, the request and a summary of the conversation, and a person replies.",
            "Human in the loop: approval — some decisions stay with a person: an AI agent reads a PO application and its quotation image and checks it against the approval matrix, the manager gets the image and an Approve/Decline form, and the workflow waits (Wait node) until the manager decides.",
         ]),
    dict(num=4, code="04",
         title="Multi-Agent System: a Classifier Routes to Agents with Their Own RAG",
         subtitle="One agent vs a team of agents · The Text Classifier as a router · Specialist agents, each with its own knowledge base · A fallback · The multi-agent system on the ERP website · Reading invoices with OCR and an Information Extractor · Going to production",
         weighting="20%",
         concepts=[
            "Multi-agent system — the work is split between specialist agents, each with one job, its own instructions and its own tools.",
            "Router — n8n's Text Classifier node reads the question and sends it down one branch: 'Purchase orders', 'ERP help and policies', or 'Other'.",
            "Specialist agents with their own RAG — the PO Agent searches the 100 purchase orders; the ERP Help Agent searches the ERP knowledge pack (user guide, policies, helpdesk FAQ). Each has its own vector store.",
            "Fallback — questions that fit no category get a polite fixed reply instead of a guess.",
            "Shared memory — one Simple Memory, keyed on the session, lets a follow-up question work whichever agent answers it.",
            "OCR and information extraction — the Mistral AI node reads a scanned or PDF invoice into text (optical character recognition); the Information Extractor node turns that text into named fields and classifies the invoice (paid or overdue), ready for a Google Sheets row.",
            "Production checklist — staff sign-in, a specific allowed origin, rate limiting and logging, a persistent vector database (such as Pinecone) with scheduled re-ingestion, and live ERP data through an API rather than the vector store.",
         ]),

    dict(num=5, code="05",
         title="Bonus: Advanced Topics",
         subtitle="Fixed-size vs semantic chunking · Measuring retrieval with a test set · Reranking with Cohere · Upgrading the website chatbot · n8n Agents with skills",
         weighting="optional",
         concepts=[
            "Fixed-size chunking — cut every N characters; simple and fast, but it can split a sentence, a number or a PO in two, so a fact may never be retrieved whole.",
            "Semantic chunking — start a new chunk where the meaning changes, so each chunk holds one complete idea; the Recursive Character Text Splitter cuts at blank lines, then line ends, and at 2,000 characters keeps each PO whole.",
            "Measuring retrieval — ask the same test questions of each setting and count a hit only when a returned chunk comes from the right PO and contains the answer.",
            "Reranking — the vector store returns a wide shortlist (top 20) and a reranker such as Cohere Rerank re-scores each chunk against the question, keeping only the best few.",
            "Trade-offs — bigger chunks cost more tokens to read; reranking adds an API call and a little latency to every question.",
            "n8n Agents with skills — n8n's Agents area builds an agent outside the canvas; a skill (SKILL.md) packages one task: a description (when to use it) and a body (how).",
         ]),
]

# ------------------------------------------------------------------ day themes
DAY_THEMES = {
    1: "Build a form workflow and an AI agent in n8n, put the agent on the ERP website's chatbot, give it 100 purchase orders with RAG and two humans in the loop, then build a multi-agent router and an invoice OCR pipeline",
}

# ------------------------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. The day totals exactly 480 scheduled minutes
# (excluding the 1-hour lunch); the 30 minutes of tea breaks sit inside that, so
# the instructional total is 7.5 hours.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:00","9:20",20,"admin","Welcome, course introduction, ground rules and signing in to your n8n Cloud seat for the labs"),
        ("9:20","9:45",25,"topic","TOPIC 01 — AI Agent and Webhook: workflows, triggers and actions; a form that sends an email; production URLs and QR codes; from LLM to AI agent; the model and its sampling parameters; memory; tools and MCP (Firecrawl); instructions (concepts + live demo)"),
        ("9:45","10:10",25,"lab","Hands-on: "+lab_titles([1])),
        ("10:10","10:45",35,"lab","Hands-on: "+lab_titles([2])),
        ("10:45","11:00",15,"break","Tea break"),
        ("11:00","11:20",20,"topic","TOPIC 02 — Chatbot with an AI Agent on the ERP Website: webhooks; Respond to Webhook; CORS and session IDs; edge cases; building a chatbot website with ChatGPT and its webhook setting (concepts + live demo)"),
        ("11:20","12:10",50,"lab","Hands-on: "+lab_titles([3])),
        ("12:10","13:00",50,"lab","Hands-on: "+lab_titles([4])),
        ("13:00","14:00",60,"lunch","Lunch break"),
        ("14:00","14:20",20,"topic","TOPIC 03 — RAG: Add Knowledge to the ERP Website Chatbot: why chatbots need RAG; tokens and embeddings; chunking; vector stores and retrieval; ingesting 100 purchase-order PDFs; RAG on the ERP website; human in the loop: escalating to a person with a summary of the chat, and a manager's approval from an image (concepts + live demo)"),
        ("14:20","14:45",25,"lab","Hands-on: "+lab_titles([5])),
        ("14:45","15:05",20,"lab","Hands-on: "+lab_titles([6])),
        ("15:05","15:35",30,"lab","Hands-on: "+lab_titles([7])),
        ("15:35","15:50",15,"break","Tea break"),
        ("15:50","16:20",30,"lab","Hands-on: "+lab_titles([8])),
        ("16:20","16:35",15,"topic","TOPIC 04 — Multi-Agent System: one agent vs a team; the Text Classifier as a router; specialist agents with their own RAG; a fallback; on the ERP website; reading invoices with OCR and an Information Extractor; going to production (concepts + live demo)"),
        ("16:35","17:15",40,"lab","Hands-on: "+lab_titles([9])),
        ("17:15","17:45",30,"lab","Hands-on: "+lab_titles([10])),
        ("17:45","18:00",15,"recap","Course wrap-up, going to production and next steps"),
        ("18:00","19:00",60,"bonus","BONUS (optional, self-paced after class) — Advanced Topics: reranking with Cohere, semantic chunking, n8n Agents with skills: "+lab_titles([11, 12, 13])),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What a RAG Chatbot Really Is",
    concepts=[
        "A grounded answerer — instead of guessing from general training, the chatbot answers from your own ERP documents.",
        "Two paths, one bot — you ingest documents once, then answer questions against them again and again.",
        "Built with nodes, not code — everything is assembled visually on the n8n canvas, so no programming is required.",
        "Honest by design — a good RAG chatbot says 'I don't know' when the answer is not in your knowledge base.",
    ],
    framework_title="The RAG Loop",
    framework=[
        ("Ingest", "Load your documents, split them into chunks and store their embeddings in a vector store."),
        ("Embed", "Turn the user's question into a vector with the same model."),
        ("Retrieve", "Find the chunks whose meaning is closest to the question."),
        ("Augment", "Hand those chunks to the chat model as the context for this question."),
        ("Generate", "The model writes an answer grounded in the retrieved chunks — and cites or declines when unsure."),
    ],
    statement=dict(
        headline="A RAG chatbot is only as good as the knowledge you give it and the prompt that keeps it honest.",
        body="This course is hands-on: you build the whole thing in n8n — a form workflow, an AI agent with tools, a website chatbot, a grounded RAG agent with memory that escalates to a human, a manager's approval from an image — then route questions to a team of specialist agents and read invoices with OCR.",
        kicker="THE DESIGN RULE",
    ),
    pillars_title="What You'll Build",
    pillars=[
        ("Workflows and an agent", ["A form that sends an email", "Its production URL as a QR code", "An AI agent with Firecrawl MCP"]),
        ("A website chatbot", ["The agent behind the ERP portal's chat", "Ten edge cases tested", "Your own chatbot website, built with ChatGPT"]),
        ("RAG and humans in the loop", ["100 PO PDFs in the built-in vector store, one PO per chunk", "Answering on the ERP portal", "Escalation to a person; a manager approves from an image"]),
        ("Multi-agent and OCR", ["A Text Classifier routes each question", "PO Agent and ERP Help Agent, each with its own RAG", "Invoice PDFs → OCR → Google Sheets"]),
    ],
    arc_title="How Every Lab Works",
    arc=[
        "The trainer demonstrates the n8n technique on the shared Quorvia ERP example.",
        "You build it yourself on your own n8n canvas, or import the supplied workflow JSON to compare.",
        "You verify the result against the lab's explicit 'Test it' check.",
        "You inspect the execution data in n8n to see exactly what each node did.",
        "You keep the working workflow — it becomes the next building block of your chatbot.",
    ],
)

# ------------------------------------------------------------------ LG content
LG_INTRO = (
    "This Learner Guide accompanies the Build a RAG Chatbot with n8n (C978) course, conducted by "
    "Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 10 hands-on labs and the three bonus labs (Advanced Topics), in the "
    "order you will run them, together with the concepts each lab depends on."
)
LG_INTRO2 = (
    "The labs build a single, connected assistant for Quorvia Electronics Pte Ltd, a fictitious "
    "electronics manufacturer and distributor that runs its business on an ERP system, Quorvia ERP. The "
    "course follows four topics on the Quorvia ERP Portal website. In Topic 1 you build a form that emails you each "
    "enquiry, share its production URL as a QR code, and build an AI agent from its four parts (model, memory, tools "
    "with the Firecrawl MCP server, and instructions). In Topic 2 you connect the agent to the portal's chat widget "
    "through a webhook, test it with edge-case prompts, and use ChatGPT to build a chatbot website of your own that "
    "calls the same webhook. In Topic 3 you build the Quorvia ERP Help Assistant, a RAG chatbot that answers questions "
    "about 100 purchase orders (PO PDFs exported from the ERP), put it on the portal, and add two humans in the loop: when "
    "the chatbot can't answer, it asks for the person's name and email and escalates the request to the team by email with a "
    "summary of the conversation; and a manager approves or declines a PO application after an AI agent has checked its "
    "quotation image. In Topic 4 a Text Classifier routes each question to "
    "a specialist agent with its own knowledge base, a PO Agent and an ERP Help Agent, and a document workflow reads "
    "invoice PDFs with OCR, classifies them and logs them to Google Sheets. A bonus "
    "section, Advanced Topics, adds a Cohere reranker, upgrades the website chatbot with semantic chunking and reranking, "
    "and builds an agent in n8n's Agents area from a skill file (SKILL.md). Each lab folder holds its instructions "
    "(PDF), its n8n workflow and its data; the portal website is online at "
    ""+SITE_URL+" (" + LOCAL_SITE_NOTE + "). "
    "All company names, people, SKUs and figures are fictitious."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a current Chrome or Edge browser, and a smartphone with a camera (to scan the QR code in Lab 1).",
        "An n8n workspace: in class, a ready-made n8n Cloud seat with its own workspace URL; the trainer gives you the login. After class, use your own n8n Cloud trial or a self-hosted n8n (Docker).",
        "An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.",
        "A Google account you can connect to n8n: Gmail sends the Lab 1 enquiries, the Lab 7 escalation emails and the Lab 8 approval emails, and Google Sheets holds the Lab 10 invoice log.",
        "A Mistral AI API key for the OCR in Lab 10 (console.mistral.ai; the free Experiment plan is enough).",
        "For the bonus labs 11 and 12: a free Cohere trial API key (dashboard.cohere.com → API keys).",
        "Access to ChatGPT (a free account is enough) or another AI chatbot, to make the QR code in Lab 1 and the website in Lab 4.",
        "The Firecrawl MCP tool in Labs 2 and 3 uses n8n Cloud's managed Firecrawl connection: no API key is needed on an n8n Cloud seat.",
        "The supplied lab files: each lab folder holds its instructions (PDF), its n8n workflow (JSON) and its data (the 100 Quorvia purchase-order PDFs from Lab 5 on, three PO applications with quotation images in Lab 8, the ERP knowledge pack in Lab 9, six sample invoices in Lab 10). The Quorvia ERP Portal website used in Labs 3, 6, 7, 9 and 12 is online at "+SITE_URL+"; "+LOCAL_SITE_NOTE+".",
    ],
    verify_text="Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.",
    verify_code="Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste",
    conventions=[
        "Placeholders such as <YOUR OPENAI KEY>, <YOUR MISTRAL API KEY>, <YOUR COHERE TRIAL KEY>, <YOUR EMAIL>, <YOUR FORM URL> or <YOUR WEBHOOK URL> are replaced with your own values.",
        "Node names are shown exactly as they appear in n8n's node search, e.g. 'When chat message received', 'AI Agent', 'Simple Vector Store'.",
        "Every lab ends with a 'Test it' step — an explicit check that the workflow does the right thing before you move on.",
        "Never paste real passwords, ERP customer or supplier data, or secrets into a document you ingest or into a chat message; use the supplied sample data if in doubt.",
    ],
)
LAB_NOTE = (
    "Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — "
    "never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia "
    "ERP sample data rather than real ERP exports or other confidential material."
)
LG_WRAPUP = dict(
    title="Wrap-Up",
    intro="You have built a complete assistant in n8n across one day — from a form that emails you to a multi-agent system on the Quorvia ERP Portal, where a router sends each question to the specialist agent that has the right knowledge, and an invoice pipeline that reads PDFs with OCR.",
    sections=[
        dict(title="What you built", bullets=[
            "A form-to-email workflow, published, with its production URL shared as a QR code made with ChatGPT.",
            "An AI agent with a model, memory, tools (Firecrawl MCP, Calculator, Date & Time) and instructions.",
            "The agent on the Quorvia ERP Portal's chat through a webhook, tested with ten edge-case prompts, and a chatbot website of your own, built with ChatGPT, calling the same webhook.",
            "A RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store, with chat memory, on the portal website.",
            "Two humans in the loop: what the chatbot can't answer is escalated to a member of the team by email, with the person's name and email, the request and a summary of the conversation; and a manager approves or declines a PO application from its quotation image, which an AI agent has checked first.",
            "A multi-agent system on the portal: a Text Classifier routes each question to a PO Agent or an ERP Help Agent, each with its own vector store, with a fallback for everything else.",
            "An invoice pipeline: a form takes an invoice PDF, Mistral OCR reads it, an Information Extractor pulls out and classifies its fields, and Google Sheets logs one row per invoice.",
            "Bonus, Advanced Topics: a Cohere reranker measured against plain vector search, the website chatbot upgraded with semantic chunking and reranking, and an n8n Agent built from a skill file (SKILL.md).",
        ]),
        dict(title="What to do next", bullets=[
            "Point the agents at your own ERP's real user guides and policies (non-confidential, with approval).",
            "Move the knowledge bases to a persistent vector database (Pinecone, Qdrant Cloud or Supabase pgvector) so they survive restarts.",
            "Add a re-ingestion schedule so the chatbot stays up to date as your documents change.",
            "Answer live questions (stock, order status) through an ERP API tool with role-based access, not the vector store.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.",
    "Second pass: rebuild the Lab 2 agent with its tools, the RAG chatbot and the classifier with its two specialist agents from memory.",
    "Apply the technique to your own ERP's user guides and policies (non-confidential, with approval).",
    "Review each lab's detailed steps in this guide and re-run the workflows on your own n8n instance.",
]
LG_GLOSSARY = [
    ("RAG", "Retrieval-Augmented Generation — giving a language model relevant passages from your own documents at question time so its answer is grounded in your knowledge."),
    ("LLM", "Large Language Model — the AI model (such as OpenAI's GPT models) that generates the text of each answer."),
    ("Embedding", "A numeric vector that represents the meaning of a piece of text, so similar meanings sit close together."),
    ("Vector store", "A database that holds embedding vectors and returns the ones closest in meaning to a query."),
    ("Retrieval", "Finding the document chunks most similar to the user's question and passing them to the model as context."),
    ("Chunk", "A small slice of a document, sized so it retrieves well and fits inside the model's context window."),
    ("Chunk overlap", "A few characters shared between adjacent chunks so a sentence split across the boundary is not lost."),
    ("n8n", "A visual workflow automation tool in which you build automations, including chatbots, by connecting nodes on a canvas."),
    ("Node", "A single step in an n8n workflow that does one job, such as a trigger, a model call or a vector-store operation."),
    ("Workflow", "A connected set of n8n nodes that runs from a trigger through to a result."),
    ("Chat Trigger", "The 'When chat message received' node that starts a chatbot workflow and provides n8n's built-in chat window."),
    ("AI Agent", "The n8n node that orchestrates a chat model, tools and memory to answer conversationally."),
    ("Chat model", "The LLM connected to the AI Agent that writes the words of each answer."),
    ("Chat memory", "A component (Simple Memory) that remembers earlier turns so the chatbot handles follow-up questions."),
    ("System prompt", "The standing instruction that tells the AI Agent how to behave — for example, to answer only from the retrieved context."),
    ("Hallucination", "When a model states something that sounds plausible but is not supported by the knowledge base; RAG and a strict prompt reduce it."),
    ("Top-K", "How many of the most similar chunks the vector store returns for each question."),
    ("Recursive Character Text Splitter", "An n8n splitter that cuts at blank lines first, then line ends, then spaces, up to a chunk size; at 2,000 characters it keeps each purchase order whole."),
    ("Token", "A small piece of text (a word or part of a word) that a model reads and writes; limits and prices are counted in tokens."),
    ("Temperature", "A sampling parameter: low values make the model pick the likeliest next token (repeatable answers); high values make it more varied."),
    ("Tool", "A function an AI agent may call, such as a calculator or a web search; its description tells the model when to use it."),
    ("Skill", "A SKILL.md file that teaches an agent one task: a short description (when to use it) and a body (how)."),
    ("Edge case", "An unusual input, such as a boundary value or a prompt injection, used to test where an AI agent gives wrong answers."),
    ("Reranker", "A model (such as Cohere Rerank) that re-scores retrieved chunks against the question and keeps the best few (bonus Labs 11 and 12)."),
    ("Semantic chunking", "Cutting documents where the meaning changes (sections, paragraphs) rather than every N characters, so each chunk holds one complete idea."),
    ("Fixed-size chunking", "Cutting documents every N characters, whatever the content; simple, but it can split a fact in two."),
    ("Form Trigger", "An n8n trigger that hosts a web form; each submission starts the workflow with the form's fields."),
    ("Production URL", "The address of a published workflow's form or webhook; it works whenever the workflow is published, unlike the Test URL."),
    ("QR code", "A square barcode that a phone camera turns into a link; here it opens the Lab 1 form."),
    ("MCP", "Model Context Protocol — an open standard through which an agent discovers and calls the tools of an external server, such as Firecrawl's web search and scraping."),
    ("CORS", "Cross-Origin Resource Sharing — the browser rule that lets a web page call another site (n8n) only if that site allows the page's origin."),
    ("Text Classifier", "An n8n node that uses a model to put an input into one of the categories you define and sends it down that category's output."),
    ("Webhook", "A URL that starts an n8n workflow when another system, such as the ERP portal's chat widget, sends it a request; a Respond to Webhook node sends the answer back."),
    ("Multi-agent system", "Several AI agents with different instructions and tools; a router (or an orchestrator agent) decides which one handles each request."),
    ("Router", "The step that sends each request to the right specialist; in Topic 4, n8n's Text Classifier."),
    ("Human in the loop (HITL)", "A design in which a person stays involved in what an AI agent does: here, requests the chatbot can't answer are escalated to a member of staff (Lab 7), and a manager approves or declines a PO application in a form while the workflow waits (Lab 8)."),
    ("Wait node", "An n8n node that pauses a run until a time, a webhook call or a form submission; 'On Form Submitted' gives each run its own form link ($execution.resumeFormUrl), used for the Lab 8 approval."),
    ("OCR", "Optical character recognition — reading the text of a scanned or PDF document; in Lab 10 the Mistral AI node does it."),
    ("Information Extractor", "An n8n node that uses a chat model to fill named fields (attributes) from a text, such as the customer, amount and due date of an invoice."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", "27 July 2026", "Initial release — C978 Build a RAG Chatbot with n8n courseware.", TRAINER),
    ("1.1", "2 December 2026", "ERP class edition — every demo, lab and example re-based on Quorvia ERP, the ERP system of a fictitious electronics company, with a new Quorvia ERP knowledge pack.", TRAINER),
    ("2.0", "2 December 2026", "Restructured into four topics on the Quorvia ERP Portal: AI agents with human approval; a RAG chatbot on 100 purchase-order PDFs; chunking and reranking; a multi-agent assistant with human in the loop and Pinecone. Nine labs with n8n workflow files and system instructions; new slide deck design.", TRAINER),
    ("2.1", "3 December 2026", "Workflows simplified to built-in nodes only (no Code or HTTP Request nodes). Lab 1 now builds a first chat AI agent. Lab 2 ships its own website and mock requisitions in the lab folder. Labs 5-6 test retrieval with a test question and a HIT/MISS check; semantic chunking uses the section-aware Recursive Character Text Splitter.", TRAINER),
    ("2.2", "3 December 2026", "Topic 1 rebuilt around the four parts of an AI agent (model and sampling parameters, memory, tools, instructions) and webhooks; Lab 1 adds tools (Firecrawl web search, Calculator, Date & Time); Lab 2 connects the agent to the website chatbot through a webhook and tests ten edge-case prompts. New concept slides on tokens, embeddings, cosine similarity, vector stores, chunking and reranking. The web search in Labs 1 and 2 uses n8n's HTTP Request tool (Firecrawl), the one exception to the built-in-nodes rule. Bonus Topic 05: an n8n Agent built from a skill file (SKILL.md). Each lab folder now holds a PDF instruction sheet, its workflow and its data; the per-lab websites and the requisition form are replaced by one portal website on GitHub Pages.", TRAINER),
    ("2.3", "3 December 2026", "The Quorvia ERP Portal website also ships as a local copy in the lab files (labs/quorvia-erp-portal/, with its own PO PDFs), beside the online site on GitHub Pages. The webhook labs (2, 4, 7, 8 of v2.3) add a troubleshooting step for a Simple Memory that cannot find the session ID.", TRAINER),
    ("3.0", "3 December 2026", "Four topics: AI Agent and Webhook; Chatbot on the ERP Website; RAG on the website chatbot, with a human-in-the-loop escalation lab; a multi-agent system (Text Classifier router, agents with their own RAG) and an invoice OCR lab. New Lab 1 (form to email, shared as a QR code), Firecrawl MCP on the agent, new Lab 4 (a chatbot website built with ChatGPT). Reranking, semantic chunking and the skill lab move to Bonus: Advanced Topics (Labs 10-12); the orchestrator and Pinecone labs are retired.", TRAINER),
    ("3.1", VERSION_DATE, "Two humans in the loop in Topic 3. Lab 7's escalation email now carries the person's name and email, their request and a summary of the conversation, with Reply-To set to the person. New Lab 8: an AI agent reads a PO application and its quotation image and checks it against the approval matrix; the manager gets the image and an Approve/Decline form (Wait node) and the requester is told the decision. The multi-agent and OCR labs become Labs 9 and 10, the bonus labs 11-13; the OCR form's file field is read by its label.", TRAINER),
    ("3.2", VERSION_DATE, "New slide at the start of Topic 1: Meet n8n, with a current screenshot of the n8n.io homepage and n8n's current logo (n8n.io, December 2026); the logo also appears on the Your n8n Workspace slide. The course is tested on n8n 3.4 (latest release 3.4.3).", TRAINER),
]
