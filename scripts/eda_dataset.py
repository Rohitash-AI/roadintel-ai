import os
import xml.etree.ElementTree as ET
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

def perform_eda(ann_dir):
    """Performs Exploratory Data Analysis on the XML annotations."""
    print(f"Analyzing annotations in {ann_dir}...")

    data = []
    xml_files = [f for f in os.listdir(ann_dir) if f.endswith('.xml')]

    for xml_file in xml_files:
        tree = ET.parse(os.path.join(ann_dir, xml_file))
        root = tree.getroot()

        # Image dimensions
        size = root.find('size')
        width = int(size.find('width').text)
        height = int(size.find('height').text)

        for obj in root.findall('object'):
            cls_name = obj.find('name').text
            xmlbox = obj.find('bndbox')

            xmin = float(xmlbox.find('xmin').text)
            xmax = float(xmlbox.find('xmax').text)
            ymin = float(xmlbox.find('ymin').text)
            ymax = float(xmlbox.find('ymax').text)

            # Calculate relative area
            box_width = xmax - xmin
            box_height = ymax - ymin
            area = box_width * box_height
            rel_area = area / (width * height)

            data.append({
                'filename': xml_file,
                'class': cls_name,
                'width': width,
                'height': height,
                'box_width': box_width,
                'box_height': box_height,
                'rel_area': rel_area
            })

    df = pd.DataFrame(data)

    # 1. Class Distribution
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x='class', order=df['class'].value_counts().index)
    plt.title('Class Distribution in RDD2022 India Sample')
    plt.savefig('reports/charts/class_distribution.png')
    plt.close()

    # 2. Box Size Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['rel_area'], bins=50, kde=True)
    plt.title('Relative Bounding Box Area Distribution')
    plt.xlabel('Relative Area (Box Area / Image Area)')
    plt.savefig('reports/charts/box_area_distribution.png')
    plt.close()

    # Statistics
    stats = {
        'total_images': len(xml_files),
        'total_annotations': len(df),
        'class_counts': df['class'].value_counts().to_dict(),
        'avg_boxes_per_image': len(df) / len(xml_files) if len(xml_files) > 0 else 0
    }

    return stats

if __name__ == '__main__':
    os.makedirs('reports/charts', exist_ok=True)
    ann_path = 'data/processed/rdd2022_india_sample/annotations'
    if os.path.exists(ann_path):
        results = perform_eda(ann_path)
        print("\n=== Dataset Statistics ===")
        print(f"Total Images: {results['total_images']}")
        print(f"Total Annotations: {results['total_annotations']}")
        print(f"Avg Boxes per Image: {results['avg_boxes_per_image']:.2f}")
        print("\nClass Counts:")
        for cls, count in results['class_counts'].items():
            print(f"  {cls}: {count}")
    else:
        print(f"Path not found: {ann_path}")
