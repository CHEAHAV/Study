import io, random, string, qrcode
from fastapi import FastAPI, Response, Form, Request
from fastapi.responses import HTMLResponse
from database import init_db, get_connection
from telegram import Bot
from telegram.request import HTTPXRequest

app = FastAPI()
init_db()

# CONFIG - Replace with your actual ngrok URL and Token
BASE_URL = "https://ellsworth-laughterless-mora.ngrok-free.dev" 
TELEGRAM_TOKEN = "8700843238:AAEUGwMBXgly7-FVoIQ8RWjBG7cUlZpIxxw"
bot = Bot(token=TELEGRAM_TOKEN, request=HTTPXRequest())

@app.get("/", response_class=HTMLResponse)
async def home_page():
    return open("index.html").read()

@app.get("/generate-qr")
async def get_qr():
    # Points to the initial check
    scan_url = f"{BASE_URL}/check-user-ui"
    qr = qrcode.make(scan_url)
    buf = io.BytesIO()
    qr.save(buf, format="PNG") # type: ignore
    return Response(content=buf.getvalue(), media_type="image/png")

@app.get("/check-user-ui", response_class=HTMLResponse)
async def check_user_ui():
    return """
    <div style='text-align:center; margin-top:50px; font-family:sans-serif;'>
        <h2>Login / Register</h2>
        <form action='/process-check' method='post'>
            <input name='phone' placeholder='Phone Number' required style='padding:10px;'><br><br>
            <button type='submit' style='padding:10px 20px; background:#007bff; color:white; border:none;'>Next</button>
        </form>
    </div>
    """

@app.post("/process-check")
async def process_check(phone: str = Form(...)):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, telegram_id FROM customers WHERE phone = %s", (phone,))
    user = cur.fetchone()
    
    if not user:
        return HTMLResponse(f"<div style='text-align:center;'>User not found. <a href='/register-form?phone={phone}'>Register Now</a></div>")
    
    # User exists -> Generate OTP and update DB
    otp = ''.join(random.choices(string.digits, k=6))
    cur.execute("UPDATE customers SET otp_code = %s WHERE phone = %s", (otp, phone))
    conn.commit()
    
    if user[1]: # Has Telegram ID
        await bot.send_message(chat_id=user[1], text=f"🔐 Hello {user[0]}, your Login OTP is: {otp}")
        # Show the OTP Input Page
        return HTMLResponse(f"""
            <div style='text-align:center; margin-top:50px; font-family:sans-serif;'>
                <h2>Verify OTP</h2>
                <p>A code was sent to your Telegram.</p>
                <form action='/verify-otp' method='post'>
                    <input type='hidden' name='phone' value='{phone}'>
                    <input name='user_otp' placeholder='6-Digit Code' required maxlength='6' style='padding:10px; font-size:20px; text-align:center;'><br><br>
                    <button type='submit' style='padding:10px 20px; background:#28a745; color:white; border:none;'>Verify & Login</button>
                </form>
            </div>
        """)
    return HTMLResponse("Telegram ID missing. Contact Admin.")

@app.post("/verify-otp")
async def verify_otp(phone: str = Form(...), user_otp: str = Form(...)):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, otp_code FROM customers WHERE phone = %s", (phone,))
    user = cur.fetchone()
    
    if user and user[1] == user_otp:
        # Success! Clear OTP from DB after use
        cur.execute("UPDATE customers SET otp_code = NULL WHERE phone = %s", (phone,))
        conn.commit()
        return HTMLResponse(f"""
            <div style='text-align:center; margin-top:50px; font-family:sans-serif; color:green;'>
                <h1>🎉 Login Successful!</h1>
                <p>Welcome back, {user[0]}. You can now chat with the bot.</p>
            </div>
        """)
    else:
        return HTMLResponse("<h1 style='color:red; text-align:center;'>Invalid OTP. Try again.</h1>")

# Registration logic remains the same as previous file...
@app.get("/register-form", response_class=HTMLResponse)
async def reg_form(phone: str):
    return f"""
    <div style='text-align:center; margin-top:50px; font-family:sans-serif;'>
        <h2>Register Account</h2>
        <form action='/do-register' method='post'>
            <input name='name' placeholder='Your Name' required style='margin:5px; padding:10px;'><br>
            <input name='phone' value='{phone}' readonly style='margin:5px; padding:10px; background:#eee;'><br>
            <input name='t_id' placeholder='Your Telegram Chat ID' required style='margin:5px; padding:10px;'><br>
            <button type='submit' style='padding:10px 20px; background:#007bff; color:white; border:none;'>Submit</button>
        </form>
        <p><small>Get your Chat ID by messaging @userinfobot on Telegram.</small></p>
    </div>
    """

@app.post("/do-register")
async def do_reg(name: str = Form(...), phone: str = Form(...), t_id: str = Form(...)):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO customers (name, phone, telegram_id) VALUES (%s, %s, %s)", (name, phone, t_id))
        conn.commit()
        return HTMLResponse("<div style='text-align:center;'><h2>Success!</h2><p>Now scan the QR code to login.</p></div>")
    except:
        return HTMLResponse("Registration failed. Data exists.")
    finally:
        cur.close()
        conn.close()