students = {
    "501": {"StudentName": "Aarav", "Marks": [82, 74, 89]},
    "502": {"StudentName": "Ananya", "Marks": [94, 90, 88]},
    "503": {"StudentName": "Rohan", "Marks": [71, 69, 76]},
}


def calculate_stats(marks):
    sum_marks = sum(marks)
    avg_marks = sum_marks / len(marks)
    return sum_marks, avg_marks


def display_student(roll_no, record):
    sum_marks, avg_marks = calculate_stats(record["Marks"])
    print(f"Roll No: {roll_no} | Name: {record['StudentName']:<10} | Marks: {record['Marks']} | Sum: {sum_marks} | Avg: {avg_marks:.2f}%")


def register_student(database, roll_no, student_name, marks):
    if roll_no in database:
        print(f"[FAILED] Roll No '{roll_no}' is already in use.")
    else:
        database[roll_no] = {"StudentName": student_name, "Marks": marks}
        print(f"[DONE] Entry for '{student_name}' (Roll No: {roll_no}) saved.")


print("-" * 52)
print("STUDENT GRADEBOOK MANAGER".center(52))
print("-" * 52)

while True:
    print("\nChoose an action:")
    print("1. View All Entries")
    print("2. Register Student")
    print("3. Search Student")
    print("4. Quit")

    choice = input("\nPick an option (1-4): ")

    if choice == "1":
        print("=== Current Gradebook Entries ===")
        for roll_no, record in students.items():
            display_student(roll_no, record)
        print("Count of Students:", len(students))

    elif choice == "2":
        print("=== Register New Student ===")
        roll_no = input("Roll Number: ")
        student_name = input("Student Name: ")
        print("Input marks for 3 courses:")
        marks = []
        for subject_num in range(1, 4):
            marks.append(int(input(f"  Course {subject_num}: ")))
        register_student(students, roll_no, student_name, marks)

    elif choice == "3":
        roll_no = input("Roll Number to look up: ")
        record = students.get(roll_no)
        if record:
            print("[ENTRY FOUND]")
            display_student(roll_no, record)
        else:
            print(f"[FAILED] No student found with Roll No '{roll_no}'.")

    elif choice == "4":
        print("\nClosing Student Gradebook Manager. See you next time!")
        break

    else:
        print("[FAILED] Invalid selection. Please pick between 1 and 4.")
