
from university import University
from student import Student
from lecturer import Lecturer
from course import Course
from enrollment import Enrollment


def main():
    university = University("University Management System")

    # Load previously saved records.
    university.load_data()

    while True:
        print("\n===== UNIVERSITY MANAGEMENT SYSTEM =====")
        print("1. Register Student")
        print("2. Add Lecturer")
        print("3. Add Course")
        print("4. Enroll Student")
        print("5. View Students")
        print("6. View Lecturers")
        print("7. View Courses")
        print("8. View Enrollments")
        print("9. Save Data")
        print("10. Assign Lecturer to Course")
        print("11. Record Student Attendance")
        print("12. View Student Attendance")
        print("0. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                student_id = input("Enter student ID: ")
                name = input("Enter student name: ")
                email = input("Enter student email: ")
                course_name = input("Enter student's course: ")

                student = Student(
                    student_id, name, email, course_name
                )

                if university.add_student(student):
                    university.save_data()
                    print("Student registered successfully.")
                else:
                    print("Student ID already exists.")

            elif choice == "2":
                lecturer_id = input("Enter lecturer ID: ")
                name = input("Enter lecturer name: ")
                email = input("Enter lecturer email: ")
                department = input("Enter department: ")

                lecturer = Lecturer(
                    lecturer_id, name, email, department
                )

                if university.add_lecturer(lecturer):
                    university.save_data()
                    print("Lecturer added successfully.")
                else:
                    print("Lecturer ID already exists.")

            elif choice == "3":
                course_id = input("Enter course ID: ")
                course_name = input("Enter course name: ")
                department = input("Enter department: ")
                capacity = int(input("Enter course capacity: "))

                if capacity < 0:
                    print("Capacity cannot be negative.")
                    continue

                course = Course(
                    course_id, course_name, department, capacity
                )

                if university.add_course(course):
                    university.save_data()
                    print("Course added successfully.")
                else:
                    print("Course ID already exists.")

            elif choice == "4":
                student_id = input("Enter student ID: ")
                course_id = input("Enter course ID: ")
                enrollment_id = input("Enter enrollment ID: ")

                if student_id in university.students:
                    if course_id in university.courses:
                        student = university.students[student_id]
                        course = university.courses[course_id]

                        enrollment = Enrollment(
                            enrollment_id, student, course
                        )

                        if university.enroll_student(enrollment):
                            university.save_data()
                            print("Student enrolled successfully.")
                        else:
                            print(
                                "Enrollment failed. The course may be "
                                "full or the student may already be enrolled."
                            )
                    else:
                        print("Course not found.")
                else:
                    print("Student not found.")

            elif choice == "5":
                university.display_students()

            elif choice == "6":
                university.display_lecturers()

            elif choice == "7":
                university.display_courses()

            elif choice == "8":
                university.display_enrollments()

            elif choice == "9":
                university.save_data()
                print("Data saved successfully.")

            elif choice == "10":
                lecturer_id = input("Enter lecturer ID: ")
                course_id = input("Enter course ID: ")

                if lecturer_id in university.lecturers:
                    if course_id in university.courses:
                        lecturer = university.lecturers[lecturer_id]
                        course = university.courses[course_id]

                        if course.assign_lecturer(lecturer.name):
                            lecturer.assign_course(course.course_name)
                            university.save_data()
                            print("Lecturer assigned successfully.")
                        else:
                            print("Could not assign lecturer.")
                    else:
                        print("Course not found.")
                else:
                    print("Lecturer not found.")

            elif choice == "11":
                student_id = input("Enter student ID: ")

                if student_id in university.students:
                    student = university.students[student_id]
                    student.record_attendance()
                    university.save_data()
                    print("Attendance recorded successfully.")
                    print("Total attendance:", student.attendance)
                else:
                    print("Student not found.")

            elif choice == "12":
                student_id = input("Enter student ID: ")

                if student_id in university.students:
                    student = university.students[student_id]
                    print("Student:", student.name)
                    print("Total attendance:", student.attendance)
                else:
                    print("Student not found.")

            elif choice == "0":
                university.save_data()
                print("Thank you for using the University Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter the correct value.")

        except OSError as error:
            print("A file error occurred:", error)


if __name__ == "__main__":
    main()
