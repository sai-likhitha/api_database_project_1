from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database import SessionLocal
import crud
import schemas

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/students", response_model=schemas.StudentResponse)
             
def create_student(
        student: schemas.StudentCreate,
        db: Session = Depends(get_db)
):

    return crud.create_student(db, student)

@router.get("/students", response_model=list[schemas.StudentResponse])
            
def get_all(
        db: Session = Depends(get_db)
):

    return crud.get_all_students(db)


@router.get("/students/{student_id}",
            response_model=schemas.StudentResponse)
def get_student(
        employee_id: int,
        db: Session = Depends(get_db)
):

    emp = crud.get_student(db, student_id)

    if emp is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return emp


@router.put("/students/{student_id}",
            response_model=schemas.StudentResponse)
def update_student(
        student_id: int,
        student: schemas.StudentUpdate,
        db: Session = Depends(get_db)
):

    emp = crud.update_student(
        db,
        student_id,
        student
    )

    if emp is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return emp


@router.delete("/students/{student_id}")
def delete_student(
        student_id: int,
        db: Session = Depends(get_db)
):

    emp = crud.delete_student(
        db,
        student_id
    )

    if emp is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }