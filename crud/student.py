from sqlalchemy.orm import Session
from models.student import Student
from schemas.student import StudentCreate, StudentUpdate
from sqlalchemy import func, distinct
import csv

def create_student(db: Session, student: StudentCreate) -> Student:
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_all_students(db: Session, skip: int = 0, limit: int = 100) -> list:
    return db.query(Student).offset(skip).limit(limit).all()

def get_student_by_id(db: Session, student_id: int) -> Student | None:
    return db.query(Student).filter(Student.id == student_id).first()

def update_student(db: Session, student_id: int, student: StudentUpdate) -> Student | None:
    db_student = get_student_by_id(db, student_id)
    if db_student is None:
        return None
    update_data = student.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_student, field, value)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int) -> bool:
    db_student = get_student_by_id(db, student_id)
    if db_student is None:
        return False
    db.delete(db_student)
    db.commit()
    return True

def get_students_by_faculty(db: Session, faculty: str) -> list:
    return db.query(Student).filter(Student.faculty == faculty).all()

def get_unique_courses(db: Session) -> list:
    return db.query(distinct(Student.course)).all()

def get_students_by_course_low_grade(db: Session, course: str, max_grade: int = 30) -> list:
    return db.query(Student).filter(
        Student.course == course,
        Student.grade < max_grade
    ).all()

def get_average_grade_by_faculty(db: Session, faculty: str) -> float | None:
    result = db.query(func.avg(Student.grade)).filter(Student.faculty == faculty).scalar()
    return round(result, 2) if result else None

def load_students_from_csv(db: Session, csv_path: str = "students.csv") -> int:
    db.query(Student).delete()
    count = 0
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            student = Student(
                last_name=row["Фамилия"],
                first_name=row["Имя"],
                faculty=row["Факультет"],
                course=row["Курс"],
                grade=int(row["Оценка"])
            )
            db.add(student)
            count += 1
    db.commit()
    return count

def export_students_to_csv(db: Session, csv_path: str = "export_students.csv") -> int:
    students = db.query(Student).all()
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Фамилия", "Имя", "Факультет", "Курс", "Оценка"])
        for student in students:
            writer.writerow([
                student.last_name,
                student.first_name,
                student.faculty,
                student.course,
                student.grade
            ])
    return len(students)