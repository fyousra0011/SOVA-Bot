from faq import faq

def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -----------------------------
        # MEMORY FUNCTION
        # -----------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return chat["message"].split("is")[-1].strip()
            return None

        # -----------------------------
        # PRIORITY 1: NAME SET
        # -----------------------------
        if "my name is" in msg:
            name = user_message.split("is")[-1].strip()
            if name:
                return f"Nice to meet you {name}!"
            return "I didn't catch your name."

        # -----------------------------
        # PRIORITY 2: NAME QUERY
        # -----------------------------
        if "what is my name" in msg or "who am i" in msg:
            name = get_last_name()
            if name:
                return f"Your name is {name}"
            return "I don't know your name yet."

        # -----------------------------
        # PRIORITY 3: FAQ (IMPORTANT FIX)
        # -----------------------------
        for question, answer in faq.items():
            if question in msg:
                return answer

        # -----------------------------
        # PRIORITY 4: GREETINGS (MOVED DOWN)
        # -----------------------------
        greetings = ["hi", "hello", "hey", "yo", "sup"]

        if any(g in msg for g in greetings):
            return "Hello 👋 I am SOVA Intelligence."

        # -----------------------------
        # DEFAULT
        # -----------------------------
        return "I am still learning. Could you rephrase that?"

    except Exception:
        return "Sorry, I ran into an error."