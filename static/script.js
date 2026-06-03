const userInput = document.getElementById('user-input');
const chatBox = document.getElementById('chat-box');
const sendButton = document.getElementById('send-button');
let loadingMessageEl = null;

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
    setLoadingState(true);
    addLoadingMessage();

    fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
    })
    .then(response => response.json())
    .then(data => {
        removeLoadingMessage();
        appendMessage('SOVA', data.reply, 'bot');
    })
    .catch(() => {
        removeLoadingMessage();
        appendMessage('SOVA', 'Sorry, I could not reach the server. Please try again.', 'bot');
    })
    .finally(() => {
        setLoadingState(false);
    });
}

function setLoadingState(isLoading) {
    userInput.disabled = isLoading;
    sendButton.disabled = isLoading;
    sendButton.textContent = isLoading ? 'Typing...' : 'Send';
}

function addLoadingMessage() {
    if (loadingMessageEl) return;

    loadingMessageEl = document.createElement('div');
    loadingMessageEl.className = 'message bot loading';

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = 'S';

    const body = document.createElement('div');
    body.className = 'message-body';

    const label = document.createElement('p');
    label.className = 'message-sender';
    label.textContent = 'SOVA';

    const bubble = document.createElement('p');
    bubble.innerHTML = '<span class="typing-dots"><span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span></span> SOVA is typing...';

    body.appendChild(label);
    body.appendChild(bubble);
    loadingMessageEl.appendChild(avatar);
    loadingMessageEl.appendChild(body);
    chatBox.appendChild(loadingMessageEl);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function removeLoadingMessage() {
    if (!loadingMessageEl) return;
    loadingMessageEl.remove();
    loadingMessageEl = null;
}

if (window.THREE && document.getElementById('scene-canvas')) {
    init3DScene();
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

function init3DScene() {
    const canvas = document.getElementById('scene-canvas');
    const scene = new THREE.Scene();
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    const camera = new THREE.PerspectiveCamera(40, canvas.clientWidth / canvas.clientHeight, 0.1, 100);
    camera.position.set(0, 0, 5.2);

    const ambient = new THREE.AmbientLight(0xffffff, 0.7);
    const point = new THREE.PointLight(0x7c5dff, 1.4);
    point.position.set(4, 4, 6);
    scene.add(ambient, point);

    const geometry = new THREE.IcosahedronGeometry(1.4, 3);
    const material = new THREE.MeshStandardMaterial({
        color: 0x92a5ff,
        emissive: 0x5f7dff,
        roughness: 0.13,
        metalness: 0.85,
        transparent: true,
        opacity: 0.95,
        flatShading: false,
        envMapIntensity: 1.8
    });

    const core = new THREE.Mesh(geometry, material);
    scene.add(core);

    const edgeMaterial = new THREE.LineBasicMaterial({ color: 0xc9d9ff, transparent: true, opacity: 0.35 });
    const edge = new THREE.LineSegments(new THREE.EdgesGeometry(geometry), edgeMaterial);
    scene.add(edge);

    function resize() {
        const width = canvas.clientWidth;
        const height = canvas.clientHeight;
        renderer.setSize(width, height, false);
        camera.aspect = width / height;
        camera.updateProjectionMatrix();
    }

    function animate() {
        core.rotation.y += 0.007;
        core.rotation.x += 0.003;
        edge.rotation.copy(core.rotation);
        renderer.render(scene, camera);
        requestAnimationFrame(animate);
    }

    window.addEventListener('resize', resize);
    resize();
    animate();
}
