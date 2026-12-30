# Student Management System

A Python-based Student Management System that integrates SQLite to retrieve, filter, analyze, and organize student records through an interactive command-line interface.

## Features

- Display all student records.
- Retrieve passing and failing students.
- Rank students by academic performance.
- Search students by academic program.
- Convert numerical grades into letter grades.
- Generate student grade reports.
- Navigate features through an interactive menu.
- Execute parameterized SQL queries.

## Technologies Used

- Python 3
- SQLite
- SQL
- Python `sqlite3` module
- Git and GitHub

## Programming Concepts Implemented

| Concept | Implementation |
|---|---|
| Functions | Modular application functionality |
| Conditional Statements | Grade classification and menu selection |
| Loops | Processing student records |
| Database Connectivity | Connecting Python to SQLite |
| SQL Queries | Retrieving, filtering, and sorting records |
| Parameterized Queries | Secure program-based searches |
| Return Values | Returning and processing calculated results |

## Database Structure

The application uses a SQLite database containing a `Students` table.

| Column | Description |
|---|---|
| ID | Unique student identifier |
| Name | Student's name |
| Age | Student's age |
| Grade | Numerical academic grade |
| Program | Student's academic program |

## Project Structure

```text
student-management-system/
├── main.py
├── students.db
├── setup.sql
└── README.md
```

## Functions

| Function | Description |
|---|---|
| `get_all_students()` | Retrieves all student records |
| `get_passing_students()` | Retrieves passing students |
| `get_failing_students()` | Retrieves failing students |
| `rank_students()` | Ranks students by grade |
| `search_program(program)` | Searches students by academic program |
| `check_grade(grade)` | Converts numerical grades into letter grades |
| `generate_report()` | Generates a student grade report |
| `main()` | Manages the interactive application menu |

## Grading System

| Numerical Grade
