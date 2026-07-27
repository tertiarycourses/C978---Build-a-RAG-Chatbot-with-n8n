"""
Domain 2 — Building a RAG Chatbot with n8n. Labs 4-8.

This is where the Summit Gear chatbot is actually built. Lab 4 stands up the
chatbot skeleton (Chat Trigger + AI Agent + chat model). Lab 5 ingests the
Summit Gear documents into a vector store. Lab 6 connects that knowledge base to
the agent as a tool and adds chat memory. Lab 7 tests and tunes answer accuracy.
Lab 8 deploys and embeds the finished chatbot on a web page. Each lab follows the
design spec written in Lab 3 and builds directly on the previous one.
"""

PROJECT_NOTE = (
 "BUILDING BLOCK — this lab adds directly to your Summit Gear RAG chatbot, the connected project "
 "you assemble across all 8 labs."
)

DOMAIN2 = [
 dict(
 num=4, topic=2,
 title="Build the Chatbot Skeleton — Chat Trigger, AI Agent and Chat Model",
 objective="Create the core chatbot workflow: a Chat Trigger feeding an AI Agent connected to an OpenAI chat model, and talk to it in n8n's chat window.",
 desc="You now build the skeleton every RAG chatbot starts from. A Chat Trigger receives the user's "
 "message, an AI Agent decides how to answer, and a chat model writes the reply. At this stage the "
 "bot has no knowledge base yet, so it answers from the model's general training — a deliberate "
 "baseline you will improve in the next labs. You paste in your Lab 3 system prompt so the personality "
 "is right from the start. " + PROJECT_NOTE,
 build="A working conversational chatbot in n8n (Chat Trigger → AI Agent → chat model) that you can talk to, but which does not yet use your documents.",
 services="When chat message received (Chat Trigger), AI Agent, OpenAI Chat Model, n8n chat window",
 steps=[
 ("Create a new workflow — this one IS the chatbot, so name it clearly.", "Summit Gear RAG Chatbot"),
 ("Add the 'When chat message received' node (search 'Chat Trigger'). This gives you a built-in chat window to test in and will later provide the public chat URL.", ""),
 ("Add an 'AI Agent' node connected to the Chat Trigger's output. Leave the agent type as the default (Tools Agent).", ""),
 ("On the AI Agent, open the 'Chat Model' sub-connection and add an 'OpenAI Chat Model'. Reuse your OpenAI credential from Lab 2 and choose a model such as 'gpt-4o-mini'.", ""),
 ("In the AI Agent's options, set the System Message to the grounded system prompt you wrote in Lab 3. It is fine that there is no knowledge base yet — you are setting the behaviour.",
  "You are the Summit Gear support assistant. Answer only using the provided Summit Gear documents. If the answer is not in them, say you don't know and suggest contacting support. Be concise and friendly."),
 ("Open the chat window (the chat icon on the Chat Trigger) and ask a general question to confirm the pipe works end to end.",
  "Hi, what can you help me with?"),
 ("Now ask a Summit Gear specific question and note the answer. Because there is no knowledge base yet, the bot should either be vague or admit it doesn't know — exactly the gap Lab 5 and Lab 6 close.",
  "How long is the Summit Gear returns window?"),
 ("Save the workflow. You now have a talking chatbot; next you give it something true to talk about.", ""),
 ],
 test="You can hold a short conversation with the chatbot in n8n's chat window, and when asked a Summit Gear specific question it responds without inventing a confident policy answer — confirming it has no knowledge base yet.",
 ),
 dict(
 num=5, topic=2,
 title="Ingest Your Documents into a Vector Store",
 objective="Build a separate ingestion workflow that loads the Summit Gear documents, splits them into chunks, embeds them and inserts them into a vector store.",
 desc="A chatbot can only retrieve what you have stored. In this lab you build the ingestion workflow "
 "from your Lab 3 design: a trigger loads the Summit Gear documents, a Recursive Character Text "
 "Splitter chunks them at your chosen size and overlap, the Embeddings OpenAI node turns each chunk "
 "into a vector, and the Simple Vector Store stores them under a named key. Run it once and your "
 "knowledge base exists. " + PROJECT_NOTE,
 build="A populated Simple Vector Store containing the chunked, embedded Summit Gear knowledge base, ready for the chatbot to query.",
 services="Manual Trigger, Default Data Loader, Recursive Character Text Splitter, Embeddings OpenAI, Simple Vector Store (Insert Documents)",
 steps=[
 ("In a new workflow (or a second area of your chatbot workflow), add a Manual Trigger — you will run ingestion on demand whenever the documents change.", "Summit Gear – Document Ingestion"),
 ("Add a 'Simple Vector Store' node set to Operation = 'Insert Documents'. Give the memory/store a clear key so the chatbot can point at the same store.", "summit_gear_kb"),
 ("Connect a 'Default Data Loader' to the vector store's Document input. Point it at the Summit Gear documents — paste the text, or load the supplied files (the trainer will show the method for your setup).", ""),
 ("Inside the Default Data Loader, attach a 'Recursive Character Text Splitter' and set it to your Lab 3 plan: chunk size ~1000, overlap ~100.",
  "chunk size 1000 · overlap 100"),
 ("Connect your 'Embeddings OpenAI' model (text-embedding-3-small) to the vector store's Embedding input — the same model you will use when retrieving.", ""),
 ("Run the ingestion workflow. Watch the nodes go green and open the Simple Vector Store output to confirm how many chunks were inserted.", ""),
 ("Check the chunk count is sensible for the document length — too few means the chunks are too big; dozens for a small pack is normal. Note the number for Lab 7.", ""),
 ("Keep this ingestion workflow — you will re-run it in Lab 7 after you tune the chunk size, and again whenever the Summit Gear documents are updated.", ""),
 ],
 test="Running the ingestion workflow completes with all nodes green and the Simple Vector Store reports a sensible number of inserted chunks from the Summit Gear documents.",
 ),
 dict(
 num=6, topic=2,
 title="Connect the AI Agent to Your Knowledge Base with Chat Memory",
 objective="Give the AI Agent a vector-store retrieval tool and a Simple Memory node so it answers from the Summit Gear documents and remembers the conversation.",
 desc="This is the lab that turns your skeleton into a real RAG chatbot. You add the Simple Vector Store "
 "to the AI Agent as a retrieval TOOL (pointed at the same 'summit_gear_kb' key you filled in Lab 5), "
 "wire the same embeddings model to it, and add a Simple Memory node so follow-up questions keep "
 "context. Now the same Summit Gear question you asked in Lab 4 is answered correctly, straight from "
 "your documents. " + PROJECT_NOTE,
 build="A grounded RAG chatbot: the AI Agent retrieves from the Summit Gear vector store and holds a multi-turn conversation with memory.",
 services="AI Agent (Tool), Simple Vector Store (Retrieve as Tool), Embeddings OpenAI, Simple Memory (window buffer)",
 steps=[
 ("Open your 'Summit Gear RAG Chatbot' workflow from Lab 4. You will add two things to the AI Agent: a knowledge tool and memory.", ""),
 ("On the AI Agent, open the 'Tool' sub-connection and add a 'Simple Vector Store' set to Operation = 'Retrieve Documents (As Tool for AI Agent)'. Point it at the same store key from Lab 5.", "summit_gear_kb"),
 ("Give the tool a clear name and description so the agent knows when to use it — this description is how the agent decides to search your knowledge base.",
  "summit_gear_docs — Search Summit Gear's product manual, shipping and returns policy and FAQ to answer customer questions."),
 ("Connect your 'Embeddings OpenAI' model (text-embedding-3-small — the SAME model used in ingestion) to the retrieval tool's Embedding input. Using a different model here would break retrieval.", ""),
 ("Set how many chunks to retrieve to your Lab 3 Top-K value.", "Top-K = 4"),
 ("On the AI Agent, open the 'Memory' sub-connection and add a 'Simple Memory' (window buffer) node so the bot remembers the last several turns.", ""),
 ("Open the chat window and ask the same Summit Gear question you asked in Lab 4 — it should now answer correctly from the documents.",
  "How long is the Summit Gear returns window?"),
 ("Ask a follow-up that only makes sense with memory, to prove context is kept, then check the AI Agent execution to see the retrieved chunks it used.",
  "And what if the item is faulty?"),
 ],
 test="The chatbot answers a Summit Gear question correctly from the ingested documents, handles a follow-up question that relies on the previous turn, and the AI Agent's execution shows the retrieved chunks it used.",
 ),
 dict(
 num=7, topic=2,
 title="Test and Improve Answer Accuracy",
 objective="Evaluate the chatbot against your test questions, then improve accuracy and reduce hallucination by tuning chunking, Top-K and the system prompt.",
 desc="A first grounded answer is rarely the best one. In this lab you run the five test questions from "
 "your Lab 3 spec, score each answer, and then make targeted improvements: adjust chunk size and "
 "overlap and re-ingest, change Top-K, and sharpen the system prompt so the bot cites what it used and "
 "cleanly says 'I don't know' for the unanswerable question. You re-test and keep the version that "
 "answers best. " + PROJECT_NOTE,
 build="A tested, tuned chatbot plus a short before/after evaluation showing improved, better-grounded answers.",
 services="Test question set, chunk-size/overlap tuning + re-ingest, Top-K tuning, system-prompt refinement, hallucination check",
 steps=[
 ("Run all five Lab 3 test questions through the chat window and record each answer and whether it was correct, grounded and concise. This is your baseline.", ""),
 ("Confirm the honesty case: ask the question whose answer is NOT in the documents. A good bot says it doesn't know. If it invents an answer, that is a hallucination to fix.",
  "Do you sell mountain bikes?"),
 ("If answers miss detail, improve retrieval first: open the Lab 5 ingestion workflow, reduce chunk size (e.g. to ~700) or add overlap, and RE-RUN ingestion so the store is rebuilt.", "chunk size 700 · overlap 120"),
 ("If answers lack context, raise Top-K on the retrieval tool from 4 to 5 or 6; if answers ramble or drift off-source, lower it. Change one setting at a time.", "Top-K = 5"),
 ("Sharpen the system prompt to cut hallucination: require the bot to answer only from retrieved context and to name the source document when it can.",
  "Answer only from the retrieved Summit Gear context. If it is not there, say 'I don't have that in my documents' and suggest contacting support. When you can, mention which document the answer came from."),
 ("Re-run the same five test questions and compare against your baseline. Note which change helped.", ""),
 ("Keep the best-performing combination of chunk size, overlap, Top-K and prompt. Record the final settings in your Lab 3 spec so the build is reproducible.", ""),
 ("Confirm the honesty case again: the unanswerable question should now get a clean 'I don't know' rather than an invented answer.",
  "Do you sell mountain bikes?"),
 ],
 test="After tuning, your five test questions get correct, grounded, concise answers, the unanswerable question gets a clean 'I don't know', and you have recorded the final chunking, Top-K and prompt settings.",
 ),
 dict(
 num=8, topic=2,
 title="Deploy and Embed Your RAG Chatbot on a Website",
 objective="Activate the chatbot, obtain its hosted chat URL, and embed the n8n chat widget on a simple web page so visitors can use it.",
 desc="Your chatbot only helps customers if they can reach it. In this final lab you make the Chat "
 "Trigger publicly available, copy its hosted chat URL and embed code, and drop the n8n chat widget "
 "onto a simple HTML page. You test the whole thing from the page as a visitor would, then discuss "
 "what going to production really needs — a persistent vector store, scheduled re-ingestion, access "
 "control and monitoring. " + PROJECT_NOTE,
 build="A live, embeddable Summit Gear RAG chatbot working from a web page, plus a short production checklist.",
 services="Chat Trigger (Hosted Chat / public URL), workflow activation, @n8n/chat embed widget, a simple HTML page",
 steps=[
 ("Open your 'Summit Gear RAG Chatbot' workflow. On the 'When chat message received' node, set the chat mode so it is publicly available (Hosted Chat / 'Make chat publicly available').", ""),
 ("Activate the workflow using the Active toggle at the top right — a chatbot must be active to answer requests from outside the editor.", ""),
 ("Copy the hosted chat URL from the Chat Trigger and open it in a new browser tab. Ask a Summit Gear question to confirm the public chat works.",
  "What is your returns policy?"),
 ("Copy the embed snippet the Chat Trigger provides (the @n8n/chat widget code) — it contains your public chat webhook URL.", "<YOUR CHAT URL>"),
 ("Create a minimal web page and paste the embed snippet before the closing body tag, so the chat bubble appears on the page.",
  "<!doctype html><html><body><h1>Summit Gear Support</h1><!-- paste the n8n chat embed snippet here --></body></html>"),
 ("Open the page in your browser, click the chat bubble, and ask a couple of your test questions as a real visitor would.",
  "How do I waterproof my tent?"),
 ("Confirm the answers on the embedded widget match what you got inside n8n — same knowledge, now on a website.", ""),
 ("Discuss and note the production checklist: swap the in-memory Simple Vector Store for a persistent store (Supabase/Qdrant/Pinecone), schedule re-ingestion so answers stay current, and add access control, rate limiting and logging before real customers use it.", ""),
 ],
 test="Your activated chatbot answers correctly from its public hosted chat URL AND from the chat widget embedded on your web page, and you have written a short production checklist for taking it live.",
 ),
]
