from pathlib import Path


def identify_file(file_path):

    path = Path(file_path)

    if not path.is_file():
        return {
            "status": "Error",
            "message": "File does not exist"
        }

    with open(path, "rb") as file:
        header = file.read(16)

    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        actual_format = "PNG"

    elif header.startswith(b"\xff\xd8\xff"):
        actual_format = "JPEG"

    elif header.startswith(b"%PDF-"):
        actual_format = "PDF"

    elif header.startswith(b"RIFF") and header[8:12] == b"WAVE":
        actual_format = "WAV"

    elif header.startswith((b"GIF87a", b"GIF89a")):
        actual_format = "GIF"

    else:
        actual_format = "Unknown"

    extension = path.suffix.lower()

    expected_extensions = {
        "PNG": [".png"],
        "JPEG": [".jpg", ".jpeg"],
        "PDF": [".pdf"],
        "WAV": [".wav"],
        "GIF": [".gif"]
    }

    if actual_format == "Unknown":
        match = "Unknown"

    elif extension in expected_extensions[actual_format]:
        match = "Yes"

    else:
        match = "No - Possible mismatch"

    return {
        "filename": path.name,
        "extension": extension,
        "actual_format": actual_format,
        "extension_matches": match,
        "signature": header[:16].hex(" ").upper()
    }