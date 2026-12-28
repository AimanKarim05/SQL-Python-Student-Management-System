Student Management System

get_all_students(): return all records; print each record when testing.

get_passing_students(): return names and grades for grades >= 60 (7 students).

get_failing_students(): return names and grades below 60, lowest first (Michael 45, Daniel 52, John 58).

rank_students(): return names and grades, highest first (Jessica 95 first).

search_program(program): return names of students in the specified program. Use a ? placeholder and (program,) as query parameters. Computer Science: Adam, John, David, Ryan.

check_grade(grade): return A for >=90, B for >=80, C for >=70, D for >=60, otherwise F (assume grades 0–100).

generate_report(): retrieve names and grades, loop through them and print each name, numerical grade and letter grade using check_grade().

main(): use input(), conditionals and a while loop to offer options 1–7: all students, passing, failing, ranking, program search, grade report, exit. Handle invalid choices. Call main() before closing the connection when ready.
