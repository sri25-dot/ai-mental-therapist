import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app, origins=["https://sri25-dot.github.io"])
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

CRISIS_WORDS = ["suicide", "kill myself", "end my life", "want to die",
                "self harm", "hurt myself", "chanipovali", "chachipovali"]
CRISIS_REPLY = ("I'm really glad you told me. Your safety matters. "
                "Please call Tele-MANAS at 14416 now, or 112 if you are in "
                "immediate danger, and ask someone you trust to stay with you.")
PROMPT = ("You are a calm, supportive wellness companion, not a therapist. "
          "Do not diagnose. If there is any risk of self-harm or suicide, "
          "tell the user to call Tele-MANAS 14416 or 112.")

@app.route("/")
def home():
    return "Backend Running ✅"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    msg = str(data.get("message", "")).strip()
    if not msg:
        return jsonify({"reply": "Please type a message."}), 400
    if any(w in msg.lower() for w in CRISIS_WORDS):
        return jsonify({"reply": CRISIS_REPLY})
    try:
        r = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": PROMPT},
                      {"role": "user", "content": msg}])
        return jsonify({"reply": r.choices[0].message.content})
    except Exception as e:
        print("OpenAI error:", e)
        return jsonify({"reply": "Sorry, I can't reply right now. If you feel "
                        "very low, call Tele-MANAS at 14416."}), 500

if __name__ == "__main__":
    app.run()
    app.run(debug=True)
