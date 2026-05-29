from typing import List, Optional
from pydantic import BaseModel, Field

class StudentGrade:
    @staticmethod
    def get_grade(average_score: float) -> str:
        if average_score >= 90: return "A"
        elif average_score >= 80: return "B"
        elif average_score >= 70: return "C"
        elif average_score >= 60: return "D"
        elif average_score >= 50: return "E"
        else: return "F"

class StudentScore(BaseModel):
    kh_score: float = 0.00
    math_score: float = 0.00
    eng_score: float = 0.00

    @property
    def calculated_total(self) -> float:
        return self.kh_score + self.math_score + self.eng_score
    
    @property
    def calculated_average(self) -> float:
        return self.calculated_total / 3 if self.calculated_total > 0 else 0.0
    
    @property
    def grade(self) -> str:
        return StudentGrade.get_grade(self.calculated_average)

class StudentBase(BaseModel):
    kh_name: str = Field(min_length=3, max_length=100)
    en_name: str = Field(min_length=3, max_length=100)
    age: int = Field(gt=1, lt=150)
    gmail: str = Field(max_length=100, default="@gmail.com")
    password: str = Field(min_length=6, max_length=100)
    phone: str = Field(max_length=15)
    address: str = Field(max_length=50,)
    profile_picture: Optional[str] = None
    scores: List[StudentScore] = []