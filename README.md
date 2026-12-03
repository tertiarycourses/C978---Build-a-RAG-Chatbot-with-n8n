<div align="center">

# Build a RAG Chatbot with n8n

[![Course](https://img.shields.io/badge/Course-C978-1f6feb?style=for-the-badge)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)
[![Duration](https://img.shields.io/badge/Duration-1_day_7_5_instructional_hours-5E5E5E?style=for-the-badge)](#course-toolkit)
[![Labs](https://img.shields.io/badge/Labs-9_%2B_bonus-34d399?style=for-the-badge)](labs/README.md)
[![Website](https://img.shields.io/badge/Lab_website-GitHub_Pages-0f766e?style=for-the-badge)](https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/)
[![License](https://img.shields.io/badge/License-Educational-fbbf24?style=for-the-badge)](#license)

**Build an AI agent with tools, put it behind a website chat, then a RAG chatbot on 100 purchase orders, better retrieval with chunking and reranking, and a multi-agent assistant with human approval, in 9 hands-on n8n labs and a bonus.**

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

Open it, click **⚙ Setup**, paste your n8n **Chat Webhook** Production URL (Labs 2, 4, 7 and 8) and, for Lab 8, your own email as the approver. The settings stay in your browser. The site also lists the 100 purchase orders and links each PDF.

**Local copy:** the same website is in [`labs/quorvia-erp-portal/`](labs/quorvia-erp-portal/) with its own copy of the PO PDFs. Open its `index.html` in Chrome or Edge. Browsing works offline; the chat needs internet to reach your n8n webhook. The local copy and the online site keep separate Setup settings.

---

## Lab Activities

The labs follow one case company, the fictitious **Quorvia Electronics Pte Ltd**, and its **Quorvia ERP Portal**. Complete them in order. Each lab folder holds:

- `lab-NN-instructions.pdf`: the step-by-step instructions, with a screenshot of the finished workflow;
- `workflow-lab-NN-*.json`: the finished n8n workflow to import and compare;
- the lab's data: `data/` (the 100 PO PDFs and the answer key) in the RAG labs, `mock-data/` (edge-case prompts) in Lab 2, `skill/SKILL.md` in Lab 10.

| # | Activity | Outcome |
|---:|----------|---------|
| **1** | [Build Your First AI Agent: Model, Memory, Tools and Instructions](labs/lab-01-build-your-first-ai-agent-model-memory-tools-and-instruction/lab-01-instructions.pdf) | An AI agent with its four parts: an OpenAI model and its sampling temperature, Simple Memory, three tools (Calculator, Date & Time, Firecrawl web search) and a System Message. |
| **2** | [Connect the AI Agent to the Website Chatbot with a Webhook and Test Edge Cases](labs/lab-02-connect-the-ai-agent-to-the-website-chatbot-with-a-webhook-a/lab-02-instructions.pdf) | The same agent behind the website's chat through a webhook, then tested with ten edge-case prompts that try to make it answer wrongly. |
| **3** | [Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](labs/lab-03-build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in/lab-03-instructions.pdf) | 100 purchase-order PDFs in n8n's built-in Simple Vector Store, answered in n8n's chat. |
| **4** | [Connect the Quorvia ERP Portal Website to the RAG Chatbot](labs/lab-04-connect-the-quorvia-erp-portal-website-to-the-rag-chatbot/lab-04-instructions.pdf) | The RAG chatbot served to the website's chat widget through a webhook. |
| **5** | [Compare Chunking Strategies — Fixed-Size vs Semantic Chunking](labs/lab-05-compare-chunking-strategies-fixed-size-vs-semantic-chunking/lab-05-instructions.pdf) | Fixed-size against semantic chunking on the same questions, each marked HIT or MISS. |
| **6** | [Improve Retrieval with Reranking — Add a Cohere Reranker](labs/lab-06-improve-retrieval-with-reranking-add-a-cohere-reranker/lab-06-instructions.pdf) | A Cohere reranker: the top 4 with and without it. |
| **7** | [Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](labs/lab-07-upgrade-the-website-rag-chatbot-with-semantic-chunking-and-r/lab-07-instructions.pdf) | The website chatbot upgraded with semantic chunks and reranking. |
| **8** | [Build a Multi-Agent RAG Assistant with Human-in-the-Loop Approval](labs/lab-08-build-a-multi-agent-rag-assistant-with-human-in-the-loop-app/lab-08-instructions.pdf) | An Orchestrator, a PO Research Agent and an Email Drafting Agent; every email waits for a person to approve it in Gmail. |
| **9** | [Move to a Persistent Vector Database — Pinecone](labs/lab-09-move-to-a-persistent-vector-database-pinecone/lab-09-instructions.pdf) | The PO knowledge base in a Pinecone index that survives restarts. |
| **10** | [Bonus: Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](labs/lab-10-bonus-create-an-n8n-ai-agent-with-a-skill-skill-md-and-chat/lab-10-instructions.pdf) | Bonus: an n8n Agent (Preview) with an uploaded SKILL.md, web search and a test chat. |

---

## About

This repository contains the lab and courseware package for **Build a RAG Chatbot with n8n** (**C978**) by Tertiary Courses / Tertiary Infotech, version 2.3. The day has four topics and an optional bonus:

1. **AI Agents:** the four parts of an agent (model and sampling parameters, memory, tools, instructions), a webhook that connects it to a website chat, and edge cases.
2. **RAG Chatbot:** tokens, embeddings, cosine similarity and vector stores; 100 purchase-order PDFs in n8n's built-in vector store, served to the website.
3. **RAG Chunking and Reranking:** fixed vs semantic chunking and a Cohere reranker, tested on questions with known answers.
4. **Multi-Agent Systems with RAG and Human in the Loop:** an orchestrator, two specialist agents and Gmail approval, then Pinecone.
5. **Bonus: n8n AI Agents with Skills:** create an n8n Agent, upload a SKILL.md and chat with it.

### What you'll learn

- Explain and build the four parts of an AI agent in n8n, with tools such as Firecrawl web search.
- Connect an agent to a website through a webhook and test it with edge-case prompts.
- Build and serve a RAG chatbot, then measure and improve its retrieval with chunking and reranking.
- Combine several agents with human-in-the-loop approval, and move the knowledge base to Pinecone.

> 📖 **Full walkthrough:** see the [Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>) and the [lab index](labs/README.md). The slides ([PDF](courseware/Build%20a%20RAG%20Chatbot%20with%20n8n%20%28C978%29-v2.3.pdf)), Learner Guide and Lesson Plan are in [courseware/](courseware/).

---

## Course Toolkit

| Category | Details |
|----------|---------|
| **Duration** | 1 day · 7.5 instructional hours (bonus topic optional, after class) |
| **Delivery** | Instructor-led, hands-on practical labs |
| **Core tools** | n8n, OpenAI, Firecrawl (web search), Cohere (reranking), Pinecone, Gmail |
| **Practical work** | 9 connected labs and a bonus lab, each with its instructions PDF |
| **Data** | 100 sample PO PDFs with an answer key, edge-case prompts, a skill file, the Quorvia ERP Portal website |

---

## Learning Journey

```text
Topic 1  AI Agents                     Lab 1 agent: model, memory, tools, instructions · Lab 2 webhook chatbot + edge cases
Topic 2  RAG Chatbot                   Lab 3 100 POs + chat · Lab 4 website chatbot
Topic 3  Chunking and Reranking        Lab 5 chunking · Lab 6 reranking · Lab 7 website upgrade
Topic 4  Multi-Agent + Human in Loop   Lab 8 multi-agent approval · Lab 9 Pinecone
Topic 5  Bonus: n8n Agents + Skills    Lab 10 agent with a SKILL.md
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
│   ├── lab-01-… to lab-10-…/           # lab-NN-instructions.pdf + workflow JSON + data/ or mock-data/ or skill/
│   ├── quorvia-erp-portal/             # local copy of the lab website (open index.html)
│   ├── quorvia-po-dataset/             # 100 PO PDFs, po_index.csv, eval questions
│   ├── quorvia-erp-knowledge-pack/
│   └── tools.md                        # accounts and keys you need
└── courseware/                         # slides (PPTX + PDF), Learner Guide, Lesson Plan
```

---

## Getting Started

### Prerequisites

- An n8n account (n8n Cloud or self-hosted), an OpenAI API key, a free Firecrawl key (Labs 1–2), free Cohere and Pinecone keys, and a Google account for Gmail (Lab 8). See [`labs/tools.md`](labs/tools.md).
- A modern web browser. Never paste API keys into slides, files or chat: they go into n8n credentials only.

### 1. Clone the repository

```bash
git clone https://github.com/tertiarycourses/C978-Build-a-RAG-Chatbot-with-n8n.git
cd C978-Build-a-RAG-Chatbot-with-n8n
```

### 2. Open the lab index

Start with [labs/README.md](labs/README.md), then complete Labs 1–9 in order. In n8n, **⋯ → Import from File** loads a lab's workflow JSON; select your own credentials on each node that shows a warning.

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

This public repository holds the learner package of version 2.3: the slides (PPTX and PDF), the Lesson Plan and Learner Guide (DOCX and PDF), the Learner Guide in Markdown, every lab folder, the sample data and the lab website (online, and as a local copy in `labs/quorvia-erp-portal/`). Superseded versions, class-only material (the class n8n seat logins) and API keys are never published; every key in the labs is a placeholder such as `<YOUR OPENAI KEY>`.

---

## License

This material is provided for **educational use** as part of the commercial course **Build a RAG Chatbot with n8n (C978)**. © Tertiary Infotech Academy Pte Ltd All rights reserved. Every company, person, supplier and figure in the labs is fictitious.

---

## Developed By

**Tertiary Infotech Academy Pte Ltd** — [Tertiary Courses](https://www.tertiarycourses.com.sg)<br>
Course: [Build a RAG Chatbot with n8n (C978)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)
