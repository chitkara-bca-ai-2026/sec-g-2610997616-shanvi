# Lab 21 - Document Statistics Tool (file reading, string tokenization)

import os

FILENAME = "document.txt"


def create_sample_document(filename):
    """Pre-populate the document with sample publishing text (only if it is missing)."""
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write("Artificial Intelligence is transforming modern industries.\n")
            f.write("Python provides powerful libraries for text processing and data analysis.\n")
            f.write("Developers use file handling to store and retrieve persistent records.\n")
            f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")


def get_document_statistics(filename):
    """Read the entire file and return (line_count, word_count, char_count)."""
    with open(filename, "r") as f:
        content = f.read()

    line_count = len(content.splitlines())
    word_count = len(content.split())      # words separated by whitespace
    char_count = len(content)              # total characters (newlines included)
    return line_count, word_count, char_count


def display_document(filename):
    """Print each line of the file prefixed by its line number."""
    print(f"--- Document Preview ({filename}) ---")
    with open(filename, "r") as f:
        for number, line in enumerate(f, start=1):
            print(f"{number:>3} | {line.rstrip()}")


def show_menu():
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")


create_sample_document(FILENAME)

print("=" * 50)
print("        DOCUMENT STATISTICS ANALYZER")
print("=" * 50)

while True:
    show_menu()
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        if not os.path.exists(FILENAME):          # defensive file handling
            print(f"[ERROR] File '{FILENAME}' not found.")
        else:
            lines, words, chars = get_document_statistics(FILENAME)
            print("=" * 15 + " DOCUMENT REPORT " + "=" * 15)
            print(f"Target File      : {FILENAME}")
            print(f"Total Lines      : {lines}")
            print(f"Total Words      : {words}")
            print(f"Total Characters : {chars}")
            print("=" * 47)

    elif choice == "2":
        if not os.path.exists(FILENAME):
            print(f"[ERROR] File '{FILENAME}' not found.")
        else:
            display_document(FILENAME)

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 3.")
