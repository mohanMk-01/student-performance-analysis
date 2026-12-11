from database import save_student, get_students, search_student, update_student, delete_student
students = {}

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter subject {i} marks: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    percentage = total / len(marks)
    grade = calculate_grade(percentage)

    students[name] = {
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }
    save_student(name, total, percentage, grade)
    print("Student added successfully!")


def display_students():
    if not students:
        print("No student records found.")
        return

    for name, details in students.items():
        print("\nStudent:", name)
        print("Total:", details["total"])
        print("Percentage:", details["percentage"])
        print("Grade:", details["grade"])
def update_student_menu():
    name = input("Enter student name to update: ")
    student = search_student(name)

    if not student:
        print("Student not found!")
        return

    marks = []
    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter subject {i} marks: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    update_student(name, total, percentage, grade)
    print("Student updated successfully!")
def delete_student_menu():
    name = input("Enter student name to delete: ")
    deleted = delete_student(name)

    if deleted:
        print("Student deleted successfully!")
    else:
        print("Student not found!")
while True:
    print("\n===== STUDENT PERFORMANCE SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")
    print("5. Update Student")
    print("6. Delete Student")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student_menu()
   elif choice == "5":
    update_student_menu()
   elif choice == "6":
    delete_student_menu()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
def search_student_menu():
    name = input("Enter student name to search: ")
    student = search_student(name)

    if student:
        print("ID:", student[0])
        print("Name:", student[1])
        print("Total:", student[2])
        print("Percentage:", student[3])
        print("Grade:", student[4])
    else:
        print("Student not found!")
