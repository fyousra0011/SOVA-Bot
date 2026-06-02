const userInput = document.getElementById('user-input');
const chatBox = document.getElementById('chat-box');

userInput.addEventListener('keydown', event => {
    if (event.key === 'Enter') {
        event.preventDefault();
        sendMessage();
    }
});

function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    appendMessage('You', message, 'user');
    userInput.value = '';
    userInput.focus();

    fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
    })
    .then(response => response.json())
    .then(data => {
        appendMessage('SOVA', data.reply, 'bot');
    })
    .catch(() => {
        appendMessage('SOVA', 'Sorry, I could not reach the server. Please try again.', 'bot');
    });
}

function appendMessage(sender, text, type) {
    const message = document.createElement('div');
    message.className = `message ${type}`;

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender.charAt(0);

    const body = document.createElement('div');
    body.className = 'message-body';

    const label = document.createElement('p');
    label.className = 'message-sender';
    label.textContent = sender;

    const bubble = document.createElement('p');
    bubble.textContent = text;

    body.appendChild(label);
    body.appendChild(bubble);
    message.appendChild(avatar);
    message.appendChild(body);
    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;
}
