function sendMessage() {

    let input = document.getElementById("user-input");

    let message = input.value;

    if (message.trim() === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    let userMessage = document.createElement("div");

    userMessage.classList.add("user-message");

    userMessage.innerText = message;

    chatBox.appendChild(userMessage);

    let botMessage = document.createElement("div");

    botMessage.classList.add("bot-message");

    botMessage.innerText = "You said: " + message;

    chatBox.appendChild(botMessage);

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;
}