from src.domain.registration.course_code import CourseCode


class Course:
    def __init__(self, course_code: CourseCode, title: str, capacity: int):
        if not title or not title.strip():
            raise ValueError("Course title cannot be empty.")
        if capacity <= 0:
            raise ValueError("Course capacity must be greater than zero.")

        self.course_code = course_code
        self.title = title.strip()
        self.capacity = capacity
        self.enrolled_count = 0

    def has_available_slot(self) -> bool:
        return self.enrolled_count < self.capacity

    def increase_enrollment(self):
        if not self.has_available_slot():
            raise ValueError("Course has reached maximum capacity.")
        self.enrolled_count += 1

    def to_dict(self):
        return {
            "course_code": str(self.course_code),
            "title": self.title,
            "capacity": self.capacity,
            "enrolled_count": self.enrolled_count
        }