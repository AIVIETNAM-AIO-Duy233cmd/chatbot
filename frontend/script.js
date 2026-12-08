const form = document.getElementById('chat-form');
const input = document.getElementById('message');
const messages = document.getElementById('messages');
const send = document.getElementById('send');
const app = document.getElementById('app');
const API_URL = '/chat';

function addMessage(role, content) {
    const box = document.createElement('article');
    box.className = `message ${role}`;
    if (role === 'bot') {
        const title = document.createElement('strong');
        title.textContent = 'TechBot';
        box.append(title);
    }
    for (const line of (Array.isArray(content) ? content : [content])) {
        const p = document.createElement('p');
        p.textContent = line;
        box.append(p);
    }
    messages.append(box);
    messages.scrollTop = messages.scrollHeight;
    return box;
}

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const message = input.value.trim();
    if (!message || send.disabled) return;
    app.classList.add('active');
    addMessage('user', message);
    input.value = '';
    send.disabled = true;
    const pending = addMessage('bot', 'Đang xử lý...');
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        pending.remove();
        addMessage('bot', data.response);
    } catch (error) {
        pending.remove();
        addMessage('bot', 'Không thể kết nối với TechBot. Vui lòng kiểm tra API và thử lại.').classList.add('error');
    } finally {
        send.disabled = false;
        input.focus();
    }
});
