import qrcode

url = input("Enter your URL : ").strip()
file_path = "E:\\Study\\InoTech\\FastAPI\\qrcode\\qr\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)
img = qr.make_image()

# Save using with statement
with open(file_path, 'wb') as f:
    img.save(f)