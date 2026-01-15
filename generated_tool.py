import base64
import threading
from flask import Flask, request, Response
import subprocess
import sys
import time

# Server code
app = Flask(__name__)
commands = {}
command_lock = threading.Lock()

@app.route('/send_command', methods=['POST'])
def send_command():
    cmd = base64.b64decode(request.json["command"]).decode('utf-8')
    with command_lock:
        commands[request.json["id"]] = cmd
    return Response("Command received", status=200)

@app.route('/status', methods=['GET'])
def check_status():
    return {"status": bot_thread.is_alive()}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)

# Bot code
def bot(command_id):
    global commands
    while True:
        with command_lock:
            if command_id in commands:
                install_cmd = commands[command_id]
                exec(install_cmd)  # This is dangerous! Use with caution.
            time.sleep(1)

# Start the Flask server and the bot in a separate thread
if __name__ == "__main__":
    threading.Thread(target=app.run, kwargs={'debug': True}).start()
    bot_thread = threading.Thread(target=bot, args=(1,))  # Use a unique ID for each instance
    bot_thread.start()