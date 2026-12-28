# Student Record Management System

# All students stored in a list, each student is a dictionary
students = []

def find_student(student_id):
    """Find and return a student by ID, or None if not found"""
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def register_student():
    print("\n--- Register Student ---")
    student_id = input("Enter Student ID: ").strip()
   
    if not student_id:
        print("Error: ID cannot be empty.")
        return
    if find_student(student_id):
        print("Error: A student with this ID already exists.")
        return
       
    name = input("Enter Student Name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    student = {"id": student_id, "name": name, "scores": []}
    students.append(student)
    print(f"Student {name} registered successfully!")

def view_students():
    print("\n--- All Students ---")
    if not students:
        print("No students registered yet.")
        return
    for student in students:
        print(f"ID: {student['id']} | Name: {student['name']} | Scores: {student['scores']}")

def search_student():
    print("\n--- Search Student ---")
    student_id = input("Enter Student ID to search: ").strip()
    student = find_student(student_id)
    if student:
        print(f"Found: ID: {student['id']} | Name: {student['name']} | Scores: {student['scores']}")
    else:
        print("Student not found.")

def update_student():
    print("\n--- Update Student ---")
    student_id = input("Enter Student ID to update: ").strip()
    student = find_student(student_id)
    if not student:
        print("Student not found.")
        return
    new_name = input(f"Enter new name for {student['name']} (leave blank to keep): ").strip()
    if new_name:
        student["name"] = new_name
        print("Record updated successfully!")
    else:
        print("No changes made.")

def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ").strip()
    student = find_student(student_id)
    if student:
        students.remove(student)
        print(f"Student {student['name']} deleted successfully!")
    else:
        print("Student not found.")

def add_scores():
    print("\n--- Add Examination Scores ---")
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)
    if not student:
        print("Student not found.")
        return
   
    try:
        count = int(input("How many scores do you want to add? "))
        for i in range(count):
            score = float(input(f"Enter score {i+1} (0-100): "))
            if 0 <= score <= 100:
                student["scores"].append(score)
            else:
                print("Invalid score. Must be between 0 and 100. Skipped.")
        print(f"Scores added. Current scores: {student['scores']}")
    except ValueError:
        print("Error: Please enter numbers only.")

def calculate_average(student):
    """Return average or None if no scores"""
    if not student["scores"]:
        return None
    return sum(student["scores"]) / len(student["scores"])

def show_average():
    print("\n--- Calculate Average ---")
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)
    if not student:
        print("Student not found.")
        return
    avg = calculate_average(student)
    if avg is None:
        print(f"{student['name']} has no scores yet.")
    else:
        print(f"{student['name']}'s average is: {avg:.2f}")

def get_grade(average):
    # Day 3 grading scale
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"

def grade_student():
    print("\n--- Grade Student ---")
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)
    if not student:
        print("Student not found.")
        return
    avg = calculate_average(student)
    if avg is None:
        print(f"{student['name']} has no scores yet. Cannot grade.")
    else:
        grade = get_grade(avg)
        print(f"{student['name']} | Average: {avg:.2f} | Grade: {grade}")

def display_menu():
    print("\n================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Register Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Add Examination Scores")
    print("7. Calculate Average")
    print("8. Grade Student")
    print("9. Exit")

def main():
    while True:
        display_menu()
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            register_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            add_scores()
        elif choice == "7":
            show_average()
        elif choice == "8":
            grade_student()
        elif choice == "9":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-9.")

if __name__ == "__main__":
    main()