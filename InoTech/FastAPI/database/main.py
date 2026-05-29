from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Annotated
import models
from database import engine, SessionLocal
from sqlalchemy.orm import Session

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class ChoiceBase(BaseModel):
    choice_text: str
    is_correct: bool

class QuestionBase(BaseModel):
    question_text: str
    choices: List[ChoiceBase]
    

# Dependency for getting DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@app.get('/questions/')
async def read_questions(db: db_dependency):
    results = db.query(models.Questions).all()
    return results

@app.get('/questions/{question_id}')
async def read_question(question_id: int, db:db_dependency):
    result = db.query(models.Questions).filter(models.Questions.id == question_id).first()
    if not result:
        raise HTTPException(status_code=404, detail="Question not found")
    return result

@app.get('/choices/')
async def read_all_choices(db: db_dependency):
    results = db.query(models.Choices).all()
    return results


@app.get('/choices/{question_id}')
async def read_choices(question_id: int, db: db_dependency):
    results = db.query(models.Choices).filter(models.Choices.question_id == question_id).all()
    if not results:
        raise HTTPException(status_code=404, detail="Choices not found for the given question")
    return results

@app.post('/questions/')
async def create_question(question: QuestionBase, db: db_dependency):
    # Create question
    db_question = models.Questions(question_text=question.question_text)
    db.add(db_question)
    db.commit()  # Added commit before refresh
    db.refresh(db_question)
    
    # Create choices
    for choice in question.choices:
        db_choice = models.Choices(
            choice_text=choice.choice_text, 
            is_correct=choice.is_correct, 
            question_id=db_question.id
        )
        db.add(db_choice)
    
    db.commit()  # Commit all choices at once
    
    return {"message": "Question created successfully", "question_id": db_question.id}

@app.delete('/choices/{choice_id}')
async def delete_choice(choice_id: int, db : db_dependency):
    result = db.query(models.Choices).filter(models.Choices.id == choice_id).first()
    if not result :
        raise HTTPException(status_code=404, detail="Choice not found")
    db.delete(result)
    db.commit()
    return {"message": "Choice deleted successfully"}
    
@app.delete('/questions/{question_id}')
async def delete_question(question_id: int, db: db_dependency):
    result = db.query(models.Questions).filter(models.Questions.id == question_id).first()
    if not result:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Delete associated choices first
    db.query(models.Choices).filter(models.Choices.question_id == question_id).delete()
    
    # Then delete the question
    db.delete(result)
    db.commit()
    return {"message": "Question and its choices deleted successfully"}


@app.put('/choices/{choice_id}')
async def update_choice(choice_id: int, choice: ChoiceBase, db: db_dependency):
    db_choice = db.query(models.Choices).filter(models.Choices.id == choice_id).first()
    if not db_choice:
        raise HTTPException(status_code=404, detail="Choice not found")
    
    setattr(db_choice, 'choice_text', choice.choice_text)
    setattr(db_choice, 'is_correct', choice.is_correct)
    
    db.commit()
    db.refresh(db_choice)
    
    return {"message": "Choice updated successfully", "choice": db_choice}