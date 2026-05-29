import io
import random
import string
import qrcode
import time
from fastapi import FastAPI, Response, HTTPException
from fastapi.responses import HTMLResponse
from telegram import Bot
from telegram.request import HTTPXRequest

app = FastAPI()

# --- Configuration ---
TELEGRAM_TOKEN = "8700843238:AAEUGwMBXgly7-FVoIQ8RWjBG7cUlZpIxxw"
USER_CHAT_ID = "1647717445" 
BASE_URL = "https://ellsworth-laughterless-mora.ngrok-free.dev"

bot = Bot(token=TELEGRAM_TOKEN, request=HTTPXRequest())

def generate_otp(length=6):
    return ''.join(random.choices(string.digits, k=length))

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <html>
        <head>
            <title>Secure QR Login</title>
            <style>
                body { text-align: center; font-family: sans-serif; padding-top: 50px; background-color: #f4f7f6; }
                .container { background: white; display: inline-block; padding: 30px; border-radius: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); min-width: 350px; }
                #qr-image { width: 250px; height: 250px; margin-bottom: 10px; }
                
                #progress-container { width: 100%; background: #e0e0e0; height: 12px; border-radius: 6px; margin: 20px 0; overflow: hidden; }
                #progress-bar { width: 100%; height: 100%; background: #3498db; transition: width 1s linear; }
                
                .button-group { display: none; gap: 10px; justify-content: center; margin-top: 20px; }
                button { padding: 12px 25px; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; font-size: 16px; }
                .btn-again { background: #2ecc71; color: white; }
                .btn-end { background: #e74c3c; color: white; }
                .status-text { font-weight: bold; color: #333; margin-bottom: 5px; }
            </style>
        </head>
        <body>
            <div class="container" id="main-box">
                <h2 id="title-text">Scan for OTP</h2>
                
                <div id="active-content">
                    <img id="qr-image" src="/generate-qr">
                    <div id="progress-container">
                        <div id="progress-bar"></div>
                    </div>
                    <p class="status-text">Expires in: <span id="timer-display">90</span>s</p>
                </div>

                <div id="expired-content" style="display:none;">
                    <p style="color:red; font-size: 1.2em;">QR Code Expired!</p>
                    <p>Would you like to try again?</p>
                </div>

                <div class="button-group" id="btn-group">
                    <button class="btn-again" onclick="restartSession()">Again</button>
                    <button class="btn-end" onclick="terminateSession()">End</button>
                </div>
            </div>

            <script>
                let timeLeft = 90;
                let countdown;

                function startCountdown() {
                    // Reset UI elements
                    document.getElementById("active-content").style.display = "block";
                    document.getElementById("expired-content").style.display = "none";
                    document.getElementById("btn-group").style.display = "none";
                    document.getElementById("title-text").innerText = "Scan for OTP";
                    
                    timeLeft = 90;
                    updateUI();

                    if(countdown) clearInterval(countdown);
                    countdown = setInterval(() => {
                        timeLeft--;
                        updateUI();
                        if (timeLeft <= 0) {
                            showExpiredState();
                        }
                    }, 1000);
                }

                function updateUI() {
                    document.getElementById("timer-display").innerText = timeLeft;
                    let percentage = (timeLeft / 90) * 100;
                    document.getElementById("progress-bar").style.width = percentage + "%";
                }

                function showExpiredState() {
                    clearInterval(countdown);
                    document.getElementById("active-content").style.display = "none";
                    document.getElementById("expired-content").style.display = "block";
                    document.getElementById("btn-group").style.display = "flex";
                    document.getElementById("title-text").innerText = "Timeout";
                }

                function restartSession() {
                    // Refresh the QR image with a timestamp to avoid cache
                    document.getElementById("qr-image").src = "/generate-qr?t=" + new Date().getTime();
                    startCountdown();
                }

                function terminateSession() {
                    clearInterval(countdown);
                    document.getElementById("main-box").innerHTML = "<h2>Session Ended</h2><p>Safe to close this tab.</p>";
                }

                // Initialize on load
                window.onload = startCountdown;
            </script>
        </body>
    </html>
    """

@app.get("/generate-qr")
async def get_qr(t: str = None):
    try:
        # Create unique URL for this 90s window
        window = int(time.time() // 90)
        scan_url = f"{BASE_URL}/scan-trigger?w={window}"
        
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(scan_url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        return Response(content=buf.getvalue(), media_type="image/png")
    except Exception as e:
        return HTMLResponse(content=f"Error: {str(e)}", status_code=500)

@app.get("/scan-trigger")
async def handle_scan(w: int = None):
    otp = generate_otp()
    try:
        await bot.send_message(chat_id=USER_CHAT_ID, text=f"🔐 Your OTP: {otp}")
        return HTMLResponse(content="<h1>Success!</h1><p>OTP sent to Telegram.</p>")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)