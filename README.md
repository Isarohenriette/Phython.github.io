
# University Management System

## 1. Project Description

The University Management System is a Python application designed to manage basic university activities.

It allows users to register students, add lecturers, create courses, enroll students, assign lecturers to courses, and record student attendance.

The system uses object-oriented programming and CSV files to store information.

## 2. Features

- Register and manage students.
- Add and manage lecturers.
- Create and manage courses.
- Enroll students in courses.
- Assign lecturers to courses.
- Record student attendance.
- View students, lecturers, courses, and enrollments.
- Save and load information using CSV files.
- Handle invalid user input and file errors.

## 3. Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- CSV file handling
- Exception handling
- Unit testing

## 4. Project Structure

- `main.py` - Runs the application and displays the interactive menu.
- `university.py` - Manages university records and CSV file operations.
- `student.py` - Contains the Student class.
- `lecturer.py` - Contains the Lecturer class.
- `course.py` - Contains the Course class.
- `enrollment.py` - Handles student course enrollments.
- `test_university.py` - Contains automated unit tests.
- `students.csv` - Stores student records.
- `lecturers.csv` - Stores lecturer records.
- `courses.csv` - Stores course records.
- `enrollments.csv` - Stores enrollment records.

## 5. Installation

Make sure Python 3 is installed.

Download or clone the repository.

Open the project folder in VS Code or a terminal.

No external Python packages are required.

## 6. How to Run

Run the following command:

```bash
python3 main.py
```

The application will display a menu with different management options.

Choose an option by entering its corresponding number.

## 7. Running the Tests

Run the automated tests using:

```bash
python3 -m unittest test_university.py -v
```

The tests check important functions such as adding students, adding lecturers, creating courses, enrollment, attendance, and course capacity.

## 8. Data Storage

The system stores information in CSV files.

When the application starts, it loads previously saved records.

When records are added or updated, the system saves the information so it can be accessed the next time the application runs.

## 9. Conclusion

This project demonstrates the use of Python object-oriented programming, classes, methods, loops, conditional statements, exception handling, file handling, and unit testing to develop a basic University Management System.
