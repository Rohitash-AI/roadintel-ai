# RoadIntel AI — Final Project Report

## Executive Summary
RoadIntel AI is a complete machine learning platform for detecting and classifying road damage from photographs. It uses YOLOv8 (Ultralytics) on the RDD2022 India subset, provides heuristic severity estimation, a FastAPI backend with SQLite logging and EXIF GPS extraction, and a Streamlit dashboard.

## Key Metrics
- **Dataset**: RDD2022 India (7,706 training images, 1,542 validation images)
- **Classes**: 4 (longitudinal crack, transverse crack, alligator crack, pothole)
- **Model**: YOLOv8n (nano, 30 epochs, imgsz=640, batch=16, mosaic=1.0)
- **Framework**: PyTorch 2.14.1+cu126, CUDA 12.6

## Project Components
| Component | Location | Description |
|-----------|----------|-------------|
| Training | `ml/training/` | `train.py` (baseline), `train_production.py` |
| Inference | `ml/inference/` | `predict.py` |
| Severity | `ml/severity/` | `severity_estimator.py` (heuristic) |
| Backend | `app/backend/` | FastAPI (`main.py`, `database.py`, `exif_utils.py`) |
| Frontend | `app/frontend/` | Streamlit (`app.py`) |
| Scripts | `scripts/` | VOC→YOLO conversion, EDA, split prep |
| Tests | `tests/` | 11 Pytest tests |
| Docs | `docs/` | Roadmap, Progress, Decisions, LEARNING_NOTES, DEPLOYMENT |

## API Endpoints
- `GET /health` — service health
- `POST /upload-image` — upload image, get detections + annotated image (base64) + GPS
- `POST /detect` — returns annotated JPEG stream
- `GET /detections` — all logged detections (SQLite)
- `GET /stats` — aggregate detection stats

## Severity System
Heuristic v1: score = area_ratio*50 + confidence*30 + class_weight*10. Levels: Low (<35), Medium (35–60), High (>60). Not physically validated.

## Known Limitations
- Severity is heuristic (not ML-validated).
- GPU required for training; free hosting tiers typically lack GPU.
- Dataset not committed to Git (per license/size).

## Next Steps
- Tune model (epoch 30 complete, more data, larger model).
- Add Folium interactive map for GPS detections.
- Publish to GitHub (pending your confirmation).
