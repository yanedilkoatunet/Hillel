
import pytest

from app.database import engine, SessionLocal
from app.models import Student
from app.operations import (
    add_student,
    get_students,
    update_student,
    delete_student
)


TEST_EMAILS = [
    "test_student@test.com",
    "anna_test@test.com",
    "john_test@test.com",
    "kate_test@test.com"
]


@pytest.fixture(autouse=True)
def clean_test_students():
    with SessionLocal() as session:
        session.query(Student).filter(
            Student.email.in_(TEST_EMAILS)
        ).delete(synchronize_session=False)
        session.commit()

    yield

    with SessionLocal() as session:
        session.query(Student).filter(
            Student.email.in_(TEST_EMAILS)
        ).delete(synchronize_session=False)
        session.commit()


def test_database_connection():
    with engine.connect() as connection:
        assert connection is not None


def test_add_student():
    student_id = add_student(
        "Test",
        "Student",
        "test_student@test.com"
    )

    with SessionLocal() as session:
        student = session.get(Student, student_id)

        assert student is not None
        assert student.first_name == "Test"
        assert student.last_name == "Student"


def test_get_students():
    add_student("Anna", "Brown", "anna_test@test.com")

    students = get_students()

    assert any(student.email == "anna_test@test.com" for student in students)


def test_update_student():
    student_id = add_student(
        "John",
        "Smith",
        "john_test@test.com"
    )

    result = update_student(student_id, first_name="Michael")

    with SessionLocal() as session:
        student = session.get(Student, student_id)

        assert result is True
        assert student.first_name == "Michael"


def test_delete_student():
    student_id = add_student(
        "Kate",
        "Brown",
        "kate_test@test.com"
    )

    result = delete_student(student_id)

    with SessionLocal() as session:
        student = session.get(Student, student_id)

        assert result is True
        assert student is None
