# Lab 4 — Build the Chatbot Skeleton — Chat Trigger, AI Agent and Chat Model

**Topic 02:** Building a RAG Chatbot with n8n  |  **Day 1**  |  **Approx. 30 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Create the core chatbot workflow: a Chat Trigger feeding an AI Agent connected to an OpenAI chat model, and talk to it in n8n's chat window.

## What you'll build

A working conversational chatbot in n8n (Chat Trigger → AI Agent → chat model) that you can talk to, but which does not yet use your documents.

**Tools and techniques:** When chat message received (Chat Trigger), AI Agent, OpenAI Chat Model, n8n chat window

## Prerequisites

- Completed Lab 3 — this lab builds directly on it.
- Your n8n instance open and signed in.
- Your OpenAI credential available (created in Lab 2).

## Steps

### Step 1

Create a new workflow — this one IS the chatbot, so name it clearly.

Text to use (paste / enter in n8n):

```text
Summit Gear RAG Chatbot
```

### Step 2

Add the 'When chat message received' node (search 'Chat Trigger'). This gives you a built-in chat window to test in and will later provide the public chat URL.

### Step 3

Add an 'AI Agent' node connected to the Chat Trigger's output. Leave the agent type as the default (Tools Agent).

### Step 4

On the AI Agent, open the 'Chat Model' sub-connection and add an 'OpenAI Chat Model'. Reuse your OpenAI credential from Lab 2 and choose a model such as 'gpt-4o-mini'.

### Step 5

In the AI Agent's options, set the System Message to the grounded system prompt you wrote in Lab 3. It is fine that there is no knowledge base yet — you are setting the behaviour.

Text to use (paste / enter in n8n):

```text
You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly.
```

### Step 6

Open the chat window (the chat icon on the Chat Trigger) and ask a general question to confirm the pipe works end to end.

Text to use (paste / enter in n8n):

```text
Hi, what can you help me with?
```

### Step 7

Now ask a Summit Gear specific question and note the answer. Because there is no knowledge base yet, the bot should either be vague or admit it doesn't know — exactly the gap Lab 5 and Lab 6 close.

Text to use (paste / enter in n8n):

```text
How long is the Summit Gear returns window?
```

### Step 8

Save the workflow. You now have a talking chatbot; next you give it something true to talk about.

## Test it

You can hold a short conversation with the chatbot in n8n's chat window, and when asked a Summit Gear specific question it responds without inventing a confident policy answer — confirming it has no knowledge base yet.

## Troubleshooting

- **No chat window appears.** Make sure you added the 'When chat message received' (Chat Trigger) node and clicked its chat icon.
- **The AI Agent errors about the model.** Confirm an OpenAI Chat Model is connected to the agent's Chat Model input and that it uses your saved credential.
- **The bot answers Summit Gear questions confidently.** Expected at this stage — there is no knowledge base yet; you add it in Labs 5-6.

## Challenge

Give the AI Agent a different personality in the system prompt (e.g. very formal) and see how the same question is answered — then restore your grounded prompt.

## Reflection

LO5 — What does each of the three skeleton nodes (Chat Trigger, AI Agent, chat model) contribute to the chatbot?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
