import os


def write_note(filename, content):
    with open(filename, "w") as file_out:
        file_out.write(content)
    print(f"[SAVED] Note stored in '{filename}'.")


def read_note(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file_in:
            return file_in.read()
    return "No note file exists yet. Please create a note first."


print("-" * 52)
print("PERSONAL NOTE KEEPER".center(52))
print("-" * 52)

while True:
    print("\nChoose an action:")
    print("1. Write / Save Note")
    print("2. View Saved Note")
    print("3. Quit")

    choice = input("\nPick an option (1-3): ")

    if choice == "1":
        user_note = input("Type your note: ")
        write_note("notes.txt", user_note)

    elif choice == "2":
        print("=== Stored Note (notes.txt) ===")
        print(read_note("notes.txt"))

    elif choice == "3":
        print("\nClosing Personal Note Keeper. See you later!")
        break

    else:
        print("[INVALID] Unknown selection. Please enter 1, 2, or 3.")
