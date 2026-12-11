
from database import (
    save_student,
    get_students,
    search_student,
    update_student,
    delete_student
)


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


def get_marks():
    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter subject {i} marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    return marks


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    marks = get_marks()
    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    save_student(name, total, percentage, grade)

    print("\nStudent added successfully!")
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)


def display_students():
    records = get_students()

    if not records:
        print("No student records found.")
        return

    for student in records:
        print("\nID:", student[0])
        print("Name:", student[1])
        print("Total:", student[2])
        print("Percentage:", student[3])
        print("Grade:", student[4])


def search_student_menu():
    name = input("Enter student name to search: ").strip()
    student = search_student(name)

    if student:
        print("\nID:", student[0])
        print("Name:", student[1])
        print("Total:", student[2])
        print("Percentage:", student[3])
        print("Grade:", student[4])
    else:
        print("Student not found!")


def update_student_menu():
    name = input("Enter student name to update: ").strip()
    student = search_student(name)

    if not student:
        print("Student not found!")
        return

    print("Enter the new five subject marks:")
    marks = get_marks()

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    updated = update_student(name, total, percentage, grade)

    if updated:
        print("Student updated successfully!")
    else:
        print("Update failed!")


def delete_student_menu():
    name = input("Enter student name to delete: ").strip()
    deleted = delete_student(name)

    if deleted:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def main():
    while True:
        print("\n===== STUDENT PERFORMANCE SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")
        print("5. Update Student")
        print("6. Delete Student")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student_menu()
        elif choice == "4":
            print("Thank you!")
            break
        elif choice == "5":
            update_student_menu()
        elif choice == "6":
            delete_student_menu()
        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()
