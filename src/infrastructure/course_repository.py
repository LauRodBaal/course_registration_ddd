import json
import os
from src.domain.registration.course import Course
from src.domain.registration.course_code import CourseCode


class CourseRepository:
    def __init__(self, file_path="data/courses.json"):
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

    def add(self, course: Course):
        courses = self._read_all()
        courses.append(course.to_dict())
        self._write_all(courses)

    def get_by_code(self, course_code: str):
        courses = self._read_all()
        for c in courses:
            if c["course_code"] == course_code.upper():
                course = Course(CourseCode(c["course_code"]), c["title"], c["capacity"])
                course.enrolled_count = c.get("enrolled_count", 0)
                return course
        return None

    def get_all(self):
        courses = self._read_all()
        result = []
        for c in courses:
            course = Course(CourseCode(c["course_code"]), c["title"], c["capacity"])
            course.enrolled_count = c.get("enrolled_count", 0)
            result.append(course)
        return result

    def update(self, updated_course: Course):
        courses = self._read_all()
        for i, c in enumerate(courses):
            if c["course_code"] == str(updated_course.course_code):
                courses[i] = updated_course.to_dict()
                break
        self._write_all(courses)