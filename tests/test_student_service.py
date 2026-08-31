import unittest

from app.exceptions.student_exceptions import (
    DuplicateStudentError,
    InvalidStudentDataError,
    StudentNotFoundError,
)
from app.services.student_service import StudentService


class TestStudentService(unittest.TestCase):
    """Test StudentService functionality."""

    def setUp(self) -> None:
        """Create a fresh service for each test."""

        self.service = StudentService()

    def test_create_student(self) -> None:
        """Test student creation."""

        student = self.service.create_student(
            101,
            "Divya",
            22,
            "Python",
            "divya@gmail.com",
        )

        self.assertEqual(student.student_id, 101)
        self.assertEqual(student.name, "Divya")

    def test_duplicate_student(self) -> None:
        """Test duplicate student ID handling."""

        self.service.create_student(
            101,
            "Divya",
            22,
            "Python",
            "divya@gmail.com",
        )

        with self.assertRaises(DuplicateStudentError):
            self.service.create_student(
                101,
                "Anu",
                21,
                "Java",
                "anu@gmail.com",
            )

    def test_get_student(self) -> None:
        """Test retrieving a student."""

        self.service.create_student(
            101,
            "Divya",
            22,
            "Python",
            "divya@gmail.com",
        )

        student = self.service.get_student(101)

        self.assertEqual(student.name, "Divya")

    def test_student_not_found(self) -> None:
        """Test student not found handling."""

        with self.assertRaises(StudentNotFoundError):
            self.service.get_student(999)

    def test_update_student(self) -> None:
        """Test student update."""

        self.service.create_student(
            101,
            "Divya",
            22,
            "Python",
            "divya@gmail.com",
        )

        updated_student = self.service.update_student(
            101,
            "Divya Revuri",
            23,
            "Advanced Python",
            "divya@gmail.com",
        )

        self.assertEqual(updated_student.name, "Divya Revuri")
        self.assertEqual(updated_student.age, 23)

    def test_delete_student(self) -> None:
        """Test student deletion."""

        self.service.create_student(
            101,
            "Divya",
            22,
            "Python",
            "divya@gmail.com",
        )

        self.service.delete_student(101)

        with self.assertRaises(StudentNotFoundError):
            self.service.get_student(101)

    def test_invalid_email(self) -> None:
        """Test invalid email validation."""

        with self.assertRaises(InvalidStudentDataError):
            self.service.create_student(
                101,
                "Divya",
                22,
                "Python",
                "invalid-email",
            )


if __name__ == "__main__":
    unittest.main()