"""
SINGLE SOURCE OF TRUTH — C978 Build a RAG Chatbot with n8n (non-WSQ).
v2.x (ERP edition): every demo, lab and example uses the ERP system of a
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
VERSION      = "v2.3"
VERSION_DATE = "3 December 2026"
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
DAILY_TIMING = "9:00–18:00, optional bonus to 18:30"   # the bonus row is not class time (C978 QA)

LEARNING_OUTCOMES = [
    "LO1: Explain the four parts of an AI agent (the model and its sampling parameters, memory, tools and instructions) and build an AI agent with tools in n8n.",
    "LO2: Connect an AI agent to a website chatbot through a webhook and test it with edge-case prompts that reveal wrong answers.",
    "LO3: Explain how Retrieval-Augmented Generation works (embeddings, vector stores and retrieval) and why chatbots need it.",
    "LO4: Build a RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store and serve it to a website through a webhook.",
    "LO5: Compare fixed-size and semantic chunking and measure their effect on retrieval accuracy.",
    "LO6: Improve retrieval with a reranker and upgrade the website RAG chatbot with semantic chunking and reranking.",
    "LO7: Build a multi-agent system in which an orchestrator agent delegates to a RAG research agent and an email-drafting agent, with a person approving every action.",
    "LO8: Move the knowledge base to a persistent vector database (Pinecone) and plan the steps that take the assistant to production.",
]
LO_TITLES = [
    "AI agent parts",
    "Webhook chatbot",
    "How RAG works",
    "RAG chatbot",
    "Chunking",
    "Reranking",
    "Multi-agent + HITL",
    "Persist & deploy",
]

# ------------------------------------------------------------------ topics
# `concepts` are plain strings ("Title — explanation.") so they render cleanly
# as both slide tiles and Learner-Guide bullets. `weighting` = share of course time.
TOPICS = [
    dict(num=1, code="01",
         title="AI Agents",
         subtitle="From LLM to AI agent · The model and its sampling parameters · Memory · Tools · Instructions · Webhooks: connecting the agent to a website chatbot · Edge cases",
         weighting="21%",
         concepts=[
            "Large language model (LLM) — predicts the next token from everything before it; tokens, the context window, the maximum output and the knowledge cut-off describe any model.",
            "Sampling parameters — temperature, top-p and the maximum number of tokens decide how the model picks each next token: low temperature for repeatable answers, higher for creative wording.",
            "AI agent — a model that reads a request, follows its instructions and decides which tools to call; in n8n the AI Agent node wires the model, memory, tools and instructions together.",
            "Memory — the model remembers nothing between calls; Simple Memory resends the last few turns of the conversation so follow-up questions work.",
            "Tools — functions the agent may call, each with a name and a description that tells the model when to use it: a Calculator for sums, Date & Time for today's date, Firecrawl web search for current public facts.",
            "Instructions — the System Message gives the agent its identity, what it knows, when to use each tool and what it must refuse.",
            "Webhook — a URL that starts a workflow when another system, such as a website's chat widget, sends it data; with a 'Respond to Webhook' node the workflow sends its answer back to the page.",
            "Edge cases — boundary values, GST, arithmetic, made-up facts, rule evasion and prompt injection show where an agent can be wrong; test them before anyone relies on it.",
         ]),
    dict(num=2, code="02",
         title="RAG Chatbot",
         subtitle="Why chatbots need RAG · Embeddings, vector stores and retrieval · Ingesting 100 PO PDFs into the built-in vector store · A RAG chatbot with memory · Serving it to the website",
         weighting="29%",
         concepts=[
            "Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.",
            "Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from current, private, authoritative content.",
            "Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together.",
            "Vector store — a database that holds the vectors and finds the closest matches to a query; n8n's built-in Simple Vector Store keeps them in memory.",
            "Document ingestion — a form uploads the 100 purchase-order PDFs; the Default Data Loader reads each PDF and splits the text into chunks, and each chunk is embedded and inserted into the vector store.",
            "Vector store as a tool — the AI Agent calls the store in retrieve mode ('Search Quorvia POs'), reads the returned chunks and answers from them.",
            "Chat memory — Simple Memory keeps the last few turns of each conversation so follow-up questions work.",
            "Serving the chatbot — a Webhook and a 'Respond to Webhook' node connect the RAG chatbot to the Quorvia ERP Portal's chat widget.",
         ]),
    dict(num=3, code="03",
         title="RAG Chunking and Reranking",
         subtitle="Fixed-size vs semantic chunking · Measuring retrieval with a test set · Reranking with Cohere · Upgrading the website chatbot",
         weighting="25%",
         concepts=[
            "Chunking — how documents are cut into pieces decides what the chatbot can find; a fact split across two chunks may never be retrieved whole.",
            "Fixed-size chunking — cut every N characters; simple and fast, but it can split a sentence, a number or a table row.",
            "Semantic chunking — start a new chunk where the meaning changes, so each chunk holds one complete idea; Lab 5 cuts only at section and line breaks with the Recursive Character Text Splitter, and advanced versions compare sentence embeddings to find the breaks.",
            "Measuring retrieval — ask the same test questions of each setting and count a hit only when a returned chunk comes from the right PO and contains the answer.",
            "Reranking — the vector store returns a wide shortlist (top 20) and a reranker such as Cohere Rerank re-scores each chunk against the question, keeping only the best few.",
            "Trade-offs — semantic chunking costs more embedding calls at ingestion; reranking adds an API call and a little latency to every question.",
         ]),
    dict(num=4, code="04",
         title="Multi-Agent Systems with RAG and Human in the Loop",
         subtitle="Orchestrator and specialist agents · Agents as tools · Human approval of actions · Persistent vector databases (Pinecone) · Going to production",
         weighting="25%",
         concepts=[
            "Multi-agent system — an orchestrator agent splits the work and delegates to specialist agents, each with its own instructions and tools.",
            "Agents as tools — in n8n the 'AI Agent Tool' node lets one agent call another; the orchestrator decides when from the tool's description.",
            "RAG research agent — a specialist that only searches the purchase orders (semantic chunks + reranker) and reports facts with PO numbers.",
            "Email-drafting agent — a specialist that turns those facts into a clear, polite email, and never sends anything itself.",
            "Human in the loop for actions — answers go straight back to the user, but any action (expedite, cancel, chase a supplier) is drafted and sent to a person who must approve it first.",
            "Persistent vector database — Pinecone keeps the vectors in a cloud index, so the knowledge base survives restarts and can be shared by every workflow.",
            "Production checklist — staff sign-in, a specific allowed origin, rate limiting and logging, scheduled re-ingestion, and live ERP data through an API rather than the vector store.",
         ]),
    dict(num=5, code="05",
         title="Bonus: n8n AI Agents with Skills",
         subtitle="n8n Agents (Preview) · Model and instructions · Skills: a SKILL.md file · Web search · Testing the agent in chat",
         weighting="optional, self-paced",
         concepts=[
            "n8n Agents — n8n's Agents area builds an agent without a workflow canvas: a model, instructions, skills and capabilities such as web search and memory.",
            "Skill — a Markdown file, SKILL.md, with a short description that tells the agent WHEN to use it and a body that tells it HOW to do one task.",
            "Instructions vs skills — the instructions are always read; a skill is loaded only when the task matches its description, so an agent can hold many skills without a huge prompt.",
            "Testing an agent — chat with it in 'Test agent', check each answer against the skill, then publish it.",
         ]),
]

# ------------------------------------------------------------------ day themes
DAY_THEMES = {
    1: "Build AI agents in n8n, then a RAG chatbot on 100 purchase orders: improve it with chunking and reranking, and grow it into a multi-agent assistant with human approval",
}

# ------------------------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. The day totals exactly 480 scheduled minutes
# (excluding the 1-hour lunch); the 30 minutes of tea breaks sit inside that, so
# the instructional total is 7.5 hours.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:00","9:20",20,"admin","Welcome, course introduction, ground rules and signing in to your n8n Cloud seat for the labs"),
        ("9:20","9:50",30,"topic","TOPIC 01 — AI Agents: from LLM to AI agent; the model and its sampling parameters; memory; tools (Firecrawl web search, Calculator, Date & Time); instructions; webhooks that connect the agent to a website chatbot; edge cases (concepts + live demo)"),
        ("9:50","10:10",20,"lab","Hands-on: "+lab_titles([1])),
        ("10:10","10:45",35,"lab","Hands-on: "+lab_titles([2])),
        ("10:45","11:00",15,"break","Tea break"),
        ("11:00","11:30",30,"topic","TOPIC 02 — RAG Chatbot: why chatbots need RAG; embeddings, vector stores and retrieval; ingesting 100 purchase-order PDFs into the built-in vector store; the vector store as an agent tool with chat memory; serving the chatbot to a website (concepts + live demo)"),
        ("11:30","12:15",45,"lab","Hands-on: "+lab_titles([3])),
        ("12:15","13:00",45,"lab","Hands-on: "+lab_titles([4])),
        ("13:00","14:00",60,"lunch","Lunch break"),
        ("14:00","14:30",30,"topic","TOPIC 03 — RAG Chunking and Reranking: fixed-size vs semantic chunking; measuring retrieval with a test set; reranking with Cohere; upgrading the website chatbot (concepts + live demo)"),
        ("14:30","15:45",75,"lab","Hands-on: "+lab_titles([5,6,7])),
        ("15:45","16:00",15,"break","Tea break"),
        ("16:00","16:25",25,"topic","TOPIC 04 — Multi-Agent Systems with RAG and Human in the Loop: orchestrator and specialist agents; agents as tools; human approval of actions; persistent vector databases (Pinecone); going to production (concepts + live demo)"),
        ("16:25","17:45",80,"lab","Hands-on: "+lab_titles([8,9])),
        ("17:45","18:00",15,"recap","Course wrap-up, going to production and next steps"),
        ("18:00","18:30",30,"bonus","BONUS (optional, self-paced after class) — TOPIC 05 n8n AI Agents with Skills: "+lab_titles([10])),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What a RAG Chatbot Really Is",
    concepts=[
        "A grounded answerer — instead of guessing from general training, the chatbot answers from your own ERP documents.",
        "Two workflows, one bot — you ingest documents once, then answer questions against them again and again.",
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
        body="This course is hands-on: you build the whole thing in n8n — a chatbot skeleton, a document-ingestion workflow, a grounded AI Agent with memory — then tune its accuracy and embed it on a web page.",
        kicker="THE DESIGN RULE",
    ),
    pillars_title="What You'll Build",
    pillars=[
        ("An n8n workspace", ["An n8n account and canvas", "An OpenAI credential", "A first executed workflow"]),
        ("An AI agent with tools", ["Model, memory, tools, instructions", "Firecrawl web search + Calculator", "On the website chat via a webhook"]),
        ("A RAG chatbot", ["100 PO PDFs in the built-in vector store", "Retrieval tool + chat memory", "Answering on the ERP portal"]),
        ("A multi-agent assistant", ["Semantic chunks + Cohere reranking", "Orchestrator + specialist agents", "Human approval, then Pinecone"]),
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
    "Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 9 hands-on labs and the bonus lab, in the "
    "order you will run them, together with the concepts each lab depends on."
)
LG_INTRO2 = (
    "The labs build a single, connected RAG chatbot for Quorvia Electronics Pte Ltd, a fictitious "
    "electronics manufacturer and distributor that runs its business on an ERP system, Quorvia ERP. The "
    "course follows four topics on the Quorvia ERP Portal website. In Topic 1 you build an AI agent from its four parts "
    "(model, memory, tools and instructions), connect it to the portal's chat widget through a webhook and test it with "
    "edge-case prompts. In Topic 2 you build "
    "the Quorvia ERP Help Assistant, a RAG chatbot that answers questions about 100 purchase orders (PO PDFs exported "
    "from the ERP) and serve it to the portal. In Topic 3 you measure and improve it with semantic chunking and a "
    "Cohere reranker, and in Topic 4 you grow it into a multi-agent assistant with human approval and move its "
    "knowledge base to Pinecone. A bonus topic builds an agent in n8n's Agents area from a skill file (SKILL.md). Each "
    "lab folder holds its instructions (PDF), its n8n workflow and its data; the portal website is online at "
    ""+SITE_URL+" (" + LOCAL_SITE_NOTE + "). "
    "All company names, people, SKUs and figures are fictitious."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a current Chrome or Edge browser.",
        "An n8n workspace: in class, a ready-made n8n Cloud seat with its own workspace URL; the trainer gives you the login. After class, use your own n8n Cloud trial or a self-hosted n8n (Docker).",
        "An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.",
        "A free Firecrawl API key (firecrawl.dev) for the web-search tool in Labs 1 and 2.",
        "A Google (Gmail) account you can connect to n8n — the approval emails in Lab 8 are sent through it, to an address you choose.",
        "Free accounts you sign up for in class: a Cohere trial API key (dashboard.cohere.com, for the reranker in Labs 6–9) and a Pinecone Starter account (app.pinecone.io, for the vector database in Lab 9). No credit card is needed for either.",
        "The supplied lab files: each lab folder holds its instructions (PDF), its n8n workflow (JSON) and its data (the 100 Quorvia purchase-order PDFs from Lab 3 on). The Quorvia ERP Portal website used in Labs 2, 4, 7 and 8 is online at "+SITE_URL+"; "+LOCAL_SITE_NOTE+".",
    ],
    verify_text="Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.",
    verify_code="Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste",
    conventions=[
        "Placeholders such as <YOUR OPENAI KEY>, <YOUR FIRECRAWL API KEY>, <YOUR COHERE TRIAL KEY>, <YOUR PINECONE API KEY> or <YOUR WEBHOOK URL> are replaced with your own values.",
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
    intro="You have built a complete RAG chatbot in n8n across one day — from a first AI agent with tools to a multi-agent ERP assistant on the Quorvia ERP Portal, with a person approving every email it drafts.",
    sections=[
        dict(title="What you built", bullets=[
            "An AI agent with a model, memory, tools (Firecrawl web search, Calculator, Date & Time) and instructions, answering on the Quorvia ERP Portal's chat through a webhook and tested with edge-case prompts.",
            "A RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store, with chat memory, on the portal website.",
            "A measured comparison of fixed-size and semantic chunking, and of retrieval with and without a Cohere reranker.",
            "A multi-agent assistant: an orchestrator, a RAG research agent and an email-drafting agent, with human approval of every action.",
            "A persistent Pinecone knowledge base that survives restarts.",
            "Bonus: an n8n Agent built from a skill file (SKILL.md).",
        ]),
        dict(title="What to do next", bullets=[
            "Point the chatbot at your own ERP's real user guides and policies (non-confidential, with approval).",
            "Compare Pinecone with other persistent stores (Qdrant Cloud, Supabase pgvector) on your own data.",
            "Add a re-ingestion schedule so the chatbot stays up to date as your documents change.",
            "Answer live questions (stock, order status) through an ERP API tool with role-based access, not the vector store.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.",
    "Second pass: rebuild the Lab 1 agent with its tools, the RAG chatbot and the orchestrator with its two specialist agents from memory.",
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
    ("Fixed-size chunking", "Splitting text every N characters regardless of meaning; simple and fast, but it can cut a fact in half."),
    ("Semantic chunking", "Splitting text where the meaning changes, so each chunk holds one complete idea; Lab 5 cuts at section and line breaks with the Recursive Character Text Splitter, and advanced versions compare the embeddings of neighbouring sentences."),
    ("Token", "A small piece of text (a word or part of a word) that a model reads and writes; limits and prices are counted in tokens."),
    ("Temperature", "A sampling parameter: low values make the model pick the likeliest next token (repeatable answers); high values make it more varied."),
    ("Tool", "A function an AI agent may call, such as a calculator or a web search; its description tells the model when to use it."),
    ("Skill", "A SKILL.md file that teaches an agent one task: a short description (when to use it) and a body (how)."),
    ("Edge case", "An unusual input, such as a boundary value or a prompt injection, used to test where an AI agent gives wrong answers."),
    ("Reranker", "A model (such as Cohere Rerank) that re-scores a shortlist of retrieved chunks against the question and keeps only the most relevant."),
    ("Hit rate", "The share of test questions for which the retrieved chunks contain the right answer; used in Labs 5 and 6 to compare settings."),
    ("Pinecone", "A managed cloud vector database; its index keeps vectors after n8n restarts, unlike the in-memory Simple Vector Store."),
    ("Namespace", "A named partition inside a Pinecone index, used here to keep the purchase-order vectors together."),
    ("Webhook", "A URL that starts an n8n workflow when another system, such as the ERP portal's chat widget, sends it a request; a Respond to Webhook node sends the answer back."),
    ("Human in the loop", "A design in which a person must approve an AI-drafted action before the workflow carries it out; in n8n, Gmail 'Send and Wait for Response'."),
    ("Multi-agent system", "Several AI agents with different instructions and tools; an orchestrator agent delegates parts of the work to specialist agents."),
    ("Orchestrator", "The agent that receives the user's request, decides which specialist agents to call and combines their results."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", "27 July 2026", "Initial release — C978 Build a RAG Chatbot with n8n courseware.", TRAINER),
    ("1.1", "2 December 2026", "ERP class edition — every demo, lab and example re-based on Quorvia ERP, the ERP system of a fictitious electronics company, with a new Quorvia ERP knowledge pack.", TRAINER),
    ("2.0", "2 December 2026", "Restructured into four topics on the Quorvia ERP Portal: AI agents with human approval; a RAG chatbot on 100 purchase-order PDFs; chunking and reranking; a multi-agent assistant with human in the loop and Pinecone. Nine labs with n8n workflow files and system instructions; new slide deck design.", TRAINER),
    ("2.1", "3 December 2026", "Workflows simplified to built-in nodes only (no Code or HTTP Request nodes). Lab 1 now builds a first chat AI agent. Lab 2 ships its own website and mock requisitions in the lab folder. Labs 5-6 test retrieval with a test question and a HIT/MISS check; semantic chunking uses the section-aware Recursive Character Text Splitter.", TRAINER),
    ("2.2", VERSION_DATE, "Topic 1 rebuilt around the four parts of an AI agent (model and sampling parameters, memory, tools, instructions) and webhooks; Lab 1 adds tools (Firecrawl web search, Calculator, Date & Time); Lab 2 connects the agent to the website chatbot through a webhook and tests ten edge-case prompts. New concept slides on tokens, embeddings, cosine similarity, vector stores, chunking and reranking. The web search in Labs 1 and 2 uses n8n's HTTP Request tool (Firecrawl), the one exception to the built-in-nodes rule. Bonus Topic 05: an n8n Agent built from a skill file (SKILL.md). Each lab folder now holds a PDF instruction sheet, its workflow and its data; the per-lab websites and the requisition form are replaced by one portal website on GitHub Pages.", TRAINER),
    ("2.3", VERSION_DATE, "The Quorvia ERP Portal website also ships as a local copy in the lab files (labs/quorvia-erp-portal/, with its own PO PDFs), beside the online site on GitHub Pages. The webhook labs (2, 4, 7, 8) add a troubleshooting step for a Simple Memory that cannot find the session ID.", TRAINER),
]
