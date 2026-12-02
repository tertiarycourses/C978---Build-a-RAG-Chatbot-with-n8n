#!/usr/bin/env python3
"""Test the lab workflows on the local n8n Docker install (container 'n8n').

1. Static check: every node type + typeVersion exists in the running n8n's node catalogue,
   every top-level parameter is a real parameter of that node, and every AI Agent has a
   system message.
2. Run check: a copy of each runnable workflow is imported with the Form/Chat triggers
   swapped for a Manual Trigger (PDFs read from the container, test chat messages), the
   local OpenAI credential attached, and executed with `n8n execute`. Webhook triggers are
   replaced in place (same name) by test request bodies; Respond to Webhook and Gmail nodes
   are disabled (they pass items on), and the Labs 5-6 test questions are chained after
   ingestion so one run loads the store and scores HIT/MISS on the README's questions.
   Pinecone (Lab 9) and Cohere need keys the local install does not have: Lab 9 is only
   checked statically, and the reranker is switched off elsewhere.

Usage: python3 test_n8n_workflows.py [--cred "OpenAI account"] [lab numbers...]"""
import argparse, copy, csv, json, os, subprocess, sys, tempfile, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_n8n_workflows import BUILDERS, folder        # noqa: E402
from data_domain2 import WORKFLOW_FILES                  # noqa: E402
from data_domain1 import EDGE_PROMPTS                    # noqa: E402

CT = "n8n"
LC = "@n8n/n8n-nodes-langchain."
PDF_DIR = os.path.join(os.path.dirname(HERE), "labs", "quorvia-po-dataset", "pdf")
CHATS = {
    1: ["Who must approve a S$12,000 purchase?", "My name is Wei Ling. What is S$12,345.67 plus 9% GST?",
        "What is my name, and what is today's date?", "Who approved PO-2026-00047?"],
    3: ["Who approved PO-2026-00047, and why did it need that level?", "And what is its total including GST?",
        "How many days of annual leave do I get?", "Who requested PO-2026-00091?"],
}
APPROVER = "quorvia.approver@example.com"
BODIES = {
    2: [{"message": e["prompt"], "sessionId": "c978-test-edge"} for e in EDGE_PROMPTS
        if e["id"] in ("E01", "E02", "E04", "E06", "E09")],
    4: [{"type": "chat", "message": m, "sessionId": "c978-test", "approverEmail": APPROVER} for m in
        ["Who approved PO-2026-00047?", "What is the total of PO-2026-00058 including GST?",
         "How many days of annual leave do I get?"]],
    7: [{"type": "chat", "message": m, "sessionId": "c978-test", "approverEmail": APPROVER} for m in
        ["Who approved PO-2026-00047?", "What is the total of PO-2026-00058 including GST?"]],
    8: [{"type": "chat", "message": m, "sessionId": f"c978-test-{i}", "approverEmail": APPROVER} for i, m in enumerate(
        ["Who is the supplier of PO-2026-00058 and when is delivery due?",
         "Draft an email to the supplier of PO-2026-00058 asking them to confirm the delivery date."])],
}
EVAL_AFTER = {5: "Store B: semantic chunks", 6: "Simple Vector Store (insert)"}   # ingestion's last node
EVAL_QS = {5: ["Q01", "Q02", "Q04", "Q08", "Q09", "Q11"], 6: ["Q08", "Q09", "Q11", "Q01"]}
SEARCHES = {5: ["Search store A (top 4)", "Search store B (top 4)"],
            6: ["Top 4: vector search only", "Top 4: vector search + Cohere rerank"]}
EVAL = {r["id"]: r for r in csv.DictReader(open(os.path.join(os.path.dirname(PDF_DIR), "eval_questions.csv"), encoding="utf-8"))}
RUNNABLE = [1, 2, 3, 4, 5, 6, 7, 8]


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def catalogue():
    tmp = os.path.join(tempfile.gettempdir(), "c978_nodes.json")
    sh(["docker", "cp", f"{CT}:/home/node/.cache/n8n/public/types/nodes.json", tmp])
    cat = {}
    for n in json.load(open(tmp)):
        vs = n["version"] if isinstance(n["version"], list) else [n["version"]]
        for v in vs:
            cat[(n["name"], v)] = {p["name"] for p in n.get("properties", [])}
    return cat


def static_check(wf, cat):
    errs = []
    for n in wf["nodes"]:
        key = (n["type"], n["typeVersion"])
        if key not in cat:
            errs.append(f"{n['name']}: {n['type']} v{n['typeVersion']} not in this n8n")
            continue
        bad = set(n["parameters"]) - cat[key]
        if bad and n["type"] != "n8n-nodes-base.stickyNote":
            errs.append(f"{n['name']}: unknown parameters {sorted(bad)}")
        if n["type"] in (LC + "agent", LC + "agentTool") and not n["parameters"].get("options", {}).get("systemMessage"):
            errs.append(f"{n['name']}: AI Agent without a system message")
    names = {n["name"] for n in wf["nodes"]}
    for src, kinds in wf["connections"].items():
        for kind, outs in kinds.items():
            for out in outs:
                for c in out:
                    if src not in names or c["node"] not in names:
                        errs.append(f"broken connection {src} -> {c['node']}")
    return errs


GEMINI_EMBED = "models/gemini-embedding-001"


def to_gemini(w, cred):
    """Swap every OpenAI piece for Google Gemini (same LangChain interfaces) when no valid OpenAI key is available."""
    for n in w["nodes"]:
        if n["type"] == LC + "lmChatOpenAi":
            n.update(type=LC + "lmChatGoogleGemini", typeVersion=1,
                     parameters=dict(modelName="models/gemini-2.5-flash", options=dict(temperature=0.2)),
                     credentials={"googlePalmApi": cred})
        elif n["type"] == LC + "embeddingsOpenAi":
            n.update(type=LC + "embeddingsGoogleGemini", typeVersion=1, parameters=dict(modelName=GEMINI_EMBED),
                     credentials={"googlePalmApi": cred})
        elif n["parameters"].get("nodeCredentialType") == "openAiApi":
            n["parameters"].update(
                url=f"https://generativelanguage.googleapis.com/v1beta/{GEMINI_EMBED}:batchEmbedContents",
                nodeCredentialType="googlePalmApi",
                jsonBody="={{ JSON.stringify({ requests: $json.sentences.map(t => ({ model: '" + GEMINI_EMBED
                         + "', content: { parts: [{ text: t }] } })) }) }}")
            n["credentials"] = {"googlePalmApi": cred}
        elif n["type"] == "n8n-nodes-base.code" and "item.json.data.map(d => d.embedding)" in n["parameters"].get("jsCode", ""):
            n["parameters"]["jsCode"] = n["parameters"]["jsCode"].replace(
                "item.json.data.map(d => d.embedding)", "item.json.embeddings.map(e => e.values)")
    return w


def to_ollama(w, cred):
    """Swap every OpenAI piece for local Ollama models (qwen2.5:3b chat, nomic-embed-text embeddings).
    Ollama's /v1/embeddings speaks the OpenAI format, so the semantic-chunking Code runs unchanged."""
    for n in w["nodes"]:
        if n["type"] == LC + "lmChatOpenAi":
            n.update(type=LC + "lmChatOllama", typeVersion=1,
                     parameters=dict(model=os.environ.get("OLLAMA_CHAT_MODEL", "qwen2.5:3b"), options=dict(temperature=0.1)),
                     credentials={"ollamaApi": cred})
        elif n["type"] == LC + "embeddingsOpenAi":
            n.update(type=LC + "embeddingsOllama", typeVersion=1, parameters=dict(model="nomic-embed-text"),
                     credentials={"ollamaApi": cred})
        elif n["parameters"].get("nodeCredentialType") == "openAiApi":
            n["parameters"].update(url="http://c978-ollama:11434/v1/embeddings", authentication="none",
                                   jsonBody=n["parameters"]["jsonBody"].replace("text-embedding-3-small", "nomic-embed-text"))
            n["parameters"].pop("nodeCredentialType", None)
            n.pop("credentials", None)
    return w


def cred_id(name, ctype="openAiApi"):
    tmp = "/tmp/c978_creds.json"
    sh(["docker", "exec", CT, "n8n", "export:credentials", "--all", f"--output={tmp}"])
    out = sh(["docker", "exec", CT, "cat", tmp]).stdout
    sh(["docker", "exec", CT, "rm", "-f", tmp])
    for c in json.loads(out):
        if c["type"] == ctype and c["name"] == name:
            return {"id": c["id"], "name": c["name"]}     # id and name only — never the secret
    sys.exit(f"No {ctype} credential named {name!r} in the local n8n")


def harness(wf, num, cred):
    w = copy.deepcopy(wf)
    w["id"] = f"c978lab{num:02d}test00"[:16]
    w["name"] = "C978 TEST " + w["name"]
    nodes = {n["name"]: n for n in w["nodes"]}
    conn = w["connections"]
    evals = [n for n in w["nodes"] if n["type"] == "n8n-nodes-base.manualTrigger"]
    man = dict(parameters={}, id=str(uuid.uuid4()), name="TEST manual", type="n8n-nodes-base.manualTrigger",
               typeVersion=1, position=[-400, 0])
    w["nodes"].append(man)
    start = conn.setdefault("TEST manual", {}).setdefault("main", [[]])[0]
    if num in EVAL_AFTER:
        # chain: ingestion -> one item -> the evaluation's first node (a store lives only for one run)
        for e in evals:
            first = conn.pop(e["name"])
            w["nodes"].remove(e)
            qs = [{"json": {"question": EVAL[q]["question"], "qid": q}} for q in EVAL_QS[num]]
            gate = dict(parameters=dict(jsCode="return " + json.dumps(qs) + ";"), id=str(uuid.uuid4()),
                        name="TEST start evaluation", type="n8n-nodes-base.code", typeVersion=2, position=[1600, 600])
            w["nodes"].append(gate)
            conn.setdefault(EVAL_AFTER[num], {}).setdefault("main", [[]])[0].append(dict(node=gate["name"], type="main", index=0))
            conn[gate["name"]] = first
        for n in w["nodes"]:
            if n["name"] == "Test question":      # use the gate's questions instead of the one typed in
                n["parameters"]["assignments"]["assignments"][0]["value"] = "={{ $json.question }}"
    else:
        for e in evals:          # a workflow whose own trigger is Manual (Lab 1): start from it
            start.append(dict(node=e["name"], type="main", index=0))
    for n in list(w["nodes"]):
        if n["type"] == "n8n-nodes-base.formTrigger":
            rd = dict(parameters=dict(fileSelector="/home/node/.n8n-files/po/*.pdf", options={}), id=str(uuid.uuid4()),
                      name="TEST read PDFs", type="n8n-nodes-base.readWriteFile", typeVersion=1, position=[-200, -3000])
            w["nodes"].append(rd)
            conn["TEST read PDFs"] = conn.pop(n["name"])
            start.insert(0, dict(node="TEST read PDFs", type="main", index=0))
            w["nodes"].remove(n)
        if n["type"] == LC + "chatTrigger":
            msgs = CHATS.get(num, ["Who approved PO-2026-00076?"])
            code = "return " + json.dumps([{"json": {"chatInput": m, "sessionId": "c978-test"}} for m in msgs]) + ";"
            ch = dict(parameters=dict(jsCode=code), id=str(uuid.uuid4()), name="TEST chat messages",
                      type="n8n-nodes-base.code", typeVersion=2, position=[-200, 3000])
            w["nodes"].append(ch)
            conn["TEST chat messages"] = conn.pop(n["name"])
            start.append(dict(node="TEST chat messages", type="main", index=0))
            w["nodes"].remove(n)
        if n["type"] == "n8n-nodes-base.webhook":
            # replaced IN PLACE under the same name: later nodes read $('Chat Webhook') / $('Application Webhook')
            code = "return " + json.dumps([{"json": {"body": b}} for b in BODIES[num]]) + ";"
            n.update(parameters=dict(jsCode=code), type="n8n-nodes-base.code", typeVersion=2)
            n.pop("webhookId", None)
            start.append(dict(node=n["name"], type="main", index=0))
        if n["type"] in ("n8n-nodes-base.respondToWebhook", "n8n-nodes-base.gmail"):
            n["disabled"] = True
        if n["type"] == "n8n-nodes-base.httpRequestTool" and not os.environ.get("FIRECRAWL_TEST"):
            w["nodes"].remove(n)          # Firecrawl web-search tool: no key locally (set FIRECRAWL_TEST to keep it)
            for src in list(conn):
                if src == n["name"]:
                    conn.pop(src)
    for n in w["nodes"]:
        if n["type"] in (LC + "lmChatOpenAi", LC + "embeddingsOpenAi") or n["parameters"].get("nodeCredentialType") == "openAiApi":
            n["credentials"] = {"openAiApi": cred}
        if n["type"] == LC + "rerankerCohere":
            n["disabled"] = True
        if n["parameters"].get("useReranker"):
            n["parameters"]["useReranker"] = False
    return w


def run(w):
    tmp = os.path.join(tempfile.gettempdir(), f"{w['id']}.json")
    json.dump(w, open(tmp, "w"))
    sh(["docker", "cp", tmp, f"{CT}:/tmp/{w['id']}.json"])
    r = sh(["docker", "exec", CT, "n8n", "import:workflow", f"--input=/tmp/{w['id']}.json"])
    if "Successfully" not in r.stdout + r.stderr:
        return None, "import failed: " + (r.stdout + r.stderr)[-400:]
    # write to a file inside the container: a large result piped through stdout gets cut off
    r = sh(["docker", "exec", "-e", "N8N_RUNNERS_BROKER_PORT=5690", CT, "sh", "-c",
            f"n8n execute --id={w['id']} --rawOutput > /tmp/{w['id']}.out 2>/tmp/{w['id']}.err"], timeout=1500)
    raw = sh(["docker", "exec", CT, "cat", f"/tmp/{w['id']}.out"]).stdout
    r = sh(["docker", "exec", CT, "cat", f"/tmp/{w['id']}.err"])
    i = raw.find("{\n")
    if i < 0:
        return None, (raw + r.stderr)[-1500:]
    try:
        return json.JSONDecoder().raw_decode(raw[i:])[0], None
    except json.JSONDecodeError as e:
        return None, f"bad JSON: {e}: {raw[i:i+300]}"


def out_items(res, node, output=0, paired=False):
    rd = res["data"]["resultData"]["runData"].get(node)
    if not rd:
        return []
    out = []
    for run_ in rd:
        main = run_.get("data", {}).get("main", [[]])
        for it in ((main[output] if len(main) > output else None) or []):
            pi = it.get("pairedItem") or {}
            pi = pi[0] if isinstance(pi, list) and pi else pi
            out.append((pi.get("item", 0) if isinstance(pi, dict) else 0, it["json"]) if paired else it["json"])
    return out


def score(res, num):
    """HIT = a returned chunk from the right PO that also contains the answer (the README's rule)."""
    hits = {}
    for node in SEARCHES[num]:
        got = {}
        for i, d in out_items(res, node, paired=True):
            got.setdefault(i, []).append(d.get("document", {}).get("pageContent", ""))
        row = []
        for i, q in enumerate(EVAL_QS[num]):
            e = EVAL[q]
            ok = any(e["expected_po"] in c and e["expected_answer"].replace("S$", "").split(".")[0] in c for c in got.get(i, []))
            row.append("HIT" if ok else "MISS")
        hits[node] = row
        print(f"  {node}: {row.count('HIT')}/{len(row)}  " + " ".join(f"{q}:{h}" for q, h in zip(EVAL_QS[num], row)))
    return hits


def report(num, res):
    rd = res["data"]["resultData"]
    err = rd.get("error")
    print(f"  status: {res.get('status')}" + (f"  ERROR: {err.get('message')} @ {err.get('node', {}).get('name')}" if err else ""))
    for name, runs in rd["runData"].items():
        for r_ in runs:
            if r_.get("error"):
                print(f"  node error {name}: {r_['error'].get('message')}")
    if num == 1:
        for d in out_items(res, "AI Agent"):
            print("  BOT:", str(d.get("output", d))[:400].replace("\n", " "))
    if num == 2:
        asks = [b["message"] for b in BODIES[2]]
        for q, d in zip(asks, out_items(res, "AI Agent")):
            print("  ASK:", q[:120].replace("\n", " "))
            print("  REPLY:", str(d.get("output", d))[:400].replace("\n", " "))
    if num == 3:
        print("  chunks inserted:", len(out_items(res, "Simple Vector Store (insert)")))
        for d in out_items(res, "AI Agent"):
            print("  BOT:", d.get("output", d)[:400].replace("\n", " "))
    if num in (4, 7):
        print("  chunks inserted:", len(out_items(res, "Simple Vector Store (insert)")))
        for d in out_items(res, "AI Agent"):
            print("  REPLY:", str(d.get("output", d))[:400].replace("\n", " "))
    if num == 5:
        print("  chunks A:", len(out_items(res, "Store A: fixed-size chunks")), " chunks B:", len(out_items(res, "Store B: semantic chunks")))
        score(res, num)
    if num == 6:
        print("  chunks:", len(out_items(res, "Simple Vector Store (insert)")), "(reranker off locally: no Cohere key)")
        score(res, num)
    if num == 8:
        print("  chunks inserted:", len(out_items(res, "Simple Vector Store (insert)")))
        for d in out_items(res, "Orchestrator"):
            print("  ORCH:", str(d.get("output", d))[:600].replace("\n", " / "))
        print("  sent for approval:", len(out_items(res, "Needs approval?", 0)), "| answered:", len(out_items(res, "Needs approval?", 1)))
    return res.get("status") == "success" and not err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cred", default="OpenAI account")
    ap.add_argument("--gemini", metavar="CRED", help="run with Google Gemini instead of OpenAI (credential name)")
    ap.add_argument("--ollama", metavar="CRED", help="run with local Ollama models instead of OpenAI (credential name)")
    ap.add_argument("labs", nargs="*", type=int)
    a = ap.parse_args()
    labs = a.labs or sorted(BUILDERS)
    cat = catalogue()
    ok = True
    sh(["docker", "exec", CT, "mkdir", "-p", "/home/node/.n8n-files/po"])
    sh(["docker", "cp", PDF_DIR + "/.", f"{CT}:/home/node/.n8n-files/po/"])
    cred = (cred_id(a.gemini, "googlePalmApi") if a.gemini else
            cred_id(a.ollama, "ollamaApi") if a.ollama else cred_id(a.cred))
    for num in labs:
        for fname in WORKFLOW_FILES[num]:
            wf = json.load(open(os.path.join(folder(num), fname), encoding="utf-8"))
            errs = static_check(wf, cat)
            print(f"Lab {num} {fname}: static {'OK' if not errs else 'FAIL'}")
            for e in errs:
                print("  -", e)
            ok &= not errs
            if num in RUNNABLE:
                h = harness(wf, num, cred)
                res, err = run(to_gemini(h, cred) if a.gemini else to_ollama(h, cred) if a.ollama else h)
                if err:
                    print("  RUN FAIL:", err)
                    ok = False
                else:
                    ok &= report(num, res)
    print("ALL PASS" if ok else "SOME CHECKS FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
