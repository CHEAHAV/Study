import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition"], # Crucial for file downloads
)

class Book(BaseModel):
    id: int
    title: str
    author: str
    is_free: bool
    description: str

books_db = [
    {
        "id": 1,
        "title": "ធ្វើតាមបេះដូង (Follow Your Heart)",
        "author": "Andrew Matthews",
        "is_free": True,
        "description": "Finding purpose in your life and work."
    }
]

# TIP: Ensure this file is in the SAME folder as this python script
PDF_FILENAME = "book.pdf" 

@app.get("/")
async def root():
    return {"status": "Server is running"}

@app.get("/books", response_model=List[Book])
async def get_catalog(registered: bool = False):
    if not registered:
        # Returning an empty list or a 403 is often better for UX than a 401 error
        raise HTTPException(status_code=401, detail="Please register first")
    return books_db

@app.get("/download-book")
async def get_pdf():
    # Check if file exists
    if not os.path.exists(PDF_FILENAME):
        print(f"Error: {PDF_FILENAME} not found!") # This shows in your terminal
        raise HTTPException(status_code=404, detail="PDF file not found on server")
    
    return FileResponse(
        path=PDF_FILENAME, 
        media_type='application/pdf', 
        filename="reading_material.pdf"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)