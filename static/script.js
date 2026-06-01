const chatBox = document.getElementById("chat-box");
const input = document.getElementById("message");
const button = document.getElementById("send-btn");

async function sendMessage() {
    const text = input.value.trim();
    if (!text) return;

    // show user message
    chatBox.innerHTML += `<div class="user-msg">${text}</div>`;
    input.value = "";

    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: text })
        });

        if (!res.ok) {
            throw new Error("Server error");
        }

        const data = await res.json();

        chatBox.innerHTML += `<div class="bot-msg">${data.response}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (err) {
        chatBox.innerHTML += `<div class="bot-msg">⚠️ Server not responding</div>`;
    }
}

// CLICK EVENT (IMPORTANT)
button.addEventListener("click", sendMessage);

// ENTER KEY
input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
        sendMessage();
    }
});