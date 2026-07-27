# Lab 5 — Ingest Your Documents into a Vector Store

**Topic 02:** Building a RAG Chatbot with n8n  |  **Day 1**  |  **Approx. 30 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Build a separate ingestion workflow that loads the Summit Gear documents, splits them into chunks, embeds them and inserts them into a vector store.

## What you'll build

A populated Simple Vector Store containing the chunked, embedded Summit Gear knowledge base, ready for the chatbot to query.

**Tools and techniques:** Manual Trigger, Default Data Loader, Recursive Character Text Splitter, Embeddings OpenAI, Simple Vector Store (Insert Documents)

## Prerequisites

- Completed Lab 4 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

In a new workflow (or a second area of your chatbot workflow), add a Manual Trigger — you will run ingestion on demand whenever the documents change.

Text to use (paste / enter in n8n):

```text
Summit Gear – Document Ingestion
```

### Step 2

Add a 'Simple Vector Store' node set to Operation = 'Insert Documents'. Give the memory/store a clear key so the chatbot can point at the same store.

Text to use (paste / enter in n8n):

```text
summit_gear_kb
```

### Step 3

Connect a 'Default Data Loader' to the vector store's Document input. Point it at the Summit Gear documents — paste the text, or load the supplied files (the trainer will show the method for your setup).

### Step 4

Inside the Default Data Loader, attach a 'Recursive Character Text Splitter' and set it to your Lab 3 plan: chunk size ~1000, overlap ~100.

Text to use (paste / enter in n8n):

```text
chunk size 1000 · overlap 100
```

### Step 5

Connect your 'Embeddings OpenAI' model (text-embedding-3-small) to the vector store's Embedding input — the same model you will use when retrieving.

### Step 6

Run the ingestion workflow. Watch the nodes go green and open the Simple Vector Store output to confirm how many chunks were inserted.

### Step 7

Check the chunk count is sensible for the document length — too few means the chunks are too big; dozens for a small pack is normal. Note the number for Lab 7.

### Step 8

Keep this ingestion workflow — you will re-run it in Lab 7 after you tune the chunk size, and again whenever the Summit Gear documents are updated.

## Test it

Running the ingestion workflow completes with all nodes green and the Simple Vector Store reports a sensible number of inserted chunks from the Summit Gear documents.

## Troubleshooting

- **The Simple Vector Store inserts 0 documents.** Check the Default Data Loader actually receives text and that the Text Splitter is attached inside it.
- **'Model mismatch' or odd retrieval later.** Use the same embeddings model (text-embedding-3-small) for ingestion and retrieval.
- **Too few or huge chunks.** Adjust the Recursive Character Text Splitter's chunk size/overlap and re-run ingestion.

## Challenge

Re-run ingestion with a different chunk size and compare the number of chunks inserted; keep a note for Lab 7.

## Reflection

LO6 — Why is document ingestion a separate workflow from answering questions?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
