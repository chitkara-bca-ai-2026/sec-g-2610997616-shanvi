# Lab 24 - Student Result Analysis System (csv module, conditional filtering)

import csv
import os

FILENAME = "students_data.csv"
THRESHOLD = 50


def create_sample_file(filename):
    """Pre-populate the CSV file with sample records if it does not exist."""
    if not os.path.exists(filename):
        records = [
            ("Aman", 78, "Mathematics"),
            ("Riya", 45, "Physics"),
            ("Karan", 92, "Chemistry"),
            ("Neha", 50, "Biology"),
            ("Rohit", 63, "Mathematics"),
            ("Simran", 38, "English"),
        ]
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Marks", "Subject"])
            writer.writerows(records)


def print_table(rows):
    print("No.   Name          Marks   Subject")
    print("-" * 44)
    for i, row in enumerate(rows, start=1):
        print(f"{i:<6}{row['Name']:<14}{row['Marks']:<8}{row['Subject']}")


def read_all_students(filename):
    """Read the CSV file and print all rows in a structured format."""
    if not os.path.exists(filename):
        print("[ERROR] File not found:", filename)
        return []
    with open(filename, newline="") as f:
        rows = list(csv.DictReader(f))
    print("=============== ALL STUDENTS ===============")
    print_table(rows)
    print("-" * 44)
    print("Total students:", len(rows))
    return rows


def filter_students_above_threshold(filename, threshold):
    """Read the CSV file and display only students whose marks are above the threshold."""
    if not os.path.exists(filename):
        print("[ERROR] File not found:", filename)
        return []
    with open(filename, newline="") as f:
        matching = [row for row in csv.DictReader(f) if int(row["Marks"]) > threshold]
    print(f"======== STUDENTS SCORING ABOVE {threshold} ========")
    print_table(matching)
    print("-" * 44)
    print("Matching students:", len(matching))
    return matching


create_sample_file(FILENAME)

while True:
    print()
    print("Select an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    choice = input("Enter choice (1-3): ").strip()

    if choice == "1":
        read_all_students(FILENAME)
    elif choice == "2":
        filter_students_above_threshold(FILENAME, THRESHOLD)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter 1, 2 or 3.")
