from fastapi import FastAPI, Depends, HTTPException, status, Form, UploadFile, File
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from pydantic import BaseModel
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import List, Optional
import os
import shutil

# Database setup
DATABASE_URL = "postgresql://postgres:123123@localhost/school_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    gmail = Column(String, unique=True)
    password = Column(String)
    address = Column(String)
    profile_picture = Column(String, nullable=True)
    students = relationship("Student", back_populates="teacher")

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    gmail = Column(String, unique=True)
    password = Column(String)
    address = Column(String)
    profile_picture = Column(String, nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    teacher = relationship("Teacher", back_populates="students")
    scores = relationship("Score", back_populates="student")

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)  # e.g., "khmer", "math"
    value = Column(Integer)
    student_id = Column(Integer, ForeignKey("students.id"))
    student = relationship("Student", back_populates="scores")

Base.metadata.create_all(bind=engine)

# Pydantic models
class UserBase(BaseModel):
    name: str
    age: int
    gmail: str
    address: str

class TeacherCreate(UserBase):
    password: str

class StudentCreate(UserBase):
    password: str
    teacher_id: int

class StudentUpdate(UserBase):
    password: Optional[str] = None

class ScoreCreate(BaseModel):
    subject: str
    value: int

class ScoreUpdate(BaseModel):
    subject: Optional[str] = None
    value: Optional[int] = None

class Token(BaseModel):
    access_token: str
    token_type: str
    user_type: str
    user_id: int

# Security
SECRET_KEY = "your_secret_key"  # Change this!
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub") # type: ignore
        user_type: str = payload.get("type") # type: ignore
        if user_id is None or user_type is None:
            raise credentials_exception
        return {"id": user_id, "type": user_type}
    except JWTError:
        raise credentials_exception

# App
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")
os.makedirs("static/uploads", exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Routes
@app.get("/", response_class=HTMLResponse)
async def home():
    return templates.TemplateResponse("index.html", {"request": {}})

@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    user = db.query(Teacher).filter(Teacher.gmail == form_data.username).first()
    user_type = "teacher"
    if not user:
        user = db.query(Student).filter(Student.gmail == form_data.username).first()
        user_type = "student"
    if not user or form_data.password != user.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.id, "type": user_type}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer", "user_type": user_type, "user_id": user.id}

@app.post("/logout")
async def logout():
    # In a real app, invalidate token, but for simple, just redirect
    return RedirectResponse(url="/")

# Teacher routes
@app.get("/teacher/dashboard", response_class=HTMLResponse)
async def teacher_dashboard(current_user: dict = Depends(get_current_user), db=Depends(get_db)):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    teacher = db.query(Teacher).filter(Teacher.id == current_user["id"]).first()
    return templates.TemplateResponse("teacher_dashboard.html", {"request": {}, "teacher": teacher, "students": teacher.students})

@app.post("/teacher/create")
async def create_teacher(
    name: str = Form(...),
    age: int = Form(...),
    gmail: str = Form(...),
    password: str = Form(...),
    address: str = Form(...),
    profile_picture: UploadFile = File(None),
    db=Depends(get_db)
):
    teacher = Teacher(name=name, age=age, gmail=gmail, password=password, address=address)
    if profile_picture:
        file_path = f"static/uploads/{profile_picture.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(profile_picture.file, buffer)
        teacher.profile_picture = file_path # type: ignore
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

# Student routes
@app.get("/student/dashboard", response_class=HTMLResponse)
async def student_dashboard(current_user: dict = Depends(get_current_user), db=Depends(get_db)):
    if current_user["type"] != "student":
        raise HTTPException(status_code=403, detail="Not authorized")
    student = db.query(Student).filter(Student.id == current_user["id"]).first()
    return templates.TemplateResponse("student_dashboard.html", {"request": {}, "student": student, "scores": student.scores})

@app.post("/student/create")
async def create_student(
    name: str = Form(...),
    age: int = Form(...),
    gmail: str = Form(...),
    password: str = Form(...),
    address: str = Form(...),
    teacher_id: int = Form(...),
    profile_picture: UploadFile = File(None),
    db=Depends(get_db)
):
    student = Student(name=name, age=age, gmail=gmail, password=password, address=address, teacher_id=teacher_id)
    if profile_picture:
        file_path = f"static/uploads/{profile_picture.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(profile_picture.file, buffer)
        student.profile_picture = file_path # type: ignore
    db.add(student)
    db.commit()
    db.refresh(student)
    return RedirectResponse(url="/teacher/dashboard", status_code=303)  # Redirect to teacher dashboard assuming teacher creates


@app.post("/student/update")
async def update_student(
    student_id: int = Form(...),
    name: str = Form(...),
    age: int = Form(...),
    gmail: str = Form(...),
    password: Optional[str] = Form(None),
    address: str = Form(...),
    profile_picture: UploadFile = File(None),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.name = name
    student.age = age
    student.gmail = gmail
    if password:
        student.password = password
    student.address = address
    if profile_picture:
        file_path = f"static/uploads/{profile_picture.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(profile_picture.file, buffer)
        student.profile_picture = file_path
    db.commit()
    db.refresh(student)
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

@app.post("/student/delete")
async def delete_student(
    student_id: int = Form(...),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

# Score routes
@app.post("/score/create")
async def create_score(
    subject: str = Form(...),
    value: int = Form(...),
    student_id: int = Form(...),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    score = Score(subject=subject, value=value, student_id=student_id)
    db.add(score)
    db.commit()
    db.refresh(score)
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

@app.post("/score/update")
async def update_score(
    score_id: int = Form(...),
    subject: Optional[str] = Form(None),
    value: Optional[int] = Form(None),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    score = db.query(Score).filter(Score.id == score_id).first()
    if not score:
        raise HTTPException(status_code=404, detail="Score not found")
    if subject:
        score.subject = subject
    if value is not None:
        score.value = value
    db.commit()
    db.refresh(score)
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

@app.post("/score/delete")
async def delete_score(
    score_id: int = Form(...),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["type"] != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    score = db.query(Score).filter(Score.id == score_id).first()
    if not score:
        raise HTTPException(status_code=404, detail="Score not found")
    db.delete(score)
    db.commit()
    return RedirectResponse(url="/teacher/dashboard", status_code=303)

# Upload profile picture update (for both)
@app.post("/upload_profile")
async def upload_profile(
    profile_picture: UploadFile = File(...),
    user_type: str = Form(...),
    user_id: int = Form(...),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["id"] != user_id or current_user["type"] != user_type:
        raise HTTPException(status_code=403, detail="Not authorized")
    file_path = f"static/uploads/{profile_picture.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(profile_picture.file, buffer)
    if user_type == "teacher":
        user = db.query(Teacher).filter(Teacher.id == user_id).first()
    else:
        user = db.query(Student).filter(Student.id == user_id).first()
    user.profile_picture = file_path
    db.commit()
    return RedirectResponse(url=f"/{user_type}/dashboard", status_code=303)