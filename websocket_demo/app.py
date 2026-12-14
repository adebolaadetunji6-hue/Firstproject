from datetime import datetime

from flask import Flask, render_template, request
from flask_socketio import SocketIO


app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading")
participants = {}


def current_time():
    return datetime.now().astimezone().strftime("%H:%M:%S")


def send_roster():
    names = sorted(participants.values(), key=str.casefold)
    socketio.emit("room_update", {"users": names, "count": len(names)})


def send_notice(message):
    socketio.emit("system_message", {"message": message, "time": current_time()})


@app.route("/")
def home():
    return render_template("index.html")


@socketio.on("connect")
def handle_connect():
    socketio.emit(
        "connection_notice",
        {"message": "Connected. Choose a display name to join the room."},
        to=request.sid,
    )


@socketio.on("join_classroom")
def handle_join_classroom(payload):
    name = payload.get("name") if isinstance(payload, dict) else None
    if not isinstance(name, str) or not name.strip():
        return {"ok": False, "error": "Enter a display name to join."}

    name = name.strip()
    if len(name) > 24:
        return {"ok": False, "error": "Display names must be 24 characters or fewer."}

    previous_name = participants.get(request.sid)
    participants[request.sid] = name
    send_roster()
    if previous_name is None:
        send_notice(f"{name} joined the room.")
    elif previous_name != name:
        send_notice(f"{previous_name} is now {name}.")

    return {"ok": True, "name": name}


@socketio.on("chat_message")
def handle_chat_message(payload):
    name = participants.get(request.sid)
    if name is None:
        socketio.emit(
            "demo_error",
            {"message": "Join the room before sending a message."},
            to=request.sid,
        )
        return

    text = payload.get("text") if isinstance(payload, dict) else None
    if not isinstance(text, str) or not text.strip():
        socketio.emit(
            "demo_error",
            {"message": "Type a message before sending."},
            to=request.sid,
        )
        return

    text = text.strip()
    if len(text) > 500:
        socketio.emit(
            "demo_error",
            {"message": "Messages must be 500 characters or fewer."},
            to=request.sid,
        )
        return

    socketio.emit(
        "chat_message",
        {"name": name, "text": text, "time": current_time()},
    )


@socketio.on("disconnect")
def handle_disconnect():
    name = participants.pop(request.sid, None)
    if name is not None:
        send_roster()
        send_notice(f"{name} left the room.")


if __name__ == "__main__":
    socketio.run(
        app,
        host="127.0.0.1",
        port=5050,
        debug=True,
        use_reloader=False,
        allow_unsafe_werkzeug=True,
    )
