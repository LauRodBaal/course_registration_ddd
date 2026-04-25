import json
import os
from src.domain.student.student import Student
from src.domain.student.student_id import StudentId


class StudentRepository:
    def __init__(self, file_path="data/students.json"):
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

    def add(self, student: Student):
        students = self._read_all()
        students.append(student.to_dict())
        self._write_all(students)

    def get_by_id(self, student_id: str):
        students = self._read_all()
        for s in students:
            if s["student_id"] == student_id:
                return Student(StudentId(s["student_id"]), s["name"], s["email"])
        return None

    def get_all(self):
        students = self._read_all()
        return [
            Student(StudentId(s["student_id"]), s["name"], s["email"])
            for s in students
        ]