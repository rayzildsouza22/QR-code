import qrcode
import os

def generate_qr(data, filename="qr_code.png"):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # Save to 'output' folder
    os.makedirs("output", exist_ok=True)
    output_path = os.path.join("output", filename)
    img.save(output_path)
    print(f"✅ QR code saved at: {output_path}")

if __name__ == "__main__":
    print("=== QR Code Generator ===")
    data = input("Enter data (text or URL): ")
    filename = input("Enter output file name (e.g. mycode.png): ").strip()

    if not filename.endswith(".png"):
        filename += ".png"

    generate_qr(data, filename)
