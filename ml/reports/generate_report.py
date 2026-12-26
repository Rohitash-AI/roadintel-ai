"""Generate a simple text/markdown maintenance report from detections."""
import os
import json
from datetime import datetime

def generate_report(detection_results, output_path=None):
    """
    Args:
        detection_results: list of dicts with keys:
            filename, total_detections, detections (each with class_name, confidence, severity_level)
    Returns:
        path to generated report (or None)
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report = [
        "=== RoadIntel AI — Road Maintenance Report ===",
        f"Generated: {now}",
        "",
        "SUMMARY",
        f"Total images analyzed: {len(detection_results)}",
        f"Total detections: {sum(r['total_detections'] for r in detection_results)}",
        "",
        "PER-IMAGE DETECTIONS",
    ]
    for r in detection_results:
        report.append(f"- {r['filename']}: {r['total_detections']} detection(s)")
        for d in r.get('detections', []):
            report.append(f"  - {d['class_name']} (conf={d['confidence']}, severity={d['severity_level']})")

    text = "\n".join(report)

    if output_path is None:
        return text
    with open(output_path, 'w') as f:
        f.write(text)
    return output_path

if __name__ == '__main__':
    # Test
    results = [{
        'filename': 'India_000005.jpg',
        'total_detections': 1,
        'detections': [{'class_name': 'pothole', 'confidence': 0.85, 'severity_level': 'Medium'}]
    }]
    out = generate_report(results, 'reports/maintenance_report.txt')
    print('Report written to', out)
    print(open(out).read())
