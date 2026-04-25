from src.domain.student.student_id import StudentId
from src.domain.registration.course_code import CourseCode


class Enrollment:
    def __init__(self, student_id: StudentId, course_code: CourseCode):
        self.student_id = student_id
        self.course_code = course_code

    def to_dict(self):
        return {
            "student_id": str(self.student_id),
            "course_code": str(self.course_code)
        }