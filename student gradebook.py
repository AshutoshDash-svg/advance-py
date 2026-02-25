def add_student(gradebook):
    student_name = input("Enter student name: ")
    if student_name in gradebook:
        print("Student already exists!")
    else:
        gradebook[student_name] = []
        print(f"Student {student_name} added successfully.")

def add_grade(gradebook):
    student_name = input("Enter student name to add grade: ")
    if student_name not in gradebook:
        print("Student not found!")
        return

    try:
        grade = float(input(f"Enter grade for {student_name}: "))
        gradebook[student_name].append(grade)
        print(f"Grade {grade} added for {student_name}.")
    except ValueError:
        print("Invalid grade. Please enter a number.")

def view_grades(gradebook):
    student_name = input("Enter student name to view grades: ")
    if student_name not in gradebook:
        print("Student not found!")
        return

    grades = gradebook[student_name]
    if not grades:
        print(f"{student_name} has no grades yet.")
    else:
        print(f"Grades for {student_name}: {grades}")
        print(f"Average grade: {sum(grades) / len(grades):.2f}")

def calculate_overall_average(gradebook):
    all_grades = []
    for student in gradebook:
        all_grades.extend(gradebook[student])

    if not all_grades:
        print("No grades entered yet.")
    else:
        overall_average = sum(all_grades) / len(all_grades)
        print(f"Overall average grade for all students: {overall_average:.2f}")

def main():
    gradebook = {}

    while True:
        print("\n--- Student Gradebook Menu ---")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Student Grades and Average")
        print("4. Calculate Overall Average")
        print("5. Exit")