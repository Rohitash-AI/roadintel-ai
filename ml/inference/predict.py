from ultralytics import YOLO
import sys
import os

def predict_image(image_path, weights='artifacts/models/road_damage_baseline/best.pt', conf=0.25):
    model = YOLO(weights)
    results = model.predict(image_path, conf=conf)
    for res in results:
        # res.plot() is for visualization
        # res.boxes is for data
        if res.boxes is not None and len(res.boxes) > 0:
            for box in res.boxes:
                cls_id = int(box.cls.item())
                conf_score = float(box.conf.item())
                print(f"Detected class {cls_id} with confidence {conf_score:.2f}")
        else:
            print("No damage detected.")
    return results

if __name__ == '__main__':
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        if os.path.exists(image_path):
            predict_image(image_path)
        else:
            print(f"Image not found: {image_path}")
    else:
        print("Usage: python predict.py <image_path>")
