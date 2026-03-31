from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)

print("🔥 APP LOADED SUCCESSFULLY")

client = OpenAI(
    api_key="OPENAI_API_KEY"
)

@app.route("/")
def home():
    return "Backend Running ✅"

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are a calm mental health therapist."},
            {"role":"user","content":user_message}
        ]
    )

    reply = response.choices[0].message.content

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)