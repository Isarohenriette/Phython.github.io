
class Course:
    """Represent a university course."""

    def __init__(self, course_id, course_name, department, capacity):
        self.course_id = str(course_id)
        self.course_name = course_name
        self.department = department
        self.capacity = int(capacity)
        self.enrolled_students = []
        self.lecturer = None

    def update_course_name(self, new_name):
        """Update the course name."""
        if new_name != "":
            self.course_name = new_name
            return True
        return False

    def update_department(self, new_department):
        """Update the course department."""
        if new_department != "":
            self.department = new_department
            return True
        return False

    def update_capacity(self, new_capacity):
        """Update the course capacity."""
        try:
            new_capacity = int(new_capacity)
            if new_capacity >= len(self.enrolled_students):
                self.capacity = new_capacity
                return True
        except ValueError:
            return False
        return False

    def assign_lecturer(self, lecturer_name):
        """Assign a lecturer to the course."""
        if lecturer_name != "":
            self.lecturer = lecturer_name
            return True
        return False

    def to_dict(self):
        """Convert course information into a dictionary."""
        return {
            "course_id": self.course_id,
            "course_name": self.course_name,
            "department": self.department,
            "capacity": self.capacity,
            "enrolled_students": self.enrolled_students,
            "lecturer": self.lecturer
        }

    def __str__(self):
        """Display course information."""
        return (
            f"Course ID: {self.course_id}, "
            f"Course: {self.course_name}, "
            f"Department: {self.department}, "
            f"Capacity: {self.capacity}, "
            f"Enrolled: {len(self.enrolled_students)}, "
            f"Lecturer: {self.lecturer}"
        )
