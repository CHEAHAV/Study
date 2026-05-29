import asyncio
from fastapi import FastAPI, Response
from fastapi.responses import StreamingResponse

app = FastAPI()

#basic response
@app.get("/row/response")
async def row_response():
    content = b"Hello, this is a raw byte response!"
    return Response(
        content=content,
        status_code=200,
        headers={"X-Custom-Header": "Raw Value"},
        media_type="text/plain"
    )
    
# StreamingResponse: Stream a file in chunks
@app.get("/stream-file/")
async def stream_file():
    def file_generator(file_path: str):
        with open(file_path, "rb") as file:
            while chunk := file.read(1024):  # Read in 1KB chunks
                yield chunk

    return StreamingResponse(
        file_generator("large_file.txt"),  # Replace with your file path
        media_type="text/plain",
        headers={"Content-Disposition": "attachment; filename=large_file.txt"}
    )
    
# Advanced StreamingResponse: Async generator for real-time data (e.g., SSE)
@app.get("/stream-events/")
async def stream_events():
    async def event_generator():
        for i in range(5):
            yield f"data: Event {i}\n\n".encode()  # SSE format
            await asyncio.sleep(1)  # Simulate delay

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"  # For server-sent events
    )