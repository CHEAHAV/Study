from sqlalchemy import Column, ForeignKey, Integer, String, Float
from database import Base

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    kh_name = Column(String, index=True)
    en_name = Column(String, index=True)
    age = Column(Integer)
    gmail = Column(String, unique=True, index=True)
    password = Column(String, nullable=False)
    phone = Column(String, unique=True, index=True)
    address = Column(String)
    profile_picture = Column(String, nullable=True)

class Score(Base):
    __tablename__ = "scores"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    kh_score = Column(Float)
    math_score = Column(Float)
    eng_score = Column(Float)
    total_score = Column(Float)
    average_score = Column(Float)

class Grade(Base):
    __tablename__ = "grades"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    grade = Column(String)