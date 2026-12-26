# PROGRESS LOG: RoadIntel AI

## 2026-12-25 (Session 2): Dataset, Baseline Training, Backend & Tests

### Phase 3: Dataset Preparation (Completed)
- Downloaded RDD2022 India subset (~504MB) from Kaggle mirror `shagunkumari123/rdd2022-india-raw` (official Figshare link blocked by WAF).
- Extracted 1,000-image sample (images + PASCAL VOC XMLs) to `data/processed/rdd2022_india_sample/`.
- **Class mapping** (8 RDD codes → our 4 target classes):
  - Longitudinal: D00, D01 | Transverse: D40, D43, D44 | Alligator: D10, D11 | Pothole: D20
- Wrote `scripts/convert_voc_to_yolo.py`: converts XML → YOLO txt (normalized cx/cy/w/h). 1,000 labels converted.
- Wrote `scripts/prepare_splits.py`: 800 train / 200 val split (seed=42) at `data/processed/road_damage_yolo/`.
- Created `configs/dataset.yaml` with absolute paths (relative paths failed on Windows).

### Phase 4: ML Pipeline (Baseline complete)
- Trained `yolov8n` baseline: 10 epochs, imgsz=640, batch=8, workers=0 (Windows multiprocessing fix).
- **Real baseline metrics (epoch 10)**: mAP50 = 0.128, precision = 0.171, recall = 0.162. *(Low — expected for 10 epochs on 1k images; will improve with more data/epochs.)*
- Weights saved to `artifacts/models/road_damage_baseline/best.pt`.
- Inference script `ml/inference/predict.py` verified working (14ms/image on GPU).
- Evaluation artifacts copied to `reports/evaluation/` (results.csv, confusion matrix, PR curve).

### Phase 5: Severity Estimation (v1 heuristic)
- `ml/severity/severity_estimator.py`: score = area_ratio*50 + confidence*30 + class_weight*10.
- Clearly a heuristic (not ML-validated); documented as experimental.

### Phase 6: Backend (FastAPI) — core endpoints working
- `app/backend/main.py`: `/health`, `/upload-image`, `/detect`.
- **Verified live**: health 200, valid image upload 200, invalid file type 400.
- Fixed: corrupted image files now rejected with 400 (added cv2.imread validation).

### Phase 3 (continued): Full dataset
- Extracted the full RDD2022 India training set (7,706 images + XMLs) to `data/processed/rdd2022_india_full/`.
- Converted all 7,706 XMLs to YOLO labels with the **correct** class mapping (D00/D01→0, D10/D11→1, D20→2, D40/D43/D44→3).
- Split full dataset: 6,164 train / 1,542 val → `data/processed/road_damage_yolo_full/` (seed=42, no leakage).
- Corrected dataset config path in `configs/dataset.yaml`.

### Phase 3 (EDA)
- `scripts/eda_dataset.py` run: 1,000 images, 1,091 annotations, class counts (D40: 276, D20: 276, D00: 190, D44: 116, D01: 21, D43: 11, D10: 10, D11: 6, D50: 5). Charts saved to `reports/charts/`.
- Class definitions confirmed: D00/D01=Longitudinal, D10/D11=Transverse, D20=Alligator, D40/D43/D44=Pothole/road surface.

### Phase 3/4 fix
- Fixed class mapping (earlier version had D40/D43/D44 as Transverse — wrong per RDD2022 spec).
- Added `__init__.py` files to packages so imports work.

### Phase 8: Testing (first suite green)
- `tests/test_pipeline.py`: 6/6 passed (imports, dataset config, label format, severity, preprocessing, API health).

### Current State (Session 3, Dec 26)
- Full RDD2022 India training set extracted (7,706 images + XMLs → `data/processed/rdd2022_india_full/`).
- All 7,706 XMLs converted to YOLO labels with correct class mapping; split 6,164 train / 1,542 val → `data/processed/road_damage_yolo_full/`.
- Production training running: `ml/training/train_production.py` (yolov8n, 30 epochs, batch=16, mosaic=1.0). Currently epoch 8/30, mAP50 improving (0.068 → 0.190). Weights saved to `runs/detect/.../road_damage_production/weights/`.
- EDA completed via `scripts/eda_dataset.py` — charts saved to `reports/charts/`.
- Phase 6 complete: SQLite (`database.py`), EXIF GPS extraction (`exif_utils.py`), FastAPI `/detections`/`/stats` endpoints — all verified via API (200 OK).
- Phase 7 complete: Streamlit frontend `app/frontend/app.py` with tabs (Analyze, Statistics, Damage Map, About).
- Phase 8: 11 Pytest tests passing (added database, EXIF, report tests).
- Phase 9: README updated; GitHub publishing pending your confirmation.

### Next Actions
- Wait for production training (30 epochs) to finish, then copy weights to `artifacts/models/`.
- GitHub repo init + push (needs your confirmation).
- Final deployment docs + demo screenshots.
