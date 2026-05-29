from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os
from app.database import engine
from app import models, schemas
from app.database import SessionLocal

models.Base.metadata.create_all(bind=engine) # type: ignore

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Folder where PDFs are stored
PDF_FOLDER = "books_pdfs"

@app.get("/books", response_model=list[schemas.Book])
def list_books(db: Session = Depends(get_db)):
    books = db.query(models.Book).all()
    return books

@app.get("/books/{book_id}/download")
def download_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first() # type: ignore
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    file_location = os.path.join(PDF_FOLDER, book.file_path) # type: ignore
    if not os.path.exists(file_location):
        raise HTTPException(status_code=404, detail="PDF file missing")
    return FileResponse(file_location, media_type="application/pdf", filename=book.file_path) # type: ignore

# Optional: admin endpoint to add books (just for simplicity, we can add via script)
from fastapi import UploadFile, File, Form
@app.post("/admin/books")
def add_book(
    title: str = Form(...),
    author: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save file to disk
    file_location = os.path.join(PDF_FOLDER, file.filename) # type: ignore
    with open(file_location, "wb") as f:
        f.write(file.file.read())
    # Create DB record
    db_book = models.Book(title=title, author=author, file_path=file.filename) # type: ignore
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return {"id": db_book.id, "title": db_book.title}