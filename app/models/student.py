from dataclasses import dataclass


@dataclass
class Student:
    """Represent a student in the management system."""

    student_id: int
    name: str
    age: int
    course: str
    email: str