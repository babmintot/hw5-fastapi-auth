from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database.engine import get_db
from schemas.student import StudentCreate, StudentUpdate, StudentResponse
from crud import student as crud_student
from dependencies.auth import get_current_user, check_readonly_permission

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user.is_readonly:
        check_readonly_permission(current_user)
    return crud_student.create_student(db, student)

@router.get("/", response_model=List[StudentResponse])
def get_all_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return crud_student.get_all_students(db, skip, limit)

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    student = crud_student.get_student_by_id(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return student

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user.is_readonly:
        check_readonly_permission(current_user)
    updated = crud_student.update_student(db, student_id, student)
    if updated is None:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return updated

@router.delete("/{student_id}", status_code=204)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user.is_readonly:
        check_readonly_permission(current_user)
    success = crud_student.delete_student(db, student_id)
    if not success:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return None

@router.get("/faculty/{faculty}", response_model=List[StudentResponse])
def get_by_faculty(
    faculty: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return crud_student.get_students_by_faculty(db, faculty)

@router.get("/courses/unique", response_model=List[str])
def get_unique_courses(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    courses = crud_student.get_unique_courses(db)
    return [c[0] for c in courses]

@router.get("/courses/{course}/low-grade", response_model=List[StudentResponse])
def get_low_grade_students(
    course: str,
    max_grade: int = 30,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return crud_student.get_students_by_course_low_grade(db, course, max_grade)

@router.get("/faculty/{faculty}/average", response_model=dict)
def get_faculty_average(
    faculty: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    avg = crud_student.get_average_grade_by_faculty(db, faculty)
    if avg is None:
        raise HTTPException(status_code=404, detail="Факультет не найден")
    return {"faculty": faculty, "average_grade": avg}

@router.post("/load-csv", response_model=dict)
def load_from_csv(
    csv_path: str = "students.csv",
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        count = crud_student.load_students_from_csv(db, csv_path)
        return {"success": True, "message": f"Загружено {count} студентов", "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export-csv", response_model=dict)
def export_to_csv(
    csv_path: str = "export_students.csv",
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        count = crud_student.export_students_to_csv(db, csv_path)
        return {"success": True, "message": f"Экспортировано {count} записей", "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))