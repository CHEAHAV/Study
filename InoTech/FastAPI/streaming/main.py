from fastapi import FastAPI, Response
from fastapi.responses import StreamingResponse
from io import BytesIO

app = FastAPI()
@app.get("/customer-text")
def customer_text_response():
    return Response(content = "Plain text respose", media_type = "text/plain")

@app.get("/stream")
def stream_file():
    file_like = BytesIO(b"Stream file content...!")
    return StreamingResponse(file_like, media_type="application/octet-stream")