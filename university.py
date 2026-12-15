
import csv

from student import Student
from lecturer import Lecturer
from course import Course
from enrollment import Enrollment


class University:
    """Manage university students, lecturers and courses."""

    def __init__(self, name):
        self.name = name
        self.students = {}
        self.lecturers = {}
        self.courses = {}
        self.enrollments = []

    def add_student(self, student):
        """Add a student to the university."""
        if student.student_id not in self.students:
            self.students[student.student_id] = student
            return True
        return False

    def add_lecturer(self, lecturer):
        """Add a lecturer to the university."""
        if lecturer.lecturer_id not in self.lecturers:
            self.lecturers[lecturer.lecturer_id] = lecturer
            return True
        return False

    def add_course(self, course):
        """Add a course to the university."""
        if course.course_id not in self.courses:
            self.courses[course.course_id] = course
            return True
        return False

    def enroll_student(self, enrollment):
        """Enroll a student in a course."""
        if enrollment.student.student_id not in self.students:
            return False

        if enrollment.course.course_id not in self.courses:
            return False

        if enrollment.enroll_student():
            self.enrollments.append(enrollment)
            return True

        return False

    def display_students(self):
        """Display all registered students."""
        if not self.students:
            print("No students registered.")
        else:
            for student in self.students.values():
                print(student)

    def display_lecturers(self):
        """Display all registered lecturers."""
        if not self.lecturers:
            print("No lecturers registered.")
        else:
            for lecturer in self.lecturers.values():
                print(lecturer)

    def display_courses(self):
        """Display all available courses."""
        if not self.courses:
            print("No courses available.")
        else:
            for course in self.courses.values():
                print(course)

    def display_enrollments(self):
        """Display all student enrollments."""
        if not self.enrollments:
            print("No enrollments available.")
        else:
            for enrollment in self.enrollments:
                print(enrollment)

    def save_data(self):
        """Save university records into CSV files."""

        with open("students.csv", "w", newline="",
                  encoding="utf-8") as file:
            fieldnames = [
                "student_id", "name", "email",
                "course", "attendance"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for student in self.students.values():
                writer.writerow(student.to_dict())

        with open("lecturers.csv", "w", newline="",
                  encoding="utf-8") as file:
            fieldnames = [
                "lecturer_id", "name", "email",
                "department", "courses_taught"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for lecturer in self.lecturers.values():
                data = lecturer.to_dict()
                data["courses_taught"] = ", ".join(
                    lecturer.courses_taught
                )
                writer.writerow(data)

        with open("courses.csv", "w", newline="",
                  encoding="utf-8") as file:
            fieldnames = [
                "course_id", "course_name", "department",
                "capacity", "enrolled_students", "lecturer"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for course in self.courses.values():
                data = course.to_dict()
                data["enrolled_students"] = ", ".join(
                    course.enrolled_students
                )
                writer.writerow(data)

        with open("enrollments.csv", "w", newline="",
                  encoding="utf-8") as file:
            fieldnames = [
                "enrollment_id", "student_id",
                "course_id", "status"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for enrollment in self.enrollments:
                writer.writerow(enrollment.to_dict())

        print("University data saved successfully.")

    def load_data(self):
        """Load university records from CSV files."""

        # Load students
        try:
            with open("students.csv", "r", newline="",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    student = Student(
                        row["student_id"],
                        row["name"],
                        row["email"],
                        row["course"]
                    )
                    student.attendance = int(
                        row.get("attendance") or 0
                    )
                    self.add_student(student)

        except FileNotFoundError:
            print("Students file not found. Starting with no students.")

        # Load lecturers
        try:
            with open("lecturers.csv", "r", newline="",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    lecturer = Lecturer(
                        row["lecturer_id"],
                        row["name"],
                        row["email"],
                        row["department"]
                    )

                    courses = row.get("courses_taught") or ""
                    if courses != "":
                        lecturer.courses_taught = courses.split(", ")

                    self.add_lecturer(lecturer)

        except FileNotFoundError:
            print("Lecturers file not found. Starting with no lecturers.")

        # Load courses
        try:
            with open("courses.csv", "r", newline="",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    course = Course(
                        row["course_id"],
                        row["course_name"],
                        row["department"],
                        int(row["capacity"])
                    )

                    enrolled = row.get("enrolled_students") or ""
                    if enrolled != "":
                        course.enrolled_students = enrolled.split(", ")

                    course.lecturer = row.get("lecturer") or None
                    self.add_course(course)

        except FileNotFoundError:
            print("Courses file not found. Starting with no courses.")

        # Load enrollments
        try:
            with open("enrollments.csv", "r", newline="",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    student_id = row["student_id"]
                    course_id = row["course_id"]

                    if (student_id in self.students
                            and course_id in self.courses):

                        enrollment = Enrollment(
                            row["enrollment_id"],
                            self.students[student_id],
                            self.courses[course_id]
                        )

                        enrollment.status = row["status"]
                        self.enrollments.append(enrollment)

        except FileNotFoundError:
            print("Enrollments file not found. Starting with no enrollments.")

        print("University data loaded successfully.")
