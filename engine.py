from faq import faq

def get_bot_response(user_message, chat_history):
    try:
        msg = user_message.lower().strip()

        # -----------------------------
        # MEMORY FUNCTION
        # -----------------------------
        def get_last_name():
            for chat in reversed(chat_history):
                if (
                    chat.get("message")
                    and "my name is" in chat["message"].lower()
                ):
                    return chat["message"].split("is")[-1].strip()
            return None

        # -----------------------------
        # NAME SET
        # -----------------------------
        if "my name is" in msg:
            name = user_message.split("is")[-1].strip()

            if name:
                return f"Nice to meet you {name}!"

            return "I didn't catch your name."

        # -----------------------------
        # NAME QUERY
        # -----------------------------
        if "what is my name" in msg or "who am i" in msg:
            name = get_last_name()

            if name:
                return f"Your name is {name}"

            return "I don't know your name yet."

        # -----------------------------
        # GREETINGS
        # -----------------------------
        greetings = ["hi", "hello", "hey", "yo", "sup"]

        if any(g in msg for g in greetings):
            return "Hello 👋 I am SOVA Intelligence."

        # -----------------------------
        # FAQ SEARCH
        # -----------------------------
        for question, answer in faq.items():
            if question in msg:
                return answer

        # -----------------------------
        # DEFAULT RESPONSE
        # -----------------------------
        return "I am still learning. Could you rephrase that?"

    except Exception as e:
        return f"Error: {str(e)}"