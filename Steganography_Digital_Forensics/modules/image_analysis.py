from pathlib import Path
from PIL import Image


def analyze_image(file_path):

    path = Path(file_path)

    if not path.is_file():
        return {
            "status": "Error",
            "message": "File does not exist"
        }

    try:
        with Image.open(path) as img:

            image_format = img.format
            width, height = img.size
            color_mode = img.mode
            image_size = path.stat().st_size

            metadata = img.getexif()

            return {
                "filename": path.name,
                "format": image_format,
                "width": width,
                "height": height,
                "dimensions": f"{width} x {height}",
                "color_mode": color_mode,
                "file_size_bytes": image_size,
                "metadata_entries": len(metadata)
            }

    except Exception as e:
        return {
            "status": "Error",
            "message": str(e)
        }