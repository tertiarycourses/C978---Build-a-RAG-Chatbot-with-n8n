# Lab 8 — Deploy and Embed Your RAG Chatbot on a Website

**Topic 02:** Building a RAG Chatbot with n8n  |  **Day 1**  |  **Approx. 37 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Activate the chatbot, obtain its hosted chat URL, and embed the n8n chat widget on a simple web page so visitors can use it.

## What you'll build

A live, embeddable Summit Gear RAG chatbot working from a web page, plus a short production checklist.

**Tools and techniques:** Chat Trigger (Hosted Chat / public URL), workflow activation, @n8n/chat embed widget, a simple HTML page

## Prerequisites

- Completed Lab 7 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Open your 'Summit Gear RAG Chatbot' workflow. On the 'When chat message received' node, set the chat mode so it is publicly available (Hosted Chat / 'Make chat publicly available').

### Step 2

Activate the workflow using the Active toggle at the top right — a chatbot must be active to answer requests from outside the editor.

### Step 3

Copy the hosted chat URL from the Chat Trigger and open it in a new browser tab. Ask a Summit Gear question to confirm the public chat works.

Text to use (paste / enter in n8n):

```text
What is your returns policy?
```

### Step 4

Copy the embed snippet the Chat Trigger provides (the @n8n/chat widget code) — it contains your public chat webhook URL.

Text to use (paste / enter in n8n):

```text
<YOUR CHAT URL>
```

### Step 5

Create a minimal web page and paste the embed snippet before the closing body tag, so the chat bubble appears on the page.

Text to use (paste / enter in n8n):

```text
<!doctype html><html><body><h1>Summit Gear Support</h1><!-- paste the n8n chat embed snippet here --></body></html>
```

### Step 6

Open the page in your browser, click the chat bubble, and ask a couple of your test questions as a real visitor would.

Text to use (paste / enter in n8n):

```text
How do I waterproof my tent?
```

### Step 7

Confirm the answers on the embedded widget match what you got inside n8n — same knowledge, now on a website.

### Step 8

Discuss and note the production checklist: swap the in-memory Simple Vector Store for a persistent store (Supabase/Qdrant/Pinecone), schedule re-ingestion so answers stay current, and add access control, rate limiting and logging before real customers use it.

## Test it

Your activated chatbot answers correctly from its public hosted chat URL AND from the chat widget embedded on your web page, and you have written a short production checklist for taking it live.

## Troubleshooting

- **The public chat URL doesn't respond.** Confirm the workflow is Active and the Chat Trigger is set to publicly available / hosted chat.
- **The embedded widget doesn't appear.** Check the embed snippet was pasted before the closing body tag and that the webhook URL in it is correct.
- **Answers differ from inside n8n.** Make sure you embedded the same, active workflow and that ingestion has been run so the store is populated.

## Challenge

Style the web page around the chat widget (heading, intro text) so it looks like a real Summit Gear support page.

## Reflection

LO8 — What must change to take this chatbot from a class demo to a production support bot?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
