# LEARNING NOTES: Phase 1 & 2

## Python Engineering
- **Virtual Environments**: Using `venv` ensures that our project's libraries (like PyTorch) don't conflict with other Python projects on your Lenovo LOQ. It's like having a dedicated "toolbox" for every project.
- **Requirements**: `requirements.txt` acts as the manifest for our project, allowing others to recreate the exact environment.

## Computer Vision & Deep Learning
- **CUDA**: This is NVIDIA's parallel computing platform. Since you have an RTX 3050, we installed a specific version of PyTorch (`+cu126`) that can talk directly to your GPU's thousands of cores, making model training ~10-50x faster than a CPU.
- **YOLO (You Only Look Once)**: A state-of-the-art, real-time object detection system. We've verified `ultralytics` which provides a clean API for YOLOv8 and YOLO11.

## Project Architecture
- **Monorepo Structure**: We are organizing the "Brains" (`ml/`), "Engine" (`app/backend/`), and "Interface" (`app/frontend/`) in one place. This is great for small-to-medium industry projects.
- **Separation of Concerns**: By keeping `ml/training` separate from `app/backend`, we ensure that the logic for training a model doesn't clutter the logic for serving the model to users.
