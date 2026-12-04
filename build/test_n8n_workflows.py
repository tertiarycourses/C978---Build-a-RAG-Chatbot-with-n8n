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
   Keys the local install does not have: Lab 1 (Form -> Gmail), Lab 10 (Mistral OCR -> Google Sheets) and Lab 8 (waits for a form) are
   checked statically only; the Firecrawl MCP node (n8n Cloud only) and the Lab 7 Gmail Tool are removed for the
   run; the Cohere reranker (Labs 11-12) is switched off.

Usage: python3 test_n8n_workflows.py [--cred "OpenAI account"] [lab numbers...]"""
import argparse, copy, csv, json, os, subprocess, sys, tempfile, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_n8n_workflows import BUILDERS, folder        # noqa: E402
from data_domain2 import WORKFLOW_FILES, ROUTER_TESTS, HITL_PROMPTS    # noqa: E402
from data_domain1 import EDGE_PROMPTS                    # noqa: E402

CT = "n8n"
LC = "@n8n/n8n-nodes-langchain."
PDF_DIR = os.path.join(os.path.dirname(HERE), "labs", "quorvia-po-dataset", "pdf")
CHATS = {
    2: ["Who must approve a S$12,000 purchase?", "My name is Wei Ling. What is S$12,345.67 plus 9% GST?",
        "What is my name, and what is today's date?", "Who approved PO-2026-00047?"],
    5: ["Who approved PO-2026-00047, and why did it need that level?", "And what is its total including GST?",
        "How many days of annual leave do I get?", "Who requested PO-2026-00091?"],
}
BODIES = {
    3: [{"message": e["prompt"], "sessionId": "c978-test-edge"} for e in EDGE_PROMPTS
        if e["id"] in ("E01", "E02", "E04", "E06", "E09")],
    6: [{"message": m, "sessionId": "c978-test"} for m in
        ["Who approved PO-2026-00047?", "What is the total of PO-2026-00058 including GST?",
         "How many days of annual leave do I get?"]],
    7: [{"message": m, "sessionId": "c978-test-hitl"} for m in HITL_PROMPTS[:3]],
    9: [{"message": q, "sessionId": f"c978-test-{i}"} for i, (q, _b, _a) in enumerate(ROUTER_TESTS)],
    12: [{"message": m, "sessionId": "c978-test"} for m in
         ["Who approved PO-2026-00047?", "What is the total of PO-2026-00058 including GST?"]],
}
EVAL_AFTER = {11: "Simple Vector Store (insert)"}   # ingestion's last node
EVAL_QS = {11: ["Q08", "Q09", "Q11", "Q01"]}
SEARCHES = {11: ["Top 4: vector search only", "Top 4: vector search + Cohere rerank"]}
EVAL = {r["id"]: r for r in csv.DictReader(open(os.path.join(os.path.dirname(PDF_DIR), "eval_questions.csv"), encoding="utf-8"))}
RUNNABLE = [2, 3, 5, 6, 7, 9, 11, 12]           # 1 and 10 need Gmail / Mistral / Google Sheets: static only;
# 8 waits for the manager's form (Wait node), which `n8n execute` cannot submit: static here, tested live on n8n Cloud
CLOUD_ONLY = {"@n8n/mcp-registry.n8nConnectFirecrawl"}   # n8n Cloud managed connection: not in self-hosted n8n
DROP = CLOUD_ONLY | {"n8n-nodes-base.gmailTool", "n8n-nodes-base.httpRequestTool"}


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
        if n["type"] in CLOUD_ONLY:
            continue                                  # checked on n8n Cloud (trainer instance), not here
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
            kp = "knowledge" in n["name"].lower()          # Lab 9's second form loads the ERP knowledge pack
            name = "TEST read knowledge pack" if kp else "TEST read PDFs"
            sel = "/home/node/.n8n-files/kp/*.md" if kp else "/home/node/.n8n-files/po/*.pdf"
            rd = dict(parameters=dict(fileSelector=sel, options={}), id=str(uuid.uuid4()),
                      name=name, type="n8n-nodes-base.readWriteFile", typeVersion=1, position=[-200, -3000])
            w["nodes"].append(rd)
            conn[name] = conn.pop(n["name"])
            start.insert(0, dict(node=name, type="main", index=0))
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
        if n["type"] in DROP:
            w["nodes"].remove(n)          # MCP (Cloud only), Gmail Tool, Firecrawl HTTP tool: no keys locally
            conn.pop(n["name"], None)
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
    if num == 2:
        for d in out_items(res, "AI Agent"):
            print("  BOT:", str(d.get("output", d))[:400].replace("\n", " "))
    if num in (3, 6, 7, 12):
        if num != 3:
            print("  chunks inserted:", len(out_items(res, "Simple Vector Store (insert)")))
        for q, d in zip([b["message"] for b in BODIES[num]], out_items(res, "AI Agent")):
            print("  ASK:", q[:120].replace("\n", " "))
            print("  REPLY:", str(d.get("output", d))[:400].replace("\n", " "))
    if num == 5:
        print("  chunks inserted:", len(out_items(res, "Simple Vector Store (insert)")))
        for d in out_items(res, "AI Agent"):
            print("  BOT:", str(d.get("output", d))[:400].replace("\n", " "))
    if num == 9:
        print("  chunks: PO", len(out_items(res, "PO store (insert)")), " ERP", len(out_items(res, "ERP knowledge store (insert)")))
        got = {}       # the classifier passes each request through on the branch it chose: read the message there
        for k, branch in enumerate(("PO Agent", "ERP Help Agent", "Fallback reply")):
            replies = out_items(res, branch)
            for j, d in enumerate(out_items(res, "Route the question", output=k)):
                r = replies[j] if j < len(replies) else {}
                got[d.get("body", {}).get("message")] = (branch, str(r.get("output", r.get("reply", r)))[:200].replace("\n", " "))
        want = {"Purchase orders": "PO Agent", "ERP help and policies": "ERP Help Agent", "Other": "Fallback reply"}
        right = 0
        for q, b_, ans in ROUTER_TESTS:
            br, txt = got.get(q, ("(none)", ""))
            right += br == want.get(b_)
            print(f"  {'OK ' if br == want.get(b_) else 'BAD'} {q[:70]} -> {br}: {txt[:140]}  [expect: {ans[:50]}]")
        print(f"  routed right: {right}/{len(ROUTER_TESTS)}")
    if num == 11:
        print("  chunks:", len(out_items(res, "Simple Vector Store (insert)")), "(reranker off locally: no Cohere key)")
        score(res, num)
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
    sh(["docker", "exec", CT, "mkdir", "-p", "/home/node/.n8n-files/kp"])
    sh(["docker", "cp", os.path.join(os.path.dirname(HERE), "labs", "quorvia-erp-knowledge-pack") + "/.", f"{CT}:/home/node/.n8n-files/kp/"])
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
