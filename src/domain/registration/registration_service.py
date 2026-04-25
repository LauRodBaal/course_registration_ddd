from src.domain.registration.enrollment import Enrollment


class RegistrationService:
    def __init__(self, student_repository, course_repository, enrollment_repository):
        self.student_repository = student_repository
        self.course_repository = course_repository
        self.enrollment_repository = enrollment_repository

    def register_student(self, student_id, course_code):
        student = self.student_repository.get_by_id(student_id)
        if not student:
            raise ValueError("Student does not exist.")

        course = self.course_repository.get_by_code(course_code)
        if not course:
            raise ValueError("Course does not exist.")

        if self.enrollment_repository.exists(student_id, course_code):
            raise ValueError("Duplicate enrollment is not allowed.")

        if not course.has_available_slot():
            raise ValueError("Course has no available slots.")

        course.increase_enrollment()
        self.course_repository.update(course)

        enrollment = Enrollment(student.student_id, course.course_code)
        self.enrollment_repository.add(enrollment)

        return enrollment