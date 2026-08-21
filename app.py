"""A tiny web service we'll carry through the whole DevOps pipeline.

Kept deliberately small so the focus stays on DevOps (packaging, shipping,
running it) rather than on application code.
"""
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hello():
    return jsonify(message="Hello, DevOps!")


@app.route("/health")
def health():
    # A dedicated health endpoint is a DevOps staple: CI, Docker, and
    # Kubernetes will all poll something like this to know the app is alive.
    return jsonify(status="ok")


if __name__ == "__main__":
    # host="0.0.0.0" makes the server reachable from outside the container
    # later (not just localhost inside it). Port 5000 by convention for Flask.
    app.run(host="0.0.0.0", port=5000)
