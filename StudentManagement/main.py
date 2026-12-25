import sqlite3
from pathlib import Path

connection = sqlite3.connect(Path(__file__).with_name('students.db'))
cursor = connection.cursor()

# Task 1: get_all_students()
def get_all_students():
    cursor.execute("SELECT * FROM Students")
    result = cursor.fetchall()
    return result

# Task 2: get_passing_students()
def get_passing_students():
    cursor.execute("SELECT Name, Grade FROM Students WHERE Grade >= 60")
    result = cursor.fetchall()
    return result

# Task 3: get_failing_students()
def get_failing_students():
    cursor.execute("SELECT Name, Grade FROM Students WHERE Grade <= 60 ORDER By Grade ASC")
    result = cursor.fetchall()
    return result 

# Task 4: rank_students()
def rank_students():
    cursor.execute("SELECT Name, Grade FROM Students ORDER BY Grade DESC")
    result = cursor.fetchall()
    return result 

# Task 5: search_program(program)
def search_program(program):
    cursor.execute("SELECT Name FROM Students WHERE Program =?", (program,))
    result = cursor.fetchall()
    return result

# Task 6: check_grade(grade)
def check_grade(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80 and grade <= 89:
        return "B"
    elif grade >= 70 and grade <= 79:
        return "C"
    elif grade >= 60 and grade <= 69:
        return "D"
    else:
        return "F"

# Task 7: generate_report()
def generate_report():
    cursor.execute("SELECT Name, Grade FROM Students")
    result = cursor.fetchall()
    for name, grade in result:
        generate_grade = check_grade(grade)
        print(name, grade, generate_grade)

# Task 8: main()
def main():    
    print("STUDENT MANAGEMENT SYSTEM\n============================\n 1. Display all students\n 2. Display Passing Students\n 3. Display failing students\n 4. Rank students\n 5. Search by program\n 6. Generate grade report\n 7. Exit")

    while True :
        user_input = int(input("Enter your choice:_"))
        if user_input == 1:
            get_students = get_all_students()
            print(get_students)
        elif user_input == 2:
            passing_students = get_passing_students()
            print(passing_students)
        elif user_input == 3:
            failing_students = get_failing_students()
            print(failing_students)
        elif user_input == 4:
            rank = rank_students()
            print(rank)
        elif user_input == 5:
            select_program = input("Which program would you like to search for?")
            selected_program = search_program(select_program)
            print(selected_program)
        elif user_input == 6:
           report = generate_report()
           print(report)
        elif user_input == 7:
            break
        else:
            print("Invalid command\nPlease select a command from the list")  

main()    

# Test your functions here, before closing the connection.
print('Database connected. Ready for Tasks')

connection.close()
