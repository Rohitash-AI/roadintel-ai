import cv2
import numpy as np

def preprocess_image(img):
    """Resize to model input size."""
    img = cv2.resize(img, (640, 640))
    return img
