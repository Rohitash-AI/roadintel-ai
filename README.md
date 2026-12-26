# RoadIntel AI

RoadIntel AI is an advanced AI-powered road intelligence platform designed to detect road damage from photographs, classify damage types, estimate damage severity, and generate intelligent maintenance reports.

## 🚀 Key Features

- **Automated Damage Detection**: High-precision identification of four road damage classes (longitudinal cracks, transverse cracks, alligator cracks, potholes).
- **Severity Estimation**: Heuristic-based severity scoring (Low, Medium, High) based on damage area, detection confidence, and class-specific weights.
- **RESTful API**: FastAPI backend providing endpoints for image upload, inference, and data management.
- **SQLite Logging**: Automated logging of every detection with timestamp, class, confidence, severity, and GPS (EXIF) metadata.
- **Interactive Dashboard**: Professional Streamlit interface for image analysis, detection results, statistics charts, and GPS-tagged damage maps.
- **Maintenance Reports**: Automated generation of text/markdown reports summarizing road conditions.
- **Testing**: Robust test suite with 17 tests (unit and integration tests for API, database, EXIF, and ML modules).

## 🛠️ Tech Stack

- **Deep Learning**: PyTorch 2.14.1+cu126, Ultralytics YOLOv8n
- **Computer Vision**: OpenCV, NumPy
- **Data Engineering**: Pandas, Scikit-learn
- **Backend**: FastAPI, Uvicorn, SQLite
- **Frontend**: Streamlit, Plotly, Folium
- **Testing**: Pytest

## 🚦 Getting Started

### Prerequisites

- Python 3.12+
- NVIDIA GPU with CUDA support (for accelerated training/inference)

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
   - Health check: `http://127.0.0.1:8000/health`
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

## 📊 Dataset

This project uses the **RDD2022 (Road Damage Dataset 2022)**, specifically the India subset (7,706 training images).

**Class Mapping** (RDD2022 CRDDC-2022 codes → YOLO IDs):
- D00/D01 → **0: longitudinal_crack**
- D10/D11 → **1: transverse_crack**
- D20 → **2: alligator_crack**
- D40/D43/D44 → **3: pothole**

## ⚖️ License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

**Note on third-party components:** Ultralytics YOLO is licensed under the AGPL-3.0. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for details.

## 👨‍💻 Author

**Rohitash Sharma**
B.Tech Computer Science Student | ML Enthusiast
