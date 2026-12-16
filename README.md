# Student Record Manager

A menu-driven Student Record Management System built using Python and JSON.

This project allows users to manage student information and semester-wise academic records through a simple command-line interface.

## Features

- Add new student records
- Display all students
- Search students using roll numbers
- Update student details
- Add subjects and marks
- Update existing marks
- Calculate semester-wise percentage and grades
- Display PASS/FAIL results
- Delete student records
- Save and load student data using JSON

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Python Modules and Packages

## Project Structure

```text
student-record-manager/
│
├── main.py
├── models/
│   ├── __init__.py
│   └── student.py
│
├── services/
│   └── manager.py
│
├── storage/
│   ├── __init__.py
│   └── json_storage.py
│
├── data/
│   └── students.json
│
├── .gitignore
└── README.md
```

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in a terminal.
4. Run:

```bash
python main.py
```

## Data Storage

Student records are stored in `data/students.json`.

The application loads saved records when it starts and updates the JSON file when records are modified.

## Learning Objectives

This project was developed to practise:

- Object-Oriented Programming
- Classes and objects
- Functions and modular programming
- Working with JSON files
- Managing structured data
- Building a menu-driven application

---

**Project:** Student Record Manager  
**Language:** Python  
**Author:** Riyanshu Singh

