import hashlib
from pathlib import Path


def calculate_hash(file_path):

    path = Path(file_path)

    if not path.is_file():
        return {
            "status": "Error",
            "message": "File does not exist"
        }

    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            data = file.read(65536)

            if not data:
                break

            sha256.update(data)

    return {
        "filename": path.name,
        "file_size_bytes": path.stat().st_size,
        "sha256": sha256.hexdigest()
    }