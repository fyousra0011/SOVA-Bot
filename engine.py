def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -----------------------------
        # SAFE MEMORY FUNCTION
        # -----------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return chat["message"].split("is")[-1].strip()
            return None

        # -----------------------------
        # FUZZY GREETING DETECTION
        # -----------------------------
        greeting_keywords = [
            "hi", "hello", "hey", "yo", "sup", "good morning",
            "good evening", "howdy"
        ]

        if any(word in msg for word in greeting_keywords):
            return "Hello 👋 I am SOVA Intelligence."

        # -----------------------------
        # NAME SET (MORE FLEXIBLE)
        # -----------------------------
        if "my name" in msg and "is" in msg:
            name = msg.split("is")[-1].strip()
            if len(name) > 0:
                return f"Nice to meet you {name}!"
            return "I didn't catch your name clearly."

        # -----------------------------
        # NAME QUERY (FUZZY)
        # -----------------------------
        name_questions = [
            "what is my name",
            "do you know my name",
            "who am i",
            "my name?"
        ]

        if any(q in msg for q in name_questions):
            name = get_last_name()
            if name:
                return f"Your name is {name}"
            return "I don't know your name yet."

        # -----------------------------
        # SIMPLE FALLBACK INTELLIGENCE
        # -----------------------------
        fallback_responses = [
            "Hmm, I am not fully sure yet.",
            "Interesting... I am still learning.",
            "I heard you, but I am not confident in a response yet.",
            "SOVA is still improving. Can you rephrase?"
        ]

        import random
        return random.choice(fallback_responses)

    except Exception:
        return "Sorry, I ran into an internal issue."