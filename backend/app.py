from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq

# Directly set your Groq API key
import os
groq_api_key = os.getenv("GROQ_API_KEY")

app = Flask(__name__)
CORS(app)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",  # Free model
            messages=[
                {"role": "system", "content": "You are a helpful AI medical assistant."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=200
        )

        reply = response.choices[0].message.content.strip()
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
