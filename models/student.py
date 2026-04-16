from sqlalchemy import Column, Integer, String
from database.engine import Base

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    last_name = Column(String(100), nullable=False, index=True)
    first_name = Column(String(100), nullable=False, index=True)
    faculty = Column(String(50), nullable=False, index=True)
    course = Column(String(100), nullable=False)
    grade = Column(Integer, nullable=False)