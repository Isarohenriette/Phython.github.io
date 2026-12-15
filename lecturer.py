
class Lecturer:
    """Represent a university lecturer."""

    def __init__(self, lecturer_id, name, email, department):
        self.lecturer_id = str(lecturer_id)
        self.name = name
        self.email = email
        self.department = department
        self.courses_taught = []

    def update_name(self, new_name):
        """Update the lecturer's name."""
        if new_name != "":
            self.name = new_name
            return True
        return False

    def update_email(self, new_email):
        """Update the lecturer's email."""
        if "@" in new_email and "." in new_email:
            self.email = new_email
            return True
        return False

    def update_department(self, new_department):
        """Update the lecturer's department."""
        if new_department != "":
            self.department = new_department
            return True
        return False

    def assign_course(self, course_name):
        """Assign a course to the lecturer."""
        if course_name != "" and course_name not in self.courses_taught:
            self.courses_taught.append(course_name)
            return True
        return False

    def to_dict(self):
        """Convert lecturer information into a dictionary."""
        return {
            "lecturer_id": self.lecturer_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "courses_taught": self.courses_taught
        }

    def __str__(self):
        """Display lecturer information."""
        return (
            f"Lecturer ID: {self.lecturer_id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}, "
            f"Department: {self.department}, "
            f"Courses: {', '.join(self.courses_taught)}"
        )
