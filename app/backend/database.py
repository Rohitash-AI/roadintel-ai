"""SQLite database module for detection logging."""
import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.getenv("DB_PATH", "roadintel.db")


def init_db():
    """Create the detections table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            filename TEXT NOT NULL,
            class_id INTEGER NOT NULL,
            class_name TEXT NOT NULL,
            confidence REAL NOT NULL,
            box TEXT NOT NULL,
            area_ratio REAL,
            severity_score REAL,
            severity_level TEXT,
            latitude REAL,
            longitude REAL
        )
    """)
    conn.commit()
    conn.close()


def log_detection(filename, detection, latitude=None, longitude=None):
    """Insert a single detection record."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """INSERT INTO detections
           (timestamp, filename, class_id, class_name, confidence, box,
            area_ratio, severity_score, severity_level, latitude, longitude)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            datetime.now().isoformat(),
            filename,
            detection["class_id"],
            detection["class_name"],
            detection["confidence"],
            json.dumps(detection["box"]),
            detection.get("area_ratio"),
            detection.get("severity_score"),
            detection.get("severity_level"),
            latitude,
            longitude,
        ),
    )
    conn.commit()
    conn.close()


def get_all_detections():
    """Return all logged detections as a list of dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM detections ORDER BY timestamp DESC")
    rows = [dict(r) for r in c.fetchall()]
    conn.close()
    return rows


def get_stats():
    """Return aggregate statistics."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        SELECT class_name, COUNT(*) as count, AVG(confidence) as avg_conf
        FROM detections GROUP BY class_name
    """)
    stats = [{"class_name": r[0], "count": r[1], "avg_conf": r[2]} for r in c.fetchall()]
    conn.close()
    return stats
