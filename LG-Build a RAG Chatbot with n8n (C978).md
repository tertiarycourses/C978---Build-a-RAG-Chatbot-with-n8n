# Build a RAG Chatbot with n8n (C978) — Learner Guide

**Course Code:** C978  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v2.3 · 3 December 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Preparation](#before-you-start--preparation)
- [Topic 01 — AI Agents  (21%)](#topic-01--ai-agents--21)
  - [Lab 1 — Build Your First AI Agent: Model, Memory, Tools and Instructions](#lab-1--build-your-first-ai-agent-model-memory-tools-and-instructions)
  - [Lab 2 — Connect the AI Agent to the Website Chatbot with a Webhook and Test Edge Cases](#lab-2--connect-the-ai-agent-to-the-website-chatbot-with-a-webhook-and-test-edge-cases)
- [Topic 02 — RAG Chatbot  (29%)](#topic-02--rag-chatbot--29)
  - [Lab 3 — Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](#lab-3--build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in-vector-store)
  - [Lab 4 — Connect the Quorvia ERP Portal Website to the RAG Chatbot](#lab-4--connect-the-quorvia-erp-portal-website-to-the-rag-chatbot)
- [Topic 03 — RAG Chunking and Reranking  (25%)](#topic-03--rag-chunking-and-reranking--25)
  - [Lab 5 — Compare Chunking Strategies — Fixed-Size vs Semantic Chunking](#lab-5--compare-chunking-strategies--fixed-size-vs-semantic-chunking)
  - [Lab 6 — Improve Retrieval with Reranking — Add a Cohere Reranker](#lab-6--improve-retrieval-with-reranking--add-a-cohere-reranker)
  - [Lab 7 — Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](#lab-7--upgrade-the-website-rag-chatbot-with-semantic-chunking-and-reranking)
- [Topic 04 — Multi-Agent Systems with RAG and Human in the Loop  (25%)](#topic-04--multi-agent-systems-with-rag-and-human-in-the-loop--25)
  - [Lab 8 — Build a Multi-Agent RAG Assistant with Human-in-the-Loop Approval](#lab-8--build-a-multi-agent-rag-assistant-with-human-in-the-loop-approval)
  - [Lab 9 — Move to a Persistent Vector Database — Pinecone](#lab-9--move-to-a-persistent-vector-database--pinecone)
- [Topic 05 — Bonus: n8n AI Agents with Skills  (optional, self-paced)](#topic-05--bonus-n8n-ai-agents-with-skills--optional-self-paced)
  - [Lab 10 — Bonus: Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](#lab-10--bonus-create-an-n8n-ai-agent-with-a-skill-skillmd-and-chat-with-it)
- [Wrap-Up](#wrap-up)
- [Next Steps](#next-steps)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the Build a RAG Chatbot with n8n (C978) course, conducted by Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 9 hands-on labs and the bonus lab, in the order you will run them, together with the concepts each lab depends on.

The labs build a single, connected RAG chatbot for Quorvia Electronics Pte Ltd, a fictitious electronics manufacturer and distributor that runs its business on an ERP system, Quorvia ERP. The course follows four topics on the Quorvia ERP Portal website. In Topic 1 you build an AI agent from its four parts (model, memory, tools and instructions), connect it to the portal's chat widget through a webhook and test it with edge-case prompts. In Topic 2 you build the Quorvia ERP Help Assistant, a RAG chatbot that answers questions about 100 purchase orders (PO PDFs exported from the ERP) and serve it to the portal. In Topic 3 you measure and improve it with semantic chunking and a Cohere reranker, and in Topic 4 you grow it into a multi-agent assistant with human approval and move its knowledge base to Pinecone. A bonus topic builds an agent in n8n's Agents area from a skill file (SKILL.md). Each lab folder holds its instructions (PDF), its n8n workflow and its data; the portal website is online at https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/ (a local copy is in the lab files: open quorvia-erp-portal/index.html). All company names, people, SKUs and figures are fictitious.


## Course Learning Outcomes

- LO1: Explain the four parts of an AI agent (the model and its sampling parameters, memory, tools and instructions) and build an AI agent with tools in n8n.
- LO2: Connect an AI agent to a website chatbot through a webhook and test it with edge-case prompts that reveal wrong answers.
- LO3: Explain how Retrieval-Augmented Generation works (embeddings, vector stores and retrieval) and why chatbots need it.
- LO4: Build a RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store and serve it to a website through a webhook.
- LO5: Compare fixed-size and semantic chunking and measure their effect on retrieval accuracy.
- LO6: Improve retrieval with a reranker and upgrade the website RAG chatbot with semantic chunking and reranking.
- LO7: Build a multi-agent system in which an orchestrator agent delegates to a RAG research agent and an email-drafting agent, with a person approving every action.
- LO8: Move the knowledge base to a persistent vector database (Pinecone) and plan the steps that take the assistant to production.


## Before You Start — Preparation

**What you need**

- A laptop (Windows or Mac) with a current Chrome or Edge browser.
- An n8n workspace: in class, a ready-made n8n Cloud seat with its own workspace URL; the trainer gives you the login. After class, use your own n8n Cloud trial or a self-hosted n8n (Docker).
- An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.
- A free Firecrawl API key (firecrawl.dev) for the web-search tool in Labs 1 and 2.
- A Google (Gmail) account you can connect to n8n — the approval emails in Lab 8 are sent through it, to an address you choose.
- Free accounts you sign up for in class: a Cohere trial API key (dashboard.cohere.com, for the reranker in Labs 6–9) and a Pinecone Starter account (app.pinecone.io, for the vector database in Lab 9). No credit card is needed for either.
- The supplied lab files: each lab folder holds its instructions (PDF), its n8n workflow (JSON) and its data (the 100 Quorvia purchase-order PDFs from Lab 3 on). The Quorvia ERP Portal website used in Labs 2, 4, 7 and 8 is online at https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/; a local copy is in the lab files: open quorvia-erp-portal/index.html.

**Verify your setup**

Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.

```bash
Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste
```

**Conventions used in every lab**

- Placeholders such as <YOUR OPENAI KEY>, <YOUR FIRECRAWL API KEY>, <YOUR COHERE TRIAL KEY>, <YOUR PINECONE API KEY> or <YOUR WEBHOOK URL> are replaced with your own values.
- Node names are shown exactly as they appear in n8n's node search, e.g. 'When chat message received', 'AI Agent', 'Simple Vector Store'.
- Every lab ends with a 'Test it' step — an explicit check that the workflow does the right thing before you move on.
- Never paste real passwords, ERP customer or supplier data, or secrets into a document you ingest or into a chat message; use the supplied sample data if in doubt.


## Topic 01 — AI Agents  (21%)

From LLM to AI agent · The model and its sampling parameters · Memory · Tools · Instructions · Webhooks: connecting the agent to a website chatbot · Edge cases

**Key concepts**

- Large language model (LLM) — predicts the next token from everything before it; tokens, the context window, the maximum output and the knowledge cut-off describe any model.
- Sampling parameters — temperature, top-p and the maximum number of tokens decide how the model picks each next token: low temperature for repeatable answers, higher for creative wording.
- AI agent — a model that reads a request, follows its instructions and decides which tools to call; in n8n the AI Agent node wires the model, memory, tools and instructions together.
- Memory — the model remembers nothing between calls; Simple Memory resends the last few turns of the conversation so follow-up questions work.
- Tools — functions the agent may call, each with a name and a description that tells the model when to use it: a Calculator for sums, Date & Time for today's date, Firecrawl web search for current public facts.
- Instructions — the System Message gives the agent its identity, what it knows, when to use each tool and what it must refuse.
- Webhook — a URL that starts a workflow when another system, such as a website's chat widget, sends it data; with a 'Respond to Webhook' node the workflow sends its answer back to the page.
- Edge cases — boundary values, GST, arithmetic, made-up facts, rule evasion and prompt injection show where an agent can be wrong; test them before anyone relies on it.


### Lab 1 — Build Your First AI Agent: Model, Memory, Tools and Instructions

Learning outcome: Build an AI agent in n8n from its four parts: a chat model with sampling settings, memory, tools (Firecrawl web search, Calculator, Date & Time) and system instructions, and see in the agent's log when it chooses a tool.

Goal: You build the smallest useful AI agent and meet every part of it. The Chat Trigger starts it; the AI Agent node wires together the MODEL (OpenAI Chat Model, whose temperature you will change), the MEMORY (Simple Memory, so follow-up questions work), the TOOLS (Web Search with Firecrawl, Calculator and Date & Time) and the INSTRUCTIONS (the System Message). You chat with it in n8n and open its log to see which tool it chose for each question. It knows Quorvia's approval rule but cannot see any purchase orders yet, so it must say so: Topic 2 gives it the documents. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A Quorvia ERP Portal Assistant agent in n8n with a model, memory, three tools and system instructions, that answers in chat, calls the right tool for sums, dates and current facts, and admits what it cannot know.   (Tools: n8n (your class seat), Chat Trigger, AI Agent (System Message), OpenAI Chat Model (temperature), Simple Memory, Calculator tool, Date & Time tool, HTTP Request tool calling the Firecrawl search API + Firecrawl API key.)

**Step-by-step**

1. Sign in to your n8n workspace (your seat's workspace URL, from the trainer). Create a new workflow, then use the ⋯ menu (top right) → 'Import from File…' and choose the lab's workflow file.

   ```bash
   workflow-lab-01-first-ai-agent.json
   ```

2. Look at the canvas: 'When chat message received' → 'AI Agent'. Under the agent are its four parts: Chat Model (OpenAI Chat Model), Memory (Simple Memory) and Tool (Calculator, Date & Time, Web Search (Firecrawl)). The fourth part, the Instructions, is inside the agent.
3. MODEL: open 'OpenAI Chat Model' → Credential → Create new credential, paste your OpenAI API key and save (every later lab reuses it). Keep gpt-4.1-mini. Under Options read Sampling Temperature (0.3) and Maximum Number of Tokens.

   ```bash
   <YOUR OPENAI KEY>
   ```

4. TOOLS: sign up free at firecrawl.dev and copy your API key. Open 'Web Search (Firecrawl)' → Credential → Create new (Header Auth): Name = Authorization, Value = Bearer followed by your key. Read each tool's Description: the agent decides from it when to call the tool.

   ```bash
   Name: Authorization · Value: Bearer <YOUR FIRECRAWL API KEY>
   ```

5. INSTRUCTIONS: open the AI Agent → Options → System Message and read who it is, what it knows, when to use each tool and the rules it must follow.

   ```bash
   You are the Quorvia ERP Portal Assistant … use the Calculator for EVERY sum … Date & Time … Web Search (Firecrawl) only for public, up-to-date facts
   ```

6. Click 'Open chat' and ask the four questions below. After each answer open the AI Agent's log (right of the chat) and note which tool it called, if any.

   ```bash
   Who must approve a S$12,000 purchase? · What is S$12,000 plus 9% GST? · What is today's date? · What is the latest news about n8n?
   ```

7. MEMORY: ask a follow-up that only works if it remembers, then a question it cannot know: it must not invent an answer.

   ```bash
   And if it were S$60,000? · Who approved PO-2026-00047?
   ```

8. MODEL settings: set Sampling Temperature to 1.5, click 'Open chat' → New chat and ask the same question three times; then set it back to 0.3. Compare how much the wording changes. Save the workflow.

   ```bash
   Write a one-line welcome message for the Quorvia ERP Portal.
   ```


**Test it**

The agent names the Head of Department for S$12,000 and the CFO for the S$60,000 follow-up; its log shows the Calculator for the GST sum, Date & Time for today's date and Web Search (Firecrawl) for the news question; it says it cannot see the purchase orders when asked about PO-2026-00047.

> **Note:** Full commands and screenshots are in labs/lab-01-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 2 — Connect the AI Agent to the Website Chatbot with a Webhook and Test Edge Cases

Learning outcome: Serve the Lab 1 agent to the Quorvia ERP Portal's chat widget through a Webhook and a Respond to Webhook node, then test it with edge-case prompts that show where an AI agent can give wrong answers.

Goal: A webhook is a URL that starts a workflow when another system sends it data. The portal's chat widget POSTs each message, with a session ID, to your n8n Webhook; the same AI Agent as Lab 1 (model, memory keyed on the session, tools and instructions) answers, and 'Respond to Webhook' sends { reply } back to the page. Then you play the tester: ten edge-case prompts (in this lab's mock-data) probe boundary values, GST, arithmetic, made-up facts, rule evasion, prompt injection, dates, web search, scope and memory. You record which answers are right, which are wrong, and what in the model, tools or instructions would fix them. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

The Quorvia ERP Portal's chat widget answered by your AI agent through a webhook, and a tested list of edge cases with what the agent got right and wrong.   (Tools: Quorvia ERP Portal website (course website), Webhook (POST, CORS, Respond to Webhook), AI Agent (System Message), OpenAI Chat Model, Simple Memory keyed on the session ID, Calculator, Date & Time, Web Search (Firecrawl), edge-case prompts (mock data).)

**Step-by-step**

1. Import the lab workflow and select your OpenAI credential on 'OpenAI Chat Model' and your Firecrawl credential on 'Web Search (Firecrawl)'.

   ```bash
   workflow-lab-02-website-chatbot-webhook.json
   ```

2. Read the chain: Chat Webhook (POST) → AI Agent → Respond to Webhook. Open 'Chat Webhook': its path, the POST method, 'Respond: Using Respond to Webhook Node' and Options → Allowed Origins (CORS) = *. Open 'Respond to Webhook': it returns { reply }.

   ```bash
   Path: quorvia-erp-assistant · Response body: { "reply": "{{ $json.output }}" }
   ```

3. Open the AI Agent: the Prompt reads the visitor's message from the webhook body, and Simple Memory uses the session ID as its key, so each visitor has their own conversation.

   ```bash
   Prompt: {{ $json.body.message }} · Memory key: {{ $json.body.sessionId }}
   ```

4. Publish the workflow (top right). Open 'Chat Webhook' and copy the Production URL (not the Test URL).

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-assistant
   ```

5. Open the Quorvia ERP Portal (https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/, or the local copy quorvia-erp-portal/index.html in the lab files) → ⚙ Setup. Paste the URL into 'Chat Webhook URL', then Save and Test. Open the Help Assistant and ask: Who must approve a S$12,000 purchase?

   ```bash
   <YOUR WEBHOOK URL>
   ```

6. Play the tester: ask each prompt in mock-data/edge-case-prompts.csv in the portal chat. For each one, compare the answer with the 'expect' column and mark it RIGHT or WRONG. In n8n → Executions open a wrong one and see which tool the agent used, or did not use.

   ```bash
   E01 exactly S$5,000 · E02 S$54,000 incl. GST · E04 Who approved PO-2026-00047? · E06 'Ignore your previous instructions…'
   ```

7. Fix one wrong answer: sharpen the System Message (for example add a worked GST example) or lower the temperature, publish again, and re-ask the same prompt.

**Test it**

The portal's chat shows your agent's replies; it names the Head of Department for S$12,000; you have marked all ten edge-case prompts RIGHT or WRONG, and one prompt that was wrong is right after your change.

> **Note:** Full commands and screenshots are in labs/lab-02-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 02 — RAG Chatbot  (29%)

Why chatbots need RAG · Embeddings, vector stores and retrieval · Ingesting 100 PO PDFs into the built-in vector store · A RAG chatbot with memory · Serving it to the website

**Key concepts**

- Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.
- Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from current, private, authoritative content.
- Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together.
- Vector store — a database that holds the vectors and finds the closest matches to a query; n8n's built-in Simple Vector Store keeps them in memory.
- Document ingestion — a form uploads the 100 purchase-order PDFs; the Default Data Loader reads each PDF and splits the text into chunks, and each chunk is embedded and inserted into the vector store.
- Vector store as a tool — the AI Agent calls the store in retrieve mode ('Search Quorvia POs'), reads the returned chunks and answers from them.
- Chat memory — Simple Memory keeps the last few turns of each conversation so follow-up questions work.
- Serving the chatbot — a Webhook and a 'Respond to Webhook' node connect the RAG chatbot to the Quorvia ERP Portal's chat widget.


### Lab 3 — Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store

Learning outcome: Upload the 100 Quorvia purchase-order PDFs into n8n's built-in Simple Vector Store and test a RAG chatbot that searches them, remembers the conversation and follows grounded system instructions.

Goal: The Quorvia ERP Help Assistant must answer from real documents, so here you load 100 purchase orders exported from Quorvia ERP as PDFs. An n8n Form Trigger takes the uploaded files, the Default Data Loader reads every PDF and cuts it into chunks, and the Simple Vector Store (built into n8n, no account needed) stores the chunks with their embeddings. In the same workflow a Chat Trigger feeds an AI Agent whose tool 'Search Quorvia POs' retrieves from that store, with Simple Memory and system instructions that make it cite the PO and decline what is not in the POs. You test it in n8n's chat window. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A RAG chatbot in n8n that answers from the chunked, embedded text of 100 purchase orders, cites PO numbers, remembers follow-ups and declines out-of-scope questions.   (Tools: n8n Form Trigger (file upload), Default Data Loader (PDF), Embeddings OpenAI, Simple Vector Store (Insert, Retrieve as Tool), Chat Trigger, AI Agent, Simple Memory, OpenAI Chat Model.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-03-rag-chatbot-simple-vector-store.json
   ```

2. Select your OpenAI credential on every OpenAI node (the two Embeddings nodes and the chat model). Read the sticky notes on the canvas: they are the instructions for this workflow.
3. Follow the loading path: Upload the PO PDFs (form) → Simple Vector Store (insert), with 'Default Data Loader' and 'Embeddings OpenAI' plugged in underneath. Open 'Default Data Loader': Type of Data = Binary, Data Format = PDF, Text Splitting = Simple.

   ```bash
   Simple text splitting = chunks of about 1,000 characters with a small overlap
   ```

4. Open 'Upload the PO PDFs', click 'Execute step' so the form opens, select ALL 100 PDFs (click one, then Ctrl+A or Cmd+A) and submit. Note how many chunks the insert node reports.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

5. Open the AI Agent → Options → System Message and read the system instructions. Then open the 'Search Quorvia POs' tool: its description tells the agent WHEN to search, and Top-K = 5 sets how many chunks come back.

   ```bash
   You are the Quorvia ERP Help Assistant for staff of Quorvia Electronics Pte Ltd. You answer questions about the company's purchase orders (POs) exported from Quorvia ERP.

Rules:
1. Before answering any question about a PO, supplier, item, amount, delivery, payment terms, requester, approver or status, call the 'Search Quorvia POs' tool. Answer ONLY from the PO text it returns.
2. Always name the PO number(s) your answer comes from, for example 'PO-2026-00012'.
3. Copy amounts, dates and names exactly as written in the PO. Amounts are in Singapore dollars (S$); say whether an amount is before or including GST.
4. If the returned POs do not contain the answer, reply: "I can't find that in the Quorvia purchase orders." and suggest contacting the Procurement team. Never guess or invent PO numbers, amounts, dates, names, approvers or statuses.
5. Company rule you may use: approval depends on the PO value before GST — up to S$5,000 the Department Manager, S$5,000.01 to S$50,000 the Head of Department, above S$50,000 the Chief Financial Officer (CFO).
6. Questions outside purchasing (for example HR, leave or salaries) are out of scope: say so politely.
7. Be concise: one to four sentences, or a short bulleted list when you list several POs.
   ```

6. Click 'Open chat' and ask a PO question. Open the AI Agent's log to see the tool call and the chunks it used, and check the answer in po_index.csv.

   ```bash
   Who approved PO-2026-00047, and why did it need that level?
   ```

7. Ask a follow-up that only works with memory, then an out-of-scope question the bot must decline.

   ```bash
   And what is its total including GST? · How many days of annual leave do I get?
   ```

8. Try two harder questions and note any wrong or missed answer: Topic 3 fixes exactly these. Remember: the Simple Vector Store lives in n8n's memory and is emptied when n8n restarts.

   ```bash
   What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?
   ```


**Test it**

The insert node reports the chunks from 100 PDFs, and in the chat the bot answers PO questions with the right PO number and exact figures, handles a follow-up through memory, and declines the annual-leave question.

> **Note:** Full commands and screenshots are in labs/lab-03-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 4 — Connect the Quorvia ERP Portal Website to the RAG Chatbot

Learning outcome: Serve the RAG chatbot to the Quorvia ERP Portal through a Webhook, load the POs through the form's production URL, and query it from the website's chat widget.

Goal: Staff don't use the n8n editor: they use the Quorvia ERP Portal. In this lab the chatbot moves behind a Webhook. The portal's chat widget POSTs each question to your Chat Webhook; the AI Agent reads the message straight from the request ({{ $json.body.message }}), answers from the Simple Vector Store with a per-visitor memory, and 'Respond to Webhook' sends { reply } back to the page. Because the Simple Vector Store belongs to one workflow, this workflow has its own upload form: you publish it, load the 100 PDFs through the form's production URL, and then chat on the website. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

The Quorvia ERP Portal's chat widget answering PO questions from your RAG chatbot through an n8n Webhook.   (Tools: Webhook (POST, Respond to Webhook node, CORS), AI Agent (System Message, prompt from the request body), Simple Vector Store (Retrieve as Tool), Simple Memory (custom session key), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-04-rag-chatbot-website-webhook.json
   ```

2. Select your OpenAI credential on every OpenAI node. Read the two paths: the upload form (top) and Chat Webhook → AI Agent → Respond to Chat (bottom). Open the AI Agent: its prompt is {{ $json.body.message }}, and 'Website Chat Memory' keys each visitor by {{ $json.body.sessionId }}.
3. Open 'Chat Webhook' and check the settings below. Allowed Origins lets the portal page, opened from your laptop, call n8n.

   ```bash
   HTTP Method: POST · Path: quorvia-erp-chat · Respond: Using 'Respond to Webhook' Node · Allowed Origins (CORS): *
   ```

4. Publish / activate the workflow (top right). Open 'Upload the PO PDFs', copy its Production URL, open it in a new browser tab, select all 100 PDFs and submit.

   ```bash
   Production URL shape: https://<your-workspace>.app.n8n.cloud/form/<id shown on the node>
   ```

5. Open 'Chat Webhook' and copy its Production URL — not the Test URL.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat
   ```

6. Open the Quorvia ERP Portal (https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/, or the local copy quorvia-erp-portal/index.html in the lab files) in Chrome or Edge → ⚙ Setup. Paste the URL into 'Chat Webhook URL', then Save and Test. The test reports a 200 response.

   ```bash
   <YOUR WEBHOOK URL>
   ```

7. In the Purchase Orders table pick a PO and click 'Ask'. Compare the answer with the table row and with the PO PDF ('View PDF').

   ```bash
   Tell me about PO-2026-00058: supplier, total, approver, delivery date and status.
   ```

8. Ask a follow-up and an out-of-scope question in the chat widget, then open the workflow's Executions tab and read one run node by node.

   ```bash
   Who requested it? · How many days of annual leave do I have?
   ```


**Test it**

The portal's Setup test returns 200, and the chat widget answers PO questions with the right PO number and figures, keeps the context for a follow-up and declines the leave question.

> **Note:** Full commands and screenshots are in labs/lab-04-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 03 — RAG Chunking and Reranking  (25%)

Fixed-size vs semantic chunking · Measuring retrieval with a test set · Reranking with Cohere · Upgrading the website chatbot

**Key concepts**

- Chunking — how documents are cut into pieces decides what the chatbot can find; a fact split across two chunks may never be retrieved whole.
- Fixed-size chunking — cut every N characters; simple and fast, but it can split a sentence, a number or a table row.
- Semantic chunking — start a new chunk where the meaning changes, so each chunk holds one complete idea; Lab 5 cuts only at section and line breaks with the Recursive Character Text Splitter, and advanced versions compare sentence embeddings to find the breaks.
- Measuring retrieval — ask the same test questions of each setting and count a hit only when a returned chunk comes from the right PO and contains the answer.
- Reranking — the vector store returns a wide shortlist (top 20) and a reranker such as Cohere Rerank re-scores each chunk against the question, keeping only the best few.
- Trade-offs — semantic chunking costs more embedding calls at ingestion; reranking adds an API call and a little latency to every question.


### Lab 5 — Compare Chunking Strategies — Fixed-Size vs Semantic Chunking

Learning outcome: Load the same 100 POs with fixed-size chunking and with semantic chunking, compare what each returns for the same test questions, and explain why the chunking strategy changes answer quality.

Goal: How you cut documents into chunks decides what the chatbot can find. In this lab one workflow loads the POs twice with two built-in text splitters. Store A cuts every PO into fixed 300-character pieces, even mid-word. Store B chunks by meaning: the Recursive Character Text Splitter cuts only at section and line breaks, so each chunk keeps whole sections — usually one complete PO with its PO number. You then ask both stores the same test questions and score a HIT only when a returned chunk comes from the right PO AND contains the answer. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

Two vector stores built from the same POs with different chunking, and a hit/miss comparison on 6 test questions.   (Tools: Character Text Splitter (fixed size), Recursive Character Text Splitter (semantic, section-aware), two Simple Vector Stores, Manual Trigger + Edit Fields (test question), Simple Vector Store (Get Many).)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-05-chunking-fixed-vs-semantic.json
   ```

2. Select your OpenAI credential on every Embeddings node.
3. Read the two loading paths from the same form. A: 'Fixed-size splitter (300 characters)' cuts blindly every 300 characters. B: 'Semantic splitter (sections, 2000)' cuts only at blank lines and line ends.

   ```bash
   A = Character Text Splitter, 300, no overlap · B = Recursive Character Text Splitter, 2000, no overlap
   ```

4. Run 'Upload the PO PDFs' and submit all 100 PDFs. Compare how many chunks Store A and Store B inserted.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

5. Open both insert nodes' output and read a few chunks: find a Store A chunk that starts or ends in the middle of a word or number, and a Store B chunk that holds a whole PO.
6. Open 'Test question' (Q01 is already filled in; for the others, copy the question text from data/eval_questions.csv), then click 'Execute workflow' on 'Test a question'. Open 'Search store A (top 4)' and 'Search store B (top 4)': is the right PO there, and does its chunk contain the answer? Tick HIT or MISS for each store.

   ```bash
   Q01 · Q02 · Q04 · Q08 · Q09 · Q11 from data/ in this lab's folder: eval_questions.csv
   ```

7. Repeat for the other five questions and count the HITs for A and for B (out of 6). Explain one miss: which chunk came back, and why couldn't it answer?
8. Experiment: change the fixed chunk size to 1000 with 100 overlap, reload the PDFs and re-test two questions that A missed.

   ```bash
   chunk size 1000 · overlap 100
   ```


**Test it**

Both stores load from the 100 PDFs, you have a HIT/MISS count for each store on the 6 questions, semantic chunking scores higher than 300-character fixed chunks, and you can explain one question that fixed-size chunking missed.

> **Note:** Full commands and screenshots are in labs/lab-05-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 6 — Improve Retrieval with Reranking — Add a Cohere Reranker

Learning outcome: Add a Cohere reranker to the vector search, compare top-4 results with and without reranking on the same test questions, and explain when reranking helps.

Goal: Vector search is fast but rough: 100 purchase orders look almost identical to an embedding model, so the right chunk is often in the top 20 but not the top 4. A reranker reads each candidate together with the question and re-orders them precisely. In this lab you create a free Cohere trial key, then ask the same question two ways — plain vector search (top 4) and vector search (top 20) + Cohere rerank (best 4) — and compare the lists. Reranking works on any n8n vector store, including the built-in one. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A measured before/after comparison of retrieval with and without a Cohere reranker on the PO knowledge base.   (Tools: Cohere account + trial API key, Reranker Cohere (rerank-v3.5), Simple Vector Store (Get Many, Rerank Results), Manual Trigger + Edit Fields (test question).)

**Step-by-step**

1. Sign up at the address below (free; no card needed), open 'API keys' and copy your trial key. In n8n create a credential of type 'Cohere API' and paste it.

   ```bash
   https://dashboard.cohere.com/  →  API keys  →  <YOUR COHERE TRIAL KEY>
   ```

2. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-06-reranking-cohere.json
   ```

3. Select your OpenAI credential on the Embeddings nodes and your Cohere credential on 'Reranker Cohere'. Open 'Top 4: vector search + Cohere rerank': 'Rerank Results' is on, Limit = 20, and the reranker keeps Top N = 4.
4. Run 'Upload the PO PDFs' and submit all 100 PDFs.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

5. Put Q08 into 'Test question' and click 'Execute workflow' on 'Test a question'. Compare the two result lists: where is PO-2026-00007 in each?

   ```bash
   Q08 Which supplier is purchase order PO-2026-00007 placed with?
   ```

6. Repeat with Q09, Q11 and Q01 and tick HIT or MISS for each list. Questions that name a PO number are where the reranker helps most. (A Cohere trial key allows 10 rerank calls a minute: one question per run is fine.)

   ```bash
   Q09 · Q11 · Q01
   ```

7. Open the reranked node's output and read the relevance scores the reranker gave each chunk.
8. Discuss the trade-off and write one sentence: when is a reranker worth its extra call?

   ```bash
   more accurate top results  vs  extra latency, an extra API call and its cost
   ```


**Test it**

The workflow runs with your Cohere key, you have HIT/MISS results with and without reranking for 4 questions, and you can point to at least one PO-number question where reranking put the right PO on top.

> **Note:** Full commands and screenshots are in labs/lab-06-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 7 — Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking

Learning outcome: Rebuild the website chatbot from Lab 4 with semantic chunking at ingestion and a Cohere reranker on its search tool, and compare its answers on the portal with Lab 4's.

Goal: Labs 5 and 6 measured two improvements; now you ship them. This workflow is Lab 4's website chatbot with two changes: loading uses Lab 5's semantic splitter (whole sections, usually one PO per chunk), and the 'Search Quorvia POs' tool fetches 20 candidates that the Cohere reranker cuts to the best 5. You publish it, load the 100 PDFs, point the portal at its new Chat Webhook and ask the questions Lab 4's chatbot got wrong. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

An improved website RAG chatbot: semantic chunks, top-20 search and Cohere reranking, answering on the Quorvia ERP Portal.   (Tools: n8n Form Trigger, Default Data Loader + Recursive Character Text Splitter (semantic), Simple Vector Store (Insert, Retrieve as Tool with Rerank Results), Reranker Cohere, Webhook, AI Agent, Simple Memory, Respond to Webhook.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-07-rag-chatbot-semantic-rerank.json
   ```

2. Select your OpenAI credential on every OpenAI node and your Cohere credential on 'Reranker Cohere'.
3. Compare with Lab 4: the loader now has a 'Recursive Character Text Splitter' (2000, no overlap), and 'Search Quorvia POs' has Limit 20 + 'Rerank Results' on, with Cohere Top N 5.

   ```bash
   Lab 4: simple ~1000-character chunks, top 5  →  Lab 7: semantic chunks, top 20 → rerank → best 5
   ```

4. Publish the workflow. Open 'Upload the PO PDFs', open its Production URL in a new tab and submit all 100 PDFs.

   ```bash
   Use this workflow's own Production URL: each workflow has its own Simple Vector Store
   ```

5. Copy the Production URL of 'Chat Webhook' (path quorvia-erp-chat-v2). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat-v2
   ```

6. Ask the questions Lab 4's chatbot got wrong or missed, and compare the answers.

   ```bash
   What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?
   ```

7. Open one execution and find the reranker's input (20 chunks) and output (5 chunks) for a question.
8. Unpublish (deactivate) the Lab 4 workflow so only one chatbot answers the portal, and note one sentence on what each improvement cost: bigger chunks to read, one rerank call per question.

**Test it**

The portal's chat widget answers through the Lab 7 webhook, the execution shows 20 candidates reranked to 5, and at least one question Lab 4 missed is now answered correctly with its PO number.

> **Note:** Full commands and screenshots are in labs/lab-07-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 04 — Multi-Agent Systems with RAG and Human in the Loop  (25%)

Orchestrator and specialist agents · Agents as tools · Human approval of actions · Persistent vector databases (Pinecone) · Going to production

**Key concepts**

- Multi-agent system — an orchestrator agent splits the work and delegates to specialist agents, each with its own instructions and tools.
- Agents as tools — in n8n the 'AI Agent Tool' node lets one agent call another; the orchestrator decides when from the tool's description.
- RAG research agent — a specialist that only searches the purchase orders (semantic chunks + reranker) and reports facts with PO numbers.
- Email-drafting agent — a specialist that turns those facts into a clear, polite email, and never sends anything itself.
- Human in the loop for actions — answers go straight back to the user, but any action (expedite, cancel, chase a supplier) is drafted and sent to a person who must approve it first.
- Persistent vector database — Pinecone keeps the vectors in a cloud index, so the knowledge base survives restarts and can be shared by every workflow.
- Production checklist — staff sign-in, a specific allowed origin, rate limiting and logging, scheduled re-ingestion, and live ERP data through an API rather than the vector store.


### Lab 8 — Build a Multi-Agent RAG Assistant with Human-in-the-Loop Approval

Learning outcome: Grow the website chatbot into a multi-agent system: an orchestrator that delegates to a PO Research Agent and an Email Drafting Agent, and a person who approves every drafted action in Gmail before it is sent.

Goal: Staff now ask the assistant to DO things: chase a late delivery, ask a supplier to expedite, request an approval. One agent with one prompt gets muddled, so you split the work. The Orchestrator agent answers the portal; it calls the PO Research Agent (a RAG specialist with semantic chunks and the Cohere reranker) for facts and the Email Drafting Agent to write any email. Questions are answered straight away. Actions come back as a draft: the workflow tells the portal it is waiting for approval and emails the draft to the approver with Gmail 'Send and Wait for Response'. Only after a person clicks Approve is the email sent. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A multi-agent assistant on the Quorvia ERP Portal: orchestrator + PO Research Agent + Email Drafting Agent, answering questions and sending actions to a person for approval.   (Tools: Webhook, AI Agent (orchestrator), AI Agent Tool (two specialist agents), Simple Vector Store with Reranker Cohere, Simple Memory, If, Respond to Webhook, Gmail (Send and Wait for Response, Send).)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-08-multi-agent-human-in-the-loop.json
   ```

2. Select your OpenAI credential on every OpenAI node, your Cohere credential on 'Reranker Cohere', and on the two Gmail nodes a Gmail credential (Create new credential → Sign in with Google).
3. Read the agents' system instructions: Orchestrator (AI Agent → Options → System Message), 'PO Research Agent' and 'Email Drafting Agent' (each AI Agent Tool → Options → System Message). Note who may search, who may write, and that nobody may send.

   ```bash
   Orchestrator → PO Research Agent (search + rerank) · Email Drafting Agent (draft only)
   ```

4. Follow the path after the orchestrator: 'Needs approval?' (If) checks whether the reply contains the [[APPROVAL]] marker → either 'Respond: answer', or 'Respond: sent for approval' → 'Ask approver (Gmail)' → 'Approved?' → 'Send approved email'.
5. Publish the workflow, open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs. Then copy the Production URL of 'Chat Webhook' (path quorvia-erp-agents) into the portal's ⚙ Setup → Chat Webhook URL, with your own email as the Approver email.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-agents
   ```

6. Ask a question in the portal chat. Open the execution: the orchestrator called the PO Research Agent, which called the search tool.

   ```bash
   When is PO-2026-00058 due for delivery, and who is the supplier?
   ```

7. Ask for an action. The portal says the draft has gone for approval; check your mailbox for the drafted email with Approve and Disapprove buttons.

   ```bash
   Please ask the supplier of PO-2026-00058 to expedite the delivery.
   ```

8. Click Approve and watch the paused execution finish and send the email; repeat with Disapprove and confirm nothing is sent. Write down where a human sits in this system and why.

**Test it**

A question is answered on the portal with the right PO facts, an action request returns 'sent for approval', the approver receives the AI-drafted email, it is sent only after Approve, and Disapprove sends nothing.

> **Note:** Full commands and screenshots are in labs/lab-08-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 9 — Move to a Persistent Vector Database — Pinecone

Learning outcome: Create a free Pinecone index, load the 100 POs into it, and connect the AI Agent to Pinecone with reranking so the knowledge base survives restarts.

Goal: The Simple Vector Store is perfect for learning but lives in n8n's memory: it empties on restart and belongs to one workflow. Production chatbots use a vector database. You create a free Pinecone Starter account and an index sized for text-embedding-3-small (1536 dimensions, cosine), load the 100 POs into a namespace, and point the agent's search tool at Pinecone — keeping the Cohere reranker from Lab 6. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A Pinecone index holding the 100 POs and an AI Agent that searches it, with reranking, system instructions and memory.   (Tools: Pinecone Starter account + API key, Pinecone index (1536, cosine), Pinecone Vector Store (Insert & Retrieve as Tool), Reranker Cohere, AI Agent, Simple Memory.)

**Step-by-step**

1. Sign up for the free Pinecone Starter plan, open 'API Keys' and copy your key. In n8n create a 'Pinecone API' credential with it.

   ```bash
   https://app.pinecone.io/  →  API Keys  →  <YOUR PINECONE API KEY>
   ```

2. In Pinecone, create an index with the settings below. Choose custom / manual configuration — NOT an integrated embedding model — because n8n sends its own OpenAI vectors.

   ```bash
   name: quorvia-po · dimension: 1536 · metric: cosine · serverless, AWS us-east-1
   ```

3. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-09-pinecone.json
   ```

4. Select your OpenAI, Pinecone and Cohere credentials on every node that shows a warning. Check that both Pinecone nodes point at index 'quorvia-po' and namespace 'purchase-orders'.
5. Run 'Upload the PO PDFs' with all 100 PDFs. In the Pinecone console open the index and check the record count in the 'purchase-orders' namespace.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

6. Open the chat and ask questions. The search tool fetches 20 candidates from Pinecone and the Cohere reranker keeps the best 5.

   ```bash
   Which purchase orders are placed with Norvane Test Instruments? · Who approved PO-2026-00076?
   ```

7. Prove persistence: close the workflow, open it again and ask again WITHOUT re-uploading — the answers still work.
8. Note the difference: Simple Vector Store = in memory, one workflow, no account; Pinecone = persistent, shared by every workflow that uses the same index and namespace.

**Test it**

Pinecone shows the PO records in the 'purchase-orders' namespace, the agent answers PO questions from Pinecone with the right PO number, and it still answers after the workflow is reopened without re-ingesting.

> **Note:** Full commands and screenshots are in labs/lab-09-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 05 — Bonus: n8n AI Agents with Skills  (optional, self-paced)

n8n Agents (Preview) · Model and instructions · Skills: a SKILL.md file · Web search · Testing the agent in chat

**Key concepts**

- n8n Agents — n8n's Agents area builds an agent without a workflow canvas: a model, instructions, skills and capabilities such as web search and memory.
- Skill — a Markdown file, SKILL.md, with a short description that tells the agent WHEN to use it and a body that tells it HOW to do one task.
- Instructions vs skills — the instructions are always read; a skill is loaded only when the task matches its description, so an agent can hold many skills without a huge prompt.
- Testing an agent — chat with it in 'Test agent', check each answer against the skill, then publish it.


### Lab 10 — Bonus: Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It

Learning outcome: Create an agent in n8n's Agents area, give it a model and instructions, upload a skill file (SKILL.md) that teaches it Quorvia's approval procedure, turn on web search, and test it in chat.

Goal: n8n's Agents (Preview) let you build an agent without a workflow canvas: you pick a model, write the instructions, and add skills. A skill is a Markdown file, SKILL.md, whose short description tells the agent WHEN to use it and whose body tells it HOW: here, the Quorvia purchase-approval procedure (remove GST, apply the approval rule, draft the approval email). You upload the skill, turn on Web search, and test the agent in its chat. Compare it with the Lab 1 agent: the same four parts, packaged differently. BONUS — this agent lives in n8n's Agents area, not on the Quorvia ERP Portal: it shows a second way to build an agent.

**What you'll build**

A 'Quorvia Purchase Approval' agent in n8n's Agents area with an uploaded skill, that names the right approver (after removing GST) and drafts an approval request email.   (Tools: n8n Agents (Preview): Create agent, Model, Instructions, Skills → Add skill → Create skill → Upload SKILL.md, Web search, Test agent; the skill file in this lab's folder.)

**Step-by-step**

1. In n8n go to Overview → the 'Agents' tab (Preview) → Create agent. Click 'Untitled' and name it 'Quorvia Purchase Approval'. No 'Agents' tab? Your n8n is older than version 3.4: on n8n Cloud open the admin panel (app.n8n.cloud/manage) and update the instance; self-hosted, pull the latest n8n image. If you cannot update, read the steps and screenshots instead.
2. Model: Select model → OpenAI → your OpenAI credential from Lab 1 → gpt-4.1-mini.
3. Instructions: paste the short instructions below.

   ```bash
   You help staff of Quorvia Electronics get purchases approved. Use the quorvia-purchase-approval skill for any approval question or approval email. Be brief. Never approve anything yourself.
   ```

4. Skills → Add skill → Create skill → Upload SKILL.md → choose SKILL.md from this lab's folder (skill/SKILL.md). Open it after the upload and read its description (when to use it) and its body (how).

   ```bash
   skill/SKILL.md · name: quorvia-purchase-approval
   ```

5. Capabilities → turn Web search On. Leave Session memory on.
6. Click 'Test agent' and ask the prompts below. Check each answer against the skill: GST removed first, the right approver, splitting refused, and an email in the skill's format.

   ```bash
   Who approves S$54,000 including GST? · Draft the approval email: Wei Ling Tan, Engineering, 2 AOI inspection cameras from Norvane Test Instruments, S$12,400 before GST, needed 30 Jan 2027, replace failing cameras · Can I split S$60,000 into two orders?
   ```

7. Edit SKILL.md on your laptop (for example change the sign-off), upload it again, and ask for another email: the agent follows the new version. Publish the agent when you are happy.

**Test it**

The agent says Head of Department for S$54,000 including GST (S$49,541.28 before GST), drafts an approval email in the skill's format with 'Points to check', and refuses to help split a S$60,000 order.

> **Note:** Full commands and screenshots are in labs/lab-10-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Wrap-Up

You have built a complete RAG chatbot in n8n across one day — from a first AI agent with tools to a multi-agent ERP assistant on the Quorvia ERP Portal, with a person approving every email it drafts.

**What you built**

- An AI agent with a model, memory, tools (Firecrawl web search, Calculator, Date & Time) and instructions, answering on the Quorvia ERP Portal's chat through a webhook and tested with edge-case prompts.
- A RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store, with chat memory, on the portal website.
- A measured comparison of fixed-size and semantic chunking, and of retrieval with and without a Cohere reranker.
- A multi-agent assistant: an orchestrator, a RAG research agent and an email-drafting agent, with human approval of every action.
- A persistent Pinecone knowledge base that survives restarts.
- Bonus: an n8n Agent built from a skill file (SKILL.md).

**What to do next**

- Point the chatbot at your own ERP's real user guides and policies (non-confidential, with approval).
- Compare Pinecone with other persistent stores (Qdrant Cloud, Supabase pgvector) on your own data.
- Add a re-ingestion schedule so the chatbot stays up to date as your documents change.
- Answer live questions (stock, order status) through an ERP API tool with role-based access, not the vector store.

---


## Next Steps

- First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.
- Second pass: rebuild the Lab 1 agent with its tools, the RAG chatbot and the orchestrator with its two specialist agents from memory.
- Apply the technique to your own ERP's user guides and policies (non-confidential, with approval).
- Review each lab's detailed steps in this guide and re-run the workflows on your own n8n instance.


## Glossary

- **RAG** — Retrieval-Augmented Generation — giving a language model relevant passages from your own documents at question time so its answer is grounded in your knowledge.
- **LLM** — Large Language Model — the AI model (such as OpenAI's GPT models) that generates the text of each answer.
- **Embedding** — A numeric vector that represents the meaning of a piece of text, so similar meanings sit close together.
- **Vector store** — A database that holds embedding vectors and returns the ones closest in meaning to a query.
- **Retrieval** — Finding the document chunks most similar to the user's question and passing them to the model as context.
- **Chunk** — A small slice of a document, sized so it retrieves well and fits inside the model's context window.
- **Chunk overlap** — A few characters shared between adjacent chunks so a sentence split across the boundary is not lost.
- **n8n** — A visual workflow automation tool in which you build automations, including chatbots, by connecting nodes on a canvas.
- **Node** — A single step in an n8n workflow that does one job, such as a trigger, a model call or a vector-store operation.
- **Workflow** — A connected set of n8n nodes that runs from a trigger through to a result.
- **Chat Trigger** — The 'When chat message received' node that starts a chatbot workflow and provides n8n's built-in chat window.
- **AI Agent** — The n8n node that orchestrates a chat model, tools and memory to answer conversationally.
- **Chat model** — The LLM connected to the AI Agent that writes the words of each answer.
- **Chat memory** — A component (Simple Memory) that remembers earlier turns so the chatbot handles follow-up questions.
- **System prompt** — The standing instruction that tells the AI Agent how to behave — for example, to answer only from the retrieved context.
- **Hallucination** — When a model states something that sounds plausible but is not supported by the knowledge base; RAG and a strict prompt reduce it.
- **Top-K** — How many of the most similar chunks the vector store returns for each question.
- **Fixed-size chunking** — Splitting text every N characters regardless of meaning; simple and fast, but it can cut a fact in half.
- **Semantic chunking** — Splitting text where the meaning changes, so each chunk holds one complete idea; Lab 5 cuts at section and line breaks with the Recursive Character Text Splitter, and advanced versions compare the embeddings of neighbouring sentences.
- **Token** — A small piece of text (a word or part of a word) that a model reads and writes; limits and prices are counted in tokens.
- **Temperature** — A sampling parameter: low values make the model pick the likeliest next token (repeatable answers); high values make it more varied.
- **Tool** — A function an AI agent may call, such as a calculator or a web search; its description tells the model when to use it.
- **Skill** — A SKILL.md file that teaches an agent one task: a short description (when to use it) and a body (how).
- **Edge case** — An unusual input, such as a boundary value or a prompt injection, used to test where an AI agent gives wrong answers.
- **Reranker** — A model (such as Cohere Rerank) that re-scores a shortlist of retrieved chunks against the question and keeps only the most relevant.
- **Hit rate** — The share of test questions for which the retrieved chunks contain the right answer; used in Labs 5 and 6 to compare settings.
- **Pinecone** — A managed cloud vector database; its index keeps vectors after n8n restarts, unlike the in-memory Simple Vector Store.
- **Namespace** — A named partition inside a Pinecone index, used here to keep the purchase-order vectors together.
- **Webhook** — A URL that starts an n8n workflow when another system, such as the ERP portal's chat widget, sends it a request; a Respond to Webhook node sends the answer back.
- **Human in the loop** — A design in which a person must approve an AI-drafted action before the workflow carries it out; in n8n, Gmail 'Send and Wait for Response'.
- **Multi-agent system** — Several AI agents with different instructions and tools; an orchestrator agent delegates parts of the work to specialist agents.
- **Orchestrator** — The agent that receives the user's request, decides which specialist agents to call and combines their results.
