
class Enrollment:
    """Manage student course enrollments."""

    def __init__(self, enrollment_id, student, course):
        self.enrollment_id = str(enrollment_id)
        self.student = student
        self.course = course
        self.status = "Active"

    def enroll_student(self):
        """Enroll a student in a course."""
        if self.student.student_id in self.course.enrolled_students:
            return False

        if len(self.course.enrolled_students) < self.course.capacity:
            self.course.enrolled_students.append(
                self.student.student_id
            )
            self.status = "Active"
            return True

        return False

    def withdraw_student(self):
        """Withdraw a student from a course."""
        if self.student.student_id in self.course.enrolled_students:
            self.course.enrolled_students.remove(
                self.student.student_id
            )
            self.status = "Withdrawn"
            return True

        return False

    def update_status(self, new_status):
        """Update the enrollment status."""
        if new_status in ["Active", "Withdrawn"]:
            self.status = new_status
            return True
        return False

    def get_enrollment_details(self):
        """Return enrollment information."""
        return (
            f"Enrollment ID: {self.enrollment_id}, "
            f"Student: {self.student.name}, "
            f"Course: {self.course.course_name}, "
            f"Status: {self.status}"
        )

    def to_dict(self):
        """Convert enrollment information into a dictionary."""
        return {
            "enrollment_id": self.enrollment_id,
            "student_id": self.student.student_id,
            "course_id": self.course.course_id,
            "status": self.status
        }

    def __str__(self):
        """Display enrollment information."""
        return self.get_enrollment_details()
