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
        # PRIORITY 1: NAME SET (MOST IMPORTANT FIX)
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
        # PRIORITY 3: GREETINGS
        # -----------------------------
        greetings = ["hi", "hello", "hey", "yo", "sup"]

        if any(g in msg for g in greetings):
            return "Hello 👋 I am SOVA Intelligence."

        # -----------------------------
        # PRIORITY 4: ABOUT SOVA
        # -----------------------------
        if "about sova" in msg or "what is sova" in msg:
            return "SOVA is a beginner AI chatbot system built to learn and evolve."

        # -----------------------------
        # DEFAULT RESPONSE
        # -----------------------------
        return "I am still learning. You said: " + user_message

    except Exception:
        return "Sorry, I ran into an error."