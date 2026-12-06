from app.database import Base, engine
from app import models
from app.operations import (
    add_student,
    get_students,
    update_student,
    delete_student
)


def main():
    # Create database tables
    Base.metadata.create_all(engine)

    # CREATE
    print("\n--- ADDING STUDENT ---")
    student_id = add_student("John", "Smith", "john@test.com")
    print(f"Student added! ID: {student_id}")

    # READ
    print("\n--- GETTING STUDENTS ---")
    students = get_students()

    for student in students:
        print(
            f"ID: {student.id}, "
            f"Name: {student.first_name} {student.last_name}, "
            f"Email: {student.email}"
        )

    # UPDATE
    print("\n--- UPDATING STUDENT ---")
    result = update_student(student_id, first_name="Michael")
    print(f"Student updated: {result}")

    # READ AFTER UPDATE
    print("\n--- CHECKING UPDATED STUDENT ---")
    students = get_students()

    for student in students:
        print(f"{student.id}: {student.first_name} {student.last_name}")

    # DELETE
    print("\n--- DELETING STUDENT ---")
    result = delete_student(student_id)
    print(f"Student deleted: {result}")


if __name__ == "__main__":
    main()