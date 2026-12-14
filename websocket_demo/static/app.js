const socket = io();

const connectionIndicator = document.querySelector("#connection-indicator");
const connectionStatus = document.querySelector("#connection-status");
const transportStatus = document.querySelector("#transport-status");
const memberCount = document.querySelector("#member-count");
const joinForm = document.querySelector("#join-form");
const displayName = document.querySelector("#display-name");
const joinFeedback = document.querySelector("#join-feedback");
const messageForm = document.querySelector("#message-form");
const messageInput = document.querySelector("#message-input");
const sendButton = document.querySelector("#send-button");
const chatLog = document.querySelector("#chat-log");
const emptyState = document.querySelector("#empty-state");

let username = "";
let joined = false;

function setConnectionState(connected) {
  connectionIndicator.classList.toggle("is-connected", connected);
  connectionStatus.textContent = connected ? "Connected" : "Disconnected";
  if (!connected) {
    transportStatus.textContent = "Waiting for connection";
  }
}

function updateTransport() {
  const transport = socket.io.engine?.transport?.name;
  transportStatus.textContent = transport === "websocket"
    ? "WebSocket"
    : transport === "polling"
      ? "HTTP long-polling"
      : "Waiting for connection";
}

function addMessage({ name, text, time, system = false }) {
  emptyState.hidden = true;

  const item = document.createElement("article");
  item.className = system ? "chat-item system-item" : "chat-item";

  const heading = document.createElement("div");
  heading.className = "chat-item-heading";

  const author = document.createElement("strong");
  author.textContent = system ? "Room update" : name;

  const timestamp = document.createElement("time");
  timestamp.textContent = time || "";

  const content = document.createElement("p");
  content.textContent = text;

  heading.append(author, timestamp);
  item.append(heading, content);
  chatLog.append(item);
  chatLog.scrollTop = chatLog.scrollHeight;
}

function setJoined(name) {
  joined = true;
  displayName.value = name;
  displayName.disabled = true;
  joinForm.querySelector("button").disabled = true;
  joinFeedback.textContent = `You joined as ${name}.`;
  messageInput.disabled = false;
  sendButton.disabled = false;
  messageInput.placeholder = "Write a message…";
  messageInput.focus();
}

function joinRoom() {
  if (!username || !socket.connected) {
    return;
  }

  socket.emit("join_classroom", { name: username }, (result) => {
    if (!result?.ok) {
      joined = false;
      joinFeedback.textContent = result?.error || "Could not join the room.";
      return;
    }

    setJoined(result.name);
  });
}

socket.on("connect", () => {
  setConnectionState(true);
  updateTransport();
  socket.io.engine.on("upgrade", updateTransport);
  if (username) {
    joinRoom();
  }
});

socket.on("disconnect", () => {
  setConnectionState(false);
  joined = false;
  messageInput.disabled = true;
  sendButton.disabled = true;
  joinFeedback.textContent = "Connection lost. Reconnecting…";
  displayName.disabled = false;
  joinForm.querySelector("button").disabled = false;
});

socket.on("connect_error", () => {
  setConnectionState(false);
  connectionStatus.textContent = "Connection failed";
});

socket.on("connection_notice", ({ message }) => {
  joinFeedback.textContent = message;
});

socket.on("room_update", ({ users, count }) => {
  memberCount.textContent = `${count} ${count === 1 ? "person" : "people"} here`;
});

socket.on("system_message", ({ message, time }) => {
  addMessage({ text: message, time, system: true });
});

socket.on("chat_message", (message) => {
  addMessage(message);
});

socket.on("demo_error", ({ message }) => {
  joinFeedback.textContent = message;
});

joinForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = displayName.value.trim();
  if (!name) {
    joinFeedback.textContent = "Enter a display name to join.";
    return;
  }

  username = name;
  joinRoom();
});

messageForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = messageInput.value.trim();
  if (!joined || !text) {
    return;
  }

  socket.emit("chat_message", { text });
  messageInput.value = "";
  messageInput.focus();
});
