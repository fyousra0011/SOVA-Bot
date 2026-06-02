from faq import faq
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ai(user_message):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3",
                "prompt": user_message,
                "stream": False
            }
        )

        return response.json()["response"]

    except:
        return "AI service is not available."


def get_bot_response(user_message, chat_history):
    msg = user_message.lower().strip()

    def get_last_name():
        for chat in reversed(chat_history):
            if chat.get("message") and "my name is" in chat["message"].lower():
                return chat["message"].split("is")[-1].strip()
        return None

    # -------------------------
    # RULE SYSTEM (FAST LAYER)
    # -------------------------

    if "my name is" in msg:
        name = user_message.split("is")[-1].strip()
        return f"Nice to meet you {name}!"

    if "what is my name" in msg or "who am i" in msg:
        name = get_last_name()
        return f"Your name is {name}" if name else "I don't know your name yet."

    if any(g in msg for g in ["hi", "hello", "hey", "yo"]):
        return "Hello 👋 I am SOVA Intelligence."

    if "what is sova" in msg or "about sova" in msg:
        return "SOVA is an AI chatbot system designed to evolve from rules to intelligence."

for question, answer in faq.items():
    if question in msg:
        return answer
    # -------------------------
    # AI FALLBACK (SMART LAYER)
    # -------------------------
    return ask_ai(user_message)