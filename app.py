from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_KEY = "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"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("query", "")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-4o-mini",
        "input": user_input
    }

    try:
        response = requests.post("https://api.openai.com/v1/responses", headers=headers, json=payload)
        response.raise_for_status()
        reply = response.json()["output"][0]["content"][0]["text"]
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"⚠️ Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
