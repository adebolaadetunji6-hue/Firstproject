# Standalone WebSocket classroom demo

This mini-project is separate from the main Flask application. It has its own server, page, assets, and dependency list; it does not change the root app, database, or root `requirements.txt`.

## Run on Windows

From the project root in PowerShell, create an isolated environment for the demo and install only its dependencies there:

```powershell
& ".\venv\Scripts\python.exe" -m venv ".\websocket_demo\.venv"
& ".\websocket_demo\.venv\Scripts\python.exe" -m pip install -r ".\websocket_demo\requirements.txt"
& ".\websocket_demo\.venv\Scripts\python.exe" ".\websocket_demo\app.py"
```

Open [http://127.0.0.1:5050](http://127.0.0.1:5050) in two browser tabs. Join each tab with a different name, then send a message. The server is bound to the local machine and uses port `5050`, separate from the main app.

To run the focused event tests:

```powershell
& ".\websocket_demo\.venv\Scripts\python.exe" -m unittest discover -s ".\websocket_demo" -p "test_*.py"
```

## Teaching points

- The browser creates a persistent Socket.IO connection when the page loads.
- The client emits named events such as `join_classroom` and `chat_message`.
- Python handlers decorated with `@socketio.on(...)` process those events.
- `socketio.emit(...)` pushes room updates and messages to connected browsers; no page refresh is needed.
- Socket.IO provides event and reconnection features on top of WebSocket, and can fall back to HTTP long-polling. The page shows the active transport.

This is a local teaching example, not a production chat service. It keeps participant state in memory and does not include authentication or persistent message storage.
