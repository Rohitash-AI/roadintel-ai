"""API endpoint tests using FastAPI TestClient (no running server needed)."""
import os
import sys
import io

import cv2
import numpy as np
import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, os.getcwd())

from app.backend.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def _make_jpeg_bytes(w=64, h=64):
    img = (np.random.rand(h, w, 3) * 255).astype("uint8")
    ok, buf = cv2.imencode(".jpg", img)
    assert ok
    return buf.tobytes()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_upload_valid_image(client):
    data = _make_jpeg_bytes()
    r = client.post(
        "/upload-image",
        files={"file": ("road.jpg", io.BytesIO(data), "image/jpeg")},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["filename"] == "road.jpg"
    assert "detections" in body
    assert "annotated_image_base64" in body


def test_upload_invalid_extension(client):
    r = client.post(
        "/upload-image",
        files={"file": ("notes.txt", io.BytesIO(b"hello"), "text/plain")},
    )
    assert r.status_code == 400
    assert "Unsupported file type" in r.json()["detail"]


def test_upload_corrupted_image(client):
    r = client.post(
        "/upload-image",
        files={"file": ("fake.jpg", io.BytesIO(b"not really an image"), "image/jpeg")},
    )
    assert r.status_code == 400


def test_detections_endpoint(client):
    r = client.get("/detections")
    assert r.status_code == 200
    assert "detections" in r.json()


def test_stats_endpoint(client):
    r = client.get("/stats")
    assert r.status_code == 200
    assert "stats" in r.json()
