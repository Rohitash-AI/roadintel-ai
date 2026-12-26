"""RoadIntel AI FastAPI backend."""
import os
import base64
import tempfile
from contextlib import asynccontextmanager

import cv2
import numpy as np
from fastapi import FastAPI, HTTPException, UploadFile, File, status
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from ultralytics import YOLO

from ml.severity.severity_estimator import calculate_severity
from app.backend.database import init_db, log_detection, get_all_detections, get_stats
from app.backend.exif_utils import extract_gps

# Model configuration
MODEL_PATH = os.getenv("MODEL_PATH", "artifacts/models/road_damage_baseline/best.pt")
MODEL = None


class DetectionResponse(BaseModel):
    filename: str
    detections: list
    total_detections: int


class Detection(BaseModel):
    class_id: int
    confidence: float
    box: list[float]
    class_name: str


def load_model():
    global MODEL
    if MODEL is None:
        MODEL = YOLO(MODEL_PATH)
    return MODEL


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    load_model()
    init_db()
    yield
    # Shutdown (nothing to clean)


app = FastAPI(title="RoadIntel AI Backend", version="1.0.0", lifespan=lifespan)


@app.get("/health")
async def health_check():
    try:
        load_model()
        return {"status": "healthy", "model": "loaded"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Model load failed: {e}",
        )


@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    """Upload a road image, run YOLO inference, return detection data + annotated image."""
    # Basic file validation
    if not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing filename")
    if not file.filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported file type. Allowed: .jpg, .jpeg, .png, .bmp",
        )

    # Save to temp
    contents = await file.read()
    ext = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp.write(contents)
        temp_path = tmp.name

    # Validate that the file is a readable image
    img = cv2.imread(temp_path)
    if img is None:
        os.unlink(temp_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File is not a valid image or is corrupted",
        )

    # Extract GPS from EXIF (if any)
    lat, lon = extract_gps(temp_path)

    # Run inference
    model = load_model()
    results = model.predict(temp_path, conf=0.25)
    detections = []
    for res in results:
        if res.boxes is not None and len(res.boxes) > 0:
            for box in res.boxes:
                cls_id = int(box.cls.item())
                conf_score = float(box.conf.item())
                # Parse box data
                x1, y1, x2, y2 = [float(v) for v in box.xyxy[0].tolist()]
                area = (x2 - x1) * (y2 - y1)
                img_w, img_h = res.imsz
                area_ratio = area / (img_w * img_h)
                # Severity estimation (heuristic)
                score, level = calculate_severity(area_ratio, conf_score, cls_id)
                det = {
                    "class_id": cls_id,
                    "class_name": res.names[cls_id],
                    "confidence": round(conf_score, 3),
                    "box": [round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1)],
                    "area_ratio": round(area_ratio, 4),
                    "severity_score": score,
                    "severity_level": level,
                }
                detections.append(det)
                # Log to SQLite
                try:
                    log_detection(file.filename, det, lat, lon)
                except Exception:
                    pass  # logging must not break the API

    # Annotate image for frontend
    first_res = results[0] if results else None
    if first_res is not None and first_res.boxes is not None and len(first_res.boxes) > 0:
        annotated = first_res.plot()
    else:
        annotated = img
    ok, buf = cv2.imencode(".jpg", annotated)
    annotated_b64 = base64.b64encode(buf.tobytes()).decode("utf-8") if ok else None

    # Cleanup
    os.unlink(temp_path)

    return {
        "filename": file.filename,
        "detections": detections,
        "total_detections": len(detections),
        "annotated_image_base64": annotated_b64,
        "gps": {"latitude": lat, "longitude": lon},
    }


@app.post("/detect")
async def detect_image(file: UploadFile = File(...)):
    """Return annotated result image (JPEG bytes)."""
    if not file or not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file")
    contents = await file.read()
    ext = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp.write(contents)
        temp_path = tmp.name
    model = load_model()
    results = model.predict(temp_path, conf=0.25)
    annotated = (
        results[0].plot()
        if results[0].boxes is not None and len(results[0].boxes) > 0
        else cv2.imread(temp_path)
    )
    ok, buf = cv2.imencode(".jpg", annotated)
    os.unlink(temp_path)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to annotate image",
        )
    return StreamingResponse(iter([buf.tobytes()]), media_type="image/jpeg")


@app.get("/detections")
async def list_detections():
    """Return all logged detections from SQLite."""
    return {"detections": get_all_detections()}


@app.get("/stats")
async def stats_endpoint():
    """Return aggregate detection statistics."""
    return {"stats": get_stats()}
