import qrcode
from PIL import Image

# user se link input lo
link = input("link for qr code: ")

qr = qrcode.QRCode(version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_H,
                    box_size=10, border=4,)

qr.add_data(link)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
filename = input("give filename: ")
img.save(f"{filename}.png")

print(f"QR Code is generated: {filename}.png") 