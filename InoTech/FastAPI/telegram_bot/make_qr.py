import qrcode
import os
from dotenv import load_dotenv

load_dotenv()

def generate_my_bot_qr(payload="OFFICE_SCAN"):
    # 1. Enter your Bot's Username here (without the @)
    bot_username = "@Mart_InCamobodia_bot" 
    
    # 2. Create the special Deep Link
    # This is what triggers the /start command in your bot_logic.py
    link = f"https://t.me/{bot_username}?start={payload}"
    
    # 3. Create the QR Code object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L, # type: ignore
        box_size=10,
        border=4,
    )
    qr.add_data(link)
    qr.make(fit=True)

    # 4. Save the Image
    img = qr.make_image(fill_color="black", back_color="white")
    filename = "register_bot_qr.png"
    img.save(filename) # type: ignore
    
    print(f"✅ QR Code Generated successfully!")
    print(f"📂 Filename: {filename}")
    print(f"🔗 Hidden Link: {link}")
if __name__ == "__main__":
    generate_my_bot_qr()