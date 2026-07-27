# Tools — Build a RAG Chatbot with n8n (C978)

**Course Code:** C978  |  **Version v1.0 · 27 July 2026**

Everything in this course runs in the browser. You build the chatbot on the n8n
canvas and use OpenAI for the chat model and the embeddings. There is nothing to
install locally.

## Accounts and access

- An **n8n** account — a free **n8n Cloud** trial (sign up at n8n.io) or a **self-hosted** n8n instance (URL from the trainer).
- An **OpenAI API key** with a small amount of credit — used for both the chat model and the embeddings.
- A current **Chrome** or **Edge** browser.

## n8n nodes used

| Node | Used for |
|---|---|
| **When chat message received** (Chat Trigger) | Starts the chatbot and provides the built-in chat window and public chat URL |
| **AI Agent** | Orchestrates the chat model, the knowledge tool and memory to answer |
| **OpenAI Chat Model** | The LLM (e.g. gpt-4o-mini) that writes each answer |
| **Embeddings OpenAI** | Turns text and questions into vectors (text-embedding-3-small) |
| **Default Data Loader** | Loads your documents for ingestion |
| **Recursive Character Text Splitter** | Splits documents into overlapping chunks |
| **Simple Vector Store** | Stores embeddings and retrieves the closest chunks (Insert & Retrieve) |
| **Simple Memory** | Remembers earlier turns so follow-up questions work |
| **@n8n/chat embed widget** | Puts the chatbot on a website |

## Sample data

A **Summit Gear** knowledge pack — a product manual, a shipping and returns policy
and an FAQ — is supplied so that every learner can complete every lab. You may use
your own non-confidential documents instead.

## Safety

- Keep your **OpenAI API key private** — never paste it into a chat message, a document you ingest, or a public web page. Use placeholders such as `<YOUR OPENAI KEY>`.
- Ingest only documents you are **authorised** to use; never load confidential customer data into the class exercise.
- Before going live, add access control, rate limiting and logging, and move to a persistent vector store.
