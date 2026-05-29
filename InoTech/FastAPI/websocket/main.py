import pandas as pd
import asyncio
from fastapi import FastAPI, UploadFile, BackgroundTasks, WebSocket
from io import StringIO

app = FastAPI()

active_connection: list[WebSocket] = []

async def process_csv_task(content: str, filename : str | None):
    df = pd.read_csv(StringIO(content))
    await asyncio.sleep(5)
    
    
    summary = f"Processed {len(df)} row in {filename}. Total saled : ${df['price'].sum()}"
    
    for connection in active_connection:
        await connection.send_text(summary)
    
@app.post("/upload/")
async def upload_file(file:UploadFile, background_task: BackgroundTasks):
    content = (await file.read()).decode("utf-8")
    
    background_task.add_task(process_csv_task, content, file.filename)
    return{"message" : "File received! we will notify you vai webSocket when done."}

@app.websocket("ws/notifications")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connection.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except:
        active_connection.remove(websocket)