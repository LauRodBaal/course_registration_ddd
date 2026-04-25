class CourseCode:
    def __init__(self, value: str):
        if not value or not value.strip():
            raise ValueError("Course code cannot be empty.")
        self.value = value.strip().upper()

    def __eq__(self, other):
        return isinstance(other, CourseCode) and self.value == other.value

    def __str__(self):
        return self.value