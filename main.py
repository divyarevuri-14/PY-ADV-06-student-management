import logging

from app.config.settings import LOG_FILE
from app.exceptions.student_exceptions import (
    StudentManagementError,
)
from app.services.student_service import StudentService


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def display_menu() -> None:
    """Display the application menu."""

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. View All Students")
    print("6. Exit")


def add_student(service: StudentService) -> None:
    """Read input and create a student."""

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    student = service.create_student(
        student_id,
        name,
        age,
        course,
        email,
    )

    print(f"Student created successfully: {student}")


def update_student(service: StudentService) -> None:
    """Read input and update a student."""

    student_id = int(input("Enter Student ID: "))
    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    course = input("Enter New Course: ")
    email = input("Enter New Email: ")

    student = service.update_student(
        student_id,
        name,
        age,
        course,
        email,
    )

    print(f"Student updated successfully: {student}")


def delete_student(service: StudentService) -> None:
    """Delete a student."""

    student_id = int(input("Enter Student ID: "))

    service.delete_student(student_id)

    print("Student deleted successfully.")


def search_students(service: StudentService) -> None:
    """Search for students."""

    keyword = input("Enter search keyword: ")

    students = service.search_students(keyword)

    if not students:
        print("No students found.")
        return

    for student in students:
        print(student)


def display_all_students(service: StudentService) -> None:
    """Display all students."""

    students = service.get_all_students()

    if not students:
        print("No students available.")
        return

    for student in students:
        print(student)


def main() -> None:
    """Run the Student Management System."""

    service = StudentService()

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                add_student(service)

            elif choice == "2":
                update_student(service)

            elif choice == "3":
                delete_student(service)

            elif choice == "4":
                search_students(service)

            elif choice == "5":
                display_all_students(service)

            elif choice == "6":
                print("Thank you for using Student Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Please enter valid numeric values.")

        except StudentManagementError as error:
            logging.error("Application error: %s", error)
            print(f"Error: {error}")


if __name__ == "__main__":
    main()