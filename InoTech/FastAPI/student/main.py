import json
import os
import uuid
from typing import List
from fastapi import Depends, FastAPI, Form, HTTPException, File, UploadFile
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

import model
from database import engine, get_db, db_dependency
from validator import StudentBase, StudentScore
from hashing import Hash

# Create Tables
model.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

UPLOAD_DIR = "uploads/profile_pictures"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.post('/students/', tags=["Students"])
async def create_student(
    kh_name: str = Form(...),
    en_name: str = Form(...),
    age: int = Form(...),
    gmail: str = Form(...),
    password: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    profile_picture: UploadFile = File(default=None),
    scores_json: str = Form(default='[]'),
    db: Session = Depends(get_db)
):
    try:
        # 1. Parse JSON Scores
        try:
            scores_data = json.loads(scores_json)
            if isinstance(scores_data, dict): scores_data = [scores_data]
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid JSON in scores_json")

        # 2. Handle File
        profile_filename = None
        if profile_picture and profile_picture.filename:
            # Save file with original name 
            profile_filename = profile_picture.filename
            # To avoid filename conflicts, you can generate a unique name using uuid:
            file_path = os.path.join(UPLOAD_DIR, profile_filename)
            # Save the uploaded file
            content = await profile_picture.read()
            with open(file_path, "wb") as f:
                f.write(content)
            
            # if you want to generate unique filenames, uncomment below:
            # file_ext = os.path.splitext(profile_picture.filename)[1]
            # profile_filename = f"{uuid.uuid4()}{file_ext}"
            # file_path = os.path.join(UPLOAD_DIR, profile_filename)
                
    

        # 3. Check Uniqueness
        if db.query(model.Student).filter(model.Student.gmail == gmail).first():
            raise HTTPException(status_code=400, detail="Email exists")

        # 4. Save Student
        new_student = model.Student(
            kh_name=kh_name, en_name=en_name, age=age, gmail=gmail,
            password=Hash.bcrypt(password), phone=phone, address=address,
            profile_picture=profile_filename
        )
        db.add(new_student)
        db.flush()

        # 5. Save Scores & Grades
        for item in scores_data:
            s_obj = StudentScore(**item)
            db_score = model.Score(
                student_id=new_student.id,
                kh_score=s_obj.kh_score,
                math_score=s_obj.math_score,
                eng_score=s_obj.eng_score,
                total_score=s_obj.calculated_total,
                average_score=s_obj.calculated_average
            )
            db.add(db_score)
            db.add(model.Grade(student_id=new_student.id, grade=s_obj.grade))

        db.commit()
        return {"message": "Success", "id": new_student.id}

    except Exception as e:
        db.rollback()
        raise e

@app.get('/students/{student_id}', tags=["Students"])
def get_student_info(student_id: int, db: db_dependency):
    student = db.query(model.Student).filter(model.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    scores = db.query(model.Score).filter(model.Score.student_id == student_id).all()
    grades = db.query(model.Grade).filter(model.Grade.student_id == student_id).all()
    
    return {"student": student, "scores": scores, "grades": grades}

@app.put('/students/{student_id}', tags=["Students"])
async def update_student(
    student_id: int,
    kh_name: str = Form(...),
    en_name: str = Form(...),
    age: int = Form(...),
    gmail: str = Form(...),
    password: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    profile_picture: UploadFile = File(None),
    scores_json: str = Form(default='[]'),
    db: Session = Depends(get_db)
):
    # 1. Check if student exists
    db_student = db.query(model.Student).filter(model.Student.id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    try:
        # 2. Parse JSON Scores
        try:
            scores_data = json.loads(scores_json)
            if isinstance(scores_data, dict): scores_data = [scores_data]
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid JSON in scores_json")

       # 3. Handle File Upload & Cleanup
        if profile_picture and profile_picture.filename:
            # REMOVE OLD IMAGE
            if db_student.profile_picture is not None:
                old_file_path = os.path.join(UPLOAD_DIR, str(db_student.profile_picture))
                if os.path.exists(old_file_path):
                    try:
                        os.remove(old_file_path)
                    except Exception as e:
                        print(f"Warning: Could not delete old file {old_file_path}: {e}")

            # Save the new file with original filename
            profile_filename = profile_picture.filename
            file_path = os.path.join(UPLOAD_DIR, profile_filename)
            
            content = await profile_picture.read()
            with open(file_path, "wb") as f:
                f.write(content)
            
            # Update database record for the picture
            setattr(db_student, 'profile_picture', profile_filename)

        # 4. Update Student Text Fields
        update_data = {
            model.Student.kh_name: kh_name,
            model.Student.en_name: en_name,
            model.Student.age: age,
            model.Student.gmail: gmail,
            model.Student.phone: phone,
            model.Student.address: address,
            model.Student.password: Hash.bcrypt(password)
        }
        db.query(model.Student).filter(model.Student.id == student_id).update(update_data, synchronize_session=False)
        db.flush()

        # 5. Refresh Scores and Grades
        # Delete old ones first
        db.query(model.Score).filter(model.Score.student_id == student_id).delete()
        db.query(model.Grade).filter(model.Grade.student_id == student_id).delete()

        # Add new ones from the form
        for item in scores_data:
            s_obj = StudentScore(**item)
            new_score = model.Score(
                student_id=student_id,
                kh_score=s_obj.kh_score,
                math_score=s_obj.math_score,
                eng_score=s_obj.eng_score,
                total_score=s_obj.calculated_total,
                average_score=s_obj.calculated_average
            )
            db.add(new_score)
            db.add(model.Grade(student_id=student_id, grade=s_obj.grade))

        db.commit()
        return {"message": "Student updated successfully", "id": student_id}

    except Exception as e:
        db.rollback()
        print(f"Update Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.delete('/students/{student_id}', tags=["Students"])
def delete_student(student_id: int, db: db_dependency):
    student = db.query(model.Student).filter(model.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    db.query(model.Score).filter(model.Score.student_id == student_id).delete()
    db.query(model.Grade).filter(model.Grade.student_id == student_id).delete()
    db.delete(student)
    db.commit()
    return {"message": "Deleted"}