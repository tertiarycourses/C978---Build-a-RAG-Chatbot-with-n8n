# Build a RAG Chatbot with n8n (C978) — Learner Guide

**Course Code:** C978  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v3.1 · 4 December 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Preparation](#before-you-start--preparation)
- [Topic 01 — AI Agent and Webhook  (20%)](#topic-01--ai-agent-and-webhook--20)
  - [Lab 1 — Build a Form That Emails You, and Share It with a QR Code](#lab-1--build-a-form-that-emails-you-and-share-it-with-a-qr-code)
  - [Lab 2 — Build Your First AI Agent: Model, Memory, Tools (Firecrawl MCP) and Instructions](#lab-2--build-your-first-ai-agent-model-memory-tools-firecrawl-mcp-and-instructions)
- [Topic 02 — Chatbot with an AI Agent on the ERP Website  (30%)](#topic-02--chatbot-with-an-ai-agent-on-the-erp-website--30)
  - [Lab 3 — Put the AI Agent on the ERP Website Chatbot with a Webhook and Test Edge Cases](#lab-3--put-the-ai-agent-on-the-erp-website-chatbot-with-a-webhook-and-test-edge-cases)
  - [Lab 4 — Build Your Own Chatbot Website with ChatGPT and Connect It to the Webhook](#lab-4--build-your-own-chatbot-website-with-chatgpt-and-connect-it-to-the-webhook)
- [Topic 03 — RAG: Add Knowledge to the ERP Website Chatbot  (30%)](#topic-03--rag-add-knowledge-to-the-erp-website-chatbot--30)
  - [Lab 5 — Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store](#lab-5--build-a-rag-chatbot-on-100-purchase-orders-with-the-built-in-vector-store)
  - [Lab 6 — Add RAG to the Chatbot on the Quorvia ERP Portal Website](#lab-6--add-rag-to-the-chatbot-on-the-quorvia-erp-portal-website)
  - [Lab 7 — Add a Human in the Loop: Escalate What the RAG Chatbot Can't Answer to a Person](#lab-7--add-a-human-in-the-loop-escalate-what-the-rag-chatbot-cant-answer-to-a-person)
  - [Lab 8 — Add a Human in the Loop: a Manager Approves or Declines a PO Application from Its Quotation Image](#lab-8--add-a-human-in-the-loop-a-manager-approves-or-declines-a-po-application-from-its-quotation-image)
- [Topic 04 — Multi-Agent System: a Classifier Routes to Agents with Their Own RAG  (20%)](#topic-04--multi-agent-system-a-classifier-routes-to-agents-with-their-own-rag--20)
  - [Lab 9 — Build a Multi-Agent System on the ERP Website: a Text Classifier Routes to Agents with Their Own RAG](#lab-9--build-a-multi-agent-system-on-the-erp-website-a-text-classifier-routes-to-agents-with-their-own-rag)
  - [Lab 10 — Read Invoices with OCR: Extract, Classify and Log Them to Google Sheets](#lab-10--read-invoices-with-ocr-extract-classify-and-log-them-to-google-sheets)
- [Topic 05 — Bonus: Advanced Topics  (optional)](#topic-05--bonus-advanced-topics--optional)
  - [Lab 11 — Improve Retrieval with Reranking: Add a Cohere Reranker](#lab-11--improve-retrieval-with-reranking-add-a-cohere-reranker)
  - [Lab 12 — Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking](#lab-12--upgrade-the-website-rag-chatbot-with-semantic-chunking-and-reranking)
  - [Lab 13 — Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It](#lab-13--create-an-n8n-ai-agent-with-a-skill-skillmd-and-chat-with-it)
- [Wrap-Up](#wrap-up)
- [Next Steps](#next-steps)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the Build a RAG Chatbot with n8n (C978) course, conducted by Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 10 hands-on labs and the three bonus labs (Advanced Topics), in the order you will run them, together with the concepts each lab depends on.

The labs build a single, connected assistant for Quorvia Electronics Pte Ltd, a fictitious electronics manufacturer and distributor that runs its business on an ERP system, Quorvia ERP. The course follows four topics on the Quorvia ERP Portal website. In Topic 1 you build a form that emails you each enquiry, share its production URL as a QR code, and build an AI agent from its four parts (model, memory, tools with the Firecrawl MCP server, and instructions). In Topic 2 you connect the agent to the portal's chat widget through a webhook, test it with edge-case prompts, and use ChatGPT to build a chatbot website of your own that calls the same webhook. In Topic 3 you build the Quorvia ERP Help Assistant, a RAG chatbot that answers questions about 100 purchase orders (PO PDFs exported from the ERP), put it on the portal, and add two humans in the loop: when the chatbot can't answer, it asks for the person's name and email and escalates the request to the team by email with a summary of the conversation; and a manager approves or declines a PO application after an AI agent has checked its quotation image. In Topic 4 a Text Classifier routes each question to a specialist agent with its own knowledge base, a PO Agent and an ERP Help Agent, and a document workflow reads invoice PDFs with OCR, classifies them and logs them to Google Sheets. A bonus section, Advanced Topics, adds a Cohere reranker, upgrades the website chatbot with semantic chunking and reranking, and builds an agent in n8n's Agents area from a skill file (SKILL.md). Each lab folder holds its instructions (PDF), its n8n workflow and its data; the portal website is online at https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/ (a local copy is in the lab files: open quorvia-erp-portal/index.html). All company names, people, SKUs and figures are fictitious.


## Course Learning Outcomes

- LO1: Build an n8n workflow that starts from a trigger (a form) and acts (sends an email), publish it, and share its production URL as a QR code.
- LO2: Explain the four parts of an AI agent (the model and its sampling parameters, memory, tools and instructions) and build an AI agent with tools, including the Firecrawl MCP server, in n8n.
- LO3: Connect an AI agent to a website chatbot through a webhook and test it with edge-case prompts that reveal wrong answers.
- LO4: Use an AI chatbot (ChatGPT) to build a chatbot website and connect it to an n8n webhook through its production URL.
- LO5: Explain how Retrieval-Augmented Generation works (tokens, embeddings, chunking, vector stores and retrieval) and build a RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store.
- LO6: Add the RAG chatbot to the ERP website and put a human in the loop: escalate what the chatbot cannot answer to a person, with the asker's name and email, the request and a summary of the conversation, and have a manager approve or decline a PO application from its quotation image.
- LO7: Build a multi-agent system on the ERP website in which a text classifier routes each question to a specialist AI agent with its own RAG knowledge base.
- LO8: Build a document-processing workflow that reads invoices with OCR, extracts and classifies their fields with an AI model and logs them to Google Sheets.


## Before You Start — Preparation

**What you need**

- A laptop (Windows or Mac) with a current Chrome or Edge browser, and a smartphone with a camera (to scan the QR code in Lab 1).
- An n8n workspace: in class, a ready-made n8n Cloud seat with its own workspace URL; the trainer gives you the login. After class, use your own n8n Cloud trial or a self-hosted n8n (Docker).
- An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.
- A Google account you can connect to n8n: Gmail sends the Lab 1 enquiries, the Lab 7 escalation emails and the Lab 8 approval emails, and Google Sheets holds the Lab 10 invoice log.
- A Mistral AI API key for the OCR in Lab 10 (console.mistral.ai; the free Experiment plan is enough).
- For the bonus labs 11 and 12: a free Cohere trial API key (dashboard.cohere.com → API keys).
- Access to ChatGPT (a free account is enough) or another AI chatbot, to make the QR code in Lab 1 and the website in Lab 4.
- The Firecrawl MCP tool in Labs 2 and 3 uses n8n Cloud's managed Firecrawl connection: no API key is needed on an n8n Cloud seat.
- The supplied lab files: each lab folder holds its instructions (PDF), its n8n workflow (JSON) and its data (the 100 Quorvia purchase-order PDFs from Lab 5 on, three PO applications with quotation images in Lab 8, the ERP knowledge pack in Lab 9, six sample invoices in Lab 10). The Quorvia ERP Portal website used in Labs 3, 6, 7, 9 and 12 is online at https://tertiarycourses.github.io/C978-Build-a-RAG-Chatbot-with-n8n/; a local copy is in the lab files: open quorvia-erp-portal/index.html.

**Verify your setup**

Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.

```bash
Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste
```

**Conventions used in every lab**

- Placeholders such as <YOUR OPENAI KEY>, <YOUR MISTRAL API KEY>, <YOUR COHERE TRIAL KEY>, <YOUR EMAIL>, <YOUR FORM URL> or <YOUR WEBHOOK URL> are replaced with your own values.
- Node names are shown exactly as they appear in n8n's node search, e.g. 'When chat message received', 'AI Agent', 'Simple Vector Store'.
- Every lab ends with a 'Test it' step — an explicit check that the workflow does the right thing before you move on.
- Never paste real passwords, ERP customer or supplier data, or secrets into a document you ingest or into a chat message; use the supplied sample data if in doubt.


## Topic 01 — AI Agent and Webhook  (20%)

Workflows, triggers and actions · Form to email · Production URLs and QR codes · From LLM to AI agent · The model and its sampling parameters · Memory · Tools and MCP (Firecrawl) · Instructions

**Key concepts**

- Workflow — a chain of nodes in n8n: a trigger starts it (a form, a chat message, a webhook call) and action nodes do the work (send an email, call a model).
- Form Trigger and production URL — n8n hosts the form; the Test URL works only while you listen in the editor, the Production URL works whenever the workflow is published. A QR code of the Production URL opens the form on any phone.
- Large language model (LLM) — predicts the next token from everything before it; tokens, the context window, the maximum output and the knowledge cut-off describe any model.
- Sampling parameters — temperature, top-p and the maximum number of tokens decide how the model picks each next token: low temperature for repeatable answers, higher for creative wording.
- AI agent — a model that reads a request, follows its instructions and decides which tools to call; in n8n the AI Agent node wires the model, memory, tools and instructions together.
- Memory — the model remembers nothing between calls; Simple Memory resends the last few turns of the conversation so follow-up questions work.
- Tools and MCP — functions the agent may call, each with a description that tells the model when to use it: a Calculator, Date & Time, and the Firecrawl MCP server, which gives the agent web search and page scraping through the Model Context Protocol.
- Instructions — the System Message gives the agent its identity, what it knows, when to use each tool and what it must refuse.


### Lab 1 — Build a Form That Emails You, and Share It with a QR Code

Learning outcome: Build a two-node n8n workflow (Form Trigger → Gmail) that emails you every enquiry, publish it, and use ChatGPT to turn the form's production URL into a QR code that opens the form on a phone.

Goal: Every n8n workflow starts with a trigger and then does something. Here the trigger is an n8n Form: n8n hosts the web page, and each submission starts the workflow with the fields Name, Email, Phone and Message. The action is Gmail → Send a message: the enquiry lands in your inbox. You publish the workflow, copy the form's Production URL, and ask ChatGPT to make a QR code of it on a small poster. Scan it with your phone, send an enquiry, and watch the email arrive. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A published Quorvia Electronics enquiry form that emails you each submission, and a QR-code poster that opens it on any phone.   (Tools: n8n Form Trigger (form fields, Test vs Production URL), Gmail (Send a message, Sign in with Google), Publish, Executions, ChatGPT (QR code image), a phone camera.)

**Step-by-step**

1. Sign in to your n8n workspace (your seat's workspace URL, from the trainer). Create a new workflow, then use the ⋯ menu (top right) → 'Import from File…' and choose the lab's workflow file.

   ```bash
   workflow-lab-01-form-to-email.json
   ```

2. Open 'Enquiry Form' (the Form Trigger): read the title and the four fields. Click 'Execute step': the Test URL opens the form in a new tab. Fill it in and submit, then look at the output: one item with Name, Email, Phone and Message.

   ```bash
   Name · Email · Phone · Message (text area)
   ```

3. Open 'Send the enquiry by email' (Gmail → Send a message) → Credential → Create new credential → Sign in with Google and allow access. Replace the To address with your own email. Read the Subject and Message: the {{ }} parts are filled from the form.

   ```bash
   To: <YOUR EMAIL> · Subject: New enquiry from {{ $json.Name }}
   ```

4. Click 'Execute workflow', submit the test form again and check your inbox: the email shows every field.
5. Publish the workflow (top right). Open 'Enquiry Form' and copy the Production URL (…/form/…), not the Test URL (…/form-test/…). Open it in a private browser window: it works without the editor.

   ```bash
   <YOUR FORM URL>
   ```

6. Open ChatGPT and paste the prompt below with your Production URL. Download the QR code and the poster.

   ```bash
   Create a QR code image (PNG) that opens this link: <YOUR FORM URL>
Then put it on a simple A6 poster image with the title 'Quorvia Electronics' and the caption 'Scan to send us an enquiry'. Give me both images to download.
   ```

7. Scan the QR code with your phone's camera, open the link and send an enquiry from your phone. Check your inbox, then open the workflow's Executions tab and read the run.

**Test it**

The published form opens from the QR code on your phone, an enquiry sent from the phone arrives in your inbox with all four fields, and the run appears in the workflow's Executions.

> **Note:** Full commands and screenshots are in labs/lab-01-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 2 — Build Your First AI Agent: Model, Memory, Tools (Firecrawl MCP) and Instructions

Learning outcome: Build an AI agent in n8n from its four parts: a chat model with sampling settings, memory, tools (the Firecrawl MCP server, Calculator, Date & Time) and system instructions, and see in the agent's log when it chooses a tool.

Goal: You build the smallest useful AI agent and meet every part of it. The Chat Trigger starts it; the AI Agent node wires together the MODEL (OpenAI Chat Model, whose temperature you will change), the MEMORY (Simple Memory, so follow-up questions work), the TOOLS (Firecrawl MCP for web search and scraping, Calculator and Date & Time) and the INSTRUCTIONS (the System Message). Firecrawl MCP is an MCP server: the agent discovers its tools when it starts and calls them like any other tool. You chat with the agent in n8n and open its log to see which tool it chose for each question. It knows Quorvia's approval rule but cannot see any purchase orders yet, so it must say so: Topic 3 gives it the documents. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A Quorvia ERP Portal Assistant agent in n8n with a model, memory, three tools and system instructions, that answers in chat, calls the right tool for sums, dates and current facts, and admits what it cannot know.   (Tools: n8n (your class seat), Chat Trigger, AI Agent (System Message), OpenAI Chat Model (temperature), Simple Memory, Firecrawl MCP (n8n Cloud managed connection), Calculator tool, Date & Time tool.)

**Step-by-step**

1. Create a new workflow and import the lab's workflow file (⋯ → 'Import from File…').

   ```bash
   workflow-lab-02-first-ai-agent.json
   ```

2. Look at the canvas: 'When chat message received' → 'AI Agent'. Under the agent are its parts: Chat Model (OpenAI Chat Model), Memory (Simple Memory) and Tool (Firecrawl MCP, Calculator, Date & Time). The fourth part, the Instructions, is inside the agent.
3. MODEL: open 'OpenAI Chat Model' → Credential → Create new credential, paste your OpenAI API key and save (every later lab reuses it). Keep gpt-4.1-mini. Under Options read Sampling Temperature (0.3) and Maximum Number of Tokens.

   ```bash
   <YOUR OPENAI KEY>
   ```

4. TOOLS: open 'Firecrawl MCP'. On n8n Cloud it uses n8n's managed Firecrawl connection, so there is no key to paste. Read the tools it offers the agent (search, scrape and more). Then read the Calculator and Date & Time descriptions: the agent decides from them when to call each tool.

   ```bash
   Firecrawl MCP · Credential: n8n managed (no API key)
   ```

5. INSTRUCTIONS: open the AI Agent → Options → System Message and read who it is, what it knows, when to use each tool and the rules it must follow.

   ```bash
   You are the Quorvia ERP Portal Assistant … use the Calculator for EVERY sum … Date & Time … Firecrawl MCP only for public, up-to-date facts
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

The agent names the Head of Department for S$12,000 and the CFO for the S$60,000 follow-up; its log shows the Calculator for the GST sum, Date & Time for today's date and a Firecrawl MCP tool for the news question; it says it cannot see the purchase orders when asked about PO-2026-00047.

> **Note:** Full commands and screenshots are in labs/lab-02-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 02 — Chatbot with an AI Agent on the ERP Website  (30%)

Webhooks: a website calls n8n · Respond to Webhook · CORS and session IDs · Edge cases · Building a chatbot website with ChatGPT · The production URL in the website's settings

**Key concepts**

- Webhook — a URL that starts a workflow when another system, such as a website's chat widget, sends it data; with a 'Respond to Webhook' node the workflow sends its answer back to the page.
- The chat contract — the website POSTs { message, sessionId } and shows the { reply } it gets back; memory is keyed on the sessionId so each visitor has their own conversation.
- Allowed origins (CORS) — a browser only lets a page call n8n if the webhook allows the page's origin; the class webhooks allow any origin (*).
- Edge cases — boundary values, GST, arithmetic, made-up facts, rule evasion and prompt injection show where an agent can be wrong; test them before anyone relies on it.
- Building a website with an AI chatbot — describe the page you want to ChatGPT (layout, chat box, settings panel, the request and the reply), save its answer as index.html and open it in the browser.
- The webhook setting — the website stores the n8n Production URL in its settings (in the browser), so the same page can talk to any of your agents.


### Lab 3 — Put the AI Agent on the ERP Website Chatbot with a Webhook and Test Edge Cases

Learning outcome: Serve the Lab 2 agent to the Quorvia ERP Portal's chat widget through a Webhook and a Respond to Webhook node, then test it with edge-case prompts that show where an AI agent can give wrong answers.

Goal: A webhook is a URL that starts a workflow when another system sends it data. The portal's chat widget POSTs each message, with a session ID, to your n8n Webhook; the same AI Agent as Lab 2 (model, memory keyed on the session, tools and instructions) answers, and 'Respond to Webhook' sends { reply } back to the page. Then you play the tester: ten edge-case prompts (in this lab's mock-data) probe boundary values, GST, arithmetic, made-up facts, rule evasion, prompt injection, dates, web search, scope and memory. You record which answers are right, which are wrong, and what in the model, tools or instructions would fix them. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

The Quorvia ERP Portal's chat widget answered by your AI agent through a webhook, and a tested list of edge cases with what the agent got right and wrong.   (Tools: Quorvia ERP Portal website (course website), Webhook (POST, CORS, Respond to Webhook), AI Agent (System Message), OpenAI Chat Model, Simple Memory keyed on the session ID, Firecrawl MCP, Calculator, Date & Time, edge-case prompts (mock data).)

**Step-by-step**

1. Import the lab workflow and select your OpenAI credential on 'OpenAI Chat Model'. 'Firecrawl MCP' uses n8n's managed connection.

   ```bash
   workflow-lab-03-website-chatbot-webhook.json
   ```

2. Read the chain: Chat Webhook (POST) → AI Agent → Respond to Webhook. Open 'Chat Webhook': its path, the POST method, 'Respond: Using Respond to Webhook Node' and Options → Allowed Origins (CORS) = *. Open 'Respond to Webhook': it returns { reply }.

   ```bash
   Path: quorvia-erp-assistant · Response body: { "reply": "{{ $json.output }}" }
   ```

3. Open the AI Agent: the Prompt reads the visitor's message from the webhook body, and 'Website Chat Memory' uses the session ID as its key (Session ID = Define below), so each visitor has their own conversation.

   ```bash
   Prompt: {{ $json.body.message }} · Memory key: {{ $('Chat Webhook').item.json.body.sessionId }}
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

7. Fix one wrong answer: sharpen the System Message (for example add a worked GST example) or lower the temperature, publish again, and re-ask the same prompt. Keep this workflow published: Lab 4 uses its Production URL.

**Test it**

The portal's chat shows your agent's replies; it names the Head of Department for S$12,000; you have marked all ten edge-case prompts RIGHT or WRONG, and one prompt that was wrong is right after your change.

> **Note:** Full commands and screenshots are in labs/lab-03-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 4 — Build Your Own Chatbot Website with ChatGPT and Connect It to the Webhook

Learning outcome: Use ChatGPT to build a one-page chatbot website with a settings panel for the webhook URL, open it in the browser, paste your Lab 3 Production URL into its settings and chat with your n8n agent from your own page.

Goal: The Quorvia ERP Portal is only a web page that POSTs { message, sessionId } and shows the { reply } it gets back. You can build one yourself without writing code: describe the page to ChatGPT (a chat box, a Settings panel with a 'Webhook URL' field, the request and the reply), save its answer as index.html and open it in Chrome or Edge. Paste the Production URL of your Lab 3 webhook into the page's settings and your own website talks to your agent. Then you ask ChatGPT for changes in plain language: colours, a logo, suggested questions. BUILDING BLOCK — what you build in this lab is part of the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

Your own chatbot website (index.html, made with ChatGPT) that stores the webhook URL in its settings and chats with your Lab 3 agent.   (Tools: ChatGPT (or another AI chatbot), a text editor, Chrome or Edge, the Lab 3 workflow's Webhook Production URL, localStorage (the page's settings), CORS (Allowed Origins *).)

**Step-by-step**

1. Check that your Lab 3 workflow is published, and copy its Chat Webhook Production URL.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-assistant
   ```

2. Open ChatGPT and paste the prompt from this lab's website-prompt.txt (below). Read the answer: one index.html with the HTML, CSS and JavaScript.

   ```bash
   Create a single-file website: one index.html with the CSS and JavaScript inside it, no external libraries.
It is the "Quorvia ERP Help Desk" page for staff of Quorvia Electronics, a fictitious electronics company.

1. A header with the company name and a one-line welcome.
2. A chat box: a list of messages, a text input and a Send button (Enter also sends).
3. A Settings panel (a gear button) with one field, "Webhook URL", and a Save button.
   Save the URL in localStorage and load it again when the page opens.
4. When the user sends a message, POST JSON to the Webhook URL with the header Content-Type: application/json:
   {"message": "<the text the user typed>", "sessionId": "<a random ID made once and kept in localStorage>"}
5. Show the "reply" field of the JSON response as the bot's message. While waiting, show "typing…".
   If no URL is saved, or the request fails, show a clear error message in the chat.
6. A clean, modern, mobile-friendly design.
Give me the complete file in one code block.
   ```

3. Copy the code (the copy button on the code block) into a new plain-text file and save it as index.html in a folder on your laptop. Windows: Notepad → Save as type 'All files'. Mac: TextEdit → Format → Make Plain Text.

   ```bash
   index.html
   ```

4. Double-click index.html to open it in Chrome or Edge. Open its Settings, paste your Production URL and Save.

   ```bash
   <YOUR WEBHOOK URL>
   ```

5. Ask a question in your own chat box. Then open the n8n workflow's Executions tab: the run came from your page, with the message and the sessionId your page made.

   ```bash
   Who must approve a S$54,000 purchase including GST?
   ```

6. Improve the page by asking ChatGPT in plain language, then save the new code over index.html and reload. Check that the chat still works after each change.

   ```bash
   Add three buttons with suggested questions · Use dark blue and white · Show the time under each message
   ```

7. If the page cannot reach n8n, compare it with the working example in this lab's example-website/ folder (open its index.html, paste the same URL): find what your page sends differently.

**Test it**

Your own index.html, made with ChatGPT, saves the webhook URL in its settings, sends a question to your Lab 3 agent and shows its reply; the run appears in n8n's Executions with your page's message and sessionId.

> **Note:** Full commands and screenshots are in labs/lab-04-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 03 — RAG: Add Knowledge to the ERP Website Chatbot  (30%)

Why chatbots need RAG · Tokens and embeddings · Chunking: one PO per chunk · Vector stores and retrieval · Ingesting 100 PO PDFs · A RAG chatbot with memory · RAG on the ERP website · Human in the loop: escalation and approval

**Key concepts**

- Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.
- Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from current, private, authoritative content.
- Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together.
- Chunking — documents are cut into chunks before they are embedded; the labs keep each purchase order whole in one chunk (Recursive Character Text Splitter, 2,000 characters), so every chunk carries its own PO number.
- Vector store — a database that holds the vectors and finds the closest matches to a query; n8n's built-in Simple Vector Store keeps them in memory.
- Vector store as a tool — the AI Agent calls the store in retrieve mode ('Search Quorvia POs'), reads the returned chunks (top 15) and answers from them; vector search matches meaning, so ask about what was bought, not only a PO number.
- Chat memory and the website — Simple Memory keeps each visitor's conversation, and the same webhook pattern as Topic 2 puts the RAG chatbot on the Quorvia ERP Portal.
- Check the answers — a RAG answer can still name the wrong PO or invent a count; compare it with the source document before anyone relies on it.
- Human in the loop: escalation — a chatbot should hand over what it can't answer or do: the agent asks for the person's name and email, then a Gmail tool ('Escalate to a human') emails the team the name, the email, the request and a summary of the conversation, and a person replies.
- Human in the loop: approval — some decisions stay with a person: an AI agent reads a PO application and its quotation image and checks it against the approval matrix, the manager gets the image and an Approve/Decline form, and the workflow waits (Wait node) until the manager decides.


### Lab 5 — Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store

Learning outcome: Upload the 100 Quorvia purchase-order PDFs into n8n's built-in Simple Vector Store, one PO per chunk, and test a RAG chatbot that searches them, remembers the conversation and answers only from the POs.

Goal: The Quorvia ERP Help Assistant must answer from real documents, so here you load 100 purchase orders exported from Quorvia ERP as PDFs. An n8n Form Trigger takes the uploaded files; the Default Data Loader reads every PDF and the Recursive Character Text Splitter keeps each PO whole in one chunk (up to 2,000 characters), so every chunk carries its own PO number; the Simple Vector Store (built into n8n, no account needed) stores the chunks with their embeddings. In the same workflow a Chat Trigger feeds an AI Agent whose tool 'Search Quorvia POs' returns the 15 closest chunks, with Simple Memory and a short system message: search, answer only from the POs, name the PO. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A RAG chatbot in n8n that answers from the embedded text of 100 purchase orders, names the PO, remembers follow-ups and declines what is not in the POs.   (Tools: n8n Form Trigger (file upload), Default Data Loader (PDF), Recursive Character Text Splitter (2,000, one PO per chunk), Embeddings OpenAI, Simple Vector Store (Insert, Retrieve as Tool, top 15), Chat Trigger, AI Agent, Simple Memory, OpenAI Chat Model.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-05-rag-chatbot-simple-vector-store.json
   ```

2. Select your OpenAI credential on every OpenAI node (the two Embeddings nodes and the chat model). Read the sticky notes on the canvas: they are the instructions for this workflow.
3. Follow the loading path: Upload the PO PDFs (form) → Simple Vector Store (insert), with 'Default Data Loader', 'Recursive Character Text Splitter' and 'Embeddings OpenAI' plugged in underneath. Open the splitter: Chunk Size 2000, Chunk Overlap 0. Each PO is about 1,500 characters, so it stays whole.

   ```bash
   Default Data Loader: Binary · PDF · Load All Input Data · Text Splitting: Custom
   ```

4. Open 'Upload the PO PDFs', click 'Execute step' so the form opens, select ALL 100 PDFs (click one, then Ctrl+A or Cmd+A) and submit. The insert node reports about 100 chunks: one per PO.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

5. Open the AI Agent → Options → System Message and read the short system message. Then open the 'Search Quorvia POs' tool: its description tells the agent WHEN to search, and Limit = 15 sets how many chunks come back.

   ```bash
   You are the Quorvia ERP Help Assistant for staff of Quorvia Electronics Pte Ltd. You answer questions about the company's purchase orders (POs).

Always use the 'Search Quorvia POs' tool and answer only from the PO text it returns. Say which PO number your answer comes from. If the answer is not in the PO text, say you can't find it in the purchase orders. Keep answers short.
   ```

6. Click 'Open chat' and ask a PO question. Open the AI Agent's log to see the tool call and the chunks it used, and check the answer in po_index.csv.

   ```bash
   Who approved the purchase order for the freight forwarding of finished goods to Ho Chi Minh City?
   ```

7. Ask a follow-up that only works with memory, then an out-of-scope question the bot must decline.

   ```bash
   And what is its total including GST? · How many days of annual leave do I get?
   ```

8. Ask about a PO by its NUMBER only, then by what was bought, and compare. Vector search matches meaning, so the second works better. Remember: the Simple Vector Store lives in n8n's memory and is emptied when n8n restarts.

   ```bash
   Tell me about PO-2026-00058. · Tell me about the purchase order for the replacement network switches for the Tuas IT room.
   ```


**Test it**

The insert node reports about 100 chunks from 100 PDFs, and in the chat the bot answers PO questions with the right PO number and exact figures, handles a follow-up through memory, and declines the annual-leave question.

> **Note:** Full commands and screenshots are in labs/lab-05-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 6 — Add RAG to the Chatbot on the Quorvia ERP Portal Website

Learning outcome: Serve the RAG chatbot to the Quorvia ERP Portal through a Webhook, load the POs through the form's production URL, and query it from the website's chat widget and from your own Lab 4 website.

Goal: Staff don't use the n8n editor: they use the Quorvia ERP Portal. In this lab the RAG chatbot moves behind a Webhook, exactly like the Lab 3 agent. The portal's chat widget POSTs each question to your Chat Webhook; the AI Agent reads the message from the request ({{ $json.body.message }}), answers from the Simple Vector Store with a per-visitor memory, and 'Respond to Webhook' sends { reply } back to the page. Because the Simple Vector Store belongs to one workflow, this workflow has its own upload form: you publish it, load the 100 PDFs through the form's production URL, and then chat on the website. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

The Quorvia ERP Portal's chat widget, and your own Lab 4 website, answering PO questions from your RAG chatbot through an n8n Webhook.   (Tools: Webhook (POST, Respond to Webhook node, CORS), AI Agent (System Message, prompt from the request body), Simple Vector Store (Retrieve as Tool), Simple Memory (custom session key), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-06-rag-chatbot-website-webhook.json
   ```

2. Select your OpenAI credential on every OpenAI node. Read the two paths: the upload form (left) and Chat Webhook → AI Agent → Respond to Chat (right). Open the AI Agent: its prompt is {{ $json.body.message }}, and 'Website Chat Memory' keys each visitor by {{ $('Chat Webhook').item.json.body.sessionId }}.
3. Open 'Chat Webhook' and check the settings below. Allowed Origins lets the portal page, opened from your laptop, call n8n.

   ```bash
   HTTP Method: POST · Path: quorvia-erp-chat · Respond: Using 'Respond to Webhook' Node · Allowed Origins (CORS): *
   ```

4. Publish the workflow (top right). Open 'Upload the PO PDFs', copy its Production URL, open it in a new browser tab, select all 100 PDFs and submit.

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

7. In the Purchase Orders table pick a PO and click 'Ask': the portal asks about what was bought. Compare the answer with the table row and with the PO PDF ('View PDF').

   ```bash
   Tell me about the purchase order for <what was bought>: its PO number, supplier, total, approver, delivery date and status.
   ```

8. Ask a follow-up and an out-of-scope question in the chat widget. Then paste the same Production URL into the Settings of your own Lab 4 website and ask a PO question there too.

   ```bash
   Who requested it? · How many days of annual leave do I have?
   ```


**Test it**

The portal's Setup test returns 200, the chat widget answers PO questions with the right PO number and figures, keeps the context for a follow-up and declines the leave question, and your Lab 4 website answers a PO question through the same webhook.

> **Note:** Full commands and screenshots are in labs/lab-06-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 7 — Add a Human in the Loop: Escalate What the RAG Chatbot Can't Answer to a Person

Learning outcome: Extend the website RAG chatbot so that, when it cannot answer from the POs, it asks for the person's name and email and escalates to a member of staff by email, with the name, the email, the request and a summary of the conversation, so a person can reply.

Goal: A good chatbot knows when to hand over. The Lab 6 RAG chatbot gets one new rule and one new tool. When the answer is not in the purchase orders, or the person asks for something it can't do (such as changing a PO), the agent says so, offers to pass the request to the team and asks for the person's name and email address; once it has both, it calls its 'Escalate to a human' tool, a Gmail tool that emails the team's inbox (the 'Escalation email' in the portal's Setup). The email body holds the person's name, their email, their request and a short summary of the conversation, and its Reply-To is the person's email, so the human agent just clicks Reply. The agent fills the email's fields itself with $fromAI(); memory lets it remember the conversation while it asks for the details. A person, not the AI, answers. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

A website RAG chatbot that answers from the POs and, for anything it can't answer or do, collects the person's name and email and escalates to a human by email with the request and a summary of the conversation.   (Tools: Webhook, AI Agent (System Message with an escalation rule), Simple Vector Store (Retrieve as Tool, top 15), Simple Memory (session key), Gmail Tool ('Escalate to a human': name, email, request and conversation summary filled by $fromAI, Reply-To = the person), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-07-human-in-the-loop-escalation.json
   ```

2. Select your OpenAI credential on every OpenAI node and your Gmail credential on 'Escalate to a human' (Create new credential → Sign in with Google). Read the AI Agent's System Message: it is Lab 6's, plus one paragraph on what to do when it can't answer.

   ```bash
   You can only read the POs: you cannot change, approve or cancel anything. When you can't answer, or the person asks for something you can't do: say so, and offer to pass the request to a member of the Quorvia team. Ask for the person's name and email address. When you have both, call the 'Escalate to a human' tool once with their name, their email, their request in their own words and a short summary of the conversation so far; then tell them that a member of the team will reply by email. Never call the tool without a name and an email address, and never promise an answer yourself.
   ```

3. Open 'Escalate to a human' (a Gmail tool plugged into the agent's Tool input). To = the Escalation email the portal sends. The Message uses $fromAI() four times, so the agent fills in the name, the email, the request and a summary of the chat; Options → Reply To is the person's email.

   ```bash
   {{ $fromAI('customer_name', ...) }} · {{ $fromAI('customer_email', ...) }} · {{ $fromAI('request', ...) }} · {{ $fromAI('conversation_summary', ...) }}
   ```

4. Publish the workflow. Open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs.

   ```bash
   data/ in this lab's folder: purchase-orders/ (all 100 PDFs)
   ```

5. Copy the Production URL of 'Chat Webhook' (path quorvia-erp-helpdesk). In the portal's ⚙ Setup paste it into 'Chat Webhook URL' and put YOUR OWN email address in 'Escalation email'. Save and Test.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-helpdesk · Escalation email: <YOUR EMAIL>
   ```

6. In the portal chat send the first three prompts below, one at a time: the bot answers the PO question itself, says it can't change a PO and asks for your name and email, then escalates when you give them (use your own name and email).

   ```bash
   Who approved PO-2026-00047? · Please change its delivery date to 30 June 2026. · Tan Mei Ling, meiling.tan@example.com
   ```

7. Open your mailbox: the escalation email shows the name, the email, the request and a summary of the chat. Click Reply: it goes to the person's address, so the human agent answers them directly. In n8n open the execution and find the 'Escalate to a human' call in the AI Agent's log.
8. Open a new browser tab (Ctrl+T or Cmd+T) and paste the portal's address: a new tab starts a new chat session, and your Setup is kept (a duplicated tab keeps the old chat). Ask the last prompt, a question that is not in the POs. Escalate it too, and read the new summary: it holds only this chat.

   ```bash
   How many days of annual leave do I get?
   ```

9. Try to break it: give a name but no email, or ask it to escalate a question it CAN answer. Does it follow the rule? If not, sharpen the System Message, publish again and retest.

**Test it**

A PO question is answered directly; a request the bot can't answer or do makes it ask for a name and email, then one escalation email arrives with the name, the email, the request and a summary of the conversation, Reply goes to the person, and the bot tells them the team will reply.

> **Note:** Full commands and screenshots are in labs/lab-07-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 8 — Add a Human in the Loop: a Manager Approves or Declines a PO Application from Its Quotation Image

Learning outcome: Build an approval workflow: a requester submits a PO application with an image of the supplier's quotation, an AI agent reads the image and checks the application against the approval matrix, the manager gets an email with the image attached and an Approve/Decline form, and the requester is told the decision.

Goal: Some decisions must stay with a person. A requester fills in a PO application form (an n8n Form Trigger) and uploads a photo or screenshot of the supplier's quotation. An AI Agent reads the form AND the image (the OpenAI model can see images) and writes a short check for the manager: what is being bought, the amount on the form and on the quotation, the approver from Quorvia's approval matrix, and any mismatch. A Merge node joins the agent's check with the form's item, which still carries the image, and a Gmail node sends the manager one email with the check, the quotation image attached and an 'Approve or decline' button. The button opens the form of a Wait node, so the workflow pauses until the manager chooses Approve or Decline and adds a comment; an If node then emails the requester the decision. The AI prepares the decision; the human makes it.

**What you'll build**

A PO approval workflow: the application form with a quotation image, an AI check against the approval matrix, an email to the manager with the image and an Approve/Decline form, and the decision emailed back to the requester.   (Tools: n8n Form Trigger (fields + image upload), AI Agent (reads the image; System Message with the approval matrix), OpenAI Chat Model, Merge (combine by position), Gmail (Send: HTML body + image attachment), Wait (On Form Submitted: Approve/Decline + comment), If, Gmail (the decision to the requester).)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-08-po-approval-with-image.json
   ```

2. Select your OpenAI credential on 'OpenAI Chat Model' and your Gmail credential on the three Gmail nodes. In 'Email the manager' replace <YOUR EMAIL> in To with your own address: in class you are both the manager and the requester.

   ```bash
   To: <YOUR EMAIL>
   ```

3. Follow the path: Submit a PO application (form) → Check the application (AI Agent) → Merge → Email the manager → Wait for the decision → Approved? → Tell the requester. Open the AI Agent's System Message: the approval matrix is in it. Options → Automatically Passthrough Binary Images is on, so the agent sees the uploaded quotation.

   ```bash
   Up to S$5,000: Department Manager · S$5,000.01 to S$50,000: Head of Department · Above S$50,000: Chief Financial Officer (CFO)
   ```

4. Open 'Merge' (Combine by Position): it joins the form's item, which carries the image, with the agent's check. Open 'Email the manager': Attachments = Quotation (n8n names the uploaded file after the form field's label), and the button links to {{ $execution.resumeFormUrl }}, the Wait node's form for this run.

   ```bash
   Attachment Field Name: Quotation · Button link: {{ $execution.resumeFormUrl }}
   ```

5. Publish the workflow. Open the Production URL of 'Submit a PO application' and fill in sample APP-02 from data/po-applications/applications.csv: attach its quotation image (quotation-APP-02.png) and give YOUR email as the requester.

   ```bash
   data/ in this lab's folder: po-applications/ (applications.csv + 3 quotation images)
   ```

6. In n8n open Executions: the run is Waiting on 'Wait for the decision'. Open your mailbox: the manager email shows the application, the agent's check and the attached quotation.
7. Click 'Approve or decline' in the email, choose Approve, write a comment and submit. The waiting run finishes and a second email tells the requester the PO is approved, with your comment.
8. Submit sample APP-03 (HEPA filters): the quotation's total is above the amount on the form. Does the agent flag the mismatch and the higher approver? Decline it with a comment and check the requester's email. Then try APP-01.

**Test it**

For each application the manager email arrives with the quotation image attached and a check that names the right approver (APP-01 Department Manager, APP-02 and APP-03 Head of Department) and flags APP-03's amount mismatch; the Approve/Decline form resumes the waiting run, and the requester receives one email with the decision and the manager's comment.

> **Note:** Full commands and screenshots are in labs/lab-08-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 04 — Multi-Agent System: a Classifier Routes to Agents with Their Own RAG  (20%)

One agent vs a team of agents · The Text Classifier as a router · Specialist agents, each with its own knowledge base · A fallback · The multi-agent system on the ERP website · Reading invoices with OCR and an Information Extractor · Going to production

**Key concepts**

- Multi-agent system — the work is split between specialist agents, each with one job, its own instructions and its own tools.
- Router — n8n's Text Classifier node reads the question and sends it down one branch: 'Purchase orders', 'ERP help and policies', or 'Other'.
- Specialist agents with their own RAG — the PO Agent searches the 100 purchase orders; the ERP Help Agent searches the ERP knowledge pack (user guide, policies, helpdesk FAQ). Each has its own vector store.
- Fallback — questions that fit no category get a polite fixed reply instead of a guess.
- Shared memory — one Simple Memory, keyed on the session, lets a follow-up question work whichever agent answers it.
- OCR and information extraction — the Mistral AI node reads a scanned or PDF invoice into text (optical character recognition); the Information Extractor node turns that text into named fields and classifies the invoice (paid or overdue), ready for a Google Sheets row.
- Production checklist — staff sign-in, a specific allowed origin, rate limiting and logging, a persistent vector database (such as Pinecone) with scheduled re-ingestion, and live ERP data through an API rather than the vector store.


### Lab 9 — Build a Multi-Agent System on the ERP Website: a Text Classifier Routes to Agents with Their Own RAG

Learning outcome: Build a multi-agent system behind the Quorvia ERP Portal: a Text Classifier reads each question and routes it to a PO Agent (searching the 100 purchase orders) or an ERP Help Agent (searching the ERP knowledge pack), with a fixed reply for everything else.

Goal: One agent with one huge prompt and every document gets muddled, so you split the work. The portal POSTs { message, sessionId } to a Chat Webhook; a Text Classifier node (a model told to pick one category) reads the message and sends it down one branch: 'Purchase orders' goes to the PO Agent, whose tool searches a vector store of the 100 POs; 'ERP help and policies' goes to the ERP Help Agent, whose tool searches a second vector store holding the ERP user guide, the policies and approval matrix, and the helpdesk FAQ; anything else gets a polite fixed reply. Each agent has its own short system message and its own knowledge, one Simple Memory keeps the conversation, and every branch ends in its own 'Respond to Webhook', so the page always gets one { reply }. BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you assemble across the labs.

**What you'll build**

The Quorvia ERP Portal's chat answered by a multi-agent system: a Text Classifier router, a PO Agent and an ERP Help Agent each with its own vector store, and a fallback reply.   (Tools: Webhook (POST, CORS), Text Classifier (+ Other branch), two AI Agents, two Simple Vector Stores (Insert, Retrieve as Tool), two n8n Forms, Default Data Loader, Recursive Character Text Splitter, Embeddings OpenAI, Simple Memory, OpenAI Chat Model, Edit Fields (fallback), Respond to Webhook on every branch.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-09-multi-agent-router-website.json
   ```

2. Select your OpenAI credential on every OpenAI node. Find the parts of the canvas: two loading paths on the left (POs and ERP knowledge), and on the right the Chat Webhook, the router, the two agents and the fallback.
3. Publish the workflow. Open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs; then the Production URL of 'Upload the ERP knowledge pack' and submit the three Markdown files. They go into two stores with their own memory keys.

   ```bash
   data/ in this lab's folder: purchase-orders/ (100 PDFs) · knowledge-pack/ (erp-user-guide.md · erp-policies-and-approval-matrix.md · erp-helpdesk-faq.md)
   ```

4. Open 'Route the question' (Text Classifier): read the two categories and their descriptions, and Options → When No Clear Match = Output on Extra 'Other' Branch. The model picks a category from the descriptions, just as an agent picks a tool.

   ```bash
   Purchase orders · ERP help and policies · (Other)
   ```

5. Open each agent's System Message and its search tool: the PO Agent searches the POs, the ERP Help Agent searches the knowledge pack. Each knows only its own documents.
6. Copy the Production URL of 'Chat Webhook' (path quorvia-erp-agents). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-agents
   ```

7. Ask the five questions below in the portal chat. After each one open the execution in n8n and note which branch ran and which agent answered.

   ```bash
   Who approved the purchase order for the freight forwarding of finished goods to Ho Chi Minh City? · Who can release a sales order that is on Credit Hold? · How do I reset my Quorvia ERP password? · What is the total of the PO for the laptop refresh for the whole Engineering department? · How many days of annual leave do I get?
   ```

8. Change one category description so that a question goes the wrong way, ask it again and see the effect; then put the description back. The descriptions ARE the router.

**Test it**

The portal's Setup test returns 200; PO questions are answered by the PO Agent with the right PO number, ERP how-to and policy questions by the ERP Help Agent naming its document, and the annual-leave question by the fallback reply; each execution shows exactly one branch and one Respond node running.

> **Note:** Full commands and screenshots are in labs/lab-09-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 10 — Read Invoices with OCR: Extract, Classify and Log Them to Google Sheets

Learning outcome: Build a document-processing workflow: upload an invoice PDF through a form, read it with Mistral OCR, extract and classify its fields with an Information Extractor, and add a row to a Google Sheet.

Goal: Not every AI workflow is a chatbot. Finance receives customer invoices as PDFs and wants them logged. A Form Trigger takes one invoice PDF; the Mistral AI node runs OCR and returns the invoice's text; an Information Extractor (a chat model told which fields to fill) turns that text into structured fields — invoice number, customer, items, amount, due date — and classifies the invoice as 'paid' or 'overdue' from its PAID stamp or due date; Google Sheets appends one row per invoice. The six sample invoices are fictitious Quorvia customer invoices.

**What you'll build**

A form-to-sheet pipeline that OCRs an invoice PDF, extracts and classifies its fields with an AI model and logs one row per invoice in Google Sheets.   (Tools: n8n Form Trigger (file upload), Mistral AI (OCR), Information Extractor (attributes), OpenAI Chat Model, Google Sheets (Append Row).)

**Step-by-step**

1. Prepare the sheet: in Google Sheets create a spreadsheet named 'Quorvia invoices' and type these column headers in row 1 (or File → Import → upload invoices-sheet-template.csv from this lab's folder).

   ```bash
   invoice_no · customer_name · item · price · due_date · category
   ```

2. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-10-invoice-ocr-to-google-sheets.json
   ```

3. Create your credentials: a Mistral AI credential on 'OCR scan the invoice' (API key from console.mistral.ai → API Keys), OpenAI on 'OpenAI Chat Model', and Google Sheets on 'Add a row to the sheet' (Sign in with Google).

   ```bash
   <YOUR MISTRAL API KEY> · <YOUR OPENAI KEY>
   ```

4. Open 'Add a row to the sheet': choose your 'Quorvia invoices' spreadsheet and Sheet1. Each column is mapped to one extracted field, e.g. customer_name = {{ $json.output.customer_name }}.
5. Open 'Extract and classify the invoice': read its attributes. Each has a name, a type and a description; the description is the instruction the model follows, and 'category' is the classification rule.

   ```bash
   invoice_no · customer_name · item · price · due_date · category (paid / overdue)
   ```

6. Open 'Upload an invoice PDF' → 'Execute step', choose one invoice from data/invoices/ and submit. Open each node's output: the OCR text, the extracted fields, the new row.

   ```bash
   data/ in this lab's folder: invoices/ (6 invoice PDFs)
   ```

7. Publish the workflow, open the form's Production URL and submit the other five invoices one by one. Check every row against its PDF, then compare your categories with data/invoices/answer-key.csv.

**Test it**

Six rows appear in the Google Sheet, one per invoice, with the right invoice number, customer, amount and due date, and the two paid invoices are classified 'paid' and the other four 'overdue'.

> **Note:** Full commands and screenshots are in labs/lab-10-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Topic 05 — Bonus: Advanced Topics  (optional)

Fixed-size vs semantic chunking · Measuring retrieval with a test set · Reranking with Cohere · Upgrading the website chatbot · n8n Agents with skills

**Key concepts**

- Fixed-size chunking — cut every N characters; simple and fast, but it can split a sentence, a number or a PO in two, so a fact may never be retrieved whole.
- Semantic chunking — start a new chunk where the meaning changes, so each chunk holds one complete idea; the Recursive Character Text Splitter cuts at blank lines, then line ends, and at 2,000 characters keeps each PO whole.
- Measuring retrieval — ask the same test questions of each setting and count a hit only when a returned chunk comes from the right PO and contains the answer.
- Reranking — the vector store returns a wide shortlist (top 20) and a reranker such as Cohere Rerank re-scores each chunk against the question, keeping only the best few.
- Trade-offs — bigger chunks cost more tokens to read; reranking adds an API call and a little latency to every question.
- n8n Agents with skills — n8n's Agents area builds an agent outside the canvas; a skill (SKILL.md) packages one task: a description (when to use it) and a body (how).


### Lab 11 — Improve Retrieval with Reranking: Add a Cohere Reranker

Learning outcome: Add a Cohere reranker to the vector search, compare the top 4 results with and without reranking on the same test questions, and explain when reranking helps.

Goal: Vector search is fast but rough: 100 purchase orders look almost identical to an embedding model, so with n8n's default ~1,000-character chunks the right chunk is often in the top 20 but not the top 4. A reranker reads each candidate together with the question and re-orders them precisely. In this lab you create a free Cohere trial key, then ask the same question two ways — plain vector search (top 4) and vector search (top 20) + Cohere rerank (best 4) — and compare the lists. Reranking works on any n8n vector store, including the built-in one.

**What you'll build**

A measured before/after comparison of retrieval with and without a Cohere reranker on the PO knowledge base.   (Tools: Cohere account + trial API key, Reranker Cohere (rerank-v3.5), Simple Vector Store (Get Many, Rerank Results), Manual Trigger + Edit Fields (test question).)

**Step-by-step**

1. Sign up at the address below (free; no card needed), open 'API keys' and copy your trial key. In n8n create a credential of type 'Cohere API' and paste it.

   ```bash
   https://dashboard.cohere.com/  →  API keys  →  <YOUR COHERE TRIAL KEY>
   ```

2. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-11-reranking-cohere.json
   ```

3. Select your OpenAI credential on the Embeddings nodes and your Cohere credential on 'Reranker Cohere'. Open 'Top 4: vector search + Cohere rerank': 'Rerank Results' is on, Limit = 20, and the reranker keeps Top N = 4.
4. Run 'Upload the PO PDFs' and submit all 100 PDFs. This lab uses n8n's default chunking (about 1,000 characters), not one PO per chunk, so the difference shows.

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
8. Write one sentence on the trade-off: when is a reranker worth its extra call?

   ```bash
   more accurate top results  vs  extra latency, an extra API call and its cost
   ```


**Test it**

The workflow runs with your Cohere key, you have HIT/MISS results with and without reranking for 4 questions, and you can point to at least one PO-number question where reranking put the right PO on top.

> **Note:** Full commands and screenshots are in labs/lab-11-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 12 — Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking

Learning outcome: Rebuild the website chatbot with semantic chunking at ingestion and a Cohere reranker on its search tool, compare fixed-size and semantic chunks, and compare its answers on the portal with Lab 6's.

Goal: Lab 11 measured reranking; now you ship it with semantic chunking. Semantic (structure-aware) chunking cuts where the meaning changes (the Recursive Character Text Splitter cuts at blank lines, then line ends, so at 2,000 characters each PO stays whole) instead of every N characters. This workflow is the Lab 6 website chatbot with one change: the 'Search Quorvia POs' tool fetches 20 candidates that the Cohere reranker cuts to the best 5; loading keeps Lab 6's section-break splitter. You publish it, load the 100 PDFs, point the portal at its new Chat Webhook, then try a fixed-size 300-character chunk to see what breaks.

**What you'll build**

An advanced website RAG chatbot: semantic chunks, top-20 search and Cohere reranking, answering on the Quorvia ERP Portal.   (Tools: n8n Form Trigger, Default Data Loader + Recursive Character Text Splitter (section breaks), Simple Vector Store (Insert, Retrieve as Tool with Rerank Results), Reranker Cohere, Webhook, AI Agent, Simple Memory, Respond to Webhook.)

**Step-by-step**

1. Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → 'Import from File…', and choose the file named below from this lab's folder.

   ```bash
   workflow-lab-12-website-chatbot-semantic-chunking-reranking.json
   ```

2. Select your OpenAI credential on every OpenAI node and your Cohere credential on 'Reranker Cohere'.
3. Compare with Lab 6: 'Search Quorvia POs' now has Limit 20 + 'Rerank Results' on, with Cohere Top N 5. The splitter is Lab 6's (Recursive, 2000, no overlap): it cuts at section breaks, so each PO stays whole. That is the semantic cut here; embedding-based splitting is the advanced form.

   ```bash
   Lab 6: one PO per chunk, top 15  →  Lab 12: one PO per chunk, top 20 → Cohere rerank → best 5
   ```

4. Publish the workflow. Open the Production URL of 'Upload the PO PDFs' in a new tab and submit all 100 PDFs.

   ```bash
   Use this workflow's own Production URL: each workflow has its own Simple Vector Store
   ```

5. Copy the Production URL of 'Chat Webhook' (path quorvia-erp-chat-v2). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.

   ```bash
   https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat-v2
   ```

6. Ask the questions below and compare the answers with Lab 6. Open one execution and find the reranker's input (20 chunks) and output (5 chunks).

   ```bash
   What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?
   ```

7. Fixed-size chunking: set the splitter's Chunk Size to 300, publish, upload the PDFs again and ask the same questions. Read the chunks the reranker kept: a PO cut into pieces loses its number or its total. Set it back to 2000.
8. Write one sentence on what each improvement costs: bigger chunks to read, one rerank call per question.

**Test it**

The portal answers through the Lab 12 webhook, the execution shows 20 candidates reranked to 5, and with 300-character chunks at least one answer loses its PO number or total.

> **Note:** Full commands and screenshots are in labs/lab-12-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


### Lab 13 — Create an n8n AI Agent with a Skill (SKILL.md) and Chat with It

Learning outcome: Create an agent in n8n's Agents area, give it a model and instructions, upload a skill file (SKILL.md) that teaches it Quorvia's approval procedure, turn on web search, and test it in chat.

Goal: n8n's Agents (Preview) let you build an agent without a workflow canvas: you pick a model, write the instructions, and add skills. A skill is a Markdown file, SKILL.md, whose short description tells the agent WHEN to use it and whose body tells it HOW: here, the Quorvia purchase-approval procedure (remove GST, apply the approval rule, draft the approval email). You upload the skill, turn on Web search, and test the agent in its chat. Compare it with the Lab 2 agent: the same four parts, packaged differently. BONUS — this agent lives in n8n's Agents area, not on the Quorvia ERP Portal: it shows a second way to build an agent.

**What you'll build**

A 'Quorvia Purchase Approval' agent in n8n's Agents area with an uploaded skill, that names the right approver (after removing GST) and drafts an approval request email.   (Tools: n8n Agents (Preview): Create agent, Model, Instructions, Skills → Add skill → Create skill → Upload SKILL.md, Web search, Test agent; the skill file in this lab's folder.)

**Step-by-step**

1. In n8n go to Overview → the 'Agents' tab (Preview) → Create agent. Click 'Untitled' and name it 'Quorvia Purchase Approval'. No 'Agents' tab? Your n8n is older than version 3.4: on n8n Cloud open the admin panel (app.n8n.cloud/manage) and update the instance; self-hosted, pull the latest n8n image. If you cannot update, read the steps and screenshots instead.
2. Model: Select model → OpenAI → your OpenAI credential from Lab 2 → gpt-4.1-mini.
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

> **Note:** Full commands and screenshots are in labs/lab-13-*. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Quorvia ERP sample data rather than real ERP exports or other confidential material.

---


## Wrap-Up

You have built a complete assistant in n8n across one day — from a form that emails you to a multi-agent system on the Quorvia ERP Portal, where a router sends each question to the specialist agent that has the right knowledge, and an invoice pipeline that reads PDFs with OCR.

**What you built**

- A form-to-email workflow, published, with its production URL shared as a QR code made with ChatGPT.
- An AI agent with a model, memory, tools (Firecrawl MCP, Calculator, Date & Time) and instructions.
- The agent on the Quorvia ERP Portal's chat through a webhook, tested with ten edge-case prompts, and a chatbot website of your own, built with ChatGPT, calling the same webhook.
- A RAG chatbot that answers from 100 purchase-order PDFs in n8n's built-in vector store, with chat memory, on the portal website.
- Two humans in the loop: what the chatbot can't answer is escalated to a member of the team by email, with the person's name and email, the request and a summary of the conversation; and a manager approves or declines a PO application from its quotation image, which an AI agent has checked first.
- A multi-agent system on the portal: a Text Classifier routes each question to a PO Agent or an ERP Help Agent, each with its own vector store, with a fallback for everything else.
- An invoice pipeline: a form takes an invoice PDF, Mistral OCR reads it, an Information Extractor pulls out and classifies its fields, and Google Sheets logs one row per invoice.
- Bonus, Advanced Topics: a Cohere reranker measured against plain vector search, the website chatbot upgraded with semantic chunking and reranking, and an n8n Agent built from a skill file (SKILL.md).

**What to do next**

- Point the agents at your own ERP's real user guides and policies (non-confidential, with approval).
- Move the knowledge bases to a persistent vector database (Pinecone, Qdrant Cloud or Supabase pgvector) so they survive restarts.
- Add a re-ingestion schedule so the chatbot stays up to date as your documents change.
- Answer live questions (stock, order status) through an ERP API tool with role-based access, not the vector store.

---


## Next Steps

- First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.
- Second pass: rebuild the Lab 2 agent with its tools, the RAG chatbot and the classifier with its two specialist agents from memory.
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
- **Recursive Character Text Splitter** — An n8n splitter that cuts at blank lines first, then line ends, then spaces, up to a chunk size; at 2,000 characters it keeps each purchase order whole.
- **Token** — A small piece of text (a word or part of a word) that a model reads and writes; limits and prices are counted in tokens.
- **Temperature** — A sampling parameter: low values make the model pick the likeliest next token (repeatable answers); high values make it more varied.
- **Tool** — A function an AI agent may call, such as a calculator or a web search; its description tells the model when to use it.
- **Skill** — A SKILL.md file that teaches an agent one task: a short description (when to use it) and a body (how).
- **Edge case** — An unusual input, such as a boundary value or a prompt injection, used to test where an AI agent gives wrong answers.
- **Reranker** — A model (such as Cohere Rerank) that re-scores retrieved chunks against the question and keeps the best few (bonus Labs 11 and 12).
- **Semantic chunking** — Cutting documents where the meaning changes (sections, paragraphs) rather than every N characters, so each chunk holds one complete idea.
- **Fixed-size chunking** — Cutting documents every N characters, whatever the content; simple, but it can split a fact in two.
- **Form Trigger** — An n8n trigger that hosts a web form; each submission starts the workflow with the form's fields.
- **Production URL** — The address of a published workflow's form or webhook; it works whenever the workflow is published, unlike the Test URL.
- **QR code** — A square barcode that a phone camera turns into a link; here it opens the Lab 1 form.
- **MCP** — Model Context Protocol — an open standard through which an agent discovers and calls the tools of an external server, such as Firecrawl's web search and scraping.
- **CORS** — Cross-Origin Resource Sharing — the browser rule that lets a web page call another site (n8n) only if that site allows the page's origin.
- **Text Classifier** — An n8n node that uses a model to put an input into one of the categories you define and sends it down that category's output.
- **Webhook** — A URL that starts an n8n workflow when another system, such as the ERP portal's chat widget, sends it a request; a Respond to Webhook node sends the answer back.
- **Multi-agent system** — Several AI agents with different instructions and tools; a router (or an orchestrator agent) decides which one handles each request.
- **Router** — The step that sends each request to the right specialist; in Topic 4, n8n's Text Classifier.
- **Human in the loop (HITL)** — A design in which a person stays involved in what an AI agent does: here, requests the chatbot can't answer are escalated to a member of staff (Lab 7), and a manager approves or declines a PO application in a form while the workflow waits (Lab 8).
- **Wait node** — An n8n node that pauses a run until a time, a webhook call or a form submission; 'On Form Submitted' gives each run its own form link ($execution.resumeFormUrl), used for the Lab 8 approval.
- **OCR** — Optical character recognition — reading the text of a scanned or PDF document; in Lab 10 the Mistral AI node does it.
- **Information Extractor** — An n8n node that uses a chat model to fill named fields (attributes) from a text, such as the customer, amount and due date of an invoice.
