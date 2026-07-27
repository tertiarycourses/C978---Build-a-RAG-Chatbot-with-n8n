# Lab 2 — Make Embeddings and Retrieval Concrete — A Mini Vector-Store Test

**Topic 01:** Understanding RAG Chatbots  |  **Day 1**  |  **Approx. 60 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Create an OpenAI credential, generate an embedding, and store and query a few text snippets so embeddings, vector stores and similarity retrieval stop being abstract.

## What you'll build

An OpenAI credential saved in n8n and a mini insert-then-retrieve test that returns the most relevant snippet for a question.

**Tools and techniques:** OpenAI credential, Embeddings OpenAI, Simple Vector Store (Insert & Retrieve modes), Default Data Loader

## Prerequisites

- Completed Lab 1 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Create a new workflow named as below — this is a throwaway experiment, not the chatbot itself.

Text to use (paste / enter in n8n):

```text
Summit Gear – Lab 2 embeddings test
```

### Step 2

Add an 'Embeddings OpenAI' node. When it asks for a credential, choose 'Create new', paste your OpenAI API key, and save it. This one credential is reused by every later lab.

Text to use (paste / enter in n8n):

```text
<YOUR OPENAI KEY>
```

### Step 3

Set the embedding model to 'text-embedding-3-small'. Run just this node on a sample text and open its output — you will see a long list of numbers. That list IS the embedding (the vector).

Text to use (paste / enter in n8n):

```text
How long is the Summit Gear returns window?
```

### Step 4

Now build a tiny store. Add a Manual Trigger, then a 'Simple Vector Store' node set to Operation = 'Insert Documents'.

### Step 5

Feed the Simple Vector Store a Default Data Loader with a few short Summit Gear facts (one per line), and connect the same Embeddings OpenAI model to it. Insert the snippets.

Text to use (paste / enter in n8n):

```text
Returns are accepted within 30 days of delivery. | Tents carry a 2-year warranty. | Standard delivery in Singapore takes 2-3 working days.
```

### Step 6

Add a second flow: a 'Simple Vector Store' node set to Operation = 'Get Many' (retrieve), with the same embeddings model, and give it a question as the query.

Text to use (paste / enter in n8n):

```text
How many days do I have to return something?
```

### Step 7

Run the retrieve node and read the result: the returns-window snippet should come back first, with the highest similarity score — even though your question used different words.

### Step 8

Write one sentence in your notes explaining, in your own words, why the right snippet was found even though the wording differed. This is retrieval, and it is the heart of RAG.

## Test it

Embedding a sentence returns a vector of numbers, and querying your mini Simple Vector Store returns the most relevant Summit Gear snippet first for a question worded differently from the stored text.

## Troubleshooting

- **'Invalid API key' on the Embeddings node.** Re-open the OpenAI credential and paste the key again with no stray spaces; confirm the key is active and has credit.
- **The retrieve step returns nothing.** Make sure you inserted the snippets first (run the Insert flow) and that both the Insert and Retrieve nodes use the SAME embeddings model.
- **The wrong snippet comes back.** That is normal for very short stores — add a couple more distinct snippets, or rephrase the query. Retrieval is about closeness, not exact words.

## Challenge

Add a fourth Summit Gear snippet that is only subtly related to your query and see whether it is retrieved — a quick feel for how similarity ranking behaves.

## Reflection

LO2 — Explain how an embedding lets the vector store find the right snippet even when the question uses different words.

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
