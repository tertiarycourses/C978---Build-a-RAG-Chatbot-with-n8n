<div align="center">

# Build a RAG Chatbot with n8n

[![Course](https://img.shields.io/badge/Course-C978-1f6feb?style=for-the-badge)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)
[![Duration](https://img.shields.io/badge/Duration-1_day_7_5_instructional_hours-5E5E5E?style=for-the-badge)](#course-toolkit)
[![Labs](https://img.shields.io/badge/Labs-8-34d399?style=for-the-badge)](labs/README.md)
[![License](https://img.shields.io/badge/License-Educational-fbbf24?style=for-the-badge)](#license)

**A connected, hands-on course in Build a RAG Chatbot with n8n — progress through 8 practical labs from Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas to Deploy and Embed Your RAG Chatbot on a Website.**

[📘 Course Page](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html) · [🧪 Hands-On Labs](labs/README.md) · [📖 Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>) · [🐛 Report Bug](https://github.com/tertiarycourses/C978---Build-a-RAG-Chatbot-with-n8n/issues) · [💡 Request Feature](https://github.com/tertiarycourses/C978---Build-a-RAG-Chatbot-with-n8n/issues)

</div>

> [!NOTE]
> **These are the official hands-on lab materials for the commercial course:**
> ### 🎓 Build a RAG Chatbot with n8n
> **Course Code:** `C978` · by Tertiary Courses / Tertiary Infotech<br>
> **Duration:** 1 day · 7.5 instructional hours<br>
> **Course page:** https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html

---

## Lab Activities

The 8 labs form one connected practical journey. Complete them in order so each verified output can support the activities that follow.

| # | Activity | Outcome |
|---:|----------|---------|
| **1** | [Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas](labs/lab-01-set-up-n8n-and-get-oriented-with-workflows-nodes-and-the-can.md) | Access n8n, understand the canvas, and build and run a first simple workflow so nodes, connections and executions make sense. |
| **2** | [Make Embeddings and Retrieval Concrete — A Mini Vector-Store Test](labs/lab-02-make-embeddings-and-retrieval-concrete-a-mini-vector-store-t.md) | Create an OpenAI credential, generate an embedding, and store and query a few text snippets so embeddings, vector stores and similarity retrieval stop being abstract. |
| **3** | [Design Your RAG Chatbot — Knowledge Sources, Chunking and the System Prompt](labs/lab-03-design-your-rag-chatbot-knowledge-sources-chunking-and-the-s.md) | Plan the Summit Gear chatbot on paper: choose the knowledge sources, decide a chunking strategy, and write a grounded system prompt you will implement in Topic 2. |
| **4** | [Build the Chatbot Skeleton — Chat Trigger, AI Agent and Chat Model](labs/lab-04-build-the-chatbot-skeleton-chat-trigger-ai-agent-and-chat-mo.md) | Create the core chatbot workflow: a Chat Trigger feeding an AI Agent connected to an OpenAI chat model, and talk to it in n8n's chat window. |
| **5** | [Ingest Your Documents into a Vector Store](labs/lab-05-ingest-your-documents-into-a-vector-store.md) | Build a separate ingestion workflow that loads the Summit Gear documents, splits them into chunks, embeds them and inserts them into a vector store. |
| **6** | [Connect the AI Agent to Your Knowledge Base with Chat Memory](labs/lab-06-connect-the-ai-agent-to-your-knowledge-base-with-chat-memory.md) | Give the AI Agent a vector-store retrieval tool and a Simple Memory node so it answers from the Summit Gear documents and remembers the conversation. |
| **7** | [Test and Improve Answer Accuracy](labs/lab-07-test-and-improve-answer-accuracy.md) | Evaluate the chatbot against your test questions, then improve accuracy and reduce hallucination by tuning chunking, Top-K and the system prompt. |
| **8** | [Deploy and Embed Your RAG Chatbot on a Website](labs/lab-08-deploy-and-embed-your-rag-chatbot-on-a-website.md) | Activate the chatbot, obtain its hosted chat URL, and embed the n8n chat widget on a simple web page so visitors can use it. |

---

## About

This repository contains the complete lab and courseware package for **Build a RAG Chatbot with n8n** (**C978**) by Tertiary Courses / Tertiary Infotech. The practical activities build progressively from **Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas** to **Deploy and Embed Your RAG Chatbot on a Website**, with explicit checks that help learners verify each result before moving on.

### What you'll learn

- Complete **8 connected hands-on activities** and carry their outputs through one coherent learning journey.
- Practise with **n8n** and the supporting resources supplied in the repository.
- Begin with **Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas** and finish with **Deploy and Embed Your RAG Chatbot on a Website**.
- Apply safe data handling, evidence checks and named human review before using AI-generated or automated outputs.

> 📖 **Full walkthrough:** see the [Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>) for the complete course narrative, and [labs/README.md](labs/README.md) for the lab index. Slides, the Learner Guide and the Lesson Plan are in [courseware/](courseware/).

---

## Course Toolkit

| Category | Details |
|----------|---------|
| **Duration** | 1 day · 7.5 instructional hours |
| **Delivery** | Instructor-led, hands-on practical labs |
| **Core tools** | n8n |
| **Practical work** | 8 connected labs with verification steps |
| **Courseware** | PowerPoint and PDF slides, Word and PDF guides, Markdown lab instructions |

---

## Learning Journey

```text
START
  Lab 1    Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas
     │
     ▼
  Connected Practical Labs
  Labs 1–8
     │
     ▼
FINISH
  Lab 8   Deploy and Embed Your RAG Chatbot on a Website
```

---

## Project Structure

```text
C978---Build-a-RAG-Chatbot-with-n8n/
├── README.md
├── LG-Build a RAG Chatbot with n8n (C978).md
│
├── labs/
│   ├── README.md                 # Start here: complete lab index
│   └── lab-*.md                    # 8 connected practical activities
│
└── courseware/
    ├── *.pptx / *.pdf             # Trainer and learner slides
    ├── LG-*.docx / LG-*.pdf       # Learner Guide
    └── LP-*.docx / LP-*.pdf       # Lesson Plan
```

---

## Getting Started

### Prerequisites

- The accounts and software required for **n8n**. Follow the setup and access notes in each lab.
- Review [`labs/tools.md`](labs/tools.md) before class for environment, account and safe-use requirements.
- A modern web browser and Git for cloning the materials.
- Synthetic or authorised data only. Do not place secrets, personal data or confidential material into an unapproved service.
- A named human reviewer for facts, calculations, decisions and any externally released output.

### 1. Clone the repository

```bash
git clone https://github.com/tertiarycourses/C978---Build-a-RAG-Chatbot-with-n8n.git
cd C978---Build-a-RAG-Chatbot-with-n8n
```

### 2. Open the lab index

Start with [labs/README.md](labs/README.md), then complete Labs 1–8 in order. Each lab provides the activity context, practical steps and a way to verify the result.

### 3. Keep your connected outputs

Store each lab output in the suggested working folder and retain the evidence or review notes requested by the lab. Later activities depend on these approved outputs.

---

## Contributing

Contributions, corrections and improvements are welcome:

1. **Fork** the repository.
2. Create a feature branch: `git checkout -b feature/my-improvement`.
3. Commit your changes: `git commit -m "Add my improvement"`.
4. Push the branch: `git push origin feature/my-improvement`.
5. Open a **Pull Request**.

Found a bug or have an idea? Open an [issue](https://github.com/tertiarycourses/C978---Build-a-RAG-Chatbot-with-n8n/issues).

---

## License

This material is provided for **educational use** as part of the commercial course **Build a RAG Chatbot with n8n (C978)**. © Tertiary Infotech Pte. Ltd. All rights reserved.

---

## Developed By

**Tertiary Infotech Pte. Ltd.** — [Tertiary Courses](https://www.tertiarycourses.com.sg)<br>
Course: [Build a RAG Chatbot with n8n (C978)](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html)

## Acknowledgements

- The teams behind n8n.
- Course trainers and learners of C978.

---

<div align="center">

⭐ **If these materials helped you learn Build a RAG Chatbot with n8n, star the repository!**

Powered by [Tertiary Infotech Academy Pte Ltd](https://www.tertiaryinfotech.com/)

[📘 Course Page](https://www.tertiarycourses.com.sg/build-rag-chatbot-with-n8n.html) · [🧪 Hands-On Labs](labs/README.md) · [📖 Learner Guide](<LG-Build a RAG Chatbot with n8n (C978).md>)

</div>
