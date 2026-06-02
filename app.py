from flask import Flask, render_template, request, jsonify
from engine import get_bot_response


app = Flask(__name__)


chat_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    return jsonify({"reply": "TEST OK"})

if __name__ == "__main__":
    app.run(debug=True)