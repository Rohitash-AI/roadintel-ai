"""EXIF GPS extraction utilities."""
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


def _to_degrees(v):
    """Convert GPS rational degrees to decimal."""
    d, m, s = v
    return float(d) + float(m) / 60.0 + float(s) / 3600.0


def extract_gps(image_path):
    """Extract (latitude, longitude) from image EXIF if present.

    Returns:
        tuple: (latitude, longitude) or (None, None)
    """
    try:
        img = Image.open(image_path)
        exif = img._getexif()
        if not exif:
            return None, None

        gps_data = {}
        for tag_id, value in exif.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "GPSInfo":
                for gps_tag_id in value:
                    gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                    gps_data[gps_tag] = value[gps_tag_id]

        if "GPSLatitude" not in gps_data or "GPSLongitude" not in gps_data:
            return None, None

        lat = _to_degrees(gps_data["GPSLatitude"])
        lon = _to_degrees(gps_data["GPSLongitude"])

        if gps_data.get("GPSLatitudeRef", "N") == "S":
            lat = -lat
        if gps_data.get("GPSLongitudeRef", "E") == "W":
            lon = -lon

        return lat, lon
    except Exception:
        return None, None
