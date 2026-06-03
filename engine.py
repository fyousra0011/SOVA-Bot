from faq import faq
from sentence_transformers import SentenceTransformer
import numpy as np
import requests

# -------------------------
# AI MODEL (LOCAL SEMANTIC ENGINE)
# -------------------------
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

faq_questions = list(faq.keys())
faq_embeddings = embed_model.encode(faq_questions)

# -------------------------
# OLLAMA CONFIG
# -------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3:latest"


# -------------------------
# SEMANTIC SEARCH (FUZZY UNDERSTANDING)
# -------------------------
def get_best_faq_match(user_message):
    user_embedding = embed_model.encode([user_message])[0]

    scores = np.dot(faq_embeddings, user_embedding)

    best_index = np.argmax(scores)
    best_score = scores[best_index]

    # threshold = confidence control
    if best_score > 0.55:
        return faq_questions[best_index]

    return None


# -------------------------
# AI FALLBACK (LLM)
# -------------------------
def ask_ai(user_message):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": f"""
You are SOVA Intelligence AI Assistant.

Company context:
SOVA is an AI company that provides:
- AI consulting
- automation
- data analytics
- training
- digital transformation

Answer clearly and professionally.

User question: {user_message}
""",
                "max_tokens": 256,
                "temperature": 0.7,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception:
        return "AI service is currently unavailable."


# -------------------------
# MAIN BRAIN
# -------------------------
def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -------------------------
        # MEMORY (NAME)
        # -------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return chat["message"].split("is")[-1].strip()
            return None

        # -------------------------
        # 1. NAME INTENT
        # -------------------------
        if "my name is" in msg:
            name = user_message.split("is")[-1].strip()
            return f"Nice to meet you {name}!"

        if "what is my name" in msg or "who am i" in msg:
            name = get_last_name()
            return f"Your name is {name}" if name else "I don't know your name yet."

        # -------------------------
        # 2. GREETING
        # -------------------------
        greetings = ["hi", "hello", "hey", "yo", "sup"]
        if any(g in msg for g in greetings):
            return "Hello 👋 I am SOVA Intelligence."

        # -------------------------
        # 3. FAQ (FAST LAYER)
        # -------------------------
        for question, answer in faq.items():
            if question in msg:
                return answer

        # -------------------------
        # 4. SEMANTIC MATCH (SMART LAYER)
        # -------------------------
        best_match = get_best_faq_match(user_message)
        if best_match:
            return faq[best_match]

        # -------------------------
        # 5. AI FALLBACK (LLM LAYER)
        # -------------------------
        return ask_ai(user_message)

    except Exception as e:
        return f"Error: {str(e)}"