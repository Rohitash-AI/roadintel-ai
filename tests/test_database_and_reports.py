"""Tests for database, EXIF, and report generation modules."""
import os
import sys
import sqlite3
import tempfile

sys.path.insert(0, os.getcwd())

from app.backend.database import init_db, log_detection, get_all_detections, get_stats
from ml.reports.generate_report import generate_report


TEST_DB = os.path.join(tempfile.gettempdir(), "test_roadintel.db")


def test_init_db_creates_table(tmp_path):
    db_path = tmp_path / "test.db"
    # We need to patch DB_PATH before init
    import app.backend.database as db_mod
    original = db_mod.DB_PATH
    db_mod.DB_PATH = str(db_path)
    try:
        db_mod.init_db()
        conn = sqlite3.connect(str(db_path))
        c = conn.cursor()
        c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='detections'")
        assert c.fetchone() is not None
        conn.close()
    finally:
        db_mod.DB_PATH = original


def test_log_and_fetch_detection(tmp_path):
    import app.backend.database as db_mod
    original = db_mod.DB_PATH
    db_mod.DB_PATH = str(tmp_path / "test.db")
    try:
        db_mod.init_db()
        det = {
            "class_id": 3,
            "class_name": "pothole",
            "confidence": 0.9,
            "box": [10, 10, 50, 50],
            "area_ratio": 0.01,
            "severity_score": 40.0,
            "severity_level": "Medium",
        }
        db_mod.log_detection("test.jpg", det, 28.61, 77.20)
        rows = db_mod.get_all_detections()
        assert len(rows) == 1
        assert rows[0]["class_name"] == "pothole"
        assert rows[0]["latitude"] == 28.61
        stats = db_mod.get_stats()
        assert stats[0]["count"] == 1
    finally:
        db_mod.DB_PATH = original


def test_report_generation_string_mode():
    results = [
        {
            "filename": "img1.jpg",
            "total_detections": 2,
            "detections": [
                {"class_name": "pothole", "confidence": 0.9, "severity_level": "High"},
                {"class_name": "alligator_crack", "confidence": 0.7, "severity_level": "Medium"},
            ],
        }
    ]
    text = generate_report(results)
    assert "img1.jpg" in text
    assert "pothole" in text
    assert "Total detections: 2" in text


def test_report_generation_file_mode(tmp_path):
    results = [
        {
            "filename": "img2.jpg",
            "total_detections": 0,
            "detections": [],
        }
    ]
    out = tmp_path / "report.txt"
    result_path = generate_report(results, str(out))
    assert os.path.exists(result_path)


def test_exif_no_gps(tmp_path):
    import cv2
    import numpy as np
    from app.backend.exif_utils import extract_gps

    img = (np.random.rand(50, 50, 3) * 255).astype("uint8")
    p = str(tmp_path / "no_gps.jpg")
    cv2.imwrite(p, img)
    lat, lon = extract_gps(p)
    assert lat is None and lon is None
