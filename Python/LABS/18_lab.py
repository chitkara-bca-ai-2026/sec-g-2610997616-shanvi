def find_factorial(n):
    if n <= 1:
        return 1
    return n * find_factorial(n - 1)


def get_fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return get_fibonacci(n - 1) + get_fibonacci(n - 2)


print("-" * 50)
print("RECURSION MATH WORKBENCH".center(50))
print("-" * 50)

while True:
    print("\nSelect a task:")
    print("1. Compute Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Quit")

    selection = input("\nPick a task (1-3): ")

    if selection == "1":
        n = int(input("Input a whole number (0 or higher): "))
        if n < 0:
            print("[INVALID] Number cannot be negative.")
        else:
            print(f"[OUTPUT] {n}! = {find_factorial(n)}")

    elif selection == "2":
        num_terms = int(input("How many Fibonacci terms do you want? "))
        if num_terms <= 0:
            print("[INVALID] Please enter at least 1 term.")
        else:
            series = []
            for i in range(num_terms):
                series.append(get_fibonacci(i))
            print(f"[OUTPUT] First {num_terms} Fibonacci terms: {series}")

    elif selection == "3":
        print("\nClosing Recursion Math Workbench. See you later!")
        break

    else:
        print("[INVALID] Unknown option. Please choose between 1 and 3.")
