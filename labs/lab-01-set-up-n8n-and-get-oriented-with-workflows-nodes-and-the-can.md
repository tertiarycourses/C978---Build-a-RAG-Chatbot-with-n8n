# Lab 1 — Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas

**Topic 01:** Understanding RAG Chatbots  |  **Day 1**  |  **Approx. 40 min**  |  **Course:** Build a RAG Chatbot with n8n (C978)

## Scenario

Summit Gear is a small online retailer of outdoor and camping equipment. Its support inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery times, the returns window — and the answers already exist in the product manual, the shipping and returns policy and the FAQ. You are asked to build a chatbot that answers customer questions directly from those documents, so the answers are always correct and up to date. Across this course you build that chatbot in n8n. Use this scenario only if you cannot use a real, non-confidential knowledge base from your own workplace; your own documents are always welcome.

## Goal

Access n8n, understand the canvas, and build and run a first simple workflow so nodes, connections and executions make sense.

## What you'll build

A working n8n instance and one simple, successfully executed two-node workflow you understand end to end.

**Tools and techniques:** n8n Cloud or self-hosted n8n, canvas, Manual Trigger, Edit Fields (Set) node, executions panel

## Prerequisites

- A laptop with a current Chrome or Edge browser.
- Access to n8n — an n8n Cloud trial (n8n.io) or a self-hosted instance from the trainer.
- No OpenAI key needed yet — you add it in Lab 2.

## Steps

### Step 1

Open your n8n instance in Chrome or Edge and sign in. If you are using n8n Cloud, sign up for the free trial at n8n.io first; if self-hosted, use the URL the trainer gives you.

### Step 2

Create a new workflow (Workflows → Add workflow / the '+' button). Give it a name so you can find it again.

Text to use (paste / enter in n8n):

```text
Summit Gear – Lab 1 warm-up
```

### Step 3

On the canvas, add a trigger: click the '+' and search for 'Manual Trigger' ("When clicking Test workflow"). This lets you run the workflow on demand.

### Step 4

Add a second node: click the '+' on the trigger's output and search for 'Edit Fields (Set)'. This node just outputs some data so you can see data flow.

### Step 5

In the Edit Fields node, add a field named 'company' with the value below, then close the node. Notice the wire now connecting the two nodes.

Text to use (paste / enter in n8n):

```text
Summit Gear
```

### Step 6

Click 'Test workflow' (bottom of the canvas). Both nodes turn green when they succeed.

### Step 7

Open the Edit Fields node and look at its OUTPUT / INPUT panels: this is the execution data that passes from node to node. Every problem you debug later, you debug here.

### Step 8

Save the workflow. Take one minute to note the three things you just used: a trigger starts a workflow, nodes do the work, and executions show the data — you will use all three in every lab.

## Test it

Your two-node workflow runs with both nodes green, and you can open the Edit Fields node and see the 'company' = 'Summit Gear' value in its output panel.

## Troubleshooting

- **You can't sign in to n8n.** For n8n Cloud, check your confirmation email and reset the password if needed; for self-hosted, confirm the URL and credentials with the trainer.
- **A node shows red after running.** Open the node and read the error at the top — usually a required field is empty. Fix it and run again.
- **You don't see the data between nodes.** Click a node after running the workflow and open its INPUT/OUTPUT panels; make sure the workflow actually ran (nodes are green).

## Challenge

Add a third node (another Edit Fields) after the first and pass the 'company' value through to it, so you see data flow across three nodes.

## Reflection

LO3 — In your own words, what are a trigger, a node and an execution in n8n, and how do they work together?

## Deliverable

Save your workflow — it becomes part of your **Summit Gear RAG chatbot**, the connected project you assemble across all 8 labs and finish in Lab 8.

---

*Build a RAG Chatbot with n8n (C978) · C978 · Version v1.0 · © 2026 Tertiary Infotech Academy Pte Ltd*
