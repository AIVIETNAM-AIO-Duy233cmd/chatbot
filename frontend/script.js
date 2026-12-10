const form = document.getElementById('chat-form');
const input = document.getElementById('message');
const messages = document.getElementById('messages');
const send = document.getElementById('send');
const app = document.getElementById('app');
const API_URL = '/chatbot';

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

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

// Hiện câu trả lời của bot từng chữ một
async function typeMessage(content) {
    const lines = (Array.isArray(content) ? content : [content]).map(String);

    const box = document.createElement('article');
    box.className = 'message bot';
    const title = document.createElement('strong');
    title.textContent = 'TechBot';
    box.append(title);
    messages.append(box);

    // Câu dài thì gõ nhanh hơn để tổng thời gian không quá ~4 giây
    const total = lines.reduce((sum, line) => sum + line.length, 0);
    const delay = Math.max(4, Math.min(25, 4000 / total));

    for (const line of lines) {
        const p = document.createElement('p');
        const text = document.createTextNode('');
        p.append(text);
        box.append(p);

        for (const char of Array.from(line)) {   // Array.from giữ nguyên emoji/ký tự đặc biệt
            text.data += char;
            messages.scrollTop = messages.scrollHeight;
            await sleep(delay);
        }
    }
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
        console.log('typeMessage sẽ chạy với:', data);
        await typeMessage(data);          // thay cho addMessage('bot', data)
    } catch (error) {
        pending.remove();
        addMessage('bot', 'Không thể kết nối với TechBot. Vui lòng kiểm tra API và thử lại.').classList.add('error');
    } finally {
        send.disabled = false;
        input.focus();
    }
});