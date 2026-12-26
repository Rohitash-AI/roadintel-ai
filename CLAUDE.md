# CLAUDE.md - RoadIntel AI Project Guide

This document defines the development environment, coding standards, and common workflows for the RoadIntel AI project.

## 🛠 Project Environment
- **Python**: 3.12.8
- **Platform**: Windows 11 (MINGW64 / Git Bash)
- **Primary GPU**: NVIDIA GeForce RTX 3050 6GB
- **ML Framework**: PyTorch 2.14.1+cu126
- **Object Detection**: Ultralytics YOLOv8/11

## 📂 Project Structure Highlights
- `app/backend`: FastAPI server. Entry point: `app/backend/main.py`.
- `app/frontend`: Streamlit UI. Entry point: `app/frontend/app.py`.
- `ml/`: Core ML modules (training, inference, severity).
- `data/`: Local data storage. **Never commit raw data.**
- `artifacts/`: Model weights (`.pt`). **Never commit large weight files.**

## 💻 Commands
- **Install Dependencies**: `pip install -r requirements.txt`
- **Run Backend**: `uvicorn app.backend.main:app --reload`
- **Run Frontend**: `streamlit run app.frontend/app.py`
- **Run Tests**: `pytest`
- **Train Model**: `python ml/training/train.py`
- **Inference**: `python ml/inference/predict.py --source <path>`

## 📝 Coding Standards
- **Style**: PEP 8 compliant.
- **Type Hints**: Use Python type hints for all function signatures.
- **Docstrings**: Google-style docstrings for modules and classes.
- **Error Handling**: Use explicit try-except blocks with logging.
- **ML Best Practices**: 
  - Log experiments (metrics, configs).
  - Use reproducible seeds.
  - Implement checkpointing.

## 🔒 Security & Privacy
- Never commit `.env` files or API keys.
- Sensitive data in `data/` is ignored by `.gitignore`.
- Licenses for third-party datasets must be respected.
