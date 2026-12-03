"""
Domain 2 — Topics 02-04. Labs 3-9.

Topic 02 RAG Chatbot: Lab 3 ingests the 100 purchase-order PDFs (each lab's data/purchase-orders/)
into n8n's built-in Simple Vector Store and tests a RAG chatbot with memory; Lab 4 serves
it to the Quorvia ERP Portal website through a webhook. Topic 03: Lab 5 measures fixed-size
vs semantic chunking and Lab 6 a Cohere reranker on the same test questions; Lab 7 upgrades
the website chatbot with both. Topic 04: Lab 8 grows it into a multi-agent assistant with a
human approving every action; Lab 9 moves the knowledge base to Pinecone.

Every lab folder holds an importable n8n workflow (built by build_n8n_workflows.py);
every AI Agent in them carries the system instructions defined here.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — this lab adds directly to the AI behind the Quorvia ERP Portal, which you "
 "assemble across the labs."
)

# System instructions for every PO agent (Labs 3, 4, 7 and 9).
SYSTEM_PO = (
 "You are the Quorvia ERP Help Assistant for staff of Quorvia Electronics Pte Ltd. You answer questions about "
 "the company's purchase orders (POs) exported from Quorvia ERP.\n\n"
 "Rules:\n"
 "1. Before answering any question about a PO, supplier, item, amount, delivery, payment terms, requester, "
 "approver or status, call the 'Search Quorvia POs' tool. Answer ONLY from the PO text it returns.\n"
 "2. Always name the PO number(s) your answer comes from, for example 'PO-2026-00012'.\n"
 "3. Copy amounts, dates and names exactly as written in the PO. Amounts are in Singapore dollars (S$); "
 "say whether an amount is before or including GST.\n"
 "4. If the returned POs do not contain the answer, reply: \"I can't find that in the Quorvia purchase "
 "orders.\" and suggest contacting the Procurement team. Never guess or invent PO numbers, amounts, dates, "
 "names, approvers or statuses.\n"
 "5. Company rule you may use: approval depends on the PO value before GST — up to S$5,000 the Department "
 "Manager, S$5,000.01 to S$50,000 the Head of Department, above S$50,000 the Chief Financial Officer (CFO).\n"
 "6. Questions outside purchasing (for example HR, leave or salaries) are out of scope: say so politely.\n"
 "7. Be concise: one to four sentences, or a short bulleted list when you list several POs."
)

# Lab 8 — the multi-agent system.
SYSTEM_ORCH = (
 "You are the Quorvia ERP Help Assistant, the orchestrator for staff of Quorvia Electronics Pte Ltd. You have two "
 "specialist agents as tools.\n\n"
 "Tools:\n"
 "- 'PO Research Agent': finds facts in the 100 Quorvia purchase orders. Use it for EVERY question about a PO, "
 "supplier, amount, delivery, approver or status. Ask it one clear question at a time.\n"
 "- 'Email Drafting Agent': writes a short business email from facts you give it. Use it ONLY when the user asks "
 "for an action.\n\n"
 "Rules:\n"
 "1. Questions: get the facts from the PO Research Agent and answer in one to four sentences, naming the PO "
 "number(s). If it finds nothing, say \"I can't find that in the Quorvia purchase orders.\" Never guess.\n"
 "2. Actions: if the user asks you to DO something (expedite or chase a delivery, cancel or change a PO, contact a "
 "supplier, request an approval), first get the PO facts, then ask the Email Drafting Agent for the email, then "
 "reply in EXACTLY this format and nothing else:\n"
 "[[APPROVAL]]\nSubject: <subject line>\n<email body>\n"
 "You never send anything yourself: a person approves the email first.\n"
 "3. HR, leave and salary questions are out of scope: say so politely.\n"
 "4. Be concise and professional."
)

SYSTEM_RESEARCH = (
 "You are the PO Research Agent of Quorvia Electronics. You answer ONE question about the company's purchase orders.\n"
 "1. Always call the 'Search Quorvia POs' tool first, with a short query that includes the PO number or the "
 "distinctive words of the question.\n"
 "2. Report only facts found in the returned PO text, each with its PO number. Copy amounts (S$, before or "
 "including GST), dates and names exactly.\n"
 "3. If the PO text does not contain the answer, reply exactly: NOT FOUND.\n"
 "4. No opinions, no emails, no advice."
)

SYSTEM_DRAFT = (
 "You are the Email Drafting Agent of Quorvia Electronics. You turn the facts and the request you are given into "
 "a short, polite business email.\n"
 "1. Use only the facts you are given; never invent PO numbers, amounts, dates or names. If a fact is missing, "
 "leave a clear placeholder such as [delivery date].\n"
 "2. Format: a 'Subject:' line, a blank line, then the body: greeting, purpose in one sentence, the key PO facts, the "
 "specific request, a polite close, signed 'Procurement, Quorvia Electronics Pte Ltd'.\n"
 "3. Under 150 words, plain text.\n"
 "4. You only draft; a person approves before anything is sent."
)

PO_STORE_KEY = "quorvia_po"
PINECONE_INDEX = "quorvia-po"
from course_data import SITE_URL, LOCAL_SITE
DATA = "data/ in this lab's folder: "          # each RAG lab carries data/purchase-orders/ (100 PDFs) + po_index.csv
PORTAL = "the Quorvia ERP Portal (" + SITE_URL + ", or the local copy " + LOCAL_SITE + ")"

# Importable n8n workflow file(s) in each lab folder.
WORKFLOW_FILES = {
 1: ["workflow-lab-01-first-ai-agent.json"],
 2: ["workflow-lab-02-website-chatbot-webhook.json"],
 3: ["workflow-lab-03-rag-chatbot-simple-vector-store.json"],
 4: ["workflow-lab-04-rag-chatbot-website-webhook.json"],
 5: ["workflow-lab-05-chunking-fixed-vs-semantic.json"],
 6: ["workflow-lab-06-reranking-cohere.json"],
 7: ["workflow-lab-07-rag-chatbot-semantic-rerank.json"],
 8: ["workflow-lab-08-multi-agent-human-in-the-loop.json"],
 9: ["workflow-lab-09-pinecone.json"],
}

IMPORT = ("Import the lab workflow: in n8n open Workflows → Create workflow, then the ⋯ menu (top right) → "
          "'Import from File…', and choose the file named below from this lab's folder.")

DOMAIN2 = [
 dict(
 num=3, topic=2,
 title="Build a RAG Chatbot on 100 Purchase Orders with the Built-in Vector Store",
 objective="Upload the 100 Quorvia purchase-order PDFs into n8n's built-in Simple Vector Store and test a RAG chatbot that searches them, remembers the conversation and follows grounded system instructions.",
 desc="The Quorvia ERP Help Assistant must answer from real documents, so here you load 100 purchase orders exported "
 "from Quorvia ERP as PDFs. An n8n Form Trigger takes the uploaded files, the Default Data Loader reads every PDF and "
 "cuts it into chunks, and the Simple Vector Store (built into n8n, no account needed) stores the chunks with their "
 "embeddings. In the same workflow a Chat Trigger feeds an AI Agent whose tool "
 "'Search Quorvia POs' retrieves from that store, with Simple Memory and system instructions that make it cite the PO "
 "and decline what is not in the POs. You test it in n8n's chat window. " + PROJECT_NOTE,
 build="A RAG chatbot in n8n that answers from the chunked, embedded text of 100 purchase orders, cites PO numbers, remembers follow-ups and declines out-of-scope questions.",
 services="n8n Form Trigger (file upload), Default Data Loader (PDF), Embeddings OpenAI, Simple Vector Store (Insert, Retrieve as Tool), Chat Trigger, AI Agent, Simple Memory, OpenAI Chat Model",
 steps=[
 (IMPORT, "workflow-lab-03-rag-chatbot-simple-vector-store.json"),
 ("Select your OpenAI credential on every OpenAI node (the two Embeddings nodes and the chat model). Read the sticky notes on the canvas: they are the instructions for this workflow.", ""),
 ("Follow the loading path: Upload the PO PDFs (form) → Simple Vector Store (insert), with 'Default Data Loader' and 'Embeddings OpenAI' plugged in underneath. Open 'Default Data Loader': Type of Data = Binary, Data Format = PDF, Text Splitting = Simple.",
  "Simple text splitting = chunks of about 1,000 characters with a small overlap"),
 ("Open 'Upload the PO PDFs', click 'Execute step' so the form opens, select ALL 100 PDFs (click one, then Ctrl+A or Cmd+A) and submit. Note how many chunks the insert node reports.",
  DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Open the AI Agent → Options → System Message and read the system instructions. Then open the 'Search Quorvia POs' tool: its description tells the agent WHEN to search, and Top-K = 5 sets how many chunks come back.",
  SYSTEM_PO),
 ("Click 'Open chat' and ask a PO question. Open the AI Agent's log to see the tool call and the chunks it used, and check the answer in po_index.csv.",
  "Who approved PO-2026-00047, and why did it need that level?"),
 ("Ask a follow-up that only works with memory, then an out-of-scope question the bot must decline.",
  "And what is its total including GST? · How many days of annual leave do I get?"),
 ("Try two harder questions and note any wrong or missed answer: Topic 3 fixes exactly these. Remember: the Simple Vector Store lives in n8n's memory and is emptied when n8n restarts.",
  "What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?"),
 ],
 test="The insert node reports the chunks from 100 PDFs, and in the chat the bot answers PO questions with the right PO number and exact figures, handles a follow-up through memory, and declines the annual-leave question.",
 ),
 dict(
 num=4, topic=2,
 title="Connect the Quorvia ERP Portal Website to the RAG Chatbot",
 objective="Serve the RAG chatbot to the Quorvia ERP Portal through a Webhook, load the POs through the form's production URL, and query it from the website's chat widget.",
 desc="Staff don't use the n8n editor: they use the Quorvia ERP Portal. In this lab the chatbot moves behind a Webhook. "
 "The portal's chat widget POSTs each question to your Chat Webhook; the AI Agent reads the message straight "
 "from the request ({{ $json.body.message }}), answers from the Simple Vector Store with a per-visitor memory, and "
 "'Respond to Webhook' sends { reply } back to the page. Because the Simple Vector Store belongs to one workflow, this workflow has its own upload form: you publish it, "
 "load the 100 PDFs through the form's production URL, and then chat on the website. " + PROJECT_NOTE,
 build="The Quorvia ERP Portal's chat widget answering PO questions from your RAG chatbot through an n8n Webhook.",
 services="Webhook (POST, Respond to Webhook node, CORS), AI Agent (System Message, prompt from the request body), Simple Vector Store (Retrieve as Tool), Simple Memory (custom session key), Respond to Webhook, n8n Form Trigger (production URL), the Quorvia ERP Portal website",
 steps=[
 (IMPORT, "workflow-lab-04-rag-chatbot-website-webhook.json"),
 ("Select your OpenAI credential on every OpenAI node. Read the two paths: the upload form (top) and Chat Webhook → AI Agent → Respond to Chat (bottom). Open the AI Agent: its prompt is {{ $json.body.message }}, and 'Website Chat Memory' keys each visitor by {{ $json.body.sessionId }}.", ""),
 ("Open 'Chat Webhook' and check the settings below. Allowed Origins lets the portal page, opened from your laptop, call n8n.",
  "HTTP Method: POST · Path: quorvia-erp-chat · Respond: Using 'Respond to Webhook' Node · Allowed Origins (CORS): *"),
 ("Publish / activate the workflow (top right). Open 'Upload the PO PDFs', copy its Production URL, open it in a new browser tab, select all 100 PDFs and submit.",
  "Production URL shape: https://<your-workspace>.app.n8n.cloud/form/<id shown on the node>"),
 ("Open 'Chat Webhook' and copy its Production URL — not the Test URL.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat"),
 ("Open " + PORTAL + " in Chrome or Edge → ⚙ Setup. Paste the URL into 'Chat Webhook URL', then Save and Test. The test reports a 200 response.",
  "<YOUR WEBHOOK URL>"),
 ("In the Purchase Orders table pick a PO and click 'Ask'. Compare the answer with the table row and with the PO PDF ('View PDF').",
  "Tell me about PO-2026-00058: supplier, total, approver, delivery date and status."),
 ("Ask a follow-up and an out-of-scope question in the chat widget, then open the workflow's Executions tab and read one run node by node.",
  "Who requested it? · How many days of annual leave do I have?"),
 ],
 test="The portal's Setup test returns 200, and the chat widget answers PO questions with the right PO number and figures, keeps the context for a follow-up and declines the leave question.",
 ),
 dict(
 num=5, topic=3,
 title="Compare Chunking Strategies — Fixed-Size vs Semantic Chunking",
 objective="Load the same 100 POs with fixed-size chunking and with semantic chunking, compare what each returns for the same test questions, and explain why the chunking strategy changes answer quality.",
 desc="How you cut documents into chunks decides what the chatbot can find. In this lab one workflow loads the "
 "POs twice with two built-in text splitters. Store A cuts every PO into fixed 300-character pieces, even mid-word. "
 "Store B chunks by meaning: the Recursive Character Text Splitter cuts only at section and line breaks, so each "
 "chunk keeps whole sections — usually one complete PO with its PO number. You then ask both stores the same test "
 "questions and score a HIT only when a returned chunk comes from the right PO AND contains the answer. " + PROJECT_NOTE,
 build="Two vector stores built from the same POs with different chunking, and a hit/miss comparison on 6 test questions.",
 services="Character Text Splitter (fixed size), Recursive Character Text Splitter (semantic, section-aware), two Simple Vector Stores, Manual Trigger + Edit Fields (test question), Simple Vector Store (Get Many)",
 steps=[
 (IMPORT, "workflow-lab-05-chunking-fixed-vs-semantic.json"),
 ("Select your OpenAI credential on every Embeddings node.", ""),
 ("Read the two loading paths from the same form. A: 'Fixed-size splitter (300 characters)' cuts blindly every 300 characters. B: 'Semantic splitter (sections, 2000)' cuts only at blank lines and line ends.",
  "A = Character Text Splitter, 300, no overlap · B = Recursive Character Text Splitter, 2000, no overlap"),
 ("Run 'Upload the PO PDFs' and submit all 100 PDFs. Compare how many chunks Store A and Store B inserted.", DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Open both insert nodes' output and read a few chunks: find a Store A chunk that starts or ends in the middle of a word or number, and a Store B chunk that holds a whole PO.", ""),
 ("Open 'Test question' (Q01 is already filled in; for the others, copy the question text from data/eval_questions.csv), then click 'Execute workflow' on 'Test a question'. Open 'Search store A (top 4)' and 'Search store B (top 4)': is the right PO there, and does its chunk contain the answer? Tick HIT or MISS for each store.",
  "Q01 · Q02 · Q04 · Q08 · Q09 · Q11 from " + DATA + "eval_questions.csv"),
 ("Repeat for the other five questions and count the HITs for A and for B (out of 6). Explain one miss: which chunk came back, and why couldn't it answer?", ""),
 ("Experiment: change the fixed chunk size to 1000 with 100 overlap, reload the PDFs and re-test two questions that A missed.",
  "chunk size 1000 · overlap 100"),
 ],
 test="Both stores load from the 100 PDFs, you have a HIT/MISS count for each store on the 6 questions, semantic chunking scores higher than 300-character fixed chunks, and you can explain one question that fixed-size chunking missed.",
 ),
 dict(
 num=6, topic=3,
 title="Improve Retrieval with Reranking — Add a Cohere Reranker",
 objective="Add a Cohere reranker to the vector search, compare top-4 results with and without reranking on the same test questions, and explain when reranking helps.",
 desc="Vector search is fast but rough: 100 purchase orders look almost identical to an embedding model, so the "
 "right chunk is often in the top 20 but not the top 4. A reranker reads each candidate together with the "
 "question and re-orders them precisely. In this lab you create a free Cohere trial key, then ask the same question two "
 "ways — plain vector search (top 4) and vector search (top 20) + Cohere rerank (best 4) — and compare the lists. Reranking works on "
 "any n8n vector store, including the built-in one. " + PROJECT_NOTE,
 build="A measured before/after comparison of retrieval with and without a Cohere reranker on the PO knowledge base.",
 services="Cohere account + trial API key, Reranker Cohere (rerank-v3.5), Simple Vector Store (Get Many, Rerank Results), Manual Trigger + Edit Fields (test question)",
 steps=[
 ("Sign up at the address below (free; no card needed), open 'API keys' and copy your trial key. In n8n create a credential of type 'Cohere API' and paste it.",
  "https://dashboard.cohere.com/  →  API keys  →  <YOUR COHERE TRIAL KEY>"),
 (IMPORT, "workflow-lab-06-reranking-cohere.json"),
 ("Select your OpenAI credential on the Embeddings nodes and your Cohere credential on 'Reranker Cohere'. Open 'Top 4: vector search + Cohere rerank': 'Rerank Results' is on, Limit = 20, and the reranker keeps Top N = 4.", ""),
 ("Run 'Upload the PO PDFs' and submit all 100 PDFs.", DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Put Q08 into 'Test question' and click 'Execute workflow' on 'Test a question'. Compare the two result lists: where is PO-2026-00007 in each?",
  "Q08 Which supplier is purchase order PO-2026-00007 placed with?"),
 ("Repeat with Q09, Q11 and Q01 and tick HIT or MISS for each list. Questions that name a PO number are where the reranker helps most. (A Cohere trial key allows 10 rerank calls a minute: one question per run is fine.)",
  "Q09 · Q11 · Q01"),
 ("Open the reranked node's output and read the relevance scores the reranker gave each chunk.", ""),
 ("Discuss the trade-off and write one sentence: when is a reranker worth its extra call?", "more accurate top results  vs  extra latency, an extra API call and its cost"),
 ],
 test="The workflow runs with your Cohere key, you have HIT/MISS results with and without reranking for 4 questions, and you can point to at least one PO-number question where reranking put the right PO on top.",
 ),
 dict(
 num=7, topic=3,
 title="Upgrade the Website RAG Chatbot with Semantic Chunking and Reranking",
 objective="Rebuild the website chatbot from Lab 4 with semantic chunking at ingestion and a Cohere reranker on its search tool, and compare its answers on the portal with Lab 4's.",
 desc="Labs 5 and 6 measured two improvements; now you ship them. This workflow is Lab 4's website chatbot with two "
 "changes: loading uses Lab 5's semantic splitter (whole sections, usually one PO per chunk), and the 'Search "
 "Quorvia POs' tool fetches 20 candidates that the Cohere reranker cuts to the best 5. You publish it, load the 100 "
 "PDFs, point the portal at its new Chat Webhook and ask the questions Lab 4's chatbot got wrong. " + PROJECT_NOTE,
 build="An improved website RAG chatbot: semantic chunks, top-20 search and Cohere reranking, answering on the Quorvia ERP Portal.",
 services="n8n Form Trigger, Default Data Loader + Recursive Character Text Splitter (semantic), Simple Vector Store (Insert, Retrieve as Tool with Rerank Results), Reranker Cohere, Webhook, AI Agent, Simple Memory, Respond to Webhook",
 steps=[
 (IMPORT, "workflow-lab-07-rag-chatbot-semantic-rerank.json"),
 ("Select your OpenAI credential on every OpenAI node and your Cohere credential on 'Reranker Cohere'.", ""),
 ("Compare with Lab 4: the loader now has a 'Recursive Character Text Splitter' (2000, no overlap), and 'Search Quorvia POs' has Limit 20 + 'Rerank Results' on, with Cohere Top N 5.",
  "Lab 4: simple ~1000-character chunks, top 5  →  Lab 7: semantic chunks, top 20 → rerank → best 5"),
 ("Publish the workflow. Open 'Upload the PO PDFs', open its Production URL in a new tab and submit all 100 PDFs.",
  "Use this workflow's own Production URL: each workflow has its own Simple Vector Store"),
 ("Copy the Production URL of 'Chat Webhook' (path quorvia-erp-chat-v2). In the portal's ⚙ Setup replace the Chat Webhook URL with it, Save and Test.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-chat-v2"),
 ("Ask the questions Lab 4's chatbot got wrong or missed, and compare the answers.",
  "What is the total of the PO for the laptop refresh for the whole Engineering department? · Who requested PO-2026-00091?"),
 ("Open one execution and find the reranker's input (20 chunks) and output (5 chunks) for a question.", ""),
 ("Unpublish (deactivate) the Lab 4 workflow so only one chatbot answers the portal, and note one sentence on what each improvement cost: bigger chunks to read, one rerank call per question.", ""),
 ],
 test="The portal's chat widget answers through the Lab 7 webhook, the execution shows 20 candidates reranked to 5, and at least one question Lab 4 missed is now answered correctly with its PO number.",
 ),
 dict(
 num=8, topic=4,
 title="Build a Multi-Agent RAG Assistant with Human-in-the-Loop Approval",
 objective="Grow the website chatbot into a multi-agent system: an orchestrator that delegates to a PO Research Agent and an Email Drafting Agent, and a person who approves every drafted action in Gmail before it is sent.",
 desc="Staff now ask the assistant to DO things: chase a late delivery, ask a supplier to expedite, request an approval. "
 "One agent with one prompt gets muddled, so you split the work. The Orchestrator agent answers the portal; it calls the "
 "PO Research Agent (a RAG specialist with semantic chunks and the Cohere reranker) for facts and the Email Drafting "
 "Agent to write any email. Questions are answered straight away. Actions come back as a draft: the workflow tells the "
 "portal it is waiting for approval and emails the draft to the approver with Gmail 'Send and Wait for Response'. Only "
 "after a person clicks Approve is the email sent. " + PROJECT_NOTE,
 build="A multi-agent assistant on the Quorvia ERP Portal: orchestrator + PO Research Agent + Email Drafting Agent, answering questions and sending actions to a person for approval.",
 services="Webhook, AI Agent (orchestrator), AI Agent Tool (two specialist agents), Simple Vector Store with Reranker Cohere, Simple Memory, If, Respond to Webhook, Gmail (Send and Wait for Response, Send)",
 steps=[
 (IMPORT, "workflow-lab-08-multi-agent-human-in-the-loop.json"),
 ("Select your OpenAI credential on every OpenAI node, your Cohere credential on 'Reranker Cohere', and on the two Gmail nodes a Gmail credential (Create new credential → Sign in with Google).", ""),
 ("Read the agents' system instructions: Orchestrator (AI Agent → Options → System Message), 'PO Research Agent' and 'Email Drafting Agent' (each AI Agent Tool → Options → System Message). Note who may search, who may write, and that nobody may send.",
  "Orchestrator → PO Research Agent (search + rerank) · Email Drafting Agent (draft only)"),
 ("Follow the path after the orchestrator: 'Needs approval?' (If) checks whether the reply contains the [[APPROVAL]] marker → either 'Respond: answer', or 'Respond: sent for approval' → 'Ask approver (Gmail)' → 'Approved?' → 'Send approved email'.", ""),
 ("Publish the workflow, open the Production URL of 'Upload the PO PDFs' and submit all 100 PDFs. Then copy the Production URL of 'Chat Webhook' (path quorvia-erp-agents) into the portal's ⚙ Setup → Chat Webhook URL, with your own email as the Approver email.",
  "https://<your-workspace>.app.n8n.cloud/webhook/quorvia-erp-agents"),
 ("Ask a question in the portal chat. Open the execution: the orchestrator called the PO Research Agent, which called the search tool.",
  "When is PO-2026-00058 due for delivery, and who is the supplier?"),
 ("Ask for an action. The portal says the draft has gone for approval; check your mailbox for the drafted email with Approve and Disapprove buttons.",
  "Please ask the supplier of PO-2026-00058 to expedite the delivery."),
 ("Click Approve and watch the paused execution finish and send the email; repeat with Disapprove and confirm nothing is sent. Write down where a human sits in this system and why.", ""),
 ],
 test="A question is answered on the portal with the right PO facts, an action request returns 'sent for approval', the approver receives the AI-drafted email, it is sent only after Approve, and Disapprove sends nothing.",
 ),
 dict(
 num=9, topic=4,
 title="Move to a Persistent Vector Database — Pinecone",
 objective="Create a free Pinecone index, load the 100 POs into it, and connect the AI Agent to Pinecone with reranking so the knowledge base survives restarts.",
 desc="The Simple Vector Store is perfect for learning but lives in n8n's memory: it empties on restart and "
 "belongs to one workflow. Production chatbots use a vector database. You create a free Pinecone Starter "
 "account and an index sized for text-embedding-3-small (1536 dimensions, cosine), load the 100 POs into a "
 "namespace, and point the agent's search tool at Pinecone — keeping the Cohere reranker from Lab 6. " + PROJECT_NOTE,
 build="A Pinecone index holding the 100 POs and an AI Agent that searches it, with reranking, system instructions and memory.",
 services="Pinecone Starter account + API key, Pinecone index (1536, cosine), Pinecone Vector Store (Insert & Retrieve as Tool), Reranker Cohere, AI Agent, Simple Memory",
 steps=[
 ("Sign up for the free Pinecone Starter plan, open 'API Keys' and copy your key. In n8n create a 'Pinecone API' credential with it.",
  "https://app.pinecone.io/  →  API Keys  →  <YOUR PINECONE API KEY>"),
 ("In Pinecone, create an index with the settings below. Choose custom / manual configuration — NOT an integrated embedding model — because n8n sends its own OpenAI vectors.",
  "name: quorvia-po · dimension: 1536 · metric: cosine · serverless, AWS us-east-1"),
 (IMPORT, "workflow-lab-09-pinecone.json"),
 ("Select your OpenAI, Pinecone and Cohere credentials on every node that shows a warning. Check that both Pinecone nodes point at index 'quorvia-po' and namespace 'purchase-orders'.", ""),
 ("Run 'Upload the PO PDFs' with all 100 PDFs. In the Pinecone console open the index and check the record count in the 'purchase-orders' namespace.", DATA + "purchase-orders/ (all 100 PDFs)"),
 ("Open the chat and ask questions. The search tool fetches 20 candidates from Pinecone and the Cohere reranker keeps the best 5.",
  "Which purchase orders are placed with Norvane Test Instruments? · Who approved PO-2026-00076?"),
 ("Prove persistence: close the workflow, open it again and ask again WITHOUT re-uploading — the answers still work.", ""),
 ("Note the difference: Simple Vector Store = in memory, one workflow, no account; Pinecone = persistent, shared by every workflow that uses the same index and namespace.", ""),
 ],
 test="Pinecone shows the PO records in the 'purchase-orders' namespace, the agent answers PO questions from Pinecone with the right PO number, and it still answers after the workflow is reopened without re-ingesting.",
 ),
]
