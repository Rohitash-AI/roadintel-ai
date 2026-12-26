import os
import xml.etree.ElementTree as ET
from tqdm import tqdm

# CORRECT RDD2022 Mapping for CRDDC 2022:
# 0: Longitudinal Crack (D00)
# 1: Transverse Crack (D10)
# 2: Alligator Crack (D20)
# 3: Pothole (D40)

# We include some minor variants if present
CLASS_MAP = {
    'D00': 0, 'D01': 0, # Longitudinal
    'D10': 1, 'D11': 1, # Transverse
    'D20': 2,           # Alligator
    'D40': 3, 'D43': 3, 'D44': 3  # Pothole / Road surface damage
}

def convert(size, box):
    dw = 1./size[0]
    dh = 1./size[1]
    x = (box[0] + box[1])/2.0
    y = (box[2] + box[3])/2.0
    w = box[1] - box[0]
    h = box[3] - box[2]
    return (x*dw, y*dh, w*dw, h*dh)

def convert_annotation(xml_path, output_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    size = root.find('size')
    w = int(size.find('width').text)
    h = int(size.find('height').text)

    with open(output_path, 'w') as out_file:
        for obj in root.findall('object'):
            cls = obj.find('name').text
            if cls not in CLASS_MAP:
                continue
            cls_id = CLASS_MAP[cls]
            xmlbox = obj.find('bndbox')
            b = (float(xmlbox.find('xmin').text), float(xmlbox.find('xmax').text),
                 float(xmlbox.find('ymin').text), float(xmlbox.find('ymax').text))
            bb = convert((w, h), b)
            out_file.write(f"{cls_id} {' '.join([str(a) for a in bb])}\n")

if __name__ == '__main__':
    base_dir = 'data/processed/rdd2022_india_sample'
    ann_dir = os.path.join(base_dir, 'annotations')
    out_dir = os.path.join(base_dir, 'labels')
    os.makedirs(out_dir, exist_ok=True)

    files = [f for f in os.listdir(ann_dir) if f.endswith('.xml')]
    print(f"Converting {len(files)} annotations with CORRECT RDD2022 mapping...")

    for f in tqdm(files):
        convert_annotation(os.path.join(ann_dir, f), os.path.join(out_dir, f.replace('.xml', '.txt')))
    print("Done!")
