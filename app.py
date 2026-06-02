from flask import Flask, render_template, request, jsonify
from engine import get_bot_response


app = Flask(__name__)


chat_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    chat_history.append({"role": "user", "message": user_message})

    bot_response = get_bot_response(user_message, chat_history)

    chat_history.append({"role": "bot", "message": bot_response})

    return jsonify({"reply": bot_response})


if __name__ == "__main__":
    app.run(debug=True)