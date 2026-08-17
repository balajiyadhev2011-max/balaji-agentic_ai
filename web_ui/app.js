const API_URL = "http://127.0.0.1:8000";

const chat = document.getElementById("chat");
const input = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");


function addMessage(message, type) {

    const wrapper = document.createElement("div");
    wrapper.className = `message ${type}`;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = type === "user" ? "👤" : "🤖";

    const bubble = document.createElement("div");
    bubble.className = "bubble";

    const name = document.createElement("strong");
    name.textContent = type === "user" ? "You" : "Agent";

    bubble.appendChild(name);

    const text = document.createElement("p");
    text.style.whiteSpace = "pre-wrap";
    text.textContent = message;

    bubble.appendChild(text);

    wrapper.appendChild(avatar);
    wrapper.appendChild(bubble);

    chat.appendChild(wrapper);

    chat.scrollTop = chat.scrollHeight;

    return wrapper;
}


function addLoadingMessage() {

    const wrapper = document.createElement("div");
    wrapper.className = "message bot";

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "🤖";

    const bubble = document.createElement("div");
    bubble.className = "bubble";

    const name = document.createElement("strong");
    name.textContent = "Agent";

    const text = document.createElement("p");
    text.textContent = "Thinking...";
    text.style.whiteSpace = "pre-wrap";

    bubble.appendChild(name);
    bubble.appendChild(text);

    wrapper.appendChild(avatar);
    wrapper.appendChild(bubble);

    chat.appendChild(wrapper);

    chat.scrollTop = chat.scrollHeight;

    return wrapper;
}


async function sendMessage() {

    const message = input.value.trim();

    if (!message) {
        return;
    }

    console.log("USER MESSAGE:", message);
    console.log("API URL:", API_URL);

    addMessage(message, "user");

    input.value = "";
    sendButton.disabled = true;

    const loading = addLoadingMessage();

    try {

        console.log("Calling Agent API...");

        const response = await fetch(
            `${API_URL}/agent`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message
                })
            }
        );

        console.log("API STATUS:", response.status);

        if (!response.ok) {
            throw new Error(
                `API Error: ${response.status}`
            );
        }

        const data = await response.json();

        console.log("API RESPONSE:", data);

        loading.remove();

        addMessage(
            data.message || "Agent completed the request.",
            "bot"
        );

        if (data.file_path) {

            const filename =
                data.file_path.split("\\").pop();

            const download = document.createElement("div");

            download.className = "message bot";

            download.innerHTML = `
                <div class="avatar">📎</div>

                <div class="bubble">

                    <strong>Generated File</strong>

                    <p>
                        <a
                            href="${API_URL}/files/${filename}"
                            target="_blank"
                        >
                            📥 Download ${filename}
                        </a>
                    </p>

                </div>
            `;

            chat.appendChild(download);

            chat.scrollTop = chat.scrollHeight;
        }

    }
    catch (error) {

        console.error(
            "AGENT API ERROR:",
            error
        );

        loading.remove();

        addMessage(
            `❌ Agent API Error: ${error.message}`,
            "bot"
        );
    }
    finally {

        sendButton.disabled = false;

        input.focus();
    }
}


sendButton.addEventListener(
    "click",
    sendMessage
);


input.addEventListener(
    "keydown",
    function(event) {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();
        }
    }
);