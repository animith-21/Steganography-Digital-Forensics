from pathlib import Path
from PIL import Image


MAGIC = b"STEG"


def validate_image(file_path):

    path = Path(file_path)

    if not path.is_file():
        return False

    try:
        with Image.open(path) as img:
            return img.format == "PNG"

    except Exception:
        return False


def check_capacity(file_path):

    if not validate_image(file_path):
        return {
            "status": "Error",
            "message": "Invalid or unsupported image"
        }

    with Image.open(file_path) as img:

        width, height = img.size

        total_bits = width * height * 3

        # 64 bits reserved for header
        capacity_bytes = max(0, (total_bits - 64) // 8)

        return {
            "width": width,
            "height": height,
            "capacity_bytes": capacity_bytes
        }


def encode_message(image_path, message, output_path):

    if not validate_image(image_path):
        return {
            "status": "Error",
            "message": "Please provide a valid PNG image"
        }

    message_bytes = message.encode("utf-8")

    # Header contains identifier and message length
    header = MAGIC + len(message_bytes).to_bytes(4, "big")

    data = header + message_bytes

    with Image.open(image_path) as img:
        img = img.convert("RGB")

        pixels = list(img.getdata())

        capacity_bits = len(pixels) * 3

        if len(data) * 8 > capacity_bits:
            return {
                "status": "Error",
                "message": "Message exceeds image capacity"
            }

        binary_data = ''.join(
            format(byte, '08b') for byte in data
        )

        modified_pixels = []
        bit_index = 0

        for pixel in pixels:

            new_pixel = []

            for channel in pixel:

                if bit_index < len(binary_data):

                    bit = int(binary_data[bit_index])

                    channel = (channel & 254) | bit

                    bit_index += 1

                new_pixel.append(channel)

            modified_pixels.append(tuple(new_pixel))

        encoded_image = Image.new("RGB", img.size)

        encoded_image.putdata(modified_pixels)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        encoded_image.save(output_path, format="PNG")

    return {
        "status": "Success",
        "message": "Message embedded successfully",
        "output_file": str(output_path),
        "message_size_bytes": len(message_bytes)
    }


def decode_message(image_path):

    if not validate_image(image_path):
        return {
            "status": "Error",
            "message": "Invalid or unsupported image"
        }

    with Image.open(image_path) as img:

        img = img.convert("RGB")

        pixels = list(img.getdata())

        bits = []

        for pixel in pixels:
            for channel in pixel:
                bits.append(str(channel & 1))

        if len(bits) < 64:
            return {
                "status": "Error",
                "message": "Image too small"
            }

        header_bits = ''.join(bits[:64])

        header_bytes = bytes(
            int(header_bits[i:i+8], 2)
            for i in range(0, 64, 8)
        )

        if header_bytes[:4] != MAGIC:
            return {
                "status": "Error",
                "message": "No recognised embedded message"
            }

        message_length = int.from_bytes(
            header_bytes[4:8], "big"
        )

        total_bits = 64 + message_length * 8

        if total_bits > len(bits):
            return {
                "status": "Error",
                "message": "Incomplete or corrupted message"
            }

        message_bits = ''.join(bits[64:total_bits])

        message_bytes = bytes(
            int(message_bits[i:i+8], 2)
            for i in range(0, len(message_bits), 8)
        )

        try:
            message = message_bytes.decode("utf-8")

        except UnicodeDecodeError:
            return {
                "status": "Error",
                "message": "Unable to decode message"
            }

    return {
        "status": "Success",
        "message": message
    }