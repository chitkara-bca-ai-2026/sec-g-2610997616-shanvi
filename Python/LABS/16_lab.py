def add_numbers(a, b):
    return a + b


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


def divide_numbers(a, b):
    if b == 0:
        return None
    return a / b


def modulo_numbers(a, b):
    if b == 0:
        return None
    return a % b


def calc_exponent(base, power=2):
    return base ** power


def format_result(number):
    if number == int(number):
        return int(number)
    return number


def is_valid_number(text):
    text = text.strip()
    if text.startswith("-"):
        text = text[1:]
    parts = text.split(".")
    if len(parts) > 2:
        return False
    for part in parts:
        if part != "" and not part.isdigit():
            return False
    return text.replace(".", "") != ""


def get_number(prompt):
    while True:
        user_input = input(prompt)
        if is_valid_number(user_input):
            return float(user_input)
        print("[Invalid] That is not a valid number. Try again.")


history_records = []

print("-" * 50)
print("MATH UTILITY TOOLKIT".center(50))
print("-" * 50)

while True:
    print("\nChoose an action:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Remainder / Modulus (%)")
    print("6. Exponent / Power (Default: 2nd power)")
    print("7. Show Past Calculations")
    print("8. Quit")

    option = input("\nSelect an option (1-8): ")

    if option in ["1", "2", "3", "4", "5"]:
        a = get_number("First value: ")
        b = get_number("Second value: ")
        if option == "1":
            outcome = add_numbers(a, b)
            symbol = "+"
        elif option == "2":
            outcome = subtract_numbers(a, b)
            symbol = "-"
        elif option == "3":
            outcome = multiply_numbers(a, b)
            symbol = "*"
        elif option == "4":
            outcome = divide_numbers(a, b)
            symbol = "/"
        else:
            outcome = modulo_numbers(a, b)
            symbol = "%"

        if outcome is None:
            print("[Invalid] Division by zero is not allowed.")
        else:
            record = f"{format_result(a)} {symbol} {format_result(b)} = {format_result(outcome)}"
            history_records.append(record)
            print("[Output]", record)

    elif option == "6":
        base = get_number("Base value: ")
        exp_text = input("Exponent value (leave blank for default 2): ")
        if exp_text.strip() == "":
            outcome = calc_exponent(base)
            power = 2
        elif is_valid_number(exp_text):
            power = float(exp_text)
            outcome = calc_exponent(base, power)
        else:
            print("[Invalid] That is not a valid number. Try again.")
            continue
        record = f"{format_result(base)} ^ {format_result(power)} = {format_result(outcome)}"
        history_records.append(record)
        print("[Output]", record)

    elif option == "7":
        if len(history_records) == 0:
            print("History is currently empty.")
        else:
            print("\n=== Past Calculations ===")
            for count, record in enumerate(history_records, 1):
                print(f"{count}. {record}")

    elif option == "8":
        print("\nExiting Math Utility Toolkit. See you later!")
        break

    else:
        print("[Invalid] Please pick a valid option between 1 and 8.")
