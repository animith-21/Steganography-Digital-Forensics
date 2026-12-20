from modules.steganography import (
    encode_message,
    decode_message
)

input_image = "samples/input/image.png"

output_image = "samples/output/encoded.png"

secret_message = "This is my first steganography project!"

print("\n========== ENCODING ==========")

result = encode_message(
    input_image,
    secret_message,
    output_image
)

for key, value in result.items():
    print(f"{key}: {value}")


if result["status"] == "Success":

    print("\n========== DECODING ==========")

    decoded = decode_message(output_image)

    for key, value in decoded.items():
        print(f"{key}: {value}")

    if decoded["status"] == "Success":

        print("\n========== VERIFICATION ==========")

        if decoded["message"] == secret_message:
            print("Verification: SUCCESS")
            print("Original and decoded messages match.")

        else:
            print("Verification: FAILED")