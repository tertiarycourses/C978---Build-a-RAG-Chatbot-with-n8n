# Build a RAG Chatbot with n8n (C978) — Learner Guide

**Course Code:** C978  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v1.0 · 27 July 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Preparation](#before-you-start--preparation)
- [Topic 01 — Understanding RAG Chatbots  (40%)](#topic-01--understanding-rag-chatbots--40)
  - [Lab 1 — Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas](#lab-1--set-up-n8n-and-get-oriented-with-workflows-nodes-and-the-canvas)
  - [Lab 2 — Make Embeddings and Retrieval Concrete — A Mini Vector-Store Test](#lab-2--make-embeddings-and-retrieval-concrete--a-mini-vector-store-test)
  - [Lab 3 — Design Your RAG Chatbot — Knowledge Sources, Chunking and the System Prompt](#lab-3--design-your-rag-chatbot--knowledge-sources-chunking-and-the-system-prompt)
- [Topic 02 — Building a RAG Chatbot with n8n  (60%)](#topic-02--building-a-rag-chatbot-with-n8n--60)
  - [Lab 4 — Build the Chatbot Skeleton — Chat Trigger, AI Agent and Chat Model](#lab-4--build-the-chatbot-skeleton--chat-trigger-ai-agent-and-chat-model)
  - [Lab 5 — Ingest Your Documents into a Vector Store](#lab-5--ingest-your-documents-into-a-vector-store)
  - [Lab 6 — Connect the AI Agent to Your Knowledge Base with Chat Memory](#lab-6--connect-the-ai-agent-to-your-knowledge-base-with-chat-memory)
  - [Lab 7 — Test and Improve Answer Accuracy](#lab-7--test-and-improve-answer-accuracy)
  - [Lab 8 — Deploy and Embed Your RAG Chatbot on a Website](#lab-8--deploy-and-embed-your-rag-chatbot-on-a-website)
- [Wrap-Up](#wrap-up)
- [Next Steps](#next-steps)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the Build a RAG Chatbot with n8n (C978) course, conducted by Tertiary Infotech Academy Pte Ltd. It carries the full detail of all 8 hands-on labs, in the order you will run them, together with the concepts each lab depends on.

The labs build a single, connected RAG chatbot for a fictional outdoor-gear retailer, Summit Gear, that answers customer questions from the company's product manuals, shipping and returns policy and FAQ. You start it in Lab 1 and add one piece in every lab until, in Lab 8, it is a grounded, tuned chatbot embedded on a web page. A Summit Gear knowledge pack is supplied; you may substitute your own non-confidential documents wherever you prefer.


## Course Learning Outcomes

- LO1: Explain what Retrieval-Augmented Generation (RAG) is and why chatbots need it to give accurate, grounded answers.
- LO2: Describe how RAG works — embeddings, vector stores and retrieval — and identify real-world RAG chatbot use cases.
- LO3: Navigate n8n and identify the workflows, nodes and AI Agent components used to build a chatbot.
- LO4: Design a RAG chatbot by choosing knowledge sources, planning chunking and writing a grounded system prompt.
- LO5: Build an n8n chatbot workflow with a Chat Trigger, an AI Agent and a chat model.
- LO6: Ingest documents into a vector store and connect it to the AI Agent as a knowledge base with chat memory.
- LO7: Test and improve the answer accuracy of a RAG chatbot and reduce hallucination.
- LO8: Deploy and embed a working RAG chatbot on a website.


## Before You Start — Preparation

**What you need**

- A laptop (Windows or Mac) with a current Chrome or Edge browser.
- An n8n account — a free n8n Cloud trial (sign up at n8n.io) or a self-hosted n8n instance. The trainer will confirm access at the start of the day.
- An OpenAI API key with a small amount of credit (used for the chat model and the embeddings). The trainer will advise on the shared or personal key to use.
- The supplied Summit Gear knowledge pack (product manual, shipping and returns policy, and FAQ) — or a few of your own non-confidential documents to use instead.

**Verify your setup**

Before Lab 1, confirm you can sign in to n8n, open a new workflow on the canvas, and that you have your OpenAI API key ready to paste into a credential. If anything is missing, tell the trainer.

```bash
Open your n8n instance  ·  create a new workflow  ·  have your OpenAI API key ready to paste
```

**Conventions used in every lab**

- Placeholders such as <YOUR OPENAI KEY> or <YOUR CHAT URL> are replaced with your own values.
- Node names are shown exactly as they appear in n8n's node search, e.g. 'When chat message received', 'AI Agent', 'Simple Vector Store'.
- Every lab ends with a 'Test it' step — an explicit check that the workflow does the right thing before you move on.
- Never paste real passwords, customer data or secrets into a document you ingest or into a chat message; use the supplied sample data if in doubt.


## Topic 01 — Understanding RAG Chatbots  (40%)

What RAG is and why chatbots need it · Embeddings, vector stores and retrieval · Use cases · Introduction to n8n · Designing a RAG chatbot

**Key concepts**

- Retrieval-Augmented Generation (RAG) — the model is given relevant passages from your own documents at question time, so answers are grounded in your knowledge, not just the model's training.
- Why chatbots need RAG — a plain LLM chatbot answers from general training and can confidently make things up; RAG lets it answer from your current, private, authoritative content instead.
- Embeddings — text is turned into numeric vectors that capture meaning, so passages with similar meaning sit close together in vector space.
- Vector stores — a database that holds those embedding vectors and finds the closest matches to a query quickly.
- Retrieval — at question time the user's query is embedded and the vector store returns the most similar chunks, which are handed to the model as context.
- RAG chatbot use cases — customer support, internal knowledge bases and FAQs, product and policy Q&A, and onboarding assistants.
- Introduction to n8n — a visual workflow tool where you build automations, including chatbots, by connecting nodes on a canvas instead of writing code.
- AI Agent components in n8n — the AI Agent node orchestrates a chat model, tools (including a vector store) and memory to answer conversationally.
- Designing a RAG chatbot — decide your knowledge sources, how to split (chunk) them, and a system prompt that tells the agent to answer only from the retrieved context.


### Lab 1 — Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas

Learning outcome: Access n8n, understand the canvas, and build and run a first simple workflow so nodes, connections and executions make sense..

Goal: This lab gets your tool working before any AI is involved. You sign in to n8n, open a new workflow, add a couple of nodes on the canvas, connect them, run the workflow and read the data that flows between the nodes. By the end you can confidently add, connect, execute and inspect nodes — the skill every later lab depends on. BUILDING BLOCK — what you set up in this lab becomes part of your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A working n8n instance and one simple, successfully executed two-node workflow you understand end to end.   (Tools: n8n Cloud or self-hosted n8n, canvas, Manual Trigger, Edit Fields (Set) node, executions panel.)

**Step-by-step**

1. Open your n8n instance in Chrome or Edge and sign in. If you are using n8n Cloud, sign up for the free trial at n8n.io first; if self-hosted, use the URL the trainer gives you.
2. Create a new workflow (Workflows → Add workflow / the '+' button). Give it a name so you can find it again.

   ```bash
   Summit Gear – Lab 1 warm-up
   ```

3. On the canvas, add a trigger: click the '+' and search for 'Manual Trigger' ("When clicking Test workflow"). This lets you run the workflow on demand.
4. Add a second node: click the '+' on the trigger's output and search for 'Edit Fields (Set)'. This node just outputs some data so you can see data flow.
5. In the Edit Fields node, add a field named 'company' with the value below, then close the node. Notice the wire now connecting the two nodes.

   ```bash
   Summit Gear
   ```

6. Click 'Test workflow' (bottom of the canvas). Both nodes turn green when they succeed.
7. Open the Edit Fields node and look at its OUTPUT / INPUT panels: this is the execution data that passes from node to node. Every problem you debug later, you debug here.
8. Save the workflow. Take one minute to note the three things you just used: a trigger starts a workflow, nodes do the work, and executions show the data — you will use all three in every lab.

**Test it**

Your two-node workflow runs with both nodes green, and you can open the Edit Fields node and see the 'company' = 'Summit Gear' value in its output panel.

> **Note:** Full commands and screenshots are in labs/lab-01-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 2 — Make Embeddings and Retrieval Concrete — A Mini Vector-Store Test

Learning outcome: Create an OpenAI credential, generate an embedding, and store and query a few text snippets so embeddings, vector stores and similarity retrieval stop being abstract..

Goal: RAG rests on three ideas: embeddings turn text into vectors, a vector store holds those vectors, and retrieval finds the closest ones to a question. In this lab you make all three real. You add your OpenAI credential, embed a sentence and look at the vector, then load a handful of Summit Gear snippets into an in-memory Simple Vector Store and query it to watch the most relevant snippet come back — the exact mechanism your chatbot will use. BUILDING BLOCK — what you set up in this lab becomes part of your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

An OpenAI credential saved in n8n and a mini insert-then-retrieve test that returns the most relevant snippet for a question.   (Tools: OpenAI credential, Embeddings OpenAI, Simple Vector Store (Insert & Retrieve modes), Default Data Loader.)

**Step-by-step**

1. Create a new workflow named as below — this is a throwaway experiment, not the chatbot itself.

   ```bash
   Summit Gear – Lab 2 embeddings test
   ```

2. Add an 'Embeddings OpenAI' node. When it asks for a credential, choose 'Create new', paste your OpenAI API key, and save it. This one credential is reused by every later lab.

   ```bash
   <YOUR OPENAI KEY>
   ```

3. Set the embedding model to 'text-embedding-3-small'. Run just this node on a sample text and open its output — you will see a long list of numbers. That list IS the embedding (the vector).

   ```bash
   How long is the Summit Gear returns window?
   ```

4. Now build a tiny store. Add a Manual Trigger, then a 'Simple Vector Store' node set to Operation = 'Insert Documents'.
5. Feed the Simple Vector Store a Default Data Loader with a few short Summit Gear facts (one per line), and connect the same Embeddings OpenAI model to it. Insert the snippets.

   ```bash
   Returns are accepted within 30 days of delivery. | Tents carry a 2-year warranty. | Standard delivery in Singapore takes 2-3 working days.
   ```

6. Add a second flow: a 'Simple Vector Store' node set to Operation = 'Get Many' (retrieve), with the same embeddings model, and give it a question as the query.

   ```bash
   How many days do I have to return something?
   ```

7. Run the retrieve node and read the result: the returns-window snippet should come back first, with the highest similarity score — even though your question used different words.
8. Write one sentence in your notes explaining, in your own words, why the right snippet was found even though the wording differed. This is retrieval, and it is the heart of RAG.

**Test it**

Embedding a sentence returns a vector of numbers, and querying your mini Simple Vector Store returns the most relevant Summit Gear snippet first for a question worded differently from the stored text.

> **Note:** Full commands and screenshots are in labs/lab-02-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 3 — Design Your RAG Chatbot — Knowledge Sources, Chunking and the System Prompt

Learning outcome: Plan the Summit Gear chatbot on paper: choose the knowledge sources, decide a chunking strategy, and write a grounded system prompt you will implement in Topic 2..

Goal: A good RAG chatbot is designed before it is built. In this lab you make the three design decisions that determine answer quality: which documents form the knowledge base, how they will be chunked, and what the system prompt tells the agent to do (and not do). You capture these as a one-page design spec that you will follow node-for-node when you build the chatbot in Topic 2. BUILDING BLOCK — what you set up in this lab becomes part of your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A one-page RAG design spec: knowledge sources, a chunking plan (size and overlap), and a grounded system prompt.   (Tools: Design worksheet, Summit Gear knowledge pack, chunking strategy, system-prompt writing.)

**Step-by-step**

1. Open the supplied Summit Gear knowledge pack and list your knowledge sources. Note roughly how long each document is — this guides your chunk size.

   ```bash
   Product manual · Shipping & Returns policy · FAQ
   ```

2. Decide your chunking plan. For mixed policy/FAQ text a good starting point is a chunk size of about 1000 characters with 100 characters of overlap. Write down your chosen size and overlap and one sentence on why.

   ```bash
   chunk size ~1000 chars · overlap ~100 chars
   ```

3. Decide how many chunks to retrieve per question (Top-K). Start with 4 — enough context without drowning the model. Note it.

   ```bash
   Top-K = 4
   ```

4. Draft the system prompt. It must tell the agent to answer ONLY from the retrieved Summit Gear context and to say it doesn't know when the answer isn't there. Use the starter below and adapt it.

   ```bash
   You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly.
   ```

5. Add two guardrail lines to your prompt: never invent prices, dates or policy details, and keep answers to a few sentences.
6. Write 5 test questions you will use later to check the bot — mix easy ones (returns window) with a harder one whose answer is NOT in the documents, so you can confirm the bot admits it doesn't know.
7. Assemble the one-page spec: Sources, Chunking (size/overlap), Top-K, System prompt, Test questions. This page is your build plan for Topic 2.
8. Sanity-check the spec against the design rule: could someone else build the same chatbot from this page alone? If not, add the missing detail.

**Test it**

You have a one-page design spec listing the three Summit Gear sources, a chosen chunk size and overlap, a Top-K value, a grounded system prompt with a 'say you don't know' guardrail, and five test questions including one deliberately unanswerable from the documents.

> **Note:** Full commands and screenshots are in labs/lab-03-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


## Topic 02 — Building a RAG Chatbot with n8n  (60%)

Chat Trigger and AI Agent · Ingesting documents into a vector store · Chat memory · Testing and improving accuracy · Deploying and embedding on a website

**Key concepts**

- Chat Trigger — the 'When chat message received' node starts the workflow whenever a user sends a message and gives you n8n's built-in chat window for testing.
- AI Agent node — the brain of the chatbot; it reads the user message, decides what to do, calls its chat model and tools, and returns the reply.
- Chat model — the LLM connected to the AI Agent (for example OpenAI gpt-4o-mini) that actually writes the words of each answer.
- Document ingestion — a separate workflow loads your files, splits them into chunks, embeds each chunk, and inserts the vectors into the vector store.
- Chunking — the Recursive Character Text Splitter breaks long documents into small, slightly overlapping chunks that retrieve well and fit the model's context.
- Vector store as a tool — the AI Agent uses the vector store in retrieve mode as a tool, fetching the most relevant chunks before it answers.
- Chat memory — the Simple Memory node remembers earlier turns of the conversation so the chatbot handles follow-up questions naturally.
- Accuracy and grounding — you improve answers by tuning chunk size and overlap, how many chunks are retrieved, and a system prompt that forbids answering beyond the documents.
- Deployment — activating the workflow gives a hosted chat URL and an embeddable chat widget you can place on any website.


### Lab 4 — Build the Chatbot Skeleton — Chat Trigger, AI Agent and Chat Model

Learning outcome: Create the core chatbot workflow: a Chat Trigger feeding an AI Agent connected to an OpenAI chat model, and talk to it in n8n's chat window..

Goal: You now build the skeleton every RAG chatbot starts from. A Chat Trigger receives the user's message, an AI Agent decides how to answer, and a chat model writes the reply. At this stage the bot has no knowledge base yet, so it answers from the model's general training — a deliberate baseline you will improve in the next labs. You paste in your Lab 3 system prompt so the personality is right from the start. BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A working conversational chatbot in n8n (Chat Trigger → AI Agent → chat model) that you can talk to, but which does not yet use your documents.   (Tools: When chat message received (Chat Trigger), AI Agent, OpenAI Chat Model, n8n chat window.)

**Step-by-step**

1. Create a new workflow — this one IS the chatbot, so name it clearly.

   ```bash
   Summit Gear RAG Chatbot
   ```

2. Add the 'When chat message received' node (search 'Chat Trigger'). This gives you a built-in chat window to test in and will later provide the public chat URL.
3. Add an 'AI Agent' node connected to the Chat Trigger's output. Leave the agent type as the default (Tools Agent).
4. On the AI Agent, open the 'Chat Model' sub-connection and add an 'OpenAI Chat Model'. Reuse your OpenAI credential from Lab 2 and choose a model such as 'gpt-4o-mini'.
5. In the AI Agent's options, set the System Message to the grounded system prompt you wrote in Lab 3. It is fine that there is no knowledge base yet — you are setting the behaviour.

   ```bash
   You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly.
   ```

6. Open the chat window (the chat icon on the Chat Trigger) and ask a general question to confirm the pipe works end to end.

   ```bash
   Hi, what can you help me with?
   ```

7. Now ask a Summit Gear specific question and note the answer. Because there is no knowledge base yet, the bot should either be vague or admit it doesn't know — exactly the gap Lab 5 and Lab 6 close.

   ```bash
   How long is the Summit Gear returns window?
   ```

8. Save the workflow. You now have a talking chatbot; next you give it something true to talk about.

**Test it**

You can hold a short conversation with the chatbot in n8n's chat window, and when asked a Summit Gear specific question it responds without inventing a confident policy answer — confirming it has no knowledge base yet.

> **Note:** Full commands and screenshots are in labs/lab-04-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 5 — Ingest Your Documents into a Vector Store

Learning outcome: Build a separate ingestion workflow that loads the Summit Gear documents, splits them into chunks, embeds them and inserts them into a vector store..

Goal: A chatbot can only retrieve what you have stored. In this lab you build the ingestion workflow from your Lab 3 design: a trigger loads the Summit Gear documents, a Recursive Character Text Splitter chunks them at your chosen size and overlap, the Embeddings OpenAI node turns each chunk into a vector, and the Simple Vector Store stores them under a named key. Run it once and your knowledge base exists. BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A populated Simple Vector Store containing the chunked, embedded Summit Gear knowledge base, ready for the chatbot to query.   (Tools: Manual Trigger, Default Data Loader, Recursive Character Text Splitter, Embeddings OpenAI, Simple Vector Store (Insert Documents).)

**Step-by-step**

1. In a new workflow (or a second area of your chatbot workflow), add a Manual Trigger — you will run ingestion on demand whenever the documents change.

   ```bash
   Summit Gear – Document Ingestion
   ```

2. Add a 'Simple Vector Store' node set to Operation = 'Insert Documents'. Give the memory/store a clear key so the chatbot can point at the same store.

   ```bash
   summit_gear_kb
   ```

3. Connect a 'Default Data Loader' to the vector store's Document input. Point it at the Summit Gear documents — paste the text, or load the supplied files (the trainer will show the method for your setup).
4. Inside the Default Data Loader, attach a 'Recursive Character Text Splitter' and set it to your Lab 3 plan: chunk size ~1000, overlap ~100.

   ```bash
   chunk size 1000 · overlap 100
   ```

5. Connect your 'Embeddings OpenAI' model (text-embedding-3-small) to the vector store's Embedding input — the same model you will use when retrieving.
6. Run the ingestion workflow. Watch the nodes go green and open the Simple Vector Store output to confirm how many chunks were inserted.
7. Check the chunk count is sensible for the document length — too few means the chunks are too big; dozens for a small pack is normal. Note the number for Lab 7.
8. Keep this ingestion workflow — you will re-run it in Lab 7 after you tune the chunk size, and again whenever the Summit Gear documents are updated.

**Test it**

Running the ingestion workflow completes with all nodes green and the Simple Vector Store reports a sensible number of inserted chunks from the Summit Gear documents.

> **Note:** Full commands and screenshots are in labs/lab-05-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 6 — Connect the AI Agent to Your Knowledge Base with Chat Memory

Learning outcome: Give the AI Agent a vector-store retrieval tool and a Simple Memory node so it answers from the Summit Gear documents and remembers the conversation..

Goal: This is the lab that turns your skeleton into a real RAG chatbot. You add the Simple Vector Store to the AI Agent as a retrieval TOOL (pointed at the same 'summit_gear_kb' key you filled in Lab 5), wire the same embeddings model to it, and add a Simple Memory node so follow-up questions keep context. Now the same Summit Gear question you asked in Lab 4 is answered correctly, straight from your documents. BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A grounded RAG chatbot: the AI Agent retrieves from the Summit Gear vector store and holds a multi-turn conversation with memory.   (Tools: AI Agent (Tool), Simple Vector Store (Retrieve as Tool), Embeddings OpenAI, Simple Memory (window buffer).)

**Step-by-step**

1. Open your 'Summit Gear RAG Chatbot' workflow from Lab 4. You will add two things to the AI Agent: a knowledge tool and memory.
2. On the AI Agent, open the 'Tool' sub-connection and add a 'Simple Vector Store' set to Operation = 'Retrieve Documents (As Tool for AI Agent)'. Point it at the same store key from Lab 5.

   ```bash
   summit_gear_kb
   ```

3. Give the tool a clear name and description so the agent knows when to use it — this description is how the agent decides to search your knowledge base.

   ```bash
   summit_gear_docs — Search Summit Gear's product manual, shipping and returns policy and FAQ to answer customer questions.
   ```

4. Connect your 'Embeddings OpenAI' model (text-embedding-3-small — the SAME model used in ingestion) to the retrieval tool's Embedding input. Using a different model here would break retrieval.
5. Set how many chunks to retrieve to your Lab 3 Top-K value.

   ```bash
   Top-K = 4
   ```

6. On the AI Agent, open the 'Memory' sub-connection and add a 'Simple Memory' (window buffer) node so the bot remembers the last several turns.
7. Open the chat window and ask the same Summit Gear question you asked in Lab 4 — it should now answer correctly from the documents.

   ```bash
   How long is the Summit Gear returns window?
   ```

8. Ask a follow-up that only makes sense with memory, to prove context is kept, then check the AI Agent execution to see the retrieved chunks it used.

   ```bash
   And what if the item is faulty?
   ```


**Test it**

The chatbot answers a Summit Gear question correctly from the ingested documents, handles a follow-up question that relies on the previous turn, and the AI Agent's execution shows the retrieved chunks it used.

> **Note:** Full commands and screenshots are in labs/lab-06-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 7 — Test and Improve Answer Accuracy

Learning outcome: Evaluate the chatbot against your test questions, then improve accuracy and reduce hallucination by tuning chunking, Top-K and the system prompt..

Goal: A first grounded answer is rarely the best one. In this lab you run the five test questions from your Lab 3 spec, score each answer, and then make targeted improvements: adjust chunk size and overlap and re-ingest, change Top-K, and sharpen the system prompt so the bot cites what it used and cleanly says 'I don't know' for the unanswerable question. You re-test and keep the version that answers best. BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A tested, tuned chatbot plus a short before/after evaluation showing improved, better-grounded answers.   (Tools: Test question set, chunk-size/overlap tuning + re-ingest, Top-K tuning, system-prompt refinement, hallucination check.)

**Step-by-step**

1. Run all five Lab 3 test questions through the chat window and record each answer and whether it was correct, grounded and concise. This is your baseline.
2. Confirm the honesty case: ask the question whose answer is NOT in the documents. A good bot says it doesn't know. If it invents an answer, that is a hallucination to fix.

   ```bash
   Do you sell mountain bikes?
   ```

3. If answers miss detail, improve retrieval first: open the Lab 5 ingestion workflow, reduce chunk size (e.g. to ~700) or add overlap, and RE-RUN ingestion so the store is rebuilt.

   ```bash
   chunk size 700 · overlap 120
   ```

4. If answers lack context, raise Top-K on the retrieval tool from 4 to 5 or 6; if answers ramble or drift off-source, lower it. Change one setting at a time.

   ```bash
   Top-K = 5
   ```

5. Sharpen the system prompt to cut hallucination: require the bot to answer only from retrieved context and to name the source document when it can.

   ```bash
   Answer only from the retrieved Summit Gear context. If it is not there, say 'I don't have that in my documents' and suggest contacting support. When you can, mention which document the answer came from.
   ```

6. Re-run the same five test questions and compare against your baseline. Note which change helped.
7. Keep the best-performing combination of chunk size, overlap, Top-K and prompt. Record the final settings in your Lab 3 spec so the build is reproducible.
8. Confirm the honesty case again: the unanswerable question should now get a clean 'I don't know' rather than an invented answer.

   ```bash
   Do you sell mountain bikes?
   ```


**Test it**

After tuning, your five test questions get correct, grounded, concise answers, the unanswerable question gets a clean 'I don't know', and you have recorded the final chunking, Top-K and prompt settings.

> **Note:** Full commands and screenshots are in labs/lab-07-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


### Lab 8 — Deploy and Embed Your RAG Chatbot on a Website

Learning outcome: Activate the chatbot, obtain its hosted chat URL, and embed the n8n chat widget on a simple web page so visitors can use it..

Goal: Your chatbot only helps customers if they can reach it. In this final lab you make the Chat Trigger publicly available, copy its hosted chat URL and embed code, and drop the n8n chat widget onto a simple HTML page. You test the whole thing from the page as a visitor would, then discuss what going to production really needs — a persistent vector store, scheduled re-ingestion, access control and monitoring. BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project you assemble across all 8 labs.

**What you'll build**

A live, embeddable Summit Gear RAG chatbot working from a web page, plus a short production checklist.   (Tools: Chat Trigger (Hosted Chat / public URL), workflow activation, @n8n/chat embed widget, a simple HTML page.)

**Step-by-step**

1. Open your 'Summit Gear RAG Chatbot' workflow. On the 'When chat message received' node, set the chat mode so it is publicly available (Hosted Chat / 'Make chat publicly available').
2. Activate the workflow using the Active toggle at the top right — a chatbot must be active to answer requests from outside the editor.
3. Copy the hosted chat URL from the Chat Trigger and open it in a new browser tab. Ask a Summit Gear question to confirm the public chat works.

   ```bash
   What is your returns policy?
   ```

4. Copy the embed snippet the Chat Trigger provides (the @n8n/chat widget code) — it contains your public chat webhook URL.

   ```bash
   <YOUR CHAT URL>
   ```

5. Create a minimal web page and paste the embed snippet before the closing body tag, so the chat bubble appears on the page.

   ```bash
   <!doctype html><html><body><h1>Summit Gear Support</h1><!-- paste the n8n chat embed snippet here --></body></html>
   ```

6. Open the page in your browser, click the chat bubble, and ask a couple of your test questions as a real visitor would.

   ```bash
   How do I waterproof my tent?
   ```

7. Confirm the answers on the embedded widget match what you got inside n8n — same knowledge, now on a website.
8. Discuss and note the production checklist: swap the in-memory Simple Vector Store for a persistent store (Supabase/Qdrant/Pinecone), schedule re-ingestion so answers stay current, and add access control, rate limiting and logging before real customers use it.

**Test it**

Your activated chatbot answers correctly from its public hosted chat URL AND from the chat widget embedded on your web page, and you have written a short production checklist for taking it live.

> **Note:** Full commands and screenshots are in labs/lab-08-*.md. Use only accounts, API keys and documents you are authorised to use. Keep your OpenAI API key private — never paste it into a chat message, a document you ingest, or a public web page. Use the supplied Summit Gear sample data rather than confidential material.

---


## Wrap-Up

You have built a complete RAG chatbot in n8n across one day — from an empty canvas to a grounded, tuned bot embedded on a web page.

**What you built**

- An n8n workspace with an OpenAI credential and a first executed workflow.
- A chatbot skeleton — Chat Trigger, AI Agent and chat model — answering conversationally.
- A document-ingestion workflow that chunks, embeds and stores the Summit Gear knowledge base in a vector store.
- A grounded AI Agent that retrieves from the vector store and remembers the conversation with chat memory.
- A tuned, tested chatbot deployed as a hosted chat and embedded as a widget on a web page.

**What to do next**

- Point the chatbot at a real, non-confidential knowledge base from your own organisation.
- Move from the in-memory Simple Vector Store to a persistent store (such as Supabase, Qdrant or Pinecone) for production.
- Add a re-ingestion schedule so the chatbot stays up to date as your documents change.
- Add access control, rate limits and logging before you put the chatbot in front of real users.

---


## Next Steps

- First pass: complete every lab yourself, following the steps and verifying each 'Test it' check.
- Second pass: rebuild the chatbot skeleton, ingestion workflow and grounded agent from memory.
- Apply the technique to a real, non-confidential knowledge base from your own organisation.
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
- **Embed widget** — The n8n chat widget you place on a website so visitors can talk to your chatbot.
