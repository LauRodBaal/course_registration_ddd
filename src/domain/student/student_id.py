class StudentId:
    def __init__(self, value: str):
        if not value or not value.strip():
            raise ValueError("Student ID cannot be empty.")
        self.value = value.strip()

    def __eq__(self, other):
        return isinstance(other, StudentId) and self.value == other.value

    def __str__(self):
        return self.value