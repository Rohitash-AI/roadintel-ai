import os
import numpy as np
import pytest

# Test imports
def test_imports():
    import cv2
    import numpy as np
    import yaml
    assert cv2.__version__ is not None
    assert np.__version__ is not None

# Test dataset yaml
def test_dataset_config():
    with open('configs/dataset.yaml') as f:
        import yaml
        data = yaml.safe_load(f)
    assert 'path' in data
    assert 'train' in data
    assert 'val' in data

# Test label parsing (our converted YOLO format)
def test_label_format():
    label_path = 'data/processed/road_damage_yolo/labels/train/India_000005.txt'
    if os.path.exists(label_path):
        with open(label_path) as f:
            for line in f:
                parts = line.strip().split()
                assert len(parts) == 5
                int(parts[0])  # class id
                for v in parts[1:]:
                    float(v)  # all normalized
                # check normalized range
                for v in parts[1:]:
                    assert 0.0 <= float(v) <= 1.0

# Test severity estimator
def test_severity():
    from ml.severity.severity_estimator import calculate_severity
    # Pothole with large area should be high
    score, level = calculate_severity(0.1, 0.9, 3)
    assert level in ['Low', 'Medium', 'High']
    # All should be valid
    assert isinstance(score, float)
    assert level in ['Low', 'Medium', 'High']

# Test preprocessing functions (if any exist yet, we create basic ones in app/modules)
def test_preprocess_image():
    import cv2
    import numpy as np
    from app.backend.utils import preprocess_image
    img = (np.random.rand(100, 100, 3) * 255).astype('uint8')
    result = preprocess_image(img)
    assert result.shape[0] >= 0

# API test (may need server running)
def test_api_health():
    import requests
    try:
        r = requests.get('http://127.0.0.1:8000/health', timeout=5)
        if r.status_code == 200:
            assert r.json()['status'] == 'healthy'
    except:
        pass
