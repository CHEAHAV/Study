import datetime
import os
from dotenv import load_dotenv
from sqlalchemy import DateTime, create_engine, Column, BigInteger, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

# Database Connection String
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    phone = Column(String)
    source = Column(String)
    # OTP FIELDS
    otp_code = Column(String, nullable=True)
    otp_expiry = Column(DateTime, nullable=True)

# Create tables
Base.metadata.create_all(bind=engine)

def set_user_otp(user_id: int, otp: str):
    """Generates an OTP and sets expiration to 5 minutes from now"""
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.otp_code = otp # type: ignore
            # Fixed: Use datetime.datetime.now() and datetime.timedelta
            user.otp_expiry = datetime.datetime.now() + datetime.timedelta(minutes=5) # type: ignore
            db.commit()
    finally:
        db.close()

def verify_user_otp(user_id: int, input_code: str) -> bool:
    """Checks if the OTP is correct and not expired"""
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if user and user.otp_code == input_code: # type: ignore
            # Check if current time is before expiry time
            if user.otp_expiry and datetime.datetime.now() < user.otp_expiry: # type: ignore
                return True
        return False
    finally:
        db.close()

def save_user(user_id: int, data: dict):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            user = User(id=user_id)
            db.add(user)
        user.name = data['name']
        user.phone = data['phone']
        user.source = data.get('source', 'Unknown')
        db.commit()
    finally:
        db.close()

def get_user(user_id: int):
    db = SessionLocal()
    try:
        return db.query(User).filter(User.id == user_id).first()
    finally:
        db.close()

def get_all_users():
    db = SessionLocal()
    try:
        return db.query(User).all()
    finally:
        db.close()