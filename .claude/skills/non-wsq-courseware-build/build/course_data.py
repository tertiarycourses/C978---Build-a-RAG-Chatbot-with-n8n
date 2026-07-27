"""
SINGLE SOURCE OF TRUTH — C978 Build a RAG Chatbot with n8n (non-WSQ).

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
VERSION      = "v1.0"
VERSION_DATE = "27 July 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 1
MODE         = "Instructor-led, hands-on practical labs"

DARK_THEME = False

# ------------------------------------------------------------------ outcomes
LEARNING_OUTCOMES = [
    "LO1: Explain what Retrieval-Augmented Generation (RAG) is and why chatbots need it to give accurate, grounded answers.",
    "LO2: Describe how RAG works — embeddings, vector stores and retrieval — and identify real-world RAG chatbot use cases.",
    "LO3: Navigate n8n and identify the workflows, nodes and AI Agent components used to build a chatbot.",
    "LO4: Design a RAG chatbot by choosing knowledge sources, planning chunking and writing a grounded system prompt.",
    "LO5: Build an n8n chatbot workflow with a Chat Trigger, an AI Agent and a chat model.",
    "LO6: Ingest documents into a vector store and connect it to the AI Agent as a knowledge base with chat memory.",
    "LO7: Test and improve the answer accuracy of a RAG chatbot and reduce hallucination.",
    "LO8: Deploy and embed a working RAG chatbot on a website.",
]
LO_TITLES = [
    "What RAG is",
    "How RAG works",
    "Navigate n8n",
    "Design the chatbot",
    "Build the skeleton",
    "Ground with knowledge",
    "Test & improve",
    "Deploy & embed",
]

# ------------------------------------------------------------------ topics
# `concepts` are plain strings ("Title — explanation.") so they render cleanly
# as both slide tiles and Learner-Guide bullets. `weighting` = share of course time.
TOPICS = [
    dict(num=1, code="01",
         title="Understanding RAG Chatbots",
         subtitle="What RAG is and why chatbots need it · Embeddings, vector stores and retrieval · Use cases · Introduction to n8n · Designing a RAG chatbot",
         weighting="40%",
         concepts=[
            "Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.",
            "Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from your current, private, authoritative content instead.",
            "Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together in vector space.",
            "Vector stores — a database that holds those embedding vectors and finds the closest matches to a query quickly.",
            "Retrieval — at question time the user's query is embedded and the vector store returns the most similar chunks, which are handed to the model as context.",
            "RAG chatbot use cases — customer support, internal knowledge bases and FAQs, product and policy Q&A, and onboarding assistants.",
            "Introduction to n8n — a visual workflow tool where you build automations, including chatbots, by connecting nodes on a canvas instead of writing code.",
            "AI Agent components in n8n — the AI Agent node orchestrates a chat model, tools (including a vector store) and memory to answer conversationally.",
            "Designing a RAG chatbot — decide your knowledge sources, how to split (chunk) them, and a system prompt that tells the agent to answer only from the retrieved context.",
         ]),
    dict(num=2, code="02",
         title="Building a RAG Chatbot with n8n",
         subtitle="Chat Trigger and AI Agent · Ingesting documents into a vector store · Chat memory · Testing and improving accuracy · Deploying and embedding on a website",
         weighting="60%",
         concepts=[
            "Chat Trigger — the 'When chat message received' node starts the workflow whenever a user sends a message and gives you n8n's built-in chat window for testing.",
            "AI Agent node — the brain of the chatbot; it reads the user message, decides what to do, calls its chat model and tools, and returns the reply.",
            "Chat model — the LLM connected to the AI Agent (for example OpenAI gpt-4o-mini) that actually writes the words of each answer.",
            "Document ingestion — a separate workflow loads your files, splits them into chunks, embeds each chunk, and inserts the vectors into the vector store.",
            "Chunking — the Recursive Character Text Splitter breaks long documents into small, slightly overlapping chunks that retrieve well and fit the model's context.",
            "Vector store as a tool — the AI Agent uses the vector store in retrieve mode as a tool, fetching the most relevant chunks before it answers.",
            "Chat memory — the Simple Memory node remembers earlier turns of the conversation so the chatbot handles follow-up questions naturally.",
            "Accuracy and grounding — you improve answers by tuning chunk size and overlap, how many chunks are retrieved, and a system prompt that forbids answering beyond the documents.",
            "Deployment — activating the workflow gives a hosted chat URL and an embeddable chat widget you can place on any website.",
         ]),
]

# ------------------------------------------------------------------ day themes
DAY_THEMES = {
    1: "Understand how RAG chatbots work, then build, ground, tune and deploy one end to end in n8n",
}

# ------------------------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. The day totals exactly 480 scheduled minutes
# (excluding the 1-hour lunch); the 30 minutes of tea breaks sit inside that, so
# the instructional total is 7.5 hours.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:00","9:20",20,"admin","Welcome, course introduction, ground rules and setting up your n8n account for the labs"),
        ("9:20","10:05",45,"topic","TOPIC 01 — Understanding RAG Chatbots: what Retrieval-Augmented Generation is and why chatbots need it; how RAG works with embeddings, vector stores and retrieval; RAG chatbot use cases; introduction to n8n workflows, nodes and AI Agent components; designing a RAG chatbot (concepts + live demo)"),
        ("10:05","10:45",40,"lab","Hands-on: "+lab_titles([1])),
        ("10:45","11:00",15,"break","Tea break"),
        ("11:00","13:00",120,"lab","Hands-on: "+lab_titles([2,3])),
        ("13:00","14:00",60,"lunch","Lunch break"),
        ("14:00","14:45",45,"topic","TOPIC 02 — Building a RAG Chatbot with n8n: setting up an n8n chatbot workflow with a Chat Trigger and AI Agent; ingesting your documents into a vector store; connecting the AI Agent to your knowledge base with chat memory; testing and improving answer accuracy; deploying and embedding your chatbot on a website (concepts + live demo)"),
        ("14:45","15:45",60,"lab","Hands-on: "+lab_titles([4,5])),
        ("15:45","16:00",15,"break","Tea break"),
        ("16:00","17:50",110,"lab","Hands-on: "+lab_titles([6,7,8])),
        ("17:50","18:00",10,"recap","Course wrap-up, going to production and next steps"),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What a RAG Chatbot Really Is",
    concepts=[
        "A grounded answerer — instead of guessing from general training, the chatbot answers from your own documents.",
        "Two workflows, one bot — you ingest documents once, then answer questions against them again and again.",
        "Built with nodes, not code — everything is assembled visually on the n8n canvas, so no programming is required.",
        "Honest by design — a good RAG chatbot says 'I don't know' when the answer is not in your knowledge base.",
    ],
    framework_title="The RAG Loop",
    framework=[
        ("Ingest", "Load your documents, split them into chunks and store their embeddings in a vector store."),
        ("Embed the query", "When a user asks a question, turn the question into a vector too."),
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
        ("A chatbot skeleton", ["A Chat Trigger", "An AI Agent node", "A connected chat model"]),
        ("A knowledge base", ["A document-ingestion workflow", "Chunked, embedded documents", "A populated vector store"]),
        ("A deployed RAG bot", ["Retrieval tool + chat memory", "Tuned, tested answers", "An embeddable website widget"]),
    ],
    arc_title="How Every Lab Works",
    arc=[
        "The trainer demonstrates the n8n technique on the shared Summit Gear example.",
        "You build it yourself on your own n8n canvas using the supplied Summit Gear knowledge pack.",
        "You verify the result against the lab's explicit 'Test it' check.",
        "You inspect the execution data in n8n to see exactly what each node did.",
        "You keep the working workflow — it becomes the next building block of your chatbot.",
    ],
)

# ------------------------------------------------------------------ LG content
LG_INTRO = (
    "This Learner Guide accompanies the Build a RAG Chatbot with n8n (C978) course, conducted by "
    "Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 8 hands-on labs, in the "
    "order you will run them, together with the concepts each lab depends on."
)
LG_INTRO2 = (
    "The labs build a single, connected RAG chatbot for a fictional outdoor-gear retailer, Summit Gear, "
    "that answers customer questions from the company's product manuals, shipping and returns policy and "
    "FAQ. You start it in Lab 1 and add one piece in every lab until, in Lab 8, it is a grounded, "
    "tuned chatbot embedded on a web page. A Summit Gear knowledge pack is supplied; you may substitute "
    "your own non-confidential documents wherever you prefer."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a current Chrome or Edge browser.",
        "An n8n account — a free n8n Cloud trial (sign up at n8n.io) or a self-hosted n8n instance. The trainer will confirm access at the start of the day.",
        "An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.",
        "The supplied Summit Gear knowledge pack (product manual, shipping and returns policy, and FAQ) — or a few of your own non-confidential documents to use instead.",
    ],
    verify_text="Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.",
    verify_code="Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste",
    conventions=[
        "Placeholders such as <YOUR OPENAI KEY> or <YOUR CHAT URL> are replaced with your own values.",
        "Node names are shown exactly as they appear in n8n's node search, e.g. 'When chat message received', 'AI Agent', 'Simple Vector Store'.",
        "Every lab ends with a 'Test it' step — an explicit check that the workflow does the right thing before you move on.",
        "Never paste real passwords, customer data or secrets into a document you ingest or into a chat message; use the supplied sample data if in doubt.",
    ],
)
LAB_NOTE = (
    "Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — "
    "never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit "
    "Gear sample data rather than confidential material."
)
LG_WRAPUP = dict(
    title="Wrap-Up",
    intro="You have built a complete RAG chatbot in n8n across one day — from an empty canvas to a grounded, tuned bot embedded on a web page.",
    sections=[
        dict(title="What you built", bullets=[
            "An n8n workspace with an OpenAI credential and a first executed workflow.",
            "A chatbot skeleton — Chat Trigger, AI Agent and chat model — answering conversationally.",
            "A document-ingestion workflow that chunks, embeds and stores the Summit Gear knowledge base in a vector store.",
            "A grounded AI Agent that retrieves from the vector store and remembers the conversation with chat memory.",
            "A tuned, tested chatbot deployed as a hosted chat and embedded as a widget on a web page.",
        ]),
        dict(title="What to do next", bullets=[
            "Point the chatbot at a real, non-confidential knowledge base from your own organisation.",
            "Move from the in-memory Simple Vector Store to a persistent store (such as Supabase, Qdrant or Pinecone) for production.",
            "Add a re-ingestion schedule so the chatbot stays up to date as your documents change.",
            "Add access control, rate limits and logging before you put the chatbot in front of real users.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.",
    "Second pass: rebuild the chatbot skeleton, ingestion workflow and grounded agent from memory.",
    "Apply the technique to a real, non-confidential knowledge base from your own organisation.",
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
    ("Embed widget", "The n8n chat widget you place on a website so visitors can talk to your chatbot."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", VERSION_DATE, "Initial release — C978 Build a RAG Chatbot with n8n courseware.", TRAINER),
]
