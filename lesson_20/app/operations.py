from app.database import SessionLocal
from app.models import Student


# CREATE
def add_student(first_name, last_name, email):
    with SessionLocal() as session:
        student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email
        )

        session.add(student)
        session.commit()
        session.refresh(student)

        return student.id


# READ
def get_students():
    with SessionLocal() as session:
        return session.query(Student).all()


# UPDATE
def update_student(student_id, first_name=None, last_name=None, email=None):
    with SessionLocal() as session:
        student = session.get(Student, student_id)

        if student is None:
            return False

        if first_name is not None:
            student.first_name = first_name

        if last_name is not None:
            student.last_name = last_name

        if email is not None:
            student.email = email

        session.commit()
        return True


# DELETE
def delete_student(student_id):
    with SessionLocal() as session:
        student = session.get(Student, student_id)

        if student is None:
            return False

        session.delete(student)
        session.commit()

        return True