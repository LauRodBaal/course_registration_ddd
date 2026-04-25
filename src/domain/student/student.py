from src.domain.student.student_id import StudentId


class Student:
    def __init__(self, student_id: StudentId, name: str, email: str):
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty.")
        if not email or not email.strip():
            raise ValueError("Student email cannot be empty.")

        self.student_id = student_id
        self.name = name.strip()
        self.email = email.strip()

    def to_dict(self):
        return {
            "student_id": str(self.student_id),
            "name": self.name,
            "email": self.email
        }