from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables")

print(f"DEBUG: API key loaded: {api_key[:10]}...")

app = Flask(__name__, static_folder=".")
CORS(app)

client = Groq(api_key=api_key)

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        messages = data.get("messages", [])
        if not messages:
            return jsonify({"error": "No messages provided"}), 400

        print(f"DEBUG: Received {len(messages)} messages")
        
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            timeout=30.0
        )
        reply = response.choices[0].message.content
        print(f"DEBUG: Got reply: {reply[:50]}...")
        return jsonify({"reply": reply})
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500

# For Vercel serverless deployment
app = app

if __name__ == "__main__":
    app.run(port=5000, debug=True)
