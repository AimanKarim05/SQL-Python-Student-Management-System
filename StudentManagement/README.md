# Lab 1 — Student Management System

## Getting started
1. Extract the ZIP and open the StudentManagement folder in VS Code.
2. Open main.py and run `python main.py` in the terminal (or `py main.py` on Windows).
3. The database is already populated with 10 students. No packages or SQL setup are required.
4. Write your functions in main.py and test them before connection.close().

## Tasks (100 marks)
1. (10) get_all_students(): return all records; print each record when testing.
2. (10) get_passing_students(): return names and grades for grades >= 60 (7 students).
3. (10) get_failing_students(): return names and grades below 60, lowest first (Michael 45, Daniel 52, John 58).
4. (10) rank_students(): return names and grades, highest first (Jessica 95 first).
5. (15) search_program(program): return names of students in the specified program. Use a ? placeholder and (program,) as query parameters. Computer Science: Adam, John, David, Ryan.
6. (10) check_grade(grade): return A for >=90, B for >=80, C for >=70, D for >=60, otherwise F (assume grades 0–100).
7. (15) generate_report(): retrieve names and grades, loop through them and print each name, numerical grade and letter grade using check_grade().
8. (20) main(): use input(), conditionals and a while loop to offer options 1–7: all students, passing, failing, ranking, program search, grade report, exit. Handle invalid choices. Call main() before closing the connection when ready.

## Hints
- cursor.execute() runs SQL; cursor.fetchall() retrieves rows.
- Return results from retrieval functions, then print them when testing.
- For Task 5, ask for the program name when using the menu.
- setup.sql is included for reference; it can also initialize an empty database.

## Submission
Submit main.py, setup.sql and students.db. No solutions are included in the starter code.
