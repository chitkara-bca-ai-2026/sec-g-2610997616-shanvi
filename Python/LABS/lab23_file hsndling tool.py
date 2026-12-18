# Lab 23 - File Handling Tool (append mode, parsing, aggregation, validation)

import os

FILENAME = "student_marks.txt"


def create_sample_records(filename):
    """Pre-populate the file with sample records (only if it does not exist)."""
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write("Aman,85\n")
            f.write("Riya,92\n")
            f.write("Karan,78\n")


def store_student(filename, name, marks):
    """Append one record in 'Name,Marks' format."""
    with open(filename, "a") as f:             # append mode keeps old records
        f.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):
    """Read all records, display them as a table and print the class average."""
    if not os.path.exists(filename):            # defensive file handling
        print(f"[ERROR] File '{filename}' not found.")
        return

    names = []
    marks_list = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")             # split into name and marks
            if len(parts) != 2 or not parts[1].strip().isdigit():
                continue                        # skip damaged lines
            names.append(parts[0].strip())
            marks_list.append(int(parts[1]))    # convert text to number

    print("=" * 14 + " STUDENT MARKS LEDGER " + "=" * 14)
    if not marks_list:
        print("No student records found.")
        print("=" * 50)
        return

    print(f"{'No.':<6}{'Student Name':<22}{'Marks Obtained'}")
    print("-" * 50)
    for number, (name, marks) in enumerate(zip(names, marks_list), start=1):
        print(f"{number:<6}{name:<22}{marks}")
    print("=" * 50)

    total_marks = sum(marks_list)
    average = total_marks / len(marks_list)
    print(f"Total Students : {len(marks_list)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("=" * 50)


def show_menu():
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")


create_sample_records(FILENAME)

print("=" * 50)
print("     STUDENT MARKS FILE HANDLING TOOL")
print("=" * 50)

while True:
    show_menu()
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        display_and_calculate_average(FILENAME)

    elif choice == "2":
        name = input("Enter Student Name: ").strip()
        marks_text = input("Enter Marks (0-100): ").strip()
        if name == "" or "," in name:
            print("[ERROR] Name cannot be empty or contain a comma.")
        elif not marks_text.isdigit() or not 0 <= int(marks_text) <= 100:
            print("[ERROR] Marks must be a whole number between 0 and 100.")
        else:
            store_student(FILENAME, name, int(marks_text))

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 3.")
