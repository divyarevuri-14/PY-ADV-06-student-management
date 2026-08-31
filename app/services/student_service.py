import logging

from app.exceptions.student_exceptions import (
    DuplicateStudentError,
    StudentNotFoundError,
)
from app.models.student import Student
from app.utils.validators import (
    validate_age,
    validate_course,
    validate_email,
    validate_name,
)

logger = logging.getLogger(__name__)


class StudentService:
    """Provides business operations for student management."""

    def __init__(self) -> None:
        self._students: dict[int, Student] = {}

    def create_student(
        self,
        student_id: int,
        name: str,
        age: int,
        course: str,
        email: str,
    ) -> Student:
        """Create and store a new student."""

        if student_id in self._students:
            raise DuplicateStudentError(
                f"Student ID {student_id} already exists."
            )

        student = Student(
            student_id=student_id,
            name=validate_name(name),
            age=validate_age(age),
            course=validate_course(course),
            email=validate_email(email),
        )

        self._students[student_id] = student

        logger.info(
            "Student created successfully: ID=%s, Name=%s",
            student_id,
            student.name,
        )

        return student

    def get_student(self, student_id: int) -> Student:
        """Return a student by ID."""

        if student_id not in self._students:
            raise StudentNotFoundError(
                f"Student ID {student_id} not found."
            )

        return self._students[student_id]

    def get_all_students(self) -> list[Student]:
        """Return all students."""

        return list(self._students.values())

    def update_student(
        self,
        student_id: int,
        name: str,
        age: int,
        course: str,
        email: str,
    ) -> Student:
        """Update an existing student's information."""

        student = self.get_student(student_id)

        student.name = validate_name(name)
        student.age = validate_age(age)
        student.course = validate_course(course)
        student.email = validate_email(email)

        logger.info("Student updated successfully: ID=%s", student_id)

        return student

    def delete_student(self, student_id: int) -> None:
        """Delete a student by ID."""

        self.get_student(student_id)

        del self._students[student_id]

        logger.info("Student deleted successfully: ID=%s", student_id)

    def search_students(self, keyword: str) -> list[Student]:
        """Search students by name, course, or email."""

        search_term = keyword.strip().lower()

        return [
            student
            for student in self._students.values()
            if (
                search_term in student.name.lower()
                or search_term in student.course.lower()
                or search_term in student.email.lower()
            )
        ]