# Labs — Build a RAG Chatbot with n8n (C978)

**Course Code:** C978  |  **Version v3.2 · 4 December 2026**

The labs follow the course's four topics (plus three bonus labs in Bonus: Advanced Topics) and all use the fictitious electronics company **Quorvia Electronics Pte Ltd**, its ERP system **Quorvia ERP** and the **Quorvia ERP Portal** website. There is **no assessment**: each lab checks itself with a 'Test it' step.

Every lab folder holds its **instructions (PDF)**, its finished **n8n workflow (JSON)** and its **data**.

- **Topic 1, AI Agent and Webhook (Labs 1-2):** a form that emails each enquiry, shared as a QR code of its production URL; an AI agent built from its four parts (model, memory, tools with the Firecrawl MCP server, instructions).
- **Topic 2, Chatbot with an AI Agent on the ERP Website (Labs 3-4):** the agent behind the portal's chat through a webhook, tested with edge-case prompts; your own chatbot website built with ChatGPT.
- **Topic 3, RAG: Add Knowledge to the ERP Website Chatbot (Labs 5-8):** 100 purchase orders in n8n's built-in vector store, the RAG chatbot on the portal, and two humans in the loop: what the chatbot can't answer is escalated to a person with a summary of the chat, and a manager approves or declines a PO application from its quotation image.
- **Topic 4, Multi-Agent System (Labs 9-10):** a Text Classifier routes each question to a PO Agent or an ERP Help Agent, each with its own RAG; an invoice OCR pipeline to Google Sheets.
- **Bonus: Advanced Topics (Labs 11-13):** a Cohere reranker measured against plain vector search; the website chatbot upgraded with semantic chunking and reranking; an agent in n8n's Agents area built from a skill file (SKILL.md).

| Topic | Lab | Title (instructions PDF) | Time |
|---|---:|---|---:|
| 01 | 01 | [Build a Form That Emails You, and Share It with a QR Code](lab-01-build-a-form-that-emails-you-and-share-it-with-a-qr-code/lab-01-instructions.pdf) | 25 min |
| 01 | 02 | [Build Your First AI Agent: Model, Memory, Tools (Firecrawl MCP) and Instructions](lab-02-build-your-first-ai-agent-model-memory-tools-firecrawl-mcp-a/lab-02-instructions.pdf) | 35 min |
| 02 | 03 | [Put the AI Agent on the ERP Website Chatbot with a Webhook and Test Edge Cases](lab-03-put-the-ai-agent-on-the-erp-website-chatbot-with-a-webhook-a/lab-03-instructions.pdf) | 50 min |
| 02 | 04 | [Build Your Own Chatbot Website with ChatGPT and Connect It to the Webhook](lab-04-build-your-own-chatbot-website-with-chatgpt-and-connect-it-t/lab-04-instructions.pdf) | 50 min |
| 03 | 05 | [Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](lab-05-build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in/lab-05-instructions.pdf) | 25 min |
| 03 | 06 | [Add RAG to the Chatbot on the Quorvia ERP Portal Website](lab-06-add-rag-to-the-chatbot-on-the-quorvia-erp-portal-website/lab-06-instructions.pdf) | 20 min |
| 03 | 07 | [Add a Human in the Loop: Escalate What the RAG Chatbot Can't Answer to a Person](lab-07-add-a-human-in-the-loop-escalate-what-the-rag-chatbot-can-t/lab-07-instructions.pdf) | 30 min |
| 03 | 08 | [Add a Human in the Loop: a Manager Approves or Declines a PO Application from Its Quotation Image](lab-08-add-a-human-in-the-loop-a-manager-approves-or-declines-a-po/lab-08-instructions.pdf) | 30 min |
| 04 | 09 | [Build a Multi-Agent System on the ERP Website: a Text Classifier Routes to Agents with Their Own RAG](lab-09-build-a-multi-agent-system-on-the-erp-website-a-text-classif/lab-09-instructions.pdf) | 40 min |
| 04 | 10 | [Read Invoices with OCR: Extract, Classify and Log Them to Google Sheets](lab-10-read-invoices-with-ocr-extract-classify-and-log-them-to-goog/lab-10-instructions.pdf) | 30 min |
| Bonus | 11 | [Improve Retrieval with Reranking: Add a Cohere Reranker](lab-11-improve-retrieval-with-reranking-add-a-cohere-reranker/lab-11-instructions.pdf) | 20 min |
| Bonus | 12 | [Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](lab-12-upgrade-the-website-rag-chatbot-with-semantic-chunking-and-r/lab-12-instructions.pdf) | 20 min |
| Bonus | 13 | [Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](lab-13-create-an-n8n-ai-agent-with-a-skill-skill-md-and-chat-with-i/lab-13-instructions.pdf) | 20 min |

## Quorvia ERP Portal website

One website serves every lab that calls n8n through a webhook (Labs 3, 6, 7, 9 and 12): **<https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/>**. A local copy is in [`quorvia-erp-portal/`](quorvia-erp-portal/): open `quorvia-erp-portal/index.html` in Chrome or Edge. Browsing it and its own copy of the 100 PO PDFs works offline; the chat needs internet to reach your n8n webhook. The two copies keep separate Setup settings. Both call your n8n webhooks in the same way. Click **Setup**, paste the Production URL of your n8n Chat Webhook (and, for Lab 7, your own email as the Escalation email). Settings stay in your browser only.

## Purchase-order dataset

[`quorvia-po-dataset/`](quorvia-po-dataset/) holds the master copy of the 100 fictitious purchase orders (`pdf/`), their index (`po_index.csv`, the answer key) and the 12 evaluation questions. Each RAG lab carries its own copy in `data/`.

## Knowledge pack

[`quorvia-erp-knowledge-pack/`](quorvia-erp-knowledge-pack/) holds the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ: background reading, and the second knowledge base of Lab 9.

## Tools

See [tools.md](tools.md) for the accounts and tools used across the labs.
