from ultralytics import YOLO
import os

def train():
    # Load YOLOv8n (nano) - fast and lightweight for RTX 3050
    model = YOLO('yolov8n.pt')

    # Training
    results = model.train(
        data='configs/dataset.yaml',
        epochs=10,
        imgsz=640,
        batch=8, # Reduced batch size for stability
        device=0,
        workers=0, # Disable multiprocessing for Windows stability
        project='artifacts/models',
        name='road_damage_baseline'
    )
    print("Training complete.")

if __name__ == '__main__':
    train()
