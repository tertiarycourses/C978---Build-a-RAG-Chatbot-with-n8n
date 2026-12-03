"""Teaching visuals reused from the C434 deck (Develop Agentic AI Workflows with OpenAI Agent SDK, v8 build:
build_deck_v8.py sampling_slide / membars_slide and concept_visuals.py overview / tokens), re-based on
Quorvia Electronics and n8n. Same house theme (ccdeck), so the shapes drop straight into this deck.

Every function takes the Deck first and returns the slide it made.
"""
from pptx.enum.shapes import MSO_SHAPE

import ccdeck as K
from ccdeck import header, text, circle, line, icon, tip, ACC, TEAL, CHAR, WHITE, INK, MUTED, SERIF, MONO

MINT, SAND, RED = "E3F1F0", "F6EEDD", "A8402F"


def rr(s, x, y, w, h, fill, ln=None, shadow=False, r=0.1):
    return K.box(s, x, y, w, h, fill=fill, line=ln, lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=r, shadow=shadow)


# ---------------------------------------------------------------- small diagram parts (concept_visuals.py)
def label(s, x, y, w, value, color=INK, size=11):
    text(s, x, y, w, 0.32, value, size, color, bold=True, anchor="m", autofit=False)


def node(s, x, y, w, h, title, body="", *, glyph=None, color=TEAL, fill=WHITE):
    K.box(s, x, y, w, h, fill=fill, line=K.RULE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    if glyph:
        icon(s, glyph, x + 0.14, y + 0.13, 0.36, fill=color)
    off = 0.60 if glyph else 0.14
    text(s, x + off, y + 0.11, w - off - 0.10, 0.40, title, 14, INK, font=SERIF, bold=True, anchor="m", minpt=10.5)
    if body:
        text(s, x + 0.14, y + 0.55, w - 0.28, h - 0.60, body, 12, INK, minpt=9.5, lh=1.05)


def arrow(s, x1, y1, x2, y2, color=TEAL):
    line(s, x1, y1, x2, y2, color, 2, arrow=True)


def strip(s, x, y, w, value, color=TEAL, fill=MINT, size=13):
    K.box(s, x, y, w, 0.45, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    text(s, x + 0.13, y, w - 0.26, 0.45, value, size, color, bold=True, anchor="m", minpt=9.5)


# ---------------------------------------------------------------- slides
def sampling_slide(D, kick, spec):
    """Five small bar charts of the same next-token odds: as scored, two temperatures, top_p and top_k."""
    s = D.new(); header(D, s, kick, spec["t"], spec.get("s"))
    toks, base = spec["tokens"], spec["probs"]

    def temp(T):
        w = [p ** (1 / T) for p in base]; z = sum(w); return [x / z for x in w]

    def keep(mask):
        z = sum(p for p, m in zip(base, mask) if m); return [p / z if m else 0 for p, m in zip(base, mask)]
    cum, mp = 0, []
    for p in base: mp.append(cum < 0.8 - 1e-9); cum += p
    dist = {"base": base, "t0.3": temp(0.3), "t1.5": temp(1.5), "p0.8": keep(mp), "k2": keep([i < 2 for i in range(len(base))])}
    top = 2.42
    rr(s, 0.6, top, 12.1, 0.46, K.CODEBG, r=0.2)
    text(s, 0.8, top, 11.7, 0.46, "Prompt so far:   " + spec["prompt"], 14, "F1EDE4", font=MONO, anchor="m", autofit=False)
    n = len(spec["panels"]); gap = 0.18; pw = (12.1 - gap * (n - 1)) / n; py = top + 0.62; ph = 3.22
    cols = [MUTED, TEAL, ACC, K.ACC_D, "C98A2B"]
    for i, (title, key, note) in enumerate(spec["panels"]):
        x = 0.6 + i * (pw + gap)
        rr(s, x, py, pw, ph, WHITE, ln=K.RULE, shadow=True, r=0.05)
        text(s, x + 0.12, py + 0.08, pw - 0.24, 0.36, title, 13, cols[i] if i else INK, bold=True, font=SERIF, anchor="m", minpt=10)
        for j, (tk, p) in enumerate(zip(toks, dist[key])):
            y = py + 0.52 + j * 0.34
            text(s, x + 0.1, y, 0.82, 0.3, tk, 10, INK if p > 0 else K.DIM, font=MONO, anchor="m", autofit=False)
            if p > 0: K.box(s, x + 0.94, y + 0.05, max(0.03, p * (pw - 1.62)), 0.2, fill=cols[i])
            text(s, x + 0.96 + max(0.03, p * (pw - 1.62)), y, 0.6, 0.3, f"{round(p * 100)}%" if p > 0 else "cut", 9.5,
                 MUTED if p > 0 else K.DIM, anchor="m", autofit=False)
        text(s, x + 0.12, py + 2.3, pw - 0.24, 0.86, note, 10.5, MUTED, minpt=9)
    if spec.get("tip"): tip(D, s, spec["tip"], y=6.38)
    text(s, 0.6, 6.86, 12.1, 0.22, "Probabilities are illustrative.", 9, K.FOOT, autofit=False)
    return s


def membars_slide(D, kick, spec):
    """Left: what one turn adds to the conversation. Right: the messages each call resends, as growing bars."""
    s = D.new(); header(D, s, kick, spec["t"], spec.get("s"))
    top = 2.5; palette = [("8A867D", WHITE), (ACC, SAND), (TEAL, MINT)]
    text(s, 0.6, top - 0.06, 6.2, 0.28, spec.get("left_label", "ONE TURN ADDS"), 10.5, ACC, bold=True, autofit=False)
    for i, (who, ty, body) in enumerate(spec["items"]):
        y = top + 0.3 + i * 1.02; edge, fill = palette[i % 3]
        text(s, 0.6, y, 1.0, 0.86, who, 11.5, MUTED, font=MONO, anchor="m", autofit=False)
        rr(s, 1.65, y, 5.2, 0.86, fill, ln=edge, shadow=True, r=0.1)
        text(s, 1.8, y + 0.06, 4.9, 0.3, ty, 11, edge if i % 3 else MUTED, bold=True, font=MONO, autofit=False)
        text(s, 1.8, y + 0.36, 4.9, 0.44, body, 11.5, INK, font=MONO, minpt=8.5, cw=0.6)
    text(s, 7.4, top - 0.06, 5.3, 0.28, spec.get("right_label", "MESSAGES SENT ON EACH CALL"), 10.5, ACC, bold=True, autofit=False)
    shades = [ACC, "C98A2B", K.ACC_D, RED]; unit = 0.36
    for i, (lab, n, ret) in enumerate(spec["bars"]):
        y = top + 0.3 + i * 0.76
        text(s, 7.4, y, 0.85, 0.52, lab, 13.5, INK, bold=True, anchor="m", autofit=False)
        K.box(s, 8.3, y + 0.04, n * unit, 0.44, fill=shades[i % 4])
        text(s, 8.3 + n * unit + 0.1, y, 0.4, 0.52, str(n), 15, INK, bold=True, font=SERIF, anchor="m", autofit=False)
        text(s, 8.3 + n * unit + 0.5, y, 12.7 - (8.3 + n * unit + 0.5), 0.52, ret, 11, MUTED, font=MONO, anchor="m", minpt=8.5, cw=0.6)
    text(s, 7.4, top + 0.3 + len(spec["bars"]) * 0.76, 5.3, 0.62, spec["foot"], 12.5, MUTED, minpt=10)
    if spec.get("tip"): tip(D, s, spec["tip"], y=6.3)
    return s


def rag_overview(D, kick, title, sub):
    """Two rows: ingest the POs once (teal), answer a question every time (terracotta). From C434 concept_visuals.overview."""
    s = D.new(); header(D, s, kick, title, sub)
    label(s, 0.6, 2.36, 9, "INGEST THE KNOWLEDGE BASE  ·  ONCE, AND AGAIN WHEN THE POs CHANGE", TEAL)
    index = [(0.60, 2.13, "PO PDFs", "100 purchase orders from Quorvia ERP", "file"),
             (3.03, 2.13, "Chunk", "Default Data Loader + text splitter", "layers"),
             (5.46, 2.14, "Tokenize", "Each chunk becomes model tokens", "list"),
             (7.90, 2.32, "Embed", "OpenAI: one vector (1,536 numbers) per chunk", "hash"),
             (10.52, 2.18, "Vector store", "Vector + text + PO metadata", "memory")]
    for x, w, t, b, g in index:
        node(s, x, 2.76, w, 1.28, t, b, glyph=g, fill=MINT)
    for a, b in zip(index, index[1:]):
        arrow(s, a[0] + a[1] + 0.03, 3.37, b[0] - 0.03, 3.37)
    label(s, 0.6, 4.24, 6, "ANSWER A QUESTION  ·  EVERY TIME", K.ACC_D)
    req = [(0.60, 2.39, "Staff member", "“Who approved PO-2026-00047?”", "users"),
           (3.36, 2.34, "AI Agent", "Decides to search the POs", "robot"),
           (6.07, 3.60, "Search Quorvia POs", "Embeds the question with the SAME model", "search")]
    for x, w, t, b, g in req:
        node(s, x, 4.70, w, 1.28, t, b, glyph=g, color=K.ACC_D, fill=SAND)
    for a, b in zip(req, req[1:]):
        arrow(s, a[0] + a[1] + 0.03, 5.11, b[0] - 0.03, 5.11, K.ACC_D)
    line(s, 9.70, 5.11, 11.61, 5.11, K.ACC_D, 2)
    arrow(s, 11.61, 5.11, 11.61, 4.08, K.ACC_D)
    label(s, 10.03, 4.55, 1.48, "Query vector", K.ACC_D, 10)
    line(s, 11.92, 4.08, 11.92, 5.64, TEAL, 2)
    arrow(s, 11.92, 5.64, 9.70, 5.64)
    label(s, 9.83, 5.68, 2.1, "Top 15 chunks + PO no.", TEAL, 10)
    arrow(s, 6.04, 5.64, 5.73, 5.64)
    arrow(s, 3.33, 5.64, 3.02, 5.64)
    strip(s, 0.6, 6.26, 12.1, "The answer  ·  PO-2026-00047 was approved by Ms Evelyn Quah, the CFO: S$61,320.00 before GST is above S$50,000.  [PO-2026-00047]")
    return s


def tokens_slide(D, kick, title, sub, model_limit):
    """A chunk cut into token chips, then three things tokens decide. From C434 concept_visuals.tokens."""
    s = D.new(); header(D, s, kick, title, sub)
    label(s, 0.60, 2.46, 5, "A CHUNK FROM ONE PO")
    node(s, 0.60, 2.87, 3.45, 1.28, "One chunk", "“PO-2026-00047 … Approved by Ms Evelyn Quah”", glyph="file", fill=MINT)
    arrow(s, 4.13, 3.49, 4.52, 3.49)
    label(s, 4.67, 2.46, 6.8, "ILLUSTRATIVE TOKEN BOUNDARIES", TEAL)
    label(s, 4.67, 2.85, 7.9, "Words, word pieces, digits and punctuation", INK, 14)
    pieces = [("PO", 0.6), ("-", 0.4), ("202", 0.66), ("6", 0.4), ("-", 0.4), ("000", 0.66), ("47", 0.55), (" Approved", 1.25), (" by", 0.6)]
    x = 4.67
    for i, (v, w) in enumerate(pieces):
        strip(s, x, 3.36, w, v, INK, MINT if i % 2 == 0 else SAND, 13)
        x += w + 0.1
    label(s, 4.67, 3.96, 8.0, "Boundaries depend on the model's tokenizer. A PO number costs several tokens.", MUTED, 11)
    cards = [("Sizing", "About four characters per English token, on average. One PO page is a few hundred tokens.", "hash"),
             ("Limits", model_limit, "alert"),
             ("Billing", "Every retrieved chunk is sent to the chat model as input tokens, on every question.", "coins")]
    for i, (t, b, g) in enumerate(cards):
        node(s, 0.6 + i * 4.10, 5.13, 3.90, 1.48, t, b, glyph=g)
    return s


def toolcall_slide(D, kick, title, sub, steps, maps, foot):
    """Left: what the model is told about each tool. Right: one tool call, step by step."""
    s = D.new(); header(D, s, kick, title, sub)
    top = 2.45
    text(s, 0.6, top - 0.04, 5.6, 0.3, "WHAT THE MODEL SEES ABOUT EACH TOOL", 10.5, ACC, bold=True, autofit=False)
    for i, (a, b) in enumerate(maps):
        y = top + 0.36 + i * 0.86
        rr(s, 0.6, y, 1.9, 0.72, SAND, r=0.2); text(s, 0.68, y, 1.75, 0.72, a, 13, INK, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        line(s, 2.55, y + 0.36, 2.9, y + 0.36, K.ACC_D, 1.75, arrow=True)
        rr(s, 2.95, y, 3.25, 0.72, MINT, r=0.12); text(s, 3.05, y + 0.02, 3.05, 0.68, b, 11, INK, anchor="m", minpt=8.5)
    ch = 0.7; gap = 0.09
    for i, (ic, t, d) in enumerate(steps):
        y = top + i * (ch + gap); dark = i == len(steps) - 1
        rr(s, 6.75, y, 5.95, ch, CHAR if dark else WHITE, ln=None if dark else K.RULE, shadow=True, r=0.08)
        circle(s, 6.9, y + 0.16, 0.38, ACC if i % 2 == 0 else TEAL)
        text(s, 6.9, y + 0.16, 0.38, 0.38, str(i + 1), 13, WHITE, bold=True, align="c", anchor="m", autofit=False)
        text(s, 7.42, y + 0.04, 5.15, 0.3, t, 13, WHITE if dark else INK, bold=True, font=SERIF, anchor="m", minpt=10)
        text(s, 7.42, y + 0.34, 5.15, 0.34, d, 11, K.SOFT if dark else MUTED, minpt=8.5)
        if i < len(steps) - 1: line(s, 9.72, y + ch + 0.01, 9.72, y + ch + gap - 0.01, K.ACC_D, 2, arrow=True)
    if foot: tip(D, s, foot, y=6.45)
    return s


def webhook_slide(D, kick, title, sub, url, body, reply):
    """Website -> POST JSON -> n8n webhook -> agent -> Respond to Webhook -> website, with the payloads shown."""
    s = D.new(); header(D, s, kick, title, sub)
    y = 2.55
    nodes = [(0.6, "Website chat", "The portal's chat widget", "globe", SAND, K.ACC_D),
             (3.75, "Chat Webhook", "n8n node: a URL that waits", "send", MINT, TEAL),
             (6.9, "AI Agent", "Model + memory + tools", "robot", MINT, TEAL),
             (10.05, "Respond to Webhook", "Sends the reply back", "chat", MINT, TEAL)]
    for x, t, b, g, f, c in nodes:
        node(s, x, y, 2.65, 1.15, t, b, glyph=g, fill=f, color=c)
    for a, b in zip(nodes, nodes[1:]):
        arrow(s, a[0] + 2.68, y + 0.57, b[0] - 0.03, y + 0.57, K.ACC_D if a is nodes[0] else TEAL)
    # the reply goes back to the website
    line(s, 11.38, y + 1.18, 11.38, y + 1.5, TEAL, 2)
    line(s, 11.38, y + 1.5, 1.92, y + 1.5, TEAL, 2)
    arrow(s, 1.92, y + 1.5, 1.92, y + 1.2)
    label(s, 4.5, y + 1.52, 4.5, "HTTP response: the reply appears in the chat", TEAL, 10.5)
    py = 4.55
    rr(s, 0.6, py, 6.0, 1.75, K.CODEBG, r=0.05)
    text(s, 0.8, py + 0.08, 5.7, 0.28, "1 · THE REQUEST  ·  POST " + url, 10, K.DIM, bold=True, autofit=False, minpt=8)
    text(s, 0.8, py + 0.42, 5.7, 1.28, body, 12.5, "F1EDE4", font=MONO, cw=0.62, lh=1.08, minpt=9)
    rr(s, 6.75, py, 5.95, 1.75, K.CODEBG, r=0.05)
    text(s, 6.95, py + 0.08, 5.6, 0.28, "2 · THE RESPONSE  ·  200 OK", 10, K.DIM, bold=True, autofit=False)
    text(s, 6.95, py + 0.42, 5.6, 1.28, reply, 12.5, "F1EDE4", font=MONO, cw=0.62, lh=1.08, minpt=9)
    tip(D, s, "In the agent, {{ $json.body.message }} reads the question; memory is keyed on {{ $('Chat Webhook').item.json.body.sessionId }}.", y=6.45)
    return s
