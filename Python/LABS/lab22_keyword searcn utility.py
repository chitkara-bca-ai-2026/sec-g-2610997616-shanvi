# Lab 22 - Keyword Search Utility (line-by-line file reading, string searching)

import os

FILENAME = "report.txt"


def create_sample_report(filename):
    """Pre-populate the report with sample corporate text (only if it is missing)."""
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write("Annual Report 2026: The company achieved record revenue growth this year.\n")
            f.write("The sales team expanded into three new regions across Asia and Europe.\n")
            f.write("Customer satisfaction improved after the new support system was launched.\n")
            f.write("The finance department reduced operating costs by streamlining vendor contracts.\n")
            f.write("Next year the company plans to invest in research, training, and sustainable growth.\n")


def search_keyword(filename, keyword):
    """Search the file line by line (case-insensitive) and report every match."""
    keyword_lower = keyword.lower()
    matched_lines = []        # (line number, line text)
    total_occurrences = 0

    with open(filename, "r") as f:
        for line_no, line in enumerate(f, start=1):
            text = line.rstrip()
            if keyword_lower in text.lower():                  # case-insensitive match
                matched_lines.append((line_no, text))
                total_occurrences += text.lower().count(keyword_lower)

    print(f"\n--- Search Results for '{keyword}' ---")
    if not matched_lines:
        print(f"[NOT FOUND] '{keyword}' does not appear in {filename}.")
    else:
        for line_no, text in matched_lines:
            print(f"Line {line_no}: {text}")
        print("-" * 40)
        print(f"Lines with matches : {len(matched_lines)}")
        print(f"Total occurrences  : {total_occurrences}")
    return total_occurrences


def display_document(filename):
    """Read and display all text lines of the file."""
    print(f"\n--- Full Document ({filename}) ---")
    with open(filename, "r") as f:
        for line in f:
            print(line.rstrip())


def show_menu():
    print("\nSelect an operation:")
    print("1. Search Keyword")
    print("2. View Full Document")
    print("3. Exit")


create_sample_report(FILENAME)

print("=" * 50)
print("            KEYWORD SEARCH UTILITY")
print("=" * 50)

while True:
    show_menu()
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        if not os.path.exists(FILENAME):          # defensive file handling
            print(f"[ERROR] File '{FILENAME}' not found.")
            continue
        keyword = input("Enter keyword to search: ").strip()
        if keyword == "":
            print("[ERROR] Keyword cannot be empty.")
        else:
            search_keyword(FILENAME, keyword)

    elif choice == "2":
        if not os.path.exists(FILENAME):
            print(f"[ERROR] File '{FILENAME}' not found.")
        else:
            display_document(FILENAME)

    elif choice == "3":
        print("\nThank you for using the Keyword Search Utility. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 3.")
