from flask import Flask, request, jsonify
from flask_cors import CORS
from ai import ask_ai

# ✅ Create app FIRST
app = Flask(__name__)

# ✅ Then apply CORS
CORS(app)

# API route
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = ask_ai(user_input)
    return jsonify({"reply": response})

# Optional home route
@app.route("/")
def home():
    return "AI Assistant Backend Running"

# Run server
if __name__ == "__main__":
    app.run(debug=True)