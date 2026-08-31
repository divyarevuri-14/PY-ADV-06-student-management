import re

from app.exceptions.student_exceptions import InvalidStudentDataError


def validate_name(name: str) -> str:
    """Validate and return a student's name."""

    cleaned_name = name.strip()

    if not cleaned_name:
        raise InvalidStudentDataError("Name cannot be empty.")

    if not cleaned_name.replace(" ", "").isalpha():
        raise InvalidStudentDataError(
            "Name must contain only alphabetic characters."
        )

    return cleaned_name


def validate_age(age: int) -> int:
    """Validate and return a student's age."""

    if age < 5 or age > 100:
        raise InvalidStudentDataError(
            "Age must be between 5 and 100."
        )

    return age


def validate_course(course: str) -> str:
    """Validate and return a student's course."""

    cleaned_course = course.strip()

    if not cleaned_course:
        raise InvalidStudentDataError("Course cannot be empty.")

    return cleaned_course


def validate_email(email: str) -> str:
    """Validate and return a student's email."""

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not re.match(pattern, email):
        raise InvalidStudentDataError("Invalid email address.")

    return email.strip().lower()