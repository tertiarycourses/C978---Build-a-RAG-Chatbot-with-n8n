"""
Domain 1 — Understanding RAG Chatbots. Labs 1-3.

THE CONNECTED PROJECT STARTS HERE, IN LAB 1.

Every lab in this course adds one piece to a single, growing RAG chatbot for a
fictional outdoor-gear retailer, Summit Gear. Lab 1 sets up n8n and gets you
oriented; Labs 2-3 make embeddings and retrieval concrete and let you design the
chatbot you will build in Topic 2. A Summit Gear knowledge pack (product manual,
shipping and returns policy, and FAQ) is supplied; use your own non-confidential
documents instead wherever you prefer.
"""

SCENARIO = (
 "Summit Gear is a small online retailer of outdoor and camping equipment. Its support "
 "inbox is full of the same questions — warranty terms, how to waterproof a tent, delivery "
 "times, the returns window — and the answers already exist in the product manual, the "
 "shipping and returns policy and the FAQ. You are asked to build a chatbot that answers "
 "customer questions directly from those documents, so the answers are always correct and "
 "up to date. Across this course you build that chatbot in n8n. Use this scenario only if you "
 "cannot use a real, non-confidential knowledge base from your own workplace; your own "
 "documents are always welcome."
)

PROJECT_NOTE = (
 "BUILDING BLOCK — what you set up in this lab becomes part of your Summit Gear RAG chatbot, "
 "the connected project you assemble across all 8 labs."
)

DOMAIN1 = [
 dict(
 num=1, topic=1,
 title="Set Up n8n and Get Oriented with Workflows, Nodes and the Canvas",
 objective="Access n8n, understand the canvas, and build and run a first simple workflow so nodes, connections and executions make sense.",
 desc="This lab gets your tool working before any AI is involved. You sign in to n8n, open a new "
 "workflow, add a couple of nodes on the canvas, connect them, run the workflow and read the "
 "data that flows between the nodes. By the end you can confidently add, connect, execute and "
 "inspect nodes — the skill every later lab depends on. " + PROJECT_NOTE,
 build="A working n8n instance and one simple, successfully executed two-node workflow you understand end to end.",
 services="n8n Cloud or self-hosted n8n, canvas, Manual Trigger, Edit Fields (Set) node, executions panel",
 steps=[
 ("Open your n8n instance in Chrome or Edge and sign in. If you are using n8n Cloud, sign up for the free trial at n8n.io first; if self-hosted, use the URL the trainer gives you.", ""),
 ("Create a new workflow (Workflows → Add workflow / the '+' button). Give it a name so you can find it again.", "Summit Gear – Lab 1 warm-up"),
 ("On the canvas, add a trigger: click the '+' and search for 'Manual Trigger' (\"When clicking Test workflow\"). This lets you run the workflow on demand.", ""),
 ("Add a second node: click the '+' on the trigger's output and search for 'Edit Fields (Set)'. This node just outputs some data so you can see data flow.", ""),
 ("In the Edit Fields node, add a field named 'company' with the value below, then close the node. Notice the wire now connecting the two nodes.", "Summit Gear"),
 ("Click 'Test workflow' (bottom of the canvas). Both nodes turn green when they succeed.", ""),
 ("Open the Edit Fields node and look at its OUTPUT / INPUT panels: this is the execution data that passes from node to node. Every problem you debug later, you debug here.", ""),
 ("Save the workflow. Take one minute to note the three things you just used: a trigger starts a workflow, nodes do the work, and executions show the data — you will use all three in every lab.", ""),
 ],
 test="Your two-node workflow runs with both nodes green, and you can open the Edit Fields node and see the 'company' = 'Summit Gear' value in its output panel.",
 ),
 dict(
 num=2, topic=1,
 title="Make Embeddings and Retrieval Concrete — A Mini Vector-Store Test",
 objective="Create an OpenAI credential, generate an embedding, and store and query a few text snippets so embeddings, vector stores and similarity retrieval stop being abstract.",
 desc="RAG rests on three ideas: embeddings turn text into vectors, a vector store holds those vectors, "
 "and retrieval finds the closest ones to a question. In this lab you make all three real. You add "
 "your OpenAI credential, embed a sentence and look at the vector, then load a handful of Summit Gear "
 "snippets into an in-memory Simple Vector Store and query it to watch the most relevant snippet come "
 "back — the exact mechanism your chatbot will use. " + PROJECT_NOTE,
 build="An OpenAI credential saved in n8n and a mini insert-then-retrieve test that returns the most relevant snippet for a question.",
 services="OpenAI credential, Embeddings OpenAI, Simple Vector Store (Insert & Retrieve modes), Default Data Loader",
 steps=[
 ("Create a new workflow named as below — this is a throwaway experiment, not the chatbot itself.", "Summit Gear – Lab 2 embeddings test"),
 ("Add an 'Embeddings OpenAI' node. When it asks for a credential, choose 'Create new', paste your OpenAI API key, and save it. This one credential is reused by every later lab.", "<YOUR OPENAI KEY>"),
 ("Set the embedding model to 'text-embedding-3-small'. Run just this node on a sample text and open its output — you will see a long list of numbers. That list IS the embedding (the vector).", "How long is the Summit Gear returns window?"),
 ("Now build a tiny store. Add a Manual Trigger, then a 'Simple Vector Store' node set to Operation = 'Insert Documents'.", ""),
 ("Feed the Simple Vector Store a Default Data Loader with a few short Summit Gear facts (one per line), and connect the same Embeddings OpenAI model to it. Insert the snippets.",
  "Returns are accepted within 30 days of delivery. | Tents carry a 2-year warranty. | Standard delivery in Singapore takes 2-3 working days."),
 ("Add a second flow: a 'Simple Vector Store' node set to Operation = 'Get Many' (retrieve), with the same embeddings model, and give it a question as the query.",
  "How many days do I have to return something?"),
 ("Run the retrieve node and read the result: the returns-window snippet should come back first, with the highest similarity score — even though your question used different words.", ""),
 ("Write one sentence in your notes explaining, in your own words, why the right snippet was found even though the wording differed. This is retrieval, and it is the heart of RAG.", ""),
 ],
 test="Embedding a sentence returns a vector of numbers, and querying your mini Simple Vector Store returns the most relevant Summit Gear snippet first for a question worded differently from the stored text.",
 ),
 dict(
 num=3, topic=1,
 title="Design Your RAG Chatbot — Knowledge Sources, Chunking and the System Prompt",
 objective="Plan the Summit Gear chatbot on paper: choose the knowledge sources, decide a chunking strategy, and write a grounded system prompt you will implement in Topic 2.",
 desc="A good RAG chatbot is designed before it is built. In this lab you make the three design decisions "
 "that determine answer quality: which documents form the knowledge base, how they will be chunked, and "
 "what the system prompt tells the agent to do (and not do). You capture these as a one-page design spec "
 "that you will follow node-for-node when you build the chatbot in Topic 2. " + PROJECT_NOTE,
 build="A one-page RAG design spec: knowledge sources, a chunking plan (size and overlap), and a grounded system prompt.",
 services="Design worksheet, Summit Gear knowledge pack, chunking strategy, system-prompt writing",
 steps=[
 ("Open the supplied Summit Gear knowledge pack and list your knowledge sources. Note roughly how long each document is — this guides your chunk size.",
  "Product manual · Shipping & Returns policy · FAQ"),
 ("Decide your chunking plan. For mixed policy/FAQ text a good starting point is a chunk size of about 1000 characters with 100 characters of overlap. Write down your chosen size and overlap and one sentence on why.",
  "chunk size ~1000 chars · overlap ~100 chars"),
 ("Decide how many chunks to retrieve per question (Top-K). Start with 4 — enough context without drowning the model. Note it.",
  "Top-K = 4"),
 ("Draft the system prompt. It must tell the agent to answer ONLY from the retrieved Summit Gear context and to say it doesn't know when the answer isn't there. Use the starter below and adapt it.",
  "You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly."),
 ("Add two guardrail lines to your prompt: never invent prices, dates or policy details, and keep answers to a few sentences.", ""),
 ("Write 5 test questions you will use later to check the bot — mix easy ones (returns window) with a harder one whose answer is NOT in the documents, so you can confirm the bot admits it doesn't know.", ""),
 ("Assemble the one-page spec: Sources, Chunking (size/overlap), Top-K, System prompt, Test questions. This page is your build plan for Topic 2.", ""),
 ("Sanity-check the spec against the design rule: could someone else build the same chatbot from this page alone? If not, add the missing detail.", ""),
 ],
 test="You have a one-page design spec listing the three Summit Gear sources, a chosen chunk size and overlap, a Top-K value, a grounded system prompt with a 'say you don't know' guardrail, and five test questions including one deliberately unanswerable from the documents.",
 ),
]
