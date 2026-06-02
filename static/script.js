function sendMessage() {

    let input = document.getElementById("user-input");
    let message = input.value;

    if (message.trim() === "") return;

    let chatBox = document.getElementById("chat-box");

    // USER MESSAGE UI
    let userDiv = document.createElement("div");
    userDiv.classList.add("user-message");
    userDiv.innerText = message;
    chatBox.appendChild(userDiv);

    // CLEAR INPUT
    input.value = "";

    // SEND TO BACKEND
    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {

        // BOT MESSAGE UI
        let botDiv = document.createElement("div");
        botDiv.classList.add("bot-message");
        botDiv.innerText = data.reply;

        chatBox.appendChild(botDiv);

        chatBox.scrollTop = chatBox.scrollHeight;
    });
}