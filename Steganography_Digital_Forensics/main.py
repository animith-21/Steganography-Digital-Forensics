from modules.file_identifier import identify_file
from modules.hashing import calculate_hash
from modules.image_analysis import analyze_image

from modules.steganography import (
    encode_message,
    decode_message
)


def display_report(title, result):

    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("=" * 45)


def main():

    while True:

        print("\n===========================================")
        print("  STEGANOGRAPHY & DIGITAL FORENSICS TOOL")
        print("===========================================")

        print("1. File Identification")
        print("2. File Hashing")
        print("3. Image Analysis")
        print("4. Encode Secret Message")
        print("5. Decode Secret Message")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            filename = input("Enter file path: ")

            result = identify_file(filename)

            display_report("FILE IDENTIFICATION REPORT", result)

        elif choice == "2":

            filename = input("Enter file path: ")

            result = calculate_hash(filename)

            display_report("FILE HASHING REPORT", result)

        elif choice == "3":

            filename = input("Enter image path: ")

            result = analyze_image(filename)

            display_report("IMAGE ANALYSIS REPORT", result)

        elif choice == "4":

            image_path = input("Enter original PNG image path: ")

            message = input("Enter secret message: ")

            output_path = input("Enter output image path: ")

            result = encode_message(
                image_path,
                message,
                output_path
            )

            display_report("ENCODING REPORT", result)

        elif choice == "5":

            image_path = input("Enter encoded PNG image path: ")

            result = decode_message(image_path)

            display_report("DECODING REPORT", result)

        elif choice == "6":

            print("\nThank you for using the application!")
            break

        else:

            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()