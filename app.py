import os
import asyncio
import uuid
from flask import Flask, request, jsonify, render_template_string
from agent import ask_agent

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Habagat — Typhoon Preparedness PH</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: #060f1e; color: #e2e8f0; font-family: 'Segoe UI', sans-serif; min-height: 100vh; display: flex; flex-direction: column; align-items: center; padding: 1.5rem 1rem; }
    .header { text-align: center; margin-bottom: 1.5rem; }
    .header h1 { font-size: 2rem; font-weight: 800; color: #60a5fa; }
    .header p { color: #64748b; margin-top: 0.3rem; font-size: 0.9rem; }
    .badges { display: flex; gap: 0.5rem; justify-content: center; margin-top: 0.6rem; flex-wrap: wrap; }
    .badge { background: #0f2440; border: 1px solid #1e3a5f; color: #60a5fa; border-radius: 99px; padding: 0.2rem 0.75rem; font-size: 0.75rem; }
    .badge.green { background: #052e16; border-color: #166534; color: #4ade80; }
    .signal-banner { display: none; width: 100%; max-width: 680px; border-radius: 10px; padding: 0.9rem 1.2rem; margin-bottom: 1rem; font-size: 0.92rem; font-weight: 600; }
    .signal-1 { background: #1c3a00; border: 1px solid #4ade80; color: #4ade80; }
    .signal-2 { background: #422006; border: 1px solid #fb923c; color: #fb923c; }
    .signal-3 { background: #450a0a; border: 1px solid #f87171; color: #f87171; }
    .signal-4, .signal-5 { background: #2d0a0a; border: 2px solid #ef4444; color: #fca5a5; animation: pulse 1.5s infinite; }
    @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.6} }
    .chat-wrap { width: 100%; max-width: 680px; }
    .chat-box { background: #0c1a2e; border: 1px solid #1e3a5f; border-radius: 12px; padding: 1.2rem; min-height: 280px; max-height: 460px; overflow-y: auto; display: flex; flex-direction: column; gap: 0.9rem; margin-bottom: 0.75rem; }
    .msg { padding: 0.7rem 1rem; border-radius: 10px; max-width: 88%; line-height: 1.65; font-size: 0.9rem; white-space: pre-wrap; word-break: break-word; }
    .msg.user { background: #1e3a5f; align-self: flex-end; color: #bfdbfe; }
    .msg.agent { background: #0f2440; border: 1px solid #1e3a5f; align-self: flex-start; color: #e2e8f0; }
    .msg.loading { color: #60a5fa; font-style: italic; align-self: flex-start; }
    .city-row { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.5rem; }
    .city-row label { color: #64748b; font-size: 0.82rem; white-space: nowrap; }
    .city-input { background: #0c1a2e; border: 1px solid #1e3a5f; color: #e2e8f0; padding: 0.45rem 0.8rem; border-radius: 7px; font-size: 0.85rem; width: 180px; outline: none; }
    .city-input:focus { border-color: #2563eb; }
    .input-row { display: flex; gap: 0.5rem; }
    .q-input { background: #0c1a2e; border: 1px solid #1e3a5f; color: #e2e8f0; padding: 0.7rem 1rem; border-radius: 8px; font-size: 0.9rem; flex: 1; outline: none; }
    .q-input:focus { border-color: #2563eb; }
    .send-btn { background: #1d4ed8; color: white; border: none; padding: 0.7rem 1.3rem; border-radius: 8px; cursor: pointer; font-size: 0.9rem; font-weight: 600; }
    .send-btn:hover { background: #2563eb; }
    .send-btn:disabled { background: #1e3a5f; cursor: not-allowed; }
    .chips-wrap { width: 100%; max-width: 680px; margin-top: 0.6rem; }
    .chips-label { font-size: 0.75rem; color: #475569; margin-bottom: 0.4rem; }
    .chips { display: flex; flex-wrap: wrap; gap: 0.35rem; }
    .chip { background: #0c1a2e; border: 1px solid #1e3a5f; color: #64748b; padding: 0.28rem 0.75rem; border-radius: 99px; font-size: 0.78rem; cursor: pointer; }
    .chip:hover { border-color: #2563eb; color: #93c5fd; }
    .footer { margin-top: 1.5rem; color: #1e3a5f; font-size: 0.72rem; text-align: center; line-height: 1.8; }
  </style>
</head>
<body>
  <div class="header">
    <h1>🌀 Habagat</h1>
    <p>Typhoon Preparedness Assistant para sa Pilipinas</p>
    <div class="badges">
      <span class="badge">Google ADK + Gemini</span>
      <span class="badge green">SDG 11 · SDG 13</span>
      <span class="badge">PAGASA Signal Aware</span>
      <span class="badge">Filipino · English</span>
    </div>
  </div>

  <div class="signal-banner" id="signal-banner"></div>

  <div class="chat-wrap">
    <div class="city-row">
      <label>📍 Lungsod / City:</label>
      <input type="text" class="city-input" id="city" value="Manila" placeholder="e.g. Cebu, Tacloban">
    </div>
    <div class="chat-box" id="chat">
      <div class="msg agent">Kumusta! Ako si <strong>Habagat</strong> — ang inyong typhoon preparedness assistant. 🌀

Kaya kong tulungan kayo sa:
• <strong>Signal Number</strong> — kung anong signal ang nasa inyong lugar ngayon
• <strong>Tulong ng Gobyerno</strong> — DSWD, Malasakit, SSS, GSIS, PhilHealth
• <strong>Paghahanda sa Bagyo</strong> — go-bag, evacuation, checklist

Magtanong kayo sa Filipino o English. 🇵🇭</div>
    </div>
    <div class="input-row">
      <input type="text" class="q-input" id="question" placeholder="Magtanong tungkol sa bagyo..." onkeydown="if(event.key==='Enter')send()">
      <button class="send-btn" onclick="send()" id="btn">Itanong ➤</button>
    </div>
  </div>

  <div class="chips-wrap">
    <div class="chips-label">Halimbawa ng tanong:</div>
    <div class="chips">
      <span class="chip" onclick="fill(this)">Anong signal ang nasa Manila ngayon?</span>
      <span class="chip" onclick="fill(this)">May bagyo bukas sa Cebu, ano gagawin?</span>
      <span class="chip" onclick="fill(this)">Nawasak bahay ko, paano mag-apply sa DSWD?</span>
      <span class="chip" onclick="fill(this)">Ano ang laman ng go-bag para sa 5 miyembro?</span>
      <span class="chip" onclick="fill(this)">Paano mag-apply ng SSS calamity loan?</span>
      <span class="chip" onclick="fill(this)">What to do during a storm surge warning?</span>
      <span class="chip" onclick="fill(this)">Nasaan ang Malasakit Center?</span>
    </div>
  </div>

  <div class="footer">
    Emergency: <strong>NDRRMC 911</strong> · Red Cross <strong>143</strong> · PAGASA <strong>1555</strong><br>
    Habagat · Gen AI Academy APAC 2026 · Jericho Del Rosario
  </div>

  <script>
    const SIGNAL_COLORS = {1:'signal-1',2:'signal-2',3:'signal-3',4:'signal-4',5:'signal-5'};
    const SIGNAL_LABELS = {
      1:'🟢 Signal #1 — Moderate winds. Stay alert and monitor PAGASA updates.',
      2:'🟠 Signal #2 — Strong winds. Prepare go-bag and be ready to evacuate.',
      3:'🔴 Signal #3 — Very strong winds. Evacuate coastal areas NOW.',
      4:'🚨 Signal #4 — EXTREME winds. Emergency — evacuate immediately.',
      5:'🚨 Signal #5 — CATASTROPHIC. Life-threatening. Call 911 NOW.',
    };
    function fill(el) { document.getElementById('question').value = el.textContent; }
    function showSignalBanner(signal) {
      const b = document.getElementById('signal-banner');
      if (!signal || !SIGNAL_LABELS[signal]) { b.style.display='none'; return; }
      b.className = 'signal-banner ' + SIGNAL_COLORS[signal];
      b.textContent = SIGNAL_LABELS[signal];
      b.style.display = 'block';
    }
    async function send() {
      const q = document.getElementById('question').value.trim();
      const city = document.getElementById('city').value.trim() || 'Manila';
      if (!q) return;
      const chat = document.getElementById('chat');
      const btn = document.getElementById('btn');
      chat.innerHTML += `<div class="msg user">${q}</div>`;
      const lid = 'load-' + Date.now();
      chat.innerHTML += `<div class="msg loading" id="${lid}">Naghahanap ng sagot...</div>`;
      document.getElementById('question').value = '';
      btn.disabled = true;
      chat.scrollTop = chat.scrollHeight;
      try {
        const res = await fetch('/ask', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify({question: q, city})
        });
        const data = await res.json();
        document.getElementById(lid)?.remove();
        chat.innerHTML += `<div class="msg agent">${data.answer || data.error || 'Walang sagot.'}</div>`;
        if (data.signal) showSignalBanner(data.signal);
      } catch(e) {
        document.getElementById(lid)?.remove();
        chat.innerHTML += `<div class="msg agent">⚠️ Hindi makontak ang server. Subukan ulit.</div>`;
      }
      btn.disabled = false;
      chat.scrollTop = chat.scrollHeight;
    }
  </script>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML)


@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    if not data or "question" not in data:
        return jsonify({"error": "Please send a question"}), 400

    question = data["question"]
    city = data.get("city", "Manila")
    session_id = str(uuid.uuid4())

    result = asyncio.run(ask_agent(question, city, session_id))
    return jsonify(result)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "agent": "habagat"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(debug=False, host="0.0.0.0", port=port)
