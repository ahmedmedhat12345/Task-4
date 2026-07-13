Student Management System

A simple command-line Student Management System built in Python. This project was built as part of Task 04, practicing core Python fundamentals: variables, conditions, loops, functions, lists/dictionaries, file handling, and basic error handling.

Features


Add a student (with duplicate ID and invalid age protection)
View all students
Search for a student by ID
Update student information (name, age, grade)
Delete a student
Save all data to students.json
Automatically load saved data when the program starts


Requirements


Python 3.x
No external libraries required (uses only built-in json)


How to Run

bashpython student_management.py

On first run, students.json does not exist yet — it will be created automatically the first time you add a student. On every future run, your saved students are loaded automatically.

Usage

When you run the program, you'll see a menu:

--- Student Management System ---
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

Enter a number (1-6) to choose an action and follow the prompts.

Data Format

Each student is stored as a dictionary with the following fields:

json{
  "id": "S001",
  "name": "Ahmed",
  "age": 21,
  "grade": "A"
}

All students are saved as a list of these objects in students.json.

Project Structure

student_management.py   # Main program
students.json            # Auto-generated data file (created on first add)
