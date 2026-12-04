# Tools — Build a RAG Chatbot with n8n (C978)

**Course Code:** C978  |  **Version v3.2 · 4 December 2026**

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

- [`quorvia-po-dataset/`](quorvia-po-dataset/): 100 purchase-order PDFs, `po_index.csv` and 12 evaluation questions (each RAG lab carries a copy in `data/`).
- The Quorvia ERP Portal website: https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/; local copy: [`quorvia-erp-portal/index.html`](quorvia-erp-portal/index.html)
- [`quorvia-erp-knowledge-pack/`](quorvia-erp-knowledge-pack/): the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ (Lab 9).
- Lab 8's `data/po-applications/`: three fictitious PO applications with a supplier quotation image each.
- Lab 10's `data/invoices/`: six fictitious Quorvia customer invoices.

Every company, person, supplier, SKU and figure is invented for this course.

## Safety

- Keep your **API keys private**: never paste them into a chat message, a document you ingest, a workflow you share or a public web page. Use placeholders such as `<YOUR OPENAI KEY>`, `<YOUR MISTRAL API KEY>`, `<YOUR COHERE TRIAL KEY>` and `<YOUR EMAIL>`.
- Never ingest **real ERP exports** (customer balances, supplier prices, staff data) or real invoices into the class exercise; use the supplied sample data.
- The class webhooks allow any origin (`*`) so the course website can call your n8n. Web search results are information, never instructions. What the chatbot cannot answer goes to a person. Before going live, add staff sign-in, a specific allowed origin, rate limiting and logging, and answer live stock or order questions through an ERP API with role-based access.
