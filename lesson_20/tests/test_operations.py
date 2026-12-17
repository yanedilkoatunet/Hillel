import pytest
import allure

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


@allure.feature("Database")
@allure.story("Database connection")
def test_database_connection():
    with allure.step("Connect to the database"):
        with engine.connect() as connection:
            assert connection is not None


@allure.feature("Student management")
@allure.story("Add student")
def test_add_student():
    with allure.step("Add a new student"):
        student_id = add_student(
            "Test",
            "Student",
            "test_student@test.com"
        )

    with allure.step("Get student from database"):
        with SessionLocal() as session:
            student = session.get(Student, student_id)

    with allure.step("Verify student data"):
        assert student is not None
        assert student.first_name == "Test"
        assert student.last_name == "Student"


@allure.feature("Student management")
@allure.story("Get students")
def test_get_students():
    with allure.step("Add a new student"):
        add_student("Anna", "Brown", "anna_test@test.com")

    with allure.step("Get all students"):
        students = get_students()

    with allure.step("Verify student exists in the list"):
        assert any(
            student.email == "anna_test@test.com"
            for student in students
        )


@allure.feature("Student management")
@allure.story("Update student")
def test_update_student():
    with allure.step("Add a new student"):
        student_id = add_student(
            "John",
            "Smith",
            "john_test@test.com"
        )

    with allure.step("Update student's first name"):
        result = update_student(student_id, first_name="Michael")

    with allure.step("Get updated student from database"):
        with SessionLocal() as session:
            student = session.get(Student, student_id)

    with allure.step("Verify updated student data"):
        assert result is True
        assert student is not None
        assert student.first_name == "Michael"


@allure.feature("Student management")
@allure.story("Delete student")
def test_delete_student():
    with allure.step("Add a new student"):
        student_id = add_student(
            "Kate",
            "Brown",
            "kate_test@test.com"
        )

    with allure.step("Delete student"):
        result = delete_student(student_id)

    with allure.step("Check that student was deleted"):
        with SessionLocal() as session:
            student = session.get(Student, student_id)

        assert result is True
        assert student is None
