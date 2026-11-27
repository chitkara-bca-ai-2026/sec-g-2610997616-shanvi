import os

ACTIVITY_FILE = "daily_activity.txt"

if not os.path.exists(ACTIVITY_FILE):
    with open(ACTIVITY_FILE, "w") as file_obj:
        file_obj.write("09:00 AM - Morning system diagnostics completed.\n")
        file_obj.write("01:30 PM - Network traffic logs reviewed.\n")
        file_obj.write("05:15 PM - Daily database snapshot saved.\n")


def append_entry(filename, text):
    with open(filename, "a") as writer:
        writer.write(text + "\n")
    print(f"[DONE] Entry added to '{filename}'.")


def display_log(filename):
    line_count = 0
    print("-" * 16, "ACTIVITY LOG", "-" * 16)
    with open(filename, "r") as reader:
        for line in reader:
            if line.strip() == "":
                continue
            line_count += 1
            print(f"[{line_count:02d}] {line.strip()}")
    print("\nTotal Entries Found:", line_count)
    print("-" * 46)


print("-" * 50)
print("DAILY ACTIVITY LOGGER".center(50))
print("-" * 50)

while True:
    print("\nChoose an action:")
    print("1. Add New Entry")
    print("2. Display Activity Log")
    print("3. Quit")

    choice = input("\nPick an option (1-3): ")

    if choice == "1":
        entry_text = input("Type your entry: ")
        append_entry(ACTIVITY_FILE, entry_text)

    elif choice == "2":
        display_log(ACTIVITY_FILE)

    elif choice == "3":
        print("\nClosing Daily Activity Logger. See you later!")
        break

    else:
        print("[INVALID] Unknown selection. Please enter 1, 2, or 3.")
