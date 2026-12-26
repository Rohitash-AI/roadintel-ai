# Deployment Guide: RoadIntel AI

## Option 1: Local (Recommended for Development)

### Prerequisites
- Python 3.12+
- NVIDIA GPU with CUDA 12.x
- Git

### Steps

1. Clone the repo:
   ```bash
   git clone https://github.com/your-username/roadintel-ai.git
   cd roadintel-ai
   ```

2. Create venv:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. Install deps:
   ```bash
   pip install -r requirements.txt
   ```

4. Download YOLO weights (runs automatically on first launch) — or place your trained `.pt` at `artifacts/models/road_damage_production/best.pt`.

5. Start backend:
   ```bash
   uvicorn app.backend.main:app --reload
   ```

6. Start frontend (new terminal):
   ```bash
   streamlit run app/frontend/app.py
   ```

7. Open `http://localhost:8501` in your browser.

## Option 2: Streamlit Cloud (Free)

1. Push the repo to GitHub (exclude `data/`, `venv/`, `artifacts/models/*.pt`, `.env`).
2. Create account at [streamlit.io/cloud](https://streamlit.io/cloud).
3. Connect your GitHub repo.
4. Set entrypoint: `app/frontend/app.py`.
5. Note: Streamlit Cloud only hosts the frontend — you'll need to deploy the backend separately or call the backend API remotely.

## Option 3: Render.com (Free Tier — Backend + DB)

1. Create account at [render.com](https://render.com).
2. Connect GitHub repo.
3. Create a **Web Service**:
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.backend.main:app --host 0.0.0.0 --port $PORT`
4. Create a **Disk** for SQLite persistence (optional).
5. Set environment variables: `MODEL_PATH`, `DB_PATH`.

## Option 4: Railway / Fly.io / Hugging Face Spaces

Similar to Render — deploy FastAPI backend as a Docker container or Python web service.

### Docker (optional)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Notes for Free Hosting

- **Model weights**: Large `.pt` files (~6MB+ each) should not be stored in Git. Download them separately on the host, or use Git LFS.
- **Dataset**: Never upload the full RDD2022 dataset to GitHub.
- **SQLite**: Works on single-instance deploys but not across multiple pods/containers. Use PostgreSQL for multi-instance.
- **GPU**: Free tiers usually don't include GPU. Inference will run on CPU (slower but functional).
