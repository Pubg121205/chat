from flask import Flask, render_template, request
from flask_socketio import SocketIO, send

app = Flask(__name__)

app.config["SECRET_KEY"] = "secret"

socketio = SocketIO(
    app,
    cors_allowed_origins="*"
)

users = {}

@app.route("/")
def home():
    return render_template("index.html")


@socketio.on("join")
def handle_join(username):

    users[request.sid] = username

    send(
        {
            "user": "SYSTEM",
            "message": f"{username} joined the chat"
        },
        broadcast=True
    )


@socketio.on("message")
def handle_message(data):

    username = users.get(request.sid)

    send(
        {
            "user": username,
            "message": data
        },
        broadcast=True
    )


@socketio.on("disconnect")
def disconnect():

    username = users.get(request.sid)

    if username:

        send(
            {
                "user": "SYSTEM",
                "message": f"{username} left the chat"
            },
            broadcast=True
        )

        del users[request.sid]


if __name__ == "__main__":
    socketio.run(
        app,
        host="0.0.0.0",
        port=5000
    )