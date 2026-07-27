# C978 — Build a RAG Chatbot with n8n

Build a working **Retrieval-Augmented Generation (RAG) chatbot** with **n8n** — no programming
required. In one hands-on day you learn how RAG works, then build, ground, tune and deploy a
chatbot that answers questions directly from your own documents.

## Course Information

- **Course Code:** C978
- **Course Title:** Build a RAG Chatbot with n8n
- **Duration:** 1 day / 7.5 hours
- **Level:** Beginner
- **Mode:** Instructor-led, hands-on practical labs
- **Course Registration:** [Build a RAG Chatbot with n8n](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)

## One Connected Project

Every lab adds one piece to a single, growing **RAG chatbot for a fictional outdoor-gear
retailer, Summit Gear**, that answers customer questions from the company's product manual,
shipping and returns policy and FAQ. You set up n8n in Lab 1 and finish in Lab 8 with a grounded,
tuned chatbot embedded on a web page. A **Summit Gear knowledge pack** is supplied in
`labs/summit-gear-knowledge-pack/`; use your own non-confidential documents wherever you prefer.

There is **no assessment** — this is a commercial short course. Each lab proves itself with an
explicit *Test it* verification step instead.

## What You'll Learn

| Topic | Coverage |
|---|---|
| **01 — Understanding RAG Chatbots** | What RAG is and why chatbots need it; embeddings, vector stores and retrieval; RAG chatbot use cases; introduction to n8n workflows, nodes and AI Agent components; designing a RAG chatbot |
| **02 — Building a RAG Chatbot with n8n** | A chatbot workflow with Chat Trigger and AI Agent; ingesting documents into a vector store; connecting the AI Agent to your knowledge base with chat memory; testing and improving answer accuracy; deploying and embedding your chatbot on a website |

## Learning Outcomes

1. Explain what Retrieval-Augmented Generation (RAG) is and why chatbots need it to give accurate, grounded answers.
2. Describe how RAG works — embeddings, vector stores and retrieval — and identify real-world RAG chatbot use cases.
3. Navigate n8n and identify the workflows, nodes and AI Agent components used to build a chatbot.
4. Design a RAG chatbot by choosing knowledge sources, planning chunking and writing a grounded system prompt.
5. Build an n8n chatbot workflow with a Chat Trigger, an AI Agent and a chat model.
6. Ingest documents into a vector store and connect it to the AI Agent as a knowledge base with chat memory.
7. Test and improve the answer accuracy of a RAG chatbot and reduce hallucination.
8. Deploy and embed a working RAG chatbot on a website.

## Repository Layout

```
courseware/   Trainer slides (PPTX + PDF), Learner Guide (DOCX + PDF), Lesson Plan (DOCX + PDF)
labs/         8 hands-on labs (lab-NN-*.md), a labs README, tools.md and the Summit Gear knowledge pack
LG-*.md       Markdown mirror of the Learner Guide
.claude/      Course build engine, commands, hooks and QA agents
```

## Prerequisites

- Able to operate basic computer functions.
- An n8n account — a free n8n Cloud trial (n8n.io) or a self-hosted instance (confirmed on the day).
- An OpenAI API key with a small amount of credit (used for the chat model and the embeddings).
- Bring your own Windows or Mac laptop with a current Chrome or Edge browser.

## Building the Courseware

All artifacts are generated from a single source (`course_data.py` + `data_domainN.py`) so the
slides, Lesson Plan, Learner Guide and labs stay 100% aligned:

```bash
bash .claude/skills/non-wsq-courseware-build/build/build_courseware.sh
```

---

*© 2026 Tertiary Infotech Academy Pte Ltd (UEN 201200696W). Course code C978.*
