
UNIVERSITY UNIVERSITY SYSTEM

## 1. MY PROJECT DESCRIPTION

The University Management System is an application designed to manage basic university activities.

It allows users to register students, add lecturers, create courses, enroll students, assign lecturers to courses, and record student attendance.

The system uses object oriented programming and CSV files to store information.

## 2. ACTIVITY

Register and manage students.
Add and manage lecturers.
Create and manage courses.
Enroll students in courses.
Assign lecturers to courses.
Record student attendance.
View students, lecturers, courses, and enrollments.
Save and load information using CSV files.
Handle invalid user input and file errors.

## 3. Technologies I Used

Python 3
Object-Oriented Programming 
CSV file handling
Exception handling
Unit testing

## 4. My Project Structure

main.py - Runs the application and displays the interactive menu.
university.py - Manages university records and CSV file operations.
student.py - Contains the Student class.
lecturer.py - Contains the Lecturer class.
course.py - Contains the Course class.
enrollment.py - Handles student course enrollments.
test_university.py - Contains automated unit tests.
students.csv - keeps student records.
lecturers.csv - keeps lecturer records.
courses.csv - keeps course records.
enrollments.csv- keeps enrollment records.

## 5. How to Run

Run the following command:


python3 main.py


The application will display a menu with different management options.

Choose an option by entering its corresponding number.

## 6. Running the Tests

Run the automated tests using:


python3 -m unittest test_university.py -v


The tests check important functions such as adding students, adding lecturers, creating courses, enrollment, attendance, and course capacity.



## 7. Conclusion

This project demonstrates the use of Python objectoriented programming, classes, methods, loops, conditional statements, exception handling, file handling, and unit testing to develop a basic University Management System.
