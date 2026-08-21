"""Automated tests. In DevOps these become the gate that CI runs on every
push — if a test fails, the pipeline stops and nothing ships.
"""
from app import app


def test_hello():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json()["message"] == "Hello, DevOps!"


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
