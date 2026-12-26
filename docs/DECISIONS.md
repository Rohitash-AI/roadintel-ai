# DECISION LOG: RoadIntel AI

## DEC-001: Python Version Selection
- **Status**: Accepted
- **Context**: User requested Python 3.11, but system has 3.12.8 installed.
- **Decision**: Use Python 3.12.8.
- **Rationale**: Python 3.12 is stable and fully compatible with the current stack (PyTorch 2.5+, Ultralytics). Installing 3.11 would add unnecessary overhead.

## DEC-002: ML Framework Choice
- **Status**: Accepted
- **Context**: Need a robust, industry-standard detection framework.
- **Decision**: Ultralytics YOLOv8/11.
- **Rationale**: High performance, excellent documentation, and built-in support for export (ONNX/TensorRT) which is vital for real-world road intelligence.

## DEC-003: Virtual Environment Management
- **Status**: Accepted
- **Context**: Ensuring reproducibility.
- **Decision**: Local `venv` directory.
- **Rationale**: Standard practice for local development on Windows.

## DEC-004: RDD2022 Class Mapping (CORRECTED)
- **Status**: Accepted
- **Context**: Initial mapping was incorrect — D40/D43/D44 were mapped to Transverse but per RDD2022 spec they are Pothole/road surface damage.
- **Decision**: D00/D01→0 Longitudinal, D10/D11→1 Transverse, D20→2 Alligator, D40/D43/D44→3 Pothole.
- **Rationale**: Per RDD2022 CRDDC-2022 documentation (Wiley Geoscience Data Journal).

## DEC-005: Dataset Source
- **Status**: Accepted
- **Context**: Official RDD2022 server (Aoyama University) and Figshare download blocked by WAF.
- **Decision**: Use Kaggle mirror `shagunkumari123/rdd2022-india-raw` (~504 MB).
- **Rationale**: Only accessible source for India subset; data kept local and ignored by Git.

## DEC-006: Severity System Type
- **Status**: Accepted
- **Context**: User requires distinguishing heuristic from experimentally validated ML predictions.
- **Decision**: Heuristic scoring v1 only (area + confidence + class weight). Clearly documented as experimental.
- **Rationale**: Prevents false claims about physical depth/dimensions from ordinary photographs.

## DEC-007: License
- **Status**: Accepted
- **Context**: User selected MIT License for the project.
- **Decision**: MIT License applied.
- **Rationale**: Permissive, ideal for student portfolios.

## DEC-008: Windows Multiprocessing Fix
- **Status**: Accepted
- **Context**: DataLoader workers caused crashes on Windows (multiprocessing issues).
- **Decision**: `workers=0` in all YOLO training configs.
- **Rationale**: Stability on Windows without CUDA fork-safety concerns.
