from sqlalchemy.orm import Session
from models import Student_Details
from schemas import StudentCreate, StudentUpdate


def create_student(db: Session, student: StudentCreate):

    std = Student_Details(
        name=student.name,
        age=student.age
    )
    

    db.add(std)

    db.commit()

    db.refresh(std)
    return emp


def get_all_students(db: Session):

    return db.query(Student_Details).all()


def get_student(db: Session, student_id: int):

    return (
        db.query(Student_Details)
        .filter(Student_Details.id == student_id)
        .first()
    )


def update_employee(
    db: Session,
    student_id: int,
    student: StudentUpdate
):

    std = (
        db.query(Student_Details)
        .filter(Student_Details.id == student_id)
        .first()
    )

    if std:

        std.name = student.name
        std.age = student.age
        db.commit()

        db.refresh(std)

    return std


def delete_student(db: Session, student_id: int):

    std = (
        db.query(Student_Details)
        .filter(Student_Details.id == student_id)
        .first()
    )

    if std:
        db.delete(std)

        db.commit()

    return std