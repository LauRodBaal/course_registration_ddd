import json
import os
from src.domain.registration.enrollment import Enrollment
from src.domain.student.student_id import StudentId
from src.domain.registration.course_code import CourseCode


class EnrollmentRepository:
    def __init__(self, file_path="data/enrollments.json"):
        self.file_path = file_path
        self._ensure_file()

    def _ensure_file(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as file:
                json.dump([], file)

    def _read_all(self):
        with open(self.file_path, "r") as file:
            return json.load(file)

    def _write_all(self, data):
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=2)

    def add(self, enrollment: Enrollment):
        enrollments = self._read_all()
        enrollments.append(enrollment.to_dict())
        self._write_all(enrollments)

    def exists(self, student_id: str, course_code: str):
        enrollments = self._read_all()
        return any(
            e["student_id"] == student_id and e["course_code"] == course_code.upper()
            for e in enrollments
        )

    def get_all(self):
        enrollments = self._read_all()
        return [
            Enrollment(StudentId(e["student_id"]), CourseCode(e["course_code"]))
            for e in enrollments
        ]