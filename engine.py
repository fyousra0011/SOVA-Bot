from faq import faq

def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -------------------------
        # MEMORY
        # -------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return chat["message"].split("is")[-1].strip()
            return None

        # -------------------------
        # INTENT SCORES (CORE IDEA)
        # -------------------------
        scores = {
            "name_set": 0,
            "name_get": 0,
            "faq": 0,
            "greeting": 0
        }

        # -------------------------
        # SCORING LOGIC
        # -------------------------

        # Name set
        if "my name is" in msg:
            scores["name_set"] += 3

        # Name query
        if "what is my name" in msg or "who am i" in msg:
            scores["name_get"] += 3

        # Greeting detection
        greetings = ["hi", "hello", "hey", "yo", "sup"]
        if any(g in msg for g in greetings):
            scores["greeting"] += 2

        # FAQ detection (partial match)
        for question in faq.keys():
            if question in msg:
                scores["faq"] += 3

        # -------------------------
        # PICK BEST INTENT
        # -------------------------
        intent = max(scores, key=scores.get)

        # If everything is 0 → fallback
        if scores[intent] == 0:
            return "I am still learning. Could you rephrase that?"

        # -------------------------
        # EXECUTE INTENT
        # -------------------------

        if intent == "name_set":
            name = user_message.split("is")[-1].strip()
            return f"Nice to meet you {name}!"

        if intent == "name_get":
            name = get_last_name()
            return f"Your name is {name}" if name else "I don't know your name yet."

        if intent == "faq":
            for question, answer in faq.items():
                if question in msg:
                    return answer

        if intent == "greeting":
            return "Hello 👋 I am SOVA Intelligence."

        return "I am still learning."

    except Exception:
        return "Sorry, I ran into an error."