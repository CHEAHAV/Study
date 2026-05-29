import time, os
from config import BASE_DIR
from main import app, Body
from fastapi import FastAPI, HTTPException, Response, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, StreamingResponse
from typing import Annotated
from core.lib import getLang as ___
from fastapi import (
    Cookie,
    Depends,
    FastAPI,
    Query,
    WebSocket,
    WebSocketException,
    status,
)
from fastapi.responses import HTMLResponse
import qrcode
from io import BytesIO
from weasyprint import HTML
from PIL import Image, ImageDraw, ImageOps
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer,VerticalBarsDrawer,SquareModuleDrawer,GappedSquareModuleDrawer,CircleModuleDrawer
from qrcode.image.styledpil import StyledPilImage

@app.get("/get-list-qr/")
def get_list_qr():
    html_content = """
                        <!DOCTYPE html>
                        <html lang="km">
                        <head>
                            <meta charset="UTF-8">
                            <style>
                                @page {
                                    size: A4 portrait;
                                    margin: 1cm 0cm 0cm 0cm;
                                }
                                @font-face {
                                    font-family: 'KhmerOS';
                                    src: url('http://localhost:8000/static/fonts/KhmerOS.ttf') format('truetype');
                                }
                                @font-face {
                                    font-family: 'Krasar-Bold';
                                    src: url('http://localhost:8000/static/fonts/Krasar-Bold.ttf') format('truetype');
                                }

                                @font-face {
                                    font-family: 'Krasar-Medium';
                                    src: url('http://localhost:8000/static/fonts/Krasar-Medium.ttf') format('truetype');
                                }

                                body {
                                    font-family: 'Krasar-Bold', sans-serif;
                                }
                                
                            </style>
                        </head>
                        <body>
                    """
    
    body_data = ""
    f = []
    for (dirpath, dirnames, filenames) in os.walk(f"{BASE_DIR}/static/images/qr/"):
        f.extend(filenames)
    
    f.sort()
    for i in range(len(f)):
        print(f"{BASE_DIR}/static/images/qr/{f[i]}")
        body_data += f"""
        <div style="
                width: 188.97px;
                height: 226.77px;
                border-radius: 5px;
                background-color: #19a6de;
                display: inline-block;
                text-align: center;
                margin: 0 0 10px 0;
                "
        >
            <p style="
                font-size: 14.66px;
                color: #ffffff;
                margin: 2px 0 0 0;
                "
            >
                FROST
            </p>
            <p style="
                font-family: 'Krasar-Medium';
                font-size: 10.66px;
                color: #ffffff;
                margin: -7px 0 2px 0;
                "
            >
                IMPORT EXPORT CO., LTD.
            </p>
            <img src="http://127.0.0.1:8000/static/images/qr/{f[i]}" style="width: 160px; height: 160px; border-radius: 4px;">
            <p style="
                font-size: 13.33px;
                color: #ffffff;
                margin: -4px 0 0 0;
                "
            >
                {f[i].split('.')[0]}
            </p>
        </div>
        
        """
            
    end_html = "</body></html>"
    html_content = html_content + body_data + end_html
    # Convert HTML to PDF
    pdf_file = HTML(string=html_content).write_pdf()

    # Return the PDF as a StreamingResponse
    return StreamingResponse(BytesIO(pdf_file), media_type="application/pdf", headers={"Content-Disposition": "attachment;filename=data%s.pdf"%(time.strftime('%Y%m%d%H%M%S'))})


@app.get("/generate-qr/")
def generate_qr(data: str):
    """
    Endpoint to generate a QR code with the given data.
    """
    try:
        for i in range(512):
            code = f"24FIE2018{str(i+1).zfill(4)}"
            data = f"""BEGIN:VCARD
VERSION:3.0
FN:FROST IMPORT EXPORT CO., LTD.
N:FROST IMPORT EXPORT CO., LTD.;;;;
TEL;TYPE=Work:088 250 2508
ADR;TYPE=Work:;;;;;{code};
END:VCARD"""
            name = f"{BASE_DIR}/static/images/qr/{code}.png"
            # Generate QR code
            qr = qrcode.QRCode(
                version=4,  # Controls size of the QR Code; 1 is smallest
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=1,
            )
            qr.add_data(data)
            qr.make(fit=True)

            # Create an image from the QR Code instance
            # img = qr.make_image(fill="black", back_color="white",image_factory=StyledPilImage, module_drawer=CircleModuleDrawer()).convert("RGB")
            img = qr.make_image(fill="black", back_color="white").convert("RGB")
            # img = draw_rounded_qr(qr)
            # try:
            #     logo = Image.open(f"{BASE_DIR}/static/images/FrostLogo.png")
            #     # Resize the logo to fit inside the QR code
            #     logo_size = (img.size[0] // 4, img.size[1] // 4)  # Adjust size
            #     logo = logo.resize(logo_size, Image.ANTIALIAS)

            #     # Calculate position to paste the logo at the center
            #     pos = (
            #         (img.size[0] - logo_size[0]) // 2,
            #         (img.size[1] - logo_size[1]) // 2,
            #     )
            #     img.paste(logo, pos, mask=logo if logo.mode == 'RGBA' else None)  # Handle transparency
            # except Exception as e:
            #     raise HTTPException(status_code=400, detail=f"Failed to load logo: {e}")


            # Save image to a BytesIO stream
            # img_buffer = BytesIO()
            # img.save(img_buffer, format="PNG")
            # img_buffer.seek(0)
            img.save(name)
        return {"message": "QR code generated successfully."}
        # Return image as response
        # return Response(content=img_buffer.getvalue(), media_type="image/png")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def draw_rounded_qr(qr: qrcode.QRCode) -> Image.Image:
    """
    Draw a QR code with rounded dots using the provided QRCode matrix.
    """
    # Get the QR code matrix (True = black, False = white)
    qr_matrix = qr.get_matrix()
    size = len(qr_matrix)

    # Define the size of the image (adjust as needed)
    img_size = 600  # Image size in pixels
    dot_size = img_size // size  # Size of each dot

    # Create a white background image
    img = Image.new("RGB", (img_size, img_size), "white")
    draw = ImageDraw.Draw(img)

    # Draw rounded dots based on the matrix
    for y in range(size):
        for x in range(size):
            if qr_matrix[y][x]:  # Draw only for black dots
                top_left = (x * dot_size, y * dot_size)
                bottom_right = ((x + 1) * dot_size, (y + 1) * dot_size)
                draw.ellipse([top_left, bottom_right], fill="black")

    return img
def remove_background(image: Image.Image) -> Image.Image:
    """
    Remove the white background from the given logo image.
    """
    image = image.convert("RGBA")
    data = image.getdata()
    new_data = []

    for item in data:
        if item[0] > 200 and item[1] > 200 and item[2] > 200:
            new_data.append((255, 255, 255, 0))  # Transparent pixel
        else:
            new_data.append(item)

    image.putdata(new_data)
    return image
  
@app.get("/get-lang")
async def get():
    return ___('hello',{'name':'Dara','w':'w'},'kh')

html = """
<!DOCTYPE html>
<html>
    <head>
        <title>Chat</title>
    </head>
    <body>
        <h1>WebSocket Chat</h1>
        <form action="" onsubmit="sendMessage(event)">
            <label>Item ID: <input type="text" id="itemId" autocomplete="off" value="foo"/></label>
            <label>Token: <input type="text" id="token" autocomplete="off" value="some-key-token"/></label>
            <button onclick="connect(event)">Connect</button>
            <hr>
            <label>Message: <input type="text" id="messageText" autocomplete="off"/></label>
            <button>Send</button>
        </form>
        <ul id='messages'>
        </ul>
        <script>
        var ws = null;
            function connect(event) {
                var itemId = document.getElementById("itemId")
                var token = document.getElementById("token")
                ws = new WebSocket("ws://localhost:8000/items/" + itemId.value + "/ws?token=" + token.value);
                ws.onmessage = function(event) {
                    var messages = document.getElementById('messages')
                    var message = document.createElement('li')
                    var content = document.createTextNode(event.data)
                    message.appendChild(content)
                    messages.appendChild(message)
                };
                event.preventDefault()
            }
            function sendMessage(event) {
                var input = document.getElementById("messageText")
                ws.send(input.value)
                input.value = ''
                event.preventDefault()
            }
        </script>
    </body>
</html>
"""


# @app.get("/")
# async def get():
#     return HTMLResponse(html)


async def get_cookie_or_token(
    websocket: WebSocket,
    session: Annotated[str | None, Cookie()] = None,
    token: Annotated[str | None, Query()] = None,
):
    if session is None and token is None:
        raise WebSocketException(code=status.WS_1008_POLICY_VIOLATION)
    return session or token


@app.websocket("/items/{item_id}/ws")
async def websocket_endpoint(
    *,
    websocket: WebSocket,
    item_id: str,
    q: int | None = None,
    cookie_or_token: Annotated[str, Depends(get_cookie_or_token)],
):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(
            f"Session cookie or query token value is: {cookie_or_token}"
        )
        if q is not None:
            await websocket.send_text(f"Query parameter q is: {q}")
        await websocket.send_text(f"Message text was: {data}, for item ID: {item_id}")


'''
html = """
<!DOCTYPE html>
<html>
    <head>
        <title>Chat</title>
    </head>
    <body>
        <h1>WebSocket Chat</h1>
        <form action="" onsubmit="sendMessage(event)">
            <input type="text" id="messageText" autocomplete="off"/>
            <button>Send</button>
        </form>
        <ul id='messages'>
        </ul>
        <script>
            var ws = new WebSocket("ws://localhost:8000/ws");
            ws.onmessage = function(event) {
                var messages = document.getElementById('messages')
                var message = document.createElement('li')
                var content = document.createTextNode(event.data)
                message.appendChild(content)
                messages.appendChild(message)
            };
            function sendMessage(event) {
                var input = document.getElementById("messageText")
                ws.send(input.value)
                input.value = ''
                event.preventDefault()
            }
        </script>
    </body>
</html>
"""


@app.get("/")
async def get():
    return HTMLResponse(html)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Message text was: {data}")
'''


''' example 1

html = """
<!DOCTYPE html>
<html>
    <head>
        <title>Chat</title>
    </head>
    <body>
        <h1>WebSocket Chat</h1>
        <h2>Your ID: <span id="ws-id"></span></h2>
        <form action="" onsubmit="sendMessage(event)">
            <input type="text" id="messageText" autocomplete="off"/>
            <button>Send</button>
        </form>
        <ul id='messages'>
        </ul>
        <script>
            var client_id = Date.now()
            document.querySelector("#ws-id").textContent = client_id;
            var ws = new WebSocket(`ws://localhost:8000/ws/${client_id}`);
            ws.onmessage = function(event) {
                var messages = document.getElementById('messages')
                var message = document.createElement('li')
                var content = document.createTextNode(event.data)
                message.appendChild(content)
                messages.appendChild(message)
            };
            function sendMessage(event) {
                var input = document.getElementById("messageText")
                ws.send(input.value)
                input.value = ''
                event.preventDefault()
            }
        </script>
    </body>
</html>
"""


class WebSocketManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)


manager = WebSocketManager()


@app.get("/")
async def get():
    return HTMLResponse(html)


@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"You wrote: {data}", websocket)
            await manager.broadcast(f"Client #{client_id} says: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"Client #{client_id} left the chat")

'''