from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    author: str

class BookCreate(BookBase):
    file_path: str

class Book(BookBase):
    id: int
    file_path: str

    class Config:
        orm_mode = True
        
