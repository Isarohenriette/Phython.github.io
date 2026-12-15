
import unittest

from student import Student
from lecturer import Lecturer
from course import Course
from enrollment import Enrollment
from university import University


class TestUniversityManagementSystem(unittest.TestCase):

    def setUp(self):
        self.student = Student(
            "S001", "Isaro", "isaro@gmail.com", "Computer Science"
        )

        self.lecturer = Lecturer(
            "L001", "John", "john@gmail.com", "Computing"
        )

        self.course = Course(
            "C001", "Python Programming", "Computing", 2
        )

        self.university = University("Test University")

    def test_add_student(self):
        result = self.university.add_student(self.student)

        self.assertTrue(result)
        self.assertIn("S001", self.university.students)

    def test_add_lecturer(self):
        result = self.university.add_lecturer(self.lecturer)

        self.assertTrue(result)
        self.assertIn("L001", self.university.lecturers)

    def test_add_course(self):
        result = self.university.add_course(self.course)

        self.assertTrue(result)
        self.assertIn("C001", self.university.courses)

    def test_update_student_email(self):
        result = self.student.update_email("new@gmail.com")

        self.assertTrue(result)
        self.assertEqual(self.student.email, "new@gmail.com")

    def test_record_attendance(self):
        self.student.record_attendance()

        self.assertEqual(self.student.attendance, 1)

    def test_assign_lecturer(self):
        result = self.course.assign_lecturer("John")

        self.assertTrue(result)
        self.assertEqual(self.course.lecturer, "John")

    def test_enroll_student(self):
        enrollment = Enrollment(
            "E001", self.student, self.course
        )

        result = enrollment.enroll_student()

        self.assertTrue(result)
        self.assertIn("S001", self.course.enrolled_students)

    def test_withdraw_student(self):
        enrollment = Enrollment(
            "E001", self.student, self.course
        )

        enrollment.enroll_student()
        result = enrollment.withdraw_student()

        self.assertTrue(result)
        self.assertNotIn("S001", self.course.enrolled_students)

    def test_course_capacity(self):
        self.course.update_capacity(5)

        self.assertEqual(self.course.capacity, 5)


if __name__ == "__main__":
    unittest.main()

