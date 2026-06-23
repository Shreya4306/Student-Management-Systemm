# Student Management System

A simple command-line Student Management System written in Python. The project stores student records in memory and lets users add, view, search, update, delete, and calculate the average marks of students.

## File

- `smss.py` - Main Python program for the Student Management System.

## Features

- Add a new student record
- Display all student records
- Search for a student by roll number
- Update an existing student record
- Delete a student record
- Calculate average marks
- Input validation for roll number, name, age, and marks

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

Open a terminal in the project folder and run:

```bash
python smss.py
```

If `python` does not work on your system, try:

```bash
python3 smss.py
```

## Menu Options

When the program starts, it shows this menu:

```text
===== STUDENT MANAGEMENT SYSTEM =====
1. Add Student
2. Display Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Average
7. Exit
```

Enter the number for the operation you want to perform.

## Student Data Rules

- Roll number must be greater than `0`
- Roll number must be unique
- Name cannot be empty
- Name must contain only letters and spaces
- Age must be greater than `0`
- Marks must be between `0` and `100`

## Example

```text
Enter Choice: 1
Enter Roll Number: 101
Enter Name: Rahul Sharma
Enter Age: 18
Enter Marks: 87.5
Student Added Successfully!
```

## Note

Student records are stored only while the program is running. When the program exits, the records are not saved to a file or database.
