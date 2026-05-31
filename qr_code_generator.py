# ============================================================
# Hands-On Assignment 2: AI QR Code Generator with Python
# Description: Generates a QR code image from a given URL
#              and displays it using the PIL/Pillow library.
# Author: Sandeep Reddy Banda
# ============================================================

import qrcode                          # Library to generate QR codes
from PIL import Image                  # Pillow library to handle image display


def generate_qr_code(url: str, output_filename: str = "qr_output.png") -> None:
    """
    Generates a QR code for the given URL and saves it as an image file.

    Parameters:
        url (str): The URL or text to encode into the QR code.
        output_filename (str): The filename to save the QR code image.
                               Defaults to 'qr_output.png'.
    """

    # --- Step 1: Configure the QR Code ---
    qr = qrcode.QRCode(
        version=1,                          # Controls the size of the QR code (1 = smallest)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction (~30% recovery)
        box_size=10,                        # Size of each box/pixel in the QR grid
        border=4                            # Thickness of the white border around the QR code
    )

    # --- Step 2: Add the URL data to the QR code ---
    qr.add_data(url)
    qr.make(fit=True)                       # Automatically adjusts version to fit the data

    # --- Step 3: Generate the image ---
    qr_image = qr.make_image(
        fill_color="black",                 # Color of the QR code modules
        back_color="white"                  # Background color
    )

    # --- Step 4: Save the image to a file ---
    qr_image.save(output_filename)
    print(f"QR code successfully generated and saved as '{output_filename}'")

    # --- Step 5: Display the image ---
    img = Image.open(output_filename)
    img.show()                              # Opens the image in the default viewer


# ============================================================
# Main entry point
# ============================================================
if __name__ == "__main__":

    # URL to encode — Biox Systems as required by the assignment
    target_url = "https://www.bioxsystems.com/"

    # Output filename for the saved QR code image
    output_file = "bioxsystems_qr.png"

    print("=" * 50)
    print("   QR Code Generator")
    print("=" * 50)
    print(f"Encoding URL : {target_url}")
    print(f"Output File  : {output_file}")
    print("-" * 50)

    # Call the QR code generation function
    generate_qr_code(url=target_url, output_filename=output_file)

    print("=" * 50)
    print("Done! Scan the QR code to visit the URL.")
    print("=" * 50)

    