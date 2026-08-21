"""A tiny web service we'll carry through the whole DevOps pipeline.

Kept deliberately small so the focus stays on DevOps (packaging, shipping,
running it) rather than on application code.
"""
import os

from flask import Flask, jsonify
import redis

app = Flask(__name__)

# Connect to Redis. The hostname comes from an environment variable, NOT
# hardcoded — so the SAME code runs everywhere. On your machine REDIS_HOST is
# unset and defaults to "localhost"; in docker-compose we set it to "redis"
# (the name of the Redis service) and Compose's built-in DNS resolves that to
# the right container. Passing config via environment variables like this is a
# core "12-factor app" principle — config lives in the environment, not the code.
cache = redis.Redis(
    host=os.environ.get("REDIS_HOST", "localhost"),
    port=6379,
    socket_connect_timeout=2,
)


@app.route("/")
def hello():
    return jsonify(message="Hello, DevOps!")


@app.route("/health")
def health():
    # A dedicated health endpoint is a DevOps staple: CI, Docker, and
    # Kubernetes will all poll something like this to know the app is alive.
    return jsonify(status="ok")


@app.route("/count")
def count():
    # Increment a counter stored in Redis — a SEPARATE container. This is the
    # whole point of Module 3: two containers cooperating over a network. The
    # state (the count) lives in Redis, so it survives even if the web
    # container restarts — your first taste of separating a stateless app from
    # a stateful data store, a pattern you'll see everywhere in real systems.
    try:
        hits = cache.incr("hits")
        return jsonify(count=hits)
    except redis.exceptions.RedisError:
        # Fail clearly instead of dumping a 500 stack trace on the user.
        return jsonify(error="cache unavailable — is Redis running?"), 503


if __name__ == "__main__":
    # host="0.0.0.0" makes the server reachable from outside the container
    # later (not just localhost inside it). Port 5000 by convention for Flask.
    app.run(host="0.0.0.0", port=5000)
