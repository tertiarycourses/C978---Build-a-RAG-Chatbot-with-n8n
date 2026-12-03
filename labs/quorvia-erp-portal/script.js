/*
 * Quorvia ERP Portal (fictitious company, for training only).
 *
 * You do NOT need to edit this file. Click "Setup" in the top-right menu and
 * paste your n8n Production webhook URL (and, for Lab 7, the escalation email). The
 * values are stored in this browser (localStorage) and survive a page reload.
 *
 * Optionally pre-fill them here so the page ships ready-to-run:
 */
const DEFAULTS = {
  chatWebhook: "",
  escalationEmail: "",
};
const SETTING_KEYS = Object.keys(DEFAULTS);

const STORAGE_KEY = "quorviaErpPortal.settings";
const SESSION_KEY = "quorviaErpPortal.sessionId";

function readSettings() {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (raw) {
      // Missing keys (e.g. an older {chatWebhook}-only object) fall back to DEFAULTS.
      const saved = JSON.parse(raw) || {};
      const merged = {};
      SETTING_KEYS.forEach((key) => {
        merged[key] = String(saved[key] || DEFAULTS[key] || "");
      });
      return merged;
    }
  } catch (error) {
    // localStorage may be unavailable on file:// or in private mode.
  }
  return { ...DEFAULTS };
}

function writeSettings(values) {
  try {
    const out = {};
    SETTING_KEYS.forEach((key) => {
      out[key] = values[key] || "";
    });
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(out));
  } catch (error) {
    /* Non-fatal: settings still apply for this page session. */
  }
}

const settings = readSettings();

/* One random id per browser tab, so n8n's chat memory keeps each learner's
 * conversation separate. Kept in sessionStorage: a reload keeps it, a new tab
 * gets a new one. */
function makeId() {
  if (window.crypto && typeof window.crypto.randomUUID === "function") {
    try {
      return window.crypto.randomUUID();
    } catch (error) {
      /* Fall through to the manual version below. */
    }
  }
  const bytes = new Uint8Array(16);
  if (window.crypto && typeof window.crypto.getRandomValues === "function") {
    window.crypto.getRandomValues(bytes);
  } else {
    for (let i = 0; i < bytes.length; i += 1) {
      bytes[i] = Math.floor(Math.random() * 256);
    }
  }
  bytes[6] = (bytes[6] & 0x0f) | 0x40;
  bytes[8] = (bytes[8] & 0x3f) | 0x80;
  const hex = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20)}`;
}

function getSessionId() {
  try {
    const existing = window.sessionStorage.getItem(SESSION_KEY);
    if (existing) {
      return existing;
    }
    const created = makeId();
    window.sessionStorage.setItem(SESSION_KEY, created);
    return created;
  } catch (error) {
    // sessionStorage blocked: keep one id for the life of this page.
    if (!getSessionId.fallback) {
      getSessionId.fallback = makeId();
    }
    return getSessionId.fallback;
  }
}

const sessionId = getSessionId();

function cleanUrl(value) {
  return String(value || "").trim().replace(/\s+/g, "");
}

function looksLikeUrl(value) {
  try {
    const parsed = new URL(value);
    return parsed.protocol === "http:" || parsed.protocol === "https:";
  } catch (error) {
    return false;
  }
}

function isValidEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(value || ""));
}

function requireWebhook() {
  if (!settings.chatWebhook) {
    throw new Error(
      "No Chat Webhook URL set. Click Setup in the top-right menu and paste the Production URL from your n8n Webhook node, then Save."
    );
  }
  return settings.chatWebhook;
}

const JSON_HEADERS = {
  "Content-Type": "application/json",
  Accept: "application/json",
  "ngrok-skip-browser-warning": "true",
};

/*
 * Turn a fetch failure into something a learner can act on. A silent
 * "please try again" hides the three mistakes that actually cause this:
 * no URL set, workflow not active, or CORS not opened up.
 */
function describeWebhookError(error) {
  const message = String((error && error.message) || error);

  if (message.startsWith("No ")) {
    return message;
  }

  if (message.includes("404")) {
    return "404 — n8n did not recognise this webhook. Check the workflow is Active (published) and that you used the Production URL, not the Test URL.";
  }

  if (message.includes("500")) {
    return "500 — the workflow ran but errored. Check the n8n execution log; the usual cause is a credential (OpenAI, Gmail or Cohere) that needs re-selecting after import.";
  }

  if (message.includes("Webhook returned")) {
    return `${message}. Check the n8n execution log for this workflow.`;
  }

  return "Could not reach the webhook. Most often this is CORS — in the n8n Webhook node set Allowed Origins (CORS) to *, then Save and re-activate the workflow.";
}

/* ---- Purchase orders ---- */

const ALL_POS = Array.isArray(window.QUORVIA_POS) ? window.QUORVIA_POS : [];
const PDF_BASE = window.QUORVIA_PDF_BASE || "../quorvia-po-dataset/pdf/";
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

const poBody = document.querySelector("#poBody");
const poSearch = document.querySelector("#poSearch");
const poStatus = document.querySelector("#poStatus");
const poCount = document.querySelector("#poCount");

function formatMoney(value) {
  const amount = Number(value);
  if (!Number.isFinite(amount)) {
    return String(value || "");
  }
  return `S$${amount.toLocaleString("en-SG", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  })}`;
}

function formatCompactMoney(amount) {
  if (amount >= 1e6) {
    return `S$${(amount / 1e6).toFixed(2)}M`;
  }
  if (amount >= 1e3) {
    return `S$${(amount / 1e3).toFixed(1)}K`;
  }
  return formatMoney(amount);
}

/* "2026-01-07" -> "07 Jan 2026", parsed by hand so time zones never shift it. */
function formatDate(value) {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(value || ""));
  if (!match) {
    return String(value || "");
  }
  return `${match[3]} ${MONTHS[Number(match[2]) - 1] || match[2]} ${match[1]}`;
}

function statusSlug(status) {
  return String(status || "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

function cell(text, className) {
  const td = document.createElement("td");
  if (className) {
    td.className = className;
  }
  td.textContent = text;
  return td;
}

function buildRow(po) {
  const tr = document.createElement("tr");
  const number = String(po.po_number || "");

  tr.appendChild(cell(number, "po-number"));
  tr.appendChild(cell(formatDate(po.po_date), "po-date"));
  tr.appendChild(cell(po.department || "", "po-dept"));
  tr.appendChild(cell(po.supplier || "", "po-supplier"));
  tr.appendChild(cell(po.purpose || "", "po-purpose"));
  tr.appendChild(cell(formatMoney(po.total_incl_gst), "num"));

  const statusTd = document.createElement("td");
  const pill = document.createElement("span");
  pill.className = `pill pill-${statusSlug(po.status)}`;
  pill.textContent = po.status || "";
  statusTd.appendChild(pill);
  tr.appendChild(statusTd);

  const actionsTd = document.createElement("td");
  const actions = document.createElement("div");
  actions.className = "row-actions";

  const pdf = document.createElement("a");
  pdf.className = "row-link";
  pdf.href = `${PDF_BASE}${encodeURIComponent(number)}.pdf`;
  pdf.target = "_blank";
  pdf.rel = "noopener";
  pdf.textContent = "View PDF";
  pdf.setAttribute("aria-label", `View the PDF of ${number}`);

  const ask = document.createElement("button");
  ask.className = "row-ask";
  ask.type = "button";
  ask.textContent = "Ask";
  ask.dataset.po = number;
  ask.setAttribute("aria-label", `Ask the Help Assistant about ${number}`);

  actions.appendChild(pdf);
  actions.appendChild(ask);
  actionsTd.appendChild(actions);
  tr.appendChild(actionsTd);
  return tr;
}

function renderTable() {
  const query = poSearch.value.trim().toLowerCase();
  const status = poStatus.value;

  const rows = ALL_POS.filter((po) => {
    if (status && po.status !== status) {
      return false;
    }
    if (!query) {
      return true;
    }
    return [po.po_number, po.supplier, po.purpose, po.requester]
      .some((field) => String(field || "").toLowerCase().includes(query));
  });

  const fragment = document.createDocumentFragment();
  rows.forEach((po) => fragment.appendChild(buildRow(po)));

  if (!rows.length) {
    const tr = document.createElement("tr");
    const td = cell(
      ALL_POS.length
        ? "No purchase orders match your search."
        : "Purchase order data did not load. Keep po-data.js in the same folder as index.html.",
      "po-empty"
    );
    td.colSpan = 8;
    tr.appendChild(td);
    fragment.appendChild(tr);
  }

  poBody.replaceChildren(fragment);
  poCount.textContent = `Showing ${rows.length} of ${ALL_POS.length} purchase orders`;
}

function initPurchaseOrders() {
  const statuses = Array.from(new Set(ALL_POS.map((po) => po.status).filter(Boolean))).sort();
  statuses.forEach((status) => {
    const option = document.createElement("option");
    option.value = status;
    option.textContent = status;
    poStatus.appendChild(option);
  });

  const suppliers = new Set(ALL_POS.map((po) => po.supplier).filter(Boolean));
  const total = ALL_POS.reduce((sum, po) => sum + (Number(po.total_incl_gst) || 0), 0);
  const open = ALL_POS.filter(
    (po) => po.status === "Approved" || po.status === "Partially received"
  ).length;
  const pending = ALL_POS.filter((po) => po.status === "Pending approval").length;

  document.querySelector("#statCount").textContent = `${ALL_POS.length} purchase orders`;
  document.querySelector("#statSuppliers").textContent = `${suppliers.size} suppliers`;
  document.querySelector("#statValue").textContent = `${formatCompactMoney(total)} total value`;
  document.querySelector("#metricOpen").textContent = String(open);
  document.querySelector("#metricPending").textContent = String(pending);

  poSearch.addEventListener("input", renderTable);
  poStatus.addEventListener("change", renderTable);

  // One listener for every "Ask" button in the table.
  poBody.addEventListener("click", (event) => {
    const button = event.target.closest(".row-ask");
    if (!button) {
      return;
    }
    askAbout(button.dataset.po);
  });

  renderTable();
}

/* ---- Chat widget ---- */

const chatToggle = document.querySelector("#chatToggle");
const chatWindow = document.querySelector("#chatWindow");
const chatClose = document.querySelector("#chatClose");
const chatForm = document.querySelector("#chatForm");
const chatInput = document.querySelector("#chatInput");
const chatSend = document.querySelector("#chatSend");
const chatHistory = document.querySelector("#chatHistory");
let chatBusy = false;

function openChat() {
  chatWindow.hidden = false;
  chatToggle.hidden = true;
  chatToggle.setAttribute("aria-expanded", "true");
  window.setTimeout(() => chatInput.focus(), 80);
}

function closeChat() {
  chatWindow.hidden = true;
  chatToggle.hidden = false;
  chatToggle.setAttribute("aria-expanded", "false");
}

function appendMessage(text, sender, extraClass) {
  const message = document.createElement("div");
  message.className = ["chat-message", sender, extraClass].filter(Boolean).join(" ");
  message.textContent = text;
  chatHistory.appendChild(message);
  chatHistory.scrollTop = chatHistory.scrollHeight;
  return message;
}

function appendTyping() {
  const message = document.createElement("div");
  message.className = "chat-message bot loading";
  message.setAttribute("aria-label", "The assistant is typing");
  for (let i = 0; i < 3; i += 1) {
    const dot = document.createElement("span");
    dot.className = "typing-dot";
    dot.setAttribute("aria-hidden", "true");
    message.appendChild(dot);
  }
  chatHistory.appendChild(message);
  chatHistory.scrollTop = chatHistory.scrollHeight;
  return message;
}

function pickReply(data) {
  const item = Array.isArray(data) ? data[0] : data;
  if (item === null || item === undefined) {
    return "";
  }
  if (typeof item !== "object") {
    return String(item);
  }
  const value = item.reply || item.output || item.message || item.text || "";
  return typeof value === "string" ? value : JSON.stringify(value);
}

async function readWebhookReply(response) {
  const fallback =
    "The workflow answered, but with an empty reply. Check the Respond to Webhook node returns { \"reply\": ... }.";
  const contentType = response.headers.get("content-type") || "";

  if (contentType.includes("application/json")) {
    const data = await response.json();
    return pickReply(data) || fallback;
  }

  const text = (await response.text()).trim();
  if (!text) {
    return fallback;
  }

  try {
    return pickReply(JSON.parse(text)) || fallback;
  } catch (error) {
    return text;
  }
}

function setChatBusy(busy) {
  chatBusy = busy;
  chatInput.disabled = busy;
  chatSend.disabled = busy;
}

async function sendChatMessage(text) {
  const message = String(text || "").trim();
  if (!message || chatBusy) {
    return;
  }

  appendMessage(message, "user");
  chatInput.value = "";
  setChatBusy(true);
  const typing = appendTyping();

  try {
    const response = await fetch(requireWebhook("chat"), {
      method: "POST",
      headers: JSON_HEADERS,
      body: JSON.stringify({
        type: "chat",
        message,
        sessionId,
        escalationEmail: settings.escalationEmail,
        source: "quorvia-erp-portal",
      }),
    });

    if (!response.ok) {
      throw new Error(`Webhook returned ${response.status}`);
    }

    const reply = await readWebhookReply(response);
    typing.remove();
    appendMessage(reply, "bot");
  } catch (error) {
    typing.remove();
    appendMessage(describeWebhookError(error), "bot", "error");
  } finally {
    setChatBusy(false);
    chatInput.focus();
  }
}

function askAbout(poNumber) {
  if (!poNumber) {
    return;
  }
  openChat();
  // Vector search matches meaning, not ID numbers (C978 v3.0 RAG tests, 3 Dec 2026): ask about what was bought.
  const po = (window.QUORVIA_POS || []).find((row) => row.po_number === poNumber);
  const question = po
    ? `Tell me about the purchase order for ${po.purpose.charAt(0).toLowerCase() + po.purpose.slice(1)}: its PO number, supplier, total, approver, delivery date and status.`
    : `Tell me about ${poNumber}: supplier, total, approver, delivery date and status.`;
  if (chatBusy) {
    chatInput.value = question;
    return;
  }
  sendChatMessage(question);
}

chatToggle.addEventListener("click", openChat);
chatClose.addEventListener("click", closeChat);
document.querySelector("#heroAsk").addEventListener("click", openChat);
document.querySelector("#aboutAsk").addEventListener("click", openChat);

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  sendChatMessage(chatInput.value);
});

/* ---- Setup menu (top-right) ---- */

const setupMenu = document.querySelector(".setup-menu");
const setupToggle = document.querySelector("#setupToggle");
const setupPanel = document.querySelector("#setupPanel");
const setupClose = document.querySelector("#setupClose");
const setupSave = document.querySelector("#setupSave");
const setupClear = document.querySelector("#setupClear");
const setupBadge = document.querySelector("#setupBadge");
const chatWebhookInput = document.querySelector("#chatWebhook");
const escalationEmailInput = document.querySelector("#escalationEmail");
const chatStatusEl = document.querySelector("#chatStatus");
const escalationStatusEl = document.querySelector("#escalationStatus");
const testChat = document.querySelector("#testChat");
const connectionDot = document.querySelector("#connectionDot");
const connectionNote = document.querySelector("#connectionNote");

function setStatus(el, message, type) {
  el.textContent = message;
  el.className = `setup-status ${type || ""}`.trim();
}

/* Red dot until the chat webhook is in place (the escalation email is only for Lab 7). */
function refreshBadge() {
  const ready = Boolean(settings.chatWebhook);
  setupBadge.hidden = false;
  setupBadge.className = `setup-badge ${ready ? "ready" : ""}`.trim();
  setupBadge.title = ready ? "Setup complete" : "Setup incomplete";
  connectionDot.className = `status-dot ${ready ? "" : "off"}`.trim();

  if (ready) {
    connectionNote.textContent = "The Help Assistant is connected to your n8n webhook.";
    return;
  }
  const missing = [];
  if (!settings.chatWebhook) missing.push("Chat Webhook URL");
  connectionNote.textContent = `Setup incomplete. Click Setup and add: ${missing.join(", ")}.`;
}

function applyUrlField(input, statusEl, key) {
  const url = cleanUrl(input.value);
  input.value = url;
  if (url && !looksLikeUrl(url)) {
    setStatus(statusEl, "Must start with http:// or https://", "error");
    return false;
  }
  settings[key] = url;
  setStatus(statusEl, url ? "Saved. Click Test to check n8n answers." : "", url ? "success" : "");
  return true;
}

function applySettings() {
  let ok = applyUrlField(chatWebhookInput, chatStatusEl, "chatWebhook");

  const escalation = escalationEmailInput.value.trim();
  escalationEmailInput.value = escalation;
  if (escalation && !isValidEmail(escalation)) {
    setStatus(escalationStatusEl, "Enter a valid email address.", "error");
    ok = false;
  } else {
    settings.escalationEmail = escalation;
    setStatus(
      escalationStatusEl,
      escalation ? "Questions the assistant can't answer will be escalated here." : "",
      escalation ? "success" : ""
    );
  }

  if (ok) {
    writeSettings(settings);
  }
  refreshBadge();
  return ok;
}

function todayIso() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}

/*
 * Send a harmless probe so learners can verify the webhook before using the
 * real chat.
 */
async function testWebhook(kind, url, statusEl, button) {
  if (!url) {
    setStatus(statusEl, "Enter the webhook URL first.", "error");
    return;
  }
  if (!looksLikeUrl(url)) {
    setStatus(statusEl, "Must start with http:// or https://", "error");
    return;
  }

  button.disabled = true;
  setStatus(statusEl, "Testing...", "pending");

  const payload = {
          type: "chat",
          message: "Connection test from the Quorvia ERP Portal.",
          sessionId: "webhook-test",
          source: "webhook-test",
          test: true,
  };

  try {
    const response = await fetch(url, {
      method: "POST",
      headers: JSON_HEADERS,
      body: JSON.stringify(payload),
    });

    if (response.ok) {
      setStatus(statusEl, `Success — n8n responded with ${response.status}.`, "success");
    } else if (response.status === 404) {
      setStatus(
        statusEl,
        "404 — not recognised. Check the workflow is Active and that this is the Production URL.",
        "error"
      );
    } else if (response.status === 500) {
      setStatus(
        statusEl,
        "500 — the workflow ran but errored. Check the n8n execution log (often a credential that needs re-selecting after import).",
        "error"
      );
    } else {
      setStatus(statusEl, `n8n responded with ${response.status}.`, "error");
    }
  } catch (error) {
    setStatus(
      statusEl,
      "Could not reach it. Usually CORS — set Allowed Origins (CORS) to * in the Webhook node, then re-activate.",
      "error"
    );
  } finally {
    button.disabled = false;
  }
}

function openSetup() {
  setupPanel.hidden = false;
  setupToggle.setAttribute("aria-expanded", "true");
  window.setTimeout(() => chatWebhookInput.focus(), 60);
}

function closeSetup() {
  setupPanel.hidden = true;
  setupToggle.setAttribute("aria-expanded", "false");
}

setupToggle.addEventListener("click", () => {
  if (setupPanel.hidden) {
    openSetup();
  } else {
    closeSetup();
  }
});

setupClose.addEventListener("click", closeSetup);

setupSave.addEventListener("click", () => {
  if (applySettings()) {
    setupSave.textContent = "Saved";
    window.setTimeout(() => {
      setupSave.textContent = "Save settings";
    }, 1400);
  }
});

setupClear.addEventListener("click", () => {
  [chatWebhookInput, escalationEmailInput].forEach((input) => {
    input.value = "";
  });
  SETTING_KEYS.forEach((key) => {
    settings[key] = "";
  });
  writeSettings(settings);
  [chatStatusEl, escalationStatusEl].forEach((el) => setStatus(el, "", ""));
  refreshBadge();
});

testChat.addEventListener("click", () => {
  const url = cleanUrl(chatWebhookInput.value);
  chatWebhookInput.value = url;
  testWebhook("chat", url, chatStatusEl, testChat);
});

[chatWebhookInput, escalationEmailInput].forEach((input) => {
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      event.preventDefault();
      setupSave.click();
    }
  });
});

// Close when clicking outside the menu or pressing Escape.
document.addEventListener("click", (event) => {
  if (!setupPanel.hidden && !setupMenu.contains(event.target)) {
    closeSetup();
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") {
    return;
  }
  if (!setupPanel.hidden) {
    closeSetup();
  } else if (!chatWindow.hidden) {
    closeChat();
  }
});

chatWebhookInput.value = settings.chatWebhook;
escalationEmailInput.value = settings.escalationEmail;
refreshBadge();
initPurchaseOrders();

if (!settings.chatWebhook) {   // the escalation email is optional: only Lab 7 uses it
  openSetup();
}
