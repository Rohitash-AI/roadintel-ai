from ultralytics import YOLO
import numpy as np

def calculate_severity(box_area_ratio, confidence, class_id):
    """
    Experimental Severity Scoring System:
    Combines damage class weight, relative bounding box area, and detection confidence.
    """
    # Damage class weights (structural severity)
    # 0: Longitudinal crack, 1: Transverse crack, 2: Alligator crack (severe structural fatigue), 3: Pothole (immediate safety hazard)
    class_weights = {
        0: 1.0,  # Longitudinal
        1: 1.0,  # Transverse
        2: 1.5,  # Alligator
        3: 2.0   # Pothole
    }

    w_class = class_weights.get(class_id, 1.0)

    # Heuristic formula: Severity Score = (Area Ratio * 50 + Confidence * 30 + Class Weight * 20)
    score = (box_area_ratio * 50.0) + (confidence * 30.0) + (w_class * 10.0)

    if score > 60:
        level = "High"
    elif score > 35:
        level = "Medium"
    else:
        level = "Low"

    return round(score, 2), level

if __name__ == '__main__':
    print("Severity estimation module loaded.")
    # Test calculation
    print("Test Pothole (area 5%, conf 0.85):", calculate_severity(0.05, 0.85, 3))
    print("Test Longitudinal Crack (area 1%, conf 0.60):", calculate_severity(0.01, 0.60, 0))
