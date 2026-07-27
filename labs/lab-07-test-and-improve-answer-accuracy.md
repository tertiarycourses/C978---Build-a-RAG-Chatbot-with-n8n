# Lab 7 — Test and Improve Answer Accuracy

**Topic 02:** Building a RAG Chatbot with n8n  |  **Day 1**  |  **Approx. 37 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Evaluate the chatbot against your test questions, then improve accuracy and reduce hallucination by tuning chunking, Top-K and the system prompt.

## What you'll build

A tested, tuned chatbot plus a short before/after evaluation showing improved, better-grounded answers.

**Tools and techniques:** Test question set, chunk-size/overlap tuning + re-ingest, Top-K tuning, system-prompt refinement, hallucination check

## Prerequisites

- Completed Lab 6 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Run all five Lab 3 test questions through the chat window and record each answer and whether it was correct, grounded and concise. This is your baseline.

### Step 2

Confirm the honesty case: ask the question whose answer is NOT in the documents. A good bot says it doesn't know. If it invents an answer, that is a hallucination to fix.

Text to use (paste / enter in n8n):

```text
Do you sell mountain bikes?
```

### Step 3

If answers miss detail, improve retrieval first: open the Lab 5 ingestion workflow, reduce chunk size (e.g. to ~700) or add overlap, and RE-RUN ingestion so the store is rebuilt.

Text to use (paste / enter in n8n):

```text
chunk size 700 · overlap 120
```

### Step 4

If answers lack context, raise Top-K on the retrieval tool from 4 to 5 or 6; if answers ramble or drift off-source, lower it. Change one setting at a time.

Text to use (paste / enter in n8n):

```text
Top-K = 5
```

### Step 5

Sharpen the system prompt to cut hallucination: require the bot to answer only from retrieved context and to name the source document when it can.

Text to use (paste / enter in n8n):

```text
Answer only from the retrieved Summit Gear context. If it is not there, say 'I don't have that in my documents' and suggest contacting support. When you can, mention which document the answer came from.
```

### Step 6

Re-run the same five test questions and compare against your baseline. Note which change helped.

### Step 7

Keep the best-performing combination of chunk size, overlap, Top-K and prompt. Record the final settings in your Lab 3 spec so the build is reproducible.

### Step 8

Confirm the honesty case again: the unanswerable question should now get a clean 'I don't know' rather than an invented answer.

Text to use (paste / enter in n8n):

```text
Do you sell mountain bikes?
```

## Test it

After tuning, your five test questions get correct, grounded, concise answers, the unanswerable question gets a clean 'I don't know', and you have recorded the final chunking, Top-K and prompt settings.

## Troubleshooting

- **Answers are vague or miss details.** Reduce chunk size or add overlap and RE-RUN ingestion; then raise Top-K slightly.
- **The bot invents answers (hallucinates).** Tighten the system prompt to answer only from retrieved context and to say 'I don't know' otherwise.
- **A change made things worse.** Change one setting at a time and re-test against the same five questions so you know what helped.

## Challenge

Add a sixth test question of your own and tune until all six pass, without breaking the honesty case.

## Reflection

LO7 — Which single change improved your answers the most, and why do you think it helped?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
