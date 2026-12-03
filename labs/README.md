# Labs — Build a RAG Chatbot with n8n (C978)

**Course Code:** C978  |  **Version v2.3 · 3 December 2026**

The labs follow the course's four topics (plus a bonus topic) and all use the fictitious electronics company **Quorvia Electronics Pte Ltd**, its ERP system **Quorvia ERP** and the **Quorvia ERP Portal** website. There is **no assessment**: each lab checks itself with a 'Test it' step.

Every lab folder holds its **instructions (PDF)**, its finished **n8n workflow (JSON)** and its **data**.

- **Topic 1, AI Agents (Labs 1-2):** an AI agent built from its four parts (model, memory, tools with Firecrawl web search, instructions), then served to the portal's chat through a webhook and tested with edge-case prompts.
- **Topic 2, RAG Chatbot (Labs 3-4):** load the 100 purchase orders into n8n's built-in vector store, test a simple RAG chatbot, then answer questions from the portal.
- **Topic 3, RAG Chunking and Reranking (Labs 5-7):** measure fixed-size vs semantic chunking and Cohere reranking, then upgrade the portal chatbot.
- **Topic 4, Multi-Agent Systems with RAG and Human in the Loop (Labs 8-9):** an orchestrator with research and email-drafting agents, a human approval step, and Pinecone.
- **Bonus Topic 5 (Lab 10):** an agent in n8n's Agents area built from a skill file (SKILL.md).

| Topic | Lab | Title (instructions PDF) | Time |
|---|---:|---|---:|
| 01 | 01 | [Build Your First AI Agent: Model, Memory, Tools and Instructions](lab-01-build-your-first-ai-agent-model-memory-tools-and-instruction/lab-01-instructions.pdf) | 20 min |
| 01 | 02 | [Connect the AI Agent to the Website Chatbot with a Webhook and Test Edge Cases](lab-02-connect-the-ai-agent-to-the-website-chatbot-with-a-webhook-a/lab-02-instructions.pdf) | 35 min |
| 02 | 03 | [Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](lab-03-build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in/lab-03-instructions.pdf) | 45 min |
| 02 | 04 | [Connect the Quorvia ERP Portal Website to the RAG Chatbot](lab-04-connect-the-quorvia-erp-portal-website-to-the-rag-chatbot/lab-04-instructions.pdf) | 45 min |
| 03 | 05 | [Compare Chunking Strategies — Fixed-Size vs Semantic Chunking](lab-05-compare-chunking-strategies-fixed-size-vs-semantic-chunking/lab-05-instructions.pdf) | 25 min |
| 03 | 06 | [Improve Retrieval with Reranking — Add a Cohere Reranker](lab-06-improve-retrieval-with-reranking-add-a-cohere-reranker/lab-06-instructions.pdf) | 25 min |
| 03 | 07 | [Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](lab-07-upgrade-the-website-rag-chatbot-with-semantic-chunking-and-r/lab-07-instructions.pdf) | 25 min |
| 04 | 08 | [Build a Multi-Agent RAG Assistant with Human-in-the-Loop Approval](lab-08-build-a-multi-agent-rag-assistant-with-human-in-the-loop-app/lab-08-instructions.pdf) | 40 min |
| 04 | 09 | [Move to a Persistent Vector Database — Pinecone](lab-09-move-to-a-persistent-vector-database-pinecone/lab-09-instructions.pdf) | 40 min |
| Bonus | 10 | [Bonus: Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](lab-10-bonus-create-an-n8n-ai-agent-with-a-skill-skill-md-and-chat/lab-10-instructions.pdf) | 30 min |

## Quorvia ERP Portal website

One website serves every lab that calls n8n through a webhook (Labs 2, 4, 7 and 8): **<https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/>**. A local copy is in [`quorvia-erp-portal/`](quorvia-erp-portal/): open `quorvia-erp-portal/index.html` in Chrome or Edge. Browsing it and its own copy of the 100 PO PDFs works offline; the chat needs internet to reach your n8n webhook. The two copies keep separate Setup settings. Both call your n8n webhooks in the same way. Click **Setup**, paste the Production URL of your n8n Chat Webhook (and, for Lab 8, your own email as the Approver email). Settings stay in your browser only.

## Purchase-order dataset

[`quorvia-po-dataset/`](quorvia-po-dataset/) holds the master copy of the 100 fictitious purchase orders (`pdf/`), their index (`po_index.csv`, the answer key) and the 12 evaluation questions. Each RAG lab carries its own copy in `data/`.

## Knowledge pack

[`quorvia-erp-knowledge-pack/`](quorvia-erp-knowledge-pack/) holds the Quorvia ERP user guide, policies and approval matrix, and helpdesk FAQ: background reading, and the source for the Lab 8 challenge.

## Tools

See [tools.md](tools.md) for the accounts and tools used across the labs.
