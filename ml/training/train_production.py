from ultralytics import YOLO

def train_production():
    # Load pretrained nano (fastest for inference)
    model = YOLO('yolov8n.pt')

    # Production config
    results = model.train(
        data='configs/dataset.yaml',
        epochs=30,             # 30 epochs for a solid balance
        imgsz=640,
        batch=16,              # Optimized for 6GB VRAM
        patience=5,            # Early stopping
        device=0,
        workers=0,             # Windows-stable
        project='artifacts/models',
        name='road_damage_production',
        mosaic=1.0,            # Stronger augmentation for robustness
        val=True
    )
    print("Production training complete.")

if __name__ == '__main__':
    train_production()
