# Lab 3 — Design Your RAG Chatbot — Knowledge Sources, Chunking and the System Prompt

**Topic 01:** Understanding RAG Chatbots  |  **Day 1**  |  **Approx. 60 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Plan the Summit Gear chatbot on paper: choose the knowledge sources, decide a chunking strategy, and write a grounded system prompt you will implement in Topic 2.

## What you'll build

A one-page RAG design spec: knowledge sources, a chunking plan (size and overlap), and a grounded system prompt.

**Tools and techniques:** Design worksheet, Summit Gear knowledge pack, chunking strategy, system-prompt writing

## Prerequisites

- Completed Lab 2 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Open the supplied Summit Gear knowledge pack and list your knowledge sources. Note roughly how long each document is — this guides your chunk size.

Text to use (paste / enter in n8n):

```text
Product manual · Shipping & Returns policy · FAQ
```

### Step 2

Decide your chunking plan. For mixed policy/FAQ text a good starting point is a chunk size of about 1000 characters with 100 characters of overlap. Write down your chosen size and overlap and one sentence on why.

Text to use (paste / enter in n8n):

```text
chunk size ~1000 chars · overlap ~100 chars
```

### Step 3

Decide how many chunks to retrieve per question (Top-K). Start with 4 — enough context without drowning the model. Note it.

Text to use (paste / enter in n8n):

```text
Top-K = 4
```

### Step 4

Draft the system prompt. It must tell the agent to answer ONLY from the retrieved Summit Gear context and to say it doesn't know when the answer isn't there. Use the starter below and adapt it.

Text to use (paste / enter in n8n):

```text
You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly.
```

### Step 5

Add two guardrail lines to your prompt: never invent prices, dates or policy details, and keep answers to a few sentences.

### Step 6

Write 5 test questions you will use later to check the bot — mix easy ones (returns window) with a harder one whose answer is NOT in the documents, so you can confirm the bot admits it doesn't know.

### Step 7

Assemble the one-page spec: Sources, Chunking (size/overlap), Top-K, System prompt, Test questions. This page is your build plan for Topic 2.

### Step 8

Sanity-check the spec against the design rule: could someone else build the same chatbot from this page alone? If not, add the missing detail.

## Test it

You have a one-page design spec listing the three Summit Gear sources, a chosen chunk size and overlap, a Top-K value, a grounded system prompt with a 'say you don't know' guardrail, and five test questions including one deliberately unanswerable from the documents.

## Troubleshooting

- **You're unsure what chunk size to pick.** Start at ~1000 characters with ~100 overlap; you will tune it with real answers in Lab 7.
- **Your system prompt is too long.** Keep it to a few clear rules — answer only from context, admit when unsure, be concise. You can refine it later.
- **You can't think of an unanswerable test question.** Ask about a product Summit Gear doesn't sell (e.g. bicycles) — it must not be in the documents.

## Challenge

Write a second, stricter version of your system prompt and note how you would decide, in Lab 7, which version answers better.

## Reflection

LO4 — Why does deciding chunking and the system prompt BEFORE building lead to a better chatbot?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
