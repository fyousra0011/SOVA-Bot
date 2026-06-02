from faq import faq
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

# Pre-encode FAQ questions (done once at startup)
faq_questions = list(faq.keys())
faq_embeddings = model.encode(faq_questions)


def get_best_faq_match(user_message):
    user_embedding = model.encode([user_message])[0]

    scores = np.dot(faq_embeddings, user_embedding)

    best_index = np.argmax(scores)
    best_score = scores[best_index]

    # threshold prevents random matches
    if best_score > 0.55:
        return faq_questions[best_index]

    return None


def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -------------------------
        # NAME HANDLING (KEEP SIMPLE)
        # -------------------------
        if "my name is" in msg:
            name = user_message.split("is")[-1].strip()
            return f"Nice to meet you {name}!"

        if "what is my name" in msg or "who am i" in msg:
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return f"Your name is {chat['message'].split('is')[-1].strip()}"
            return "I don't know your name yet."

        # -------------------------
        # GREETING
        # -------------------------
        greetings = ["hi", "hello", "hey", "yo", "sup"]
        if any(g in msg for g in greetings):
            return "Hello 👋 I am SOVA Intelligence."

        # -------------------------
        # FUZZY FAQ MATCH (MAIN UPGRADE)
        # -------------------------
        best_match = get_best_faq_match(user_message)

        if best_match:
            return faq[best_match]

        # -------------------------
        # FALLBACK
        # -------------------------
        return "I am still learning. Could you rephrase that?"

    except Exception as e:
        return f"Error: {str(e)}"