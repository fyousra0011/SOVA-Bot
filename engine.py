def get_bot_response(user_message):
    msg = user_message.lower()

    # ---------------------------
    # INTENT SCORES
    # ---------------------------
    scores = {
        "greeting": 0,
        "name_set": 0,
        "name_get": 0
    }

    # ---------------------------
    # GREETING DETECTION
    # ---------------------------
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]

    for g in greetings:
        if g in msg:
            scores["greeting"] += 1

    # ---------------------------
    # NAME SET DETECTION
    # ---------------------------
    if "my name is" in msg:
        scores["name_set"] += 2

    # ---------------------------
    # NAME GET DETECTION
    # ---------------------------
    if "what is my name" in msg:
        scores["name_get"] += 2

    # ---------------------------
    # DECISION ENGINE
    # ---------------------------
    intent = max(scores, key=scores.get)

    # ---------------------------
    # RESPONSE LOGIC
    # ---------------------------
    if scores[intent] == 0:
        return "I am still learning. You said: " + user_message

    if intent == "greeting":
        return "Hello! I am SOVA Intelligence."

    if intent == "name_set":
        name = user_message.split("is")[-1].strip()
        return f"Nice to meet you {name}!"

    if intent == "name_get":
        for chat in reversed(chat_history):
            if "my name is" in chat["message"].lower():
                return f"Your name is {chat['message'].split('is')[-1].strip()}"
        return "I don't know your name yet."

    return "I am not sure how to respond."