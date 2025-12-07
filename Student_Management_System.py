students = [
    {'roll': 1, 'name': 'Ali', 'cls': '10A', 'marks': 85},
]

def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")

def roll_exists(roll):
    for s in students:
        if s['roll'] == roll:
            return True
    return False

def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        if roll_exists(roll):
            print("Roll number already exists.")
            return

        name = input("Enter Name: ")
        cls = input("Enter Class: ")

        marks = int(input("Enter Marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return

        students.append({'roll': roll, 'name': name, 'cls': cls, 'marks': marks})
        print("Student added successfully.")

    except:
        print("Invalid input.")

def view_students():
    if not students:
        print("No students found.")
        return

    sorted_students = sorted(students, key=lambda x: x['marks'], reverse=True)

    print("\n--- All Students (Sorted by Marks) ---")
    for s in sorted_students:
        print(f"Roll: {s['roll']} | Name: {s['name']} | Class: {s['cls']} | Marks: {s['marks']}")

def search_student():
    roll = int(input("Enter Roll to Search: "))
    for s in students:
        if s['roll'] == roll:
            print(s)
            return
    print("Student not found.")

def update_marks():
    roll = int(input("Enter Roll to Update: "))
    for s in students:
        if s['roll'] == roll:
            new_marks = int(input("Enter New Marks (0-100): "))
            if 0 <= new_marks <= 100:
                s['marks'] = new_marks
                print("Marks updated successfully.")
            else:
                print("Invalid marks range.")
            return
    print("Student not found.")

def delete_student():
    roll = int(input("Enter Roll to Delete: "))
    for s in students:
        if s['roll'] == roll:
            students.remove(s)
            print("Student deleted successfully.")
            return
    print("Student not found.")


while True:
    show_menu()
    choice = input("Select Option (1-6): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_marks()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("Exiting program...")
        break
    else:
        print("Invalid choice.")
