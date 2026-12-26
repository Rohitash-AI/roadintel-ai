# RoadIntel AI — System Architecture

```text
┌─────────────────────────────────────────────────────────────────────┐
│                         RoadIntel AI                                │
├─────────────────┬───────────────────────┬───────────────────────────┤
│   FRONTEND      │       BACKEND         │          ML PIPELINE      │
│                 │                       │                           │
│  Streamlit UI   │   FastAPI Server      │   YOLOv8n (PyTorch)       │
│  (port 8501)    │   (port 8000)         │                           │
│                 │                       │                           │
│  • Upload image │  • /health            │  • Training               │
│  • Annotated    │  • /upload-image      │    ml/training/             │
│    results      │  • /detect            │  • Inference              │
│  • Detection    │  • /detections (SQL)  │    ml/inference/            │
│    tables       │  • /stats             │  • Severity heuristic     │
│  • Severity     │  • SQLite + EXIF GPS  │    ml/severity/             │
│    charts       │                       │    ml/reports/              │
│  • Folium map   │                       │                           │
│  • Download     │                       │                           │
│    reports      │                       │                           │
│                 │                       │                           │
└─────────────────┴───────────────────────┴───────────────────────────┘

Data Flow:
  User uploads image → Frontend → Backend /upload-image
    → YOLOv8n inference → detections + annotated image
    → Severity heuristic → score & level
    → SQLite logging + EXIF GPS extraction
    → Response: JSON (detections, annotated base64 image, GPS)

External:
  - RDD2022 India dataset (7,706 images) → training
  - Kaggle mirror (Figshare official blocked by WAF)
  - Streamlit Cloud / Render.com for free hosting
```

## Component Details

| Layer | Technology | Role |
|-------|-----------|------|
| ML Training | PyTorch, Ultralytics YOLOv8n | Fine-tune on RDD2022 India |
| Backend | FastAPI, Uvicorn | REST API, model serving |
| Database | SQLite | Detection logging |
| EXIF | Pillow | GPS extraction from images |
| Frontend | Streamlit | Interactive dashboard |
| Charts | Plotly | Severity/class distribution |
| Map | Folium | Damage geolocation map |
| Testing | Pytest | 11 tests covering core modules |

## Deployment Options

1. **Local**: `uvicorn app.backend.main:app --reload` + `streamlit run app/frontend/app.py`
2. **Streamlit Cloud**: Frontend only (free)
3. **Render.com**: Backend web service + SQLite disk (free tier)
4. **Docker**: Containerized backend