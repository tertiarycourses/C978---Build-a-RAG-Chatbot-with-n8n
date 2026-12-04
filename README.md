<div align="center">

# Build a RAG Chatbot with n8n

[![Course](https://img.shields.io/badge/Course-C978-1f6feb?style=for-the-badge)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)
[![Duration](https://img.shields.io/badge/Duration-1_day_7_5_instructional_hours-5E5E5E?style=for-the-badge)](#course-toolkit)
[![Labs](https://img.shields.io/badge/Labs-10_%2B_3_bonus-34d399?style=for-the-badge)](labs/README.md)
[![Website](https://img.shields.io/badge/Lab_website-GitHub_Pages-0f766e?style=for-the-badge)](https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/)
[![License](https://img.shields.io/badge/License-Educational-fbbf24?style=for-the-badge)](#license)

**Build a form-to-email workflow and an AI agent with tools, put the agent on a website chatbot, give it RAG on 100 purchase orders with two humans in the loop (escalation and approval), then route questions to specialist agents and read invoices with OCR, in 10 hands-on n8n labs and 3 bonus labs.**

[📘 Course Page](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html) · [🌐 Lab Website](https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/) · [🧪 Hands-On Labs](labs/README.md) · [📖 Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>) · [🐛 Report Bug](https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n/issues) · [💡 Request Feature](https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n/issues)

</div>

> [!NOTE]
> **These are the official hands-on lab materials for the commercial course:**
> ### 🎓 Build a RAG Chatbot with n8n
> **Course Code:** `C978` · by Tertiary Courses / Tertiary Infotech<br>
> **Programme:** non-WSQ (no assessment)<br>
> **Duration:** 1 day · 7.5 instructional hours<br>
> **Register:** [View course details and register](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)

---

## Lab Website

The labs share one website, the **Quorvia ERP Portal**, published with GitHub Pages:

### 🌐 https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/

Open it, click **⚙ Setup**, paste your n8n **Chat Webhook** Production URL (Labs 3, 6, 7, 9 and 12) and, for Lab 7, your own email for the escalations. The settings stay in your browser. The site also lists the 100 purchase orders and links each PDF.

**Local copy:** the same website is in [`labs/quorvia-erp-portal/`](labs/quorvia-erp-portal/) with its own copy of the PO PDFs. Open its `index.html` in Chrome or Edge. Browsing works offline; the chat needs internet to reach your n8n webhook. The local copy and the online site keep separate Setup settings.

---

## Lab Activities

The labs follow one case company, the fictitious **Quorvia Electronics Pte Ltd**, and its **Quorvia ERP Portal**. Complete them in order. Each lab folder holds:

- `lab-NN-instructions.pdf`: the step-by-step instructions, with a screenshot of the finished workflow;
- `workflow-lab-NN-*.json`: the finished n8n workflow to import and compare;
- the lab's data: `data/` (the 100 PO PDFs and the answer key) in the RAG labs, `mock-data/` (edge-case prompts) in Lab 3, `data/po-applications/` (three quotation images) in Lab 8, `data/invoices/` in Lab 10, `skill/SKILL.md` in Lab 13.

| # | Activity | Outcome |
|---:|----------|---------|
| **1** | [Build a Form That Emails You, and Share It with a QR Code](labs/lab-01-build-a-form-that-emails-you-and-share-it-with-a-qr-code/lab-01-instructions.pdf) | An n8n form that emails each enquiry to you through Gmail, published, with its Production URL turned into a QR code with ChatGPT. |
| **2** | [Build Your First AI Agent: Model, Memory, Tools (Firecrawl MCP) and Instructions](labs/lab-02-build-your-first-ai-agent-model-memory-tools-firecrawl-mcp-a/lab-02-instructions.pdf) | An AI agent with its four parts: an OpenAI model and its temperature, Simple Memory, tools (Calculator, Date & Time, the Firecrawl MCP server for web search) and a System Message. |
| **3** | [Put the AI Agent on the ERP Website Chatbot with a Webhook and Test Edge Cases](labs/lab-03-put-the-ai-agent-on-the-erp-website-chatbot-with-a-webhook-a/lab-03-instructions.pdf) | The same agent behind the Quorvia ERP Portal's chat through a webhook, then tested with edge-case prompts that try to make it answer wrongly. |
| **4** | [Build Your Own Chatbot Website with ChatGPT and Connect It to the Webhook](labs/lab-04-build-your-own-chatbot-website-with-chatgpt-and-connect-it-t/lab-04-instructions.pdf) | Your own chatbot web page, made with ChatGPT, with the workflow's Production webhook URL in its settings. |
| **5** | [Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](labs/lab-05-build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in/lab-05-instructions.pdf) | 100 purchase-order PDFs in n8n's built-in Simple Vector Store (one PO per chunk, top 15), answered in n8n's chat. |
| **6** | [Add RAG to the Chatbot on the Quorvia ERP Portal Website](labs/lab-06-add-rag-to-the-chatbot-on-the-quorvia-erp-portal-website/lab-06-instructions.pdf) | The RAG chatbot served to the portal's chat widget through a webhook. |
| **7** | [Add a Human in the Loop: Escalate What the RAG Chatbot Can't Answer to a Person](labs/lab-07-add-a-human-in-the-loop-escalate-what-the-rag-chatbot-can-t/lab-07-instructions.pdf) | Human in the loop: what the chatbot can't answer, it escalates by email to a person, with the user's name, email, request and a summary of the chat (Reply-To is the user). |
| **8** | [Add a Human in the Loop: a Manager Approves or Declines a PO Application from Its Quotation Image](labs/lab-08-add-a-human-in-the-loop-a-manager-approves-or-declines-a-po/lab-08-instructions.pdf) | Human in the loop: an AI agent checks a PO application against its quotation image, emails the manager the image and a summary, waits for Approve or Decline, then tells the requester. |
| **9** | [Build a Multi-Agent System on the ERP Website: a Text Classifier Routes to Agents with Their Own RAG](labs/lab-09-build-a-multi-agent-system-on-the-erp-website-a-text-classif/lab-09-instructions.pdf) | A Text Classifier routes each question to a PO Agent or an ERP Help Agent, each with its own vector store, or to a fixed fallback reply. |
| **10** | [Read Invoices with OCR: Extract, Classify and Log Them to Google Sheets](labs/lab-10-read-invoices-with-ocr-extract-classify-and-log-them-to-goog/lab-10-instructions.pdf) | An invoice PDF read with Mistral OCR, its fields extracted and classified paid or overdue, and one row added to a Google Sheet. |
| **11** | [Improve Retrieval with Reranking: Add a Cohere Reranker](labs/lab-11-improve-retrieval-with-reranking-add-a-cohere-reranker/lab-11-instructions.pdf) | Bonus: the top 4 with and without a Cohere reranker, scored HIT or MISS on test questions. |
| **12** | [Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](labs/lab-12-upgrade-the-website-rag-chatbot-with-semantic-chunking-and-r/lab-12-instructions.pdf) | Bonus: the website chatbot upgraded with semantic chunks and a Cohere reranker (20 candidates, best 5). |
| **13** | [Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](labs/lab-13-create-an-n8n-ai-agent-with-a-skill-skill-md-and-chat-with-i/lab-13-instructions.pdf) | Bonus: an n8n Agent (Preview) with an uploaded SKILL.md, web search and a test chat. |

---

## About

This repository contains the lab and courseware package for **Build a RAG Chatbot with n8n** (**C978**) by Tertiary Courses / Tertiary Infotech, version 3.1. The day has four topics and an optional bonus section:

1. **AI Agent and Webhook:** workflows, triggers and actions (a form that emails you, shared as a QR code); the four parts of an agent (model and sampling parameters, memory, tools including the Firecrawl MCP server, instructions).
2. **Chatbot with an AI Agent on the ERP Website:** webhooks, Respond to Webhook, CORS and session IDs, edge cases, and a chatbot website you build with ChatGPT.
3. **RAG: Add Knowledge to the ERP Website Chatbot:** tokens, embeddings and vector stores; 100 purchase-order PDFs (one PO per chunk) in n8n's built-in vector store, served to the website; two humans in the loop: escalating what it can't answer, and a manager approving a PO application from its quotation image.
4. **Multi-Agent System:** a Text Classifier routes each question to agents with their own RAG, plus invoice OCR into Google Sheets.
5. **Bonus: Advanced Topics:** semantic chunking, measuring retrieval, Cohere reranking, and an n8n Agent with a skill (SKILL.md).

### What you'll learn

- Build an n8n workflow from a trigger to an action, and share its production URL as a QR code.
- Explain and build the four parts of an AI agent in n8n, with tools such as the Firecrawl MCP server.
- Connect an agent to a website, including one you build with ChatGPT, through a webhook, and test edge cases.
- Build and serve a RAG chatbot on 100 purchase orders, escalate what it can't answer to a person, and have a manager approve a request in the loop.
- Route questions to specialist agents with a Text Classifier, and read invoices with OCR into a sheet.

> 📖 **Full walkthrough:** see the [Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>) and the [lab index](labs/README.md). The slides ([PDF](courseware/Build%20a%20RAG%20Chatbot%20with%20n8n%20%28C978%29-v3.1.pdf)), Learner Guide and Lesson Plan are in [courseware/](courseware/).

---

## Course Toolkit

| Category | Details |
|----------|---------|
| **Duration** | 1 day · 7.5 instructional hours (bonus topic optional, after class) |
| **Delivery** | Instructor-led, hands-on practical labs |
| **Core tools** | n8n, OpenAI, Firecrawl MCP (web search), Gmail, ChatGPT, Mistral AI (OCR), Google Sheets, Cohere (bonus reranking) |
| **Practical work** | 10 connected labs and 3 bonus labs, each with its instructions PDF |
| **Data** | 100 sample PO PDFs with an answer key, three PO applications with quotation images, six sample invoices, edge-case prompts, a skill file, the Quorvia ERP Portal website |

---

## Learning Journey

```text
Topic 1  AI Agent and Webhook          Lab 1 form to email + QR code · Lab 2 first AI agent (memory, tools, Firecrawl MCP)
Topic 2  Chatbot on the ERP Website    Lab 3 agent on the portal chat + edge cases · Lab 4 your own website made with ChatGPT
Topic 3  RAG: Add Knowledge           Lab 5 100 POs + chat · Lab 6 RAG on the portal · Lab 7 escalation · Lab 8 manager approval
Topic 4  Multi-Agent System            Lab 9 Text Classifier router + agents with their own RAG · Lab 10 invoice OCR
Bonus    Advanced Topics               Lab 11 reranking · Lab 12 semantic chunking + rerank chatbot · Lab 13 agent with a SKILL.md
```

---

## Project Structure

```text
C978-Build-a-RAG-Chatbot-with-n8n/
├── README.md
├── LG-Build a RAG Chatbot with n8n (C978).md
├── docs/                               # the lab website (GitHub Pages) + the 100 PO PDFs
├── labs/
│   ├── README.md                       # lab index
│   ├── lab-01-… to lab-13-…/           # lab-NN-instructions.pdf + workflow JSON + data/ or mock-data/ or skill/
│   ├── quorvia-erp-portal/             # local copy of the lab website (open index.html)
│   ├── quorvia-po-dataset/             # 100 PO PDFs, po_index.csv, eval questions
│   ├── quorvia-erp-knowledge-pack/
│   └── tools.md                        # accounts and keys you need
└── courseware/                         # slides (PPTX + PDF), Learner Guide, Lesson Plan
```

---

## Getting Started

### Prerequisites

- An n8n Cloud account (the Firecrawl MCP connection is n8n Cloud only), an OpenAI API key, a Google account (Gmail in Labs 1, 7 and 8, Google Sheets in Lab 10), ChatGPT (Labs 1 and 4), a free Mistral AI key (Lab 10) and, for the bonus labs, a free Cohere key. See [`labs/tools.md`](labs/tools.md).
- A modern web browser. Never paste API keys into slides, files or chat: they go into n8n credentials only.

### 1. Clone the repository

```bash
git clone https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n.git
cd C978-Build-a-RAG-Chatbot-with-n8n
```

### 2. Open the lab index

Start with [labs/README.md](labs/README.md), then complete Labs 1–10 in order; Labs 11–13 are optional bonus labs. In n8n, **⋯ → Import from File** loads a lab's workflow JSON; select your own credentials on each node that shows a warning.

### 3. Open the website

Open https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/, click **⚙ Setup** and paste your n8n webhook URL. Or open the local copy, `labs/quorvia-erp-portal/index.html`.

---

## Contributing

Contributions, corrections and improvements are welcome:

1. **Fork** the repository.
2. Create a feature branch: `git checkout -b feature/my-improvement`.
3. Commit your changes: `git commit -m "Add my improvement"`.
4. Push the branch: `git push origin feature/my-improvement`.
5. Open a **Pull Request**.

Found a bug or have an idea? Open an [issue](https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n/issues).

---

## What is published here

This public repository holds the learner package of version 3.1: the slides (PPTX and PDF), the Lesson Plan and Learner Guide (DOCX and PDF), the Learner Guide in Markdown, every lab folder, the sample data and the lab website (online, and as a local copy in `labs/quorvia-erp-portal/`). Superseded versions, class-only material (the class n8n seat logins) and API keys are never published; every key in the labs is a placeholder such as `<YOUR OPENAI KEY>`.

---

## License

This material is provided for **educational use** as part of the commercial course **Build a RAG Chatbot with n8n (C978)**. © Tertiary Infotech Academy Pte Ltd All rights reserved. Every company, person, supplier and figure in the labs is fictitious.

---

## Developed By

**Tertiary Infotech Academy Pte Ltd** — [Tertiary Courses](https://www.tertiarycourses.com.sg)<br>
Course: [Build a RAG Chatbot with n8n (C978)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)
