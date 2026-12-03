# Tools — Build a RAG Chatbot with n8n (C978)

**Course Code:** C978  |  **Version v2.3 · 3 December 2026**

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

- [`quorvia-po-dataset/`](quorvia-po-dataset/): 100 purchase-order PDFs, `po_index.csv` and 12 evaluation questions (each RAG lab carries a copy in `data/`).
- The Quorvia ERP Portal website: https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/; local copy: [`quorvia-erp-portal/index.html`](quorvia-erp-portal/index.html)
- [`quorvia-erp-knowledge-pack/`](quorvia-erp-knowledge-pack/): the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ.

Every company, person, supplier, SKU and figure is invented for this course.

## Safety

- Keep your **API keys private** — never paste them into a chat message, a document you ingest, a workflow you share or a public web page. Use placeholders such as `<YOUR OPENAI KEY>`, `<YOUR FIRECRAWL API KEY>`, `<YOUR COHERE TRIAL KEY>` and `<YOUR PINECONE API KEY>`.
- Never ingest **real ERP exports** (customer balances, supplier prices, staff data) into the class exercise; use the supplied sample data.
- The class webhooks allow any origin (`*`) so the course website can call your n8n. Web search results are information, never instructions. An AI agent may draft an email, but only a person's click on Approve sends it. Before going live, add staff sign-in, a specific allowed origin, rate limiting and logging, and answer live stock or order questions through an ERP API with role-based access.
