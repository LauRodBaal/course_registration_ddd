# Course Registration System

## Project Description

This project is a simple course registration system designed to demonstrate the application of Domain-Driven Design (DDD) principles. The system allows students to be registered, courses to be created, and students to be enrolled in courses while enforcing important business rules such as capacity limits and prevention of duplicate enrollments.

## Features

- Register new students
- Create courses with limited capacity
- Enroll students in courses
- Prevent duplicate enrollments
- Enforce course capacity rules
- View students, courses, and enrollments

## 1. Domain Analysis
The domain of this project is university course registration. This domain involves managing students, courses, and the process of enrolling students into available courses.

In a typical university environment, students must register for courses each academic term. Each course has a limited capacity, and students are only allowed to enroll if there is available space. Additionally, a student cannot enroll in the same course more than once.

The system must handle the interaction between students and courses, ensuring that all business rules are respected, such as capacity limits and enrollment validation. The domain also includes maintaining accurate records of students and their enrollments.

The main actors in this domain are students and system administrators who manage course offerings. The system is responsible for enforcing rules and ensuring data consistency throughout the registration process.

## 2. Core, Supporting, and Generic Domains

The system can be divided into three types of domains according to their role and importance within the application.

The **Core Domain** is **Course Registration**. This is the most important part of the system because it contains the main business logic and the primary purpose of the application. It is responsible for enrolling students in courses, verifying course capacity, and preventing duplicate enrollments.

The **Supporting Domain** is **Student Management**. This domain supports the core functionality by maintaining student information, such as student records and identification data. Although it is necessary for the system to work correctly, it does not contain the most critical business rules.

The **Generic Domain** includes the technical and infrastructure-related elements of the system, such as data persistence, file handling, and user interaction. In this project, JSON files are used for persistence, and a simple web interface will be used to allow interaction with the system.

## 3. Bounded Contexts
The system is divided into two main bounded contexts: Student Management and Course Registration.

The Student Management bounded context is responsible for handling student-related information. Its main responsibility is to create, store, and retrieve student records. This context focuses only on student identity and basic student data.

The Course Registration bounded context is responsible for course enrollment operations. Its responsibilities include managing courses, verifying available capacity, and registering students in courses while enforcing business rules.

These two bounded contexts are separated because they represent different areas of responsibility within the domain. Student Management provides student information, while Course Registration uses that information to perform enrollment-related operations.


## 4. Context Map
The context map of the system shows the relationship between the two bounded contexts.

- Student Management provides student information.
- Course Registration depends on student information in order to enroll students in courses.

This relationship can be described as a simple upstream/downstream relationship, where Student Management acts as the upstream context and Course Registration acts as the downstream context.

Student Management ---> Course Registration

## 5. Ubiquitous Language
The following terms form the ubiquitous language of the system and are used consistently throughout the analysis, design, and implementation:

- Student: a person who can register for courses.
- Student ID: the unique identifier assigned to a student.
- Course: an academic subject offered for enrollment.
- Course Code: the unique code assigned to a course.
- Enrollment: the act of registering a student in a course.
- Course Capacity: the maximum number of students allowed in a course.
- Registration: the process of enrolling a student in a course.
- Duplicate Enrollment: an invalid situation where a student is enrolled in the same course more than once.
- Available Slot: a free space remaining in a course.
- Administrator: a system user responsible for managing students or course offerings.

## 6. Domain Model
The domain model of the system is centered on the process of registering students in courses.

The main entities in the system are:

- Student
- Course
- Enrollment

A Student represents a university student with a unique identity.  
A Course represents an academic course that has a code, a name, and a limited capacity.  
An Enrollment represents the association between a student and a course.

The main value objects in the system are:

- StudentId
- CourseCode

These value objects are used to represent identifiers in a more explicit and meaningful way.

The main aggregate root in the system is Course, because it is responsible for controlling the enrollment rules related to capacity and duplicate registration. The Course aggregate ensures that students cannot be enrolled beyond capacity and cannot be added more than once.

A domain service called RegistrationService is used to coordinate the enrollment process. This service is responsible for:

- verifying that the student exists
- verifying that the course exists
- checking course capacity
- preventing duplicate enrollment
- creating a valid enrollment

The main business rules in the domain are:

1. A student must exist before being enrolled in a course.
2. A course must exist before enrollment is possible.
3. A student cannot be enrolled in the same course more than once.
4. A course cannot exceed its maximum capacity.
5. Each enrollment must be linked to one valid student and one valid course.

## Project Structure

- docs/: Domain-Driven Design analysis and documentation
- diagrams/: Context map and domain model diagrams
- src/domain/: Domain logic (entities, value objects, domain service)
- src/infrastructure/: Repositories for data persistence
- templates/: HTML views
- static/: CSS styles
- data/: JSON files for persistence
- app.py: Main Flask application

## Technologies Used

- Python
- Flask
- HTML/CSS
- JSON (for persistence)

## How to Run the Project

1. Install dependencies:
   pip install flask

2. Run the application:
   python app.py

3. Open your browser and go to:
   http://127.0.0.1:5000