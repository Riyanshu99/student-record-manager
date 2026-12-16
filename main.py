
from services.manager import StudentManager

manager = StudentManager()

while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student Details")
    print("5. Update Marks")
    print("6. Add Subject")
    print("7. Display Result")
    print("8. Delete Student")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll_no = input("Enter roll number: ")
        name = input("Enter student name: ")
        department = input("Enter department: ")
        manager.add_student(roll_no, name, department)

    elif choice == 2:
        print("Your choice is:", choice)
        manager.display_all_students()

    elif choice == 3:
        roll_no = input("Enter roll number: ")
        student = manager.search_student(roll_no)

        if student is None:
            print("Student not found!")
        else:
            student.display_details()

    elif choice == 4:
        roll_no = input("Enter roll number: ")
        manager.update_student(roll_no)

    elif choice == 5:
        roll_no = input("Enter roll number: ")
        manager.update_marks(roll_no)

    elif choice == 6:
        roll_no = input("Enter roll number: ")
        manager.add_subject(roll_no)

    elif choice == 7:
        roll_no = input("Enter roll number: ")
        manager.display_result(roll_no)

    elif choice == 8:
        roll_no = input("Enter roll number: ")
        manager.delete_student(roll_no)

    elif choice == 9:
        print("Exiting Student Record Manager...")
        break

    else:
        print("Invalid choice! Please try again.")
