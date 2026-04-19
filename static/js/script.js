let currentChat = null;

async function createChat() {
    const res = await fetch('/new_chat', { method: 'POST' });
    const data = await res.json();

    currentChat = data.chat_id;
    loadChats();
    loadMessages();
}

async function loadChats() {
    const res = await fetch('/chats');
    const chats = await res.json();

    const list = document.getElementById('chat-list');
    list.innerHTML = '';

    chats.forEach(chat => {
        const div = document.createElement('div');
        div.innerText = chat[1];
        div.onclick = () => {
            currentChat = chat[0];
            loadMessages();
        };
        list.appendChild(div);
    });
}

async function sendMessage() {
    const input = document.getElementById('message');
    const message = input.value;

    if (!message || !currentChat) return;

    await fetch('/send', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chat_id: currentChat, message })
    });

    input.value = '';
    loadMessages();
}

async function loadMessages() {
    if (!currentChat) return;

    const res = await fetch(`/messages/${currentChat}`);
    const data = await res.json();

    const chatBox = document.getElementById('chat-box');
    chatBox.innerHTML = '';

    data.forEach(msg => {
        const div = document.createElement('div');
        div.className = msg[0] === "user" ? "me" : "bot";
        div.innerText = msg[1];
        chatBox.appendChild(div);
    });
}

loadChats();