
class Student:
    """Represent a university student."""

    def __init__(self, student_id, name, email, course):
        self.student_id = str(student_id)
        self.name = name
        self.email = email
        self.course = course
        self.attendance = 0

    def update_name(self, new_name):
        """Update the student's name."""
        if new_name != "":
            self.name = new_name
            return True
        return False

    def update_email(self, new_email):
        """Update the student's email."""
        if "@" in new_email and "." in new_email:
            self.email = new_email
            return True
        return False

    def update_course(self, new_course):
        """Update the student's course."""
        if new_course != "":
            self.course = new_course
            return True
        return False

    def record_attendance(self):
        """Record one attendance."""
        self.attendance += 1
        return self.attendance

    def to_dict(self):
        """Convert student information into a dictionary."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "course": self.course,
            "attendance": self.attendance
        }

    def __str__(self):
        """Display student information."""
        return (
            f"Student ID: {self.student_id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}, "
            f"Course: {self.course}, "
            f"Attendance: {self.attendance}"
        )
