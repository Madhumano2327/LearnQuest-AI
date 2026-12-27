
document.addEventListener("DOMContentLoaded", () => {

    const app = document.getElementById("tutorApp");

    if (!app) return;

    const chatsUrl = app.dataset.chatsUrl;
    const createUrl = app.dataset.createUrl;
    const sendUrl = app.dataset.sendUrl;

    const historyList = document.getElementById("chatHistory");
    const messageList = document.getElementById("messageList");
    const welcomeScreen = document.getElementById("welcomeScreen");
    const messageInput = document.getElementById("messageInput");
    const sendBtn = document.getElementById("sendBtn");
    const newChatBtn = document.getElementById("newChatBtn");
    const typingIndicator = document.getElementById("typingIndicator");
    const courseContext = document.getElementById("courseContext");
    const chatSearch = document.getElementById("chatSearch");

    let activeChatId = null;
    let chats = [];
    let sending = false;

    async function api(url, options = {}) {

        const response = await fetch(url, {
            ...options,
            headers: {
                "Content-Type": "application/json",
                ...(options.headers || {})
            }
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Something went wrong.");
        }

        return data;
    }

    function scrollToBottom() {
        const conversation = document.getElementById("tutorConversation");
        conversation.scrollTop = conversation.scrollHeight;
    }

    function showWelcome(show) {
        welcomeScreen.classList.toggle("hidden", !show);
        messageList.classList.toggle("hidden", show);
    }

    function addMessage(role, content) {

        showWelcome(false);

        const wrapper = document.createElement("div");
        wrapper.className = `message-row ${role}`;

        const avatar = document.createElement("div");
        avatar.className = "message-avatar";
        avatar.textContent = role === "user" ? "You" : "✦";

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";

        const sender = document.createElement("div");
        sender.className = "message-sender";
        sender.textContent = role === "user" ? "You" : "LearnQuest AI";

        const body = document.createElement("div");
        body.className = "message-content";

        // Safe plain-text rendering; no HTML from AI is executed.
        body.textContent = content;

        bubble.appendChild(sender);
        bubble.appendChild(body);

        wrapper.appendChild(avatar);
        wrapper.appendChild(bubble);

        messageList.appendChild(wrapper);

        scrollToBottom();
    }

    function renderHistory() {

        historyList.replaceChildren();

        const search = chatSearch.value.toLowerCase();

        const filtered = chats.filter(chat =>
            chat.title.toLowerCase().includes(search)
        );

        if (!filtered.length) {
            const empty = document.createElement("div");
            empty.className = "history-empty";
            empty.textContent = "No conversations yet.";
            historyList.appendChild(empty);
            return;
        }

        filtered.forEach(chat => {

            const item = document.createElement("div");
            item.className = "history-item";

            if (chat.id === activeChatId) {
                item.classList.add("active");
            }

            const title = document.createElement("button");
            title.className = "history-title";
            title.textContent = chat.title;
            title.addEventListener("click", () => loadChat(chat.id));

            const remove = document.createElement("button");
            remove.className = "history-delete";
            remove.textContent = "×";
            remove.title = "Delete conversation";

            remove.addEventListener("click", event => {
                event.stopPropagation();
                deleteChat(chat.id);
            });

            item.appendChild(title);
            item.appendChild(remove);

            historyList.appendChild(item);
        });
    }

    async function loadChats() {

        try {
            const data = await api(chatsUrl);

            chats = data.chats || [];
            renderHistory();

            if (chats.length) {
                await loadChat(chats[0].id);
            } else {
                showWelcome(true);
            }

        } catch (error) {
            historyList.textContent = error.message;
        }
    }

    async function createChat() {

        try {

            const data = await api(createUrl, {
                method: "POST",
                body: JSON.stringify({})
            });

            activeChatId = data.chat.id;

            messageList.replaceChildren();
            showWelcome(true);

            await loadChatsOnly();
            messageInput.focus();

        } catch (error) {
            alert(error.message);
        }
    }

    async function loadChatsOnly() {

        const data = await api(chatsUrl);
        chats = data.chats || [];
        renderHistory();
    }

    async function loadChat(chatId) {

        try {

            const data = await api(`${chatsUrl}/${chatId}/messages`);

            activeChatId = chatId;
            messageList.replaceChildren();

            if (!data.messages.length) {
                showWelcome(true);
            } else {
                showWelcome(false);

                data.messages.forEach(message => {
                    addMessage(
                        message.role === "user" ? "user" : "assistant",
                        message.content
                    );
                });
            }

            renderHistory();
            scrollToBottom();

        } catch (error) {
            alert(error.message);
        }
    }

    async function deleteChat(chatId) {

        if (!confirm("Delete this conversation?")) return;

        try {

            await api(`${chatsUrl}/${chatId}`, {
                method: "DELETE"
            });

            if (activeChatId === chatId) {
                activeChatId = null;
                messageList.replaceChildren();
                showWelcome(true);
            }

            await loadChatsOnly();

            if (!activeChatId && chats.length) {
                await loadChat(chats[0].id);
            }

        } catch (error) {
            alert(error.message);
        }
    }

    async function sendMessage() {

        const question = messageInput.value.trim();

        if (!question || sending) return;

        try {

            if (!activeChatId) {
                const created = await api(createUrl, {
                    method: "POST",
                    body: JSON.stringify({})
                });

                activeChatId = created.chat.id;
            }

            sending = true;
            sendBtn.disabled = true;

            addMessage("user", question);

            messageInput.value = "";
            messageInput.style.height = "auto";

            typingIndicator.classList.remove("hidden");
            scrollToBottom();

            const data = await api(sendUrl, {
                method: "POST",
                body: JSON.stringify({
                    chat_id: activeChatId,
                    message: question,
                    course: courseContext.value
                })
            });

            typingIndicator.classList.add("hidden");

            addMessage("assistant", data.answer);

            await loadChatsOnly();

        } catch (error) {

            typingIndicator.classList.add("hidden");

            addMessage(
                "assistant",
                "Sorry! " + error.message
            );

        } finally {

            sending = false;
            sendBtn.disabled = false;
            messageInput.focus();
        }
    }

    sendBtn.addEventListener("click", sendMessage);

    newChatBtn.addEventListener("click", createChat);

    chatSearch.addEventListener("input", renderHistory);

    messageInput.addEventListener("keydown", event => {

        if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            sendMessage();
        }
    });

    messageInput.addEventListener("input", () => {

        messageInput.style.height = "auto";

        messageInput.style.height =
            Math.min(messageInput.scrollHeight, 150) + "px";
    });

    document.querySelectorAll(".suggestion-card").forEach(button => {

        button.addEventListener("click", () => {
            messageInput.value = button.dataset.prompt;
            messageInput.focus();
            sendMessage();
        });
    });

    loadChats();

});