from flask import Flask, render_template, jsonify
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def index():
    return render_template(
        "index.html",
        project="FloristHub",
        author="Syifa Nurzimah",
        nim="25832074009",
        hostname=socket.gethostname(),
        timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S WIB"),
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "project": "FloristHub",
        "nim": "25832074009",
        "hostname": socket.gethostname()
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
