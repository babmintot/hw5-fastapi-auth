from pydantic import BaseModel, Field
from typing import Optional

class StudentCreate(BaseModel):
    last_name: str = Field(..., min_length=1, max_length=100)
    first_name: str = Field(..., min_length=1, max_length=100)
    faculty: str = Field(..., min_length=1, max_length=50)
    course: str = Field(..., min_length=1, max_length=100)
    grade: int = Field(..., ge=0, le=100)

class StudentUpdate(BaseModel):
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    faculty: Optional[str] = Field(None, min_length=1, max_length=50)
    course: Optional[str] = Field(None, min_length=1, max_length=100)
    grade: Optional[int] = Field(None, ge=0, le=100)

class StudentResponse(BaseModel):
    id: int
    last_name: str
    first_name: str
    faculty: str
    course: str
    grade: int
    
    class Config:
        from_attributes = True

class FacultyAverage(BaseModel):
    faculty: str
    average_grade: float