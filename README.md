# RoadIntel AI: Advanced Road Damage Detection System

RoadIntel AI is an industry-grade machine learning platform designed to detect, classify, and assess road damage from imagery. It leverages state-of-the-art computer vision models (YOLO) to identify common pavement distresses such as longitudinal cracks, transverse cracks, alligator cracks, and potholes.

## 🚀 Key Features

- **Automated Damage Detection**: High-precision identification of four road damage classes: longitudinal cracks, transverse cracks, alligator cracks, and potholes.
- **Severity Estimation**: Heuristic-based severity scoring (Low, Medium, High) based on damage area, confidence, and class weight.
- **RESTful API**: FastAPI backend with `/health`, `/upload-image`, `/detect`, `/detections`, `/stats` endpoints.
- **Input Validation & Error Handling**: Validates image formats and rejects corrupted uploads.
- **SQLite Logging**: Every detection is logged with timestamp, class, confidence, severity, and GPS (EXIF) metadata.
- **Interactive Dashboard**: Streamlit interface for image upload, annotated results, statistics tables, damage map, and session history.
- **Maintenance Reports**: Text/Markdown report generation for damage logs.
- **Testing**: 17 Pytest tests passing (imports, dataset config, label format, severity, database, EXIF, reports, API endpoints).

## 🛠️ Tech Stack

- **Deep Learning**: PyTorch 2.14.1+cu126, Ultralytics YOLOv8n
- **Computer Vision**: OpenCV, NumPy
- **Data Engineering**: Pandas, Scikit-learn
- **Backend**: FastAPI, Uvicorn, SQLite
- **Frontend**: Streamlit, Plotly, Folium
- **Testing**: Pytest

## 📁 Project Structure

```text
├── app/
│   ├── backend/        # FastAPI server (main.py, database.py, exif_utils.py)
│   └── frontend/       # Streamlit dashboard (app.py)
├── artifacts/          # Model weights (.pt) — not committed to Git
├── configs/            # Training configs (dataset.yaml)
├── data/               # Raw + processed datasets — not committed to Git
├── docs/               # Technical documentation (ROADMAP, PROGRESS, CLAUDE.md)
├── ml/                 # ML pipeline (training, inference, severity, reports)
├── scripts/            # Conversion (VOC→YOLO), EDA, splits
├── tests/              # Pytest suite (11 tests)
├── notebooks/          # Jupyter notebooks for exploration
└── reports/            # Charts and evaluation artifacts
```

## 🚦 Getting Started

### Prerequisites

- Python 3.12+
- NVIDIA GPU (RTX 3050+ recommended) with CUDA support

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/roadintel-ai.git
   cd roadintel-ai
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the App

1. **Start the FastAPI backend**:
   ```bash
   uvicorn app.backend.main:app --reload
   ```
   - Health: `http://127.0.0.1:8000/health`
   - API docs: `http://127.0.0.1:8000/docs`

2. **Start the Streamlit frontend**:
   ```bash
   streamlit run app/frontend/app.py
   ```
   - Dashboard: `http://localhost:8501`

3. **Run tests**:
   ```bash
   pytest
   ```

4. **Train (production)**:
   ```bash
   python ml/training/train_production.py
   ```

## 📊 Dataset

This project uses the **RDD2022 (Road Damage Dataset 2022)**, specifically the India subset. RDD2022 is a multi-national dataset released as part of the IEEE BigData Cup / CRDDC'2022.

**Dataset download**: The official server is currently blocked by a WAF in this environment. We used the Kaggle mirror `shagunkumari123/rdd2022-india-raw` (~504 MB). Dataset files are kept locally and ignored by Git (see `.gitignore`).

**Class mapping** (RDD2022 CRDDC-2022 codes → YOLO IDs):
- D00/D01 → **0: longitudinal_crack**
- D10/D11 → **1: transverse_crack**
- D20 → **2: alligator_crack**
- D40/D43/D44 → **3: pothole**

## ☁️ Deployment

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for local, Streamlit Cloud, Render.com, and Docker deployment options.

## ⚖️ License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

**Note on third-party components:** Ultralytics YOLO is licensed under the AGPL-3.0. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for details.

## 👨‍💻 Author

**Rohitash Sharma**
B.Tech Computer Science Student | ML Enthusiast

---
