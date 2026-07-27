# Lab 6 — Connect the AI Agent to Your Knowledge Base with Chat Memory

**Topic 02:** Building a RAG Chatbot with n8n  |  **Day 1**  |  **Approx. 37 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Give the AI Agent a vector-store retrieval tool and a Simple Memory node so it answers from the Summit Gear documents and remembers the conversation.

## What you'll build

A grounded RAG chatbot: the AI Agent retrieves from the Summit Gear vector store and holds a multi-turn conversation with memory.

**Tools and techniques:** AI Agent (Tool), Simple Vector Store (Retrieve as Tool), Embeddings OpenAI, Simple Memory (window buffer)

## Prerequisites

- Completed Lab 5 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Open your 'Summit Gear RAG Chatbot' workflow from Lab 4. You will add two things to the AI Agent: a knowledge tool and memory.

### Step 2

On the AI Agent, open the 'Tool' sub-connection and add a 'Simple Vector Store' set to Operation = 'Retrieve Documents (As Tool for AI Agent)'. Point it at the same store key from Lab 5.

Text to use (paste / enter in n8n):

```text
summit_gear_kb
```

### Step 3

Give the tool a clear name and description so the agent knows when to use it — this description is how the agent decides to search your knowledge base.

Text to use (paste / enter in n8n):

```text
summit_gear_docs — Search Summit Gear's product manual, shipping and returns policy and FAQ to answer customer questions.
```

### Step 4

Connect your 'Embeddings OpenAI' model (text-embedding-3-small — the SAME model used in ingestion) to the retrieval tool's Embedding input. Using a different model here would break retrieval.

### Step 5

Set how many chunks to retrieve to your Lab 3 Top-K value.

Text to use (paste / enter in n8n):

```text
Top-K = 4
```

### Step 6

On the AI Agent, open the 'Memory' sub-connection and add a 'Simple Memory' (window buffer) node so the bot remembers the last several turns.

### Step 7

Open the chat window and ask the same Summit Gear question you asked in Lab 4 — it should now answer correctly from the documents.

Text to use (paste / enter in n8n):

```text
How long is the Summit Gear returns window?
```

### Step 8

Ask a follow-up that only makes sense with memory, to prove context is kept, then check the AI Agent execution to see the retrieved chunks it used.

Text to use (paste / enter in n8n):

```text
And what if the item is faulty?
```

## Test it

The chatbot answers a Summit Gear question correctly from the ingested documents, handles a follow-up question that relies on the previous turn, and the AI Agent's execution shows the retrieved chunks it used.

## Troubleshooting

- **The bot still doesn't use the documents.** Confirm the Simple Vector Store tool is in 'Retrieve (As Tool)' mode, points at the same store key from Lab 5, and has the embeddings model connected.
- **The agent never calls the tool.** Improve the tool's name and description so it clearly says what knowledge it searches — the agent decides from that description.
- **Follow-ups lose context.** Make sure a Simple Memory node is connected to the AI Agent's Memory input.

## Challenge

Ask a question whose answer spans two documents and check, in the execution, whether chunks from both were retrieved.

## Reflection

LO6 — How does giving the vector store to the agent as a TOOL change the way it answers, compared with Lab 4?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
