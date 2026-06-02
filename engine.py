def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -------------------------
        # SAFE MEMORY EXTRACTION
        # -------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if chat.get("message") and "my name is" in chat["message"].lower():
                    return chat["message"].split("is")[-1].strip()
            return None

        # -------------------------
        # GREETING INTENT
        # -------------------------
        greetings = ["hi", "hello", "hey", "good morning", "good evening"]

        if any(g in msg for g in greetings):
            return "Hello! I am SOVA Intelligence."

        # -------------------------
        # NAME SET INTENT
        # -------------------------
        if "my name is" in msg:
            name = msg.split("is")[-1].strip()
            if name:
                return f"Nice to meet you {name}!"
            return "I didn't catch your name properly."

        # -------------------------
        # NAME GET INTENT
        # -------------------------
        if "what is my name" in msg:
            name = get_last_name()
            if name:
                return f"Your name is {name}"
            return "I don't know your name yet."

        # -------------------------
        # DEFAULT RESPONSE
        # -------------------------
        return "I am still learning. You said: " + user_message

    except Exception as e:
        # NEVER CRASH THE BOT
        return "Sorry, I ran into an error while processing that."