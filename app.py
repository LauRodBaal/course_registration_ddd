from flask import Flask, render_template, request, redirect, url_for

from src.domain.student.student_id import StudentId
from src.domain.student.student import Student
from src.domain.registration.course_code import CourseCode
from src.domain.registration.course import Course
from src.domain.registration.registration_service import RegistrationService

from src.infrastructure.student_repository import StudentRepository
from src.infrastructure.course_repository import CourseRepository
from src.infrastructure.enrollment_repository import EnrollmentRepository

app = Flask(__name__)

student_repository = StudentRepository()
course_repository = CourseRepository()
enrollment_repository = EnrollmentRepository()
registration_service = RegistrationService(
    student_repository,
    course_repository,
    enrollment_repository
)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def students():
    message = None

    if request.method == "POST":
        try:
            student_id = StudentId(request.form["student_id"])
            name = request.form["name"]
            email = request.form["email"]

            existing_student = student_repository.get_by_id(str(student_id))
            if existing_student:
                raise ValueError("Student ID already exists.")

            student = Student(student_id, name, email)
            student_repository.add(student)
            message = "Student registered successfully."
        except ValueError as e:
            message = str(e)

    all_students = student_repository.get_all()
    return render_template("students.html", students=all_students, message=message)


@app.route("/courses", methods=["GET", "POST"])
def courses():
    message = None

    if request.method == "POST":
        try:
            course_code = CourseCode(request.form["course_code"])
            title = request.form["title"]
            capacity = int(request.form["capacity"])

            existing_course = course_repository.get_by_code(str(course_code))
            if existing_course:
                raise ValueError("Course code already exists.")

            course = Course(course_code, title, capacity)
            course_repository.add(course)
            message = "Course created successfully."
        except ValueError as e:
            message = str(e)

    all_courses = course_repository.get_all()
    return render_template("courses.html", courses=all_courses, message=message)


@app.route("/enrollments", methods=["GET", "POST"])
def enrollments():
    message = None

    if request.method == "POST":
        try:
            student_id = request.form["student_id"]
            course_code = request.form["course_code"]

            registration_service.register_student(student_id, course_code)
            message = "Enrollment completed successfully."
        except ValueError as e:
            message = str(e)

    all_students = student_repository.get_all()
    all_courses = course_repository.get_all()
    all_enrollments = enrollment_repository.get_all()

    return render_template(
        "enrollments.html",
        students=all_students,
        courses=all_courses,
        enrollments=all_enrollments,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)