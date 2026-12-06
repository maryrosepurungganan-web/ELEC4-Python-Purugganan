
# Name: Mary Rose A. Purugganan
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026
# Implementation guide: ChatGPT


# Base case: n is 0 or 1
# Recursive call: factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Base case: n is 0 or 1
# Recursive call: fibonacci(n - 1) and fibonacci(n - 2)
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0
# Recursive call: sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: empty list or target is the first item
# Recursive call: search(items[1:], target)
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Validate numeric input
def get_number(prompt, maximum):
    while True:
        try:
            number = int(input(prompt))

            if 0 <= number <= maximum:
                return number

            print(f"Enter a number from 0 to {maximum}.")

        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    print("=" * 45)
    print("RECURSION TOOLKIT")
    print("Name: Mary Rose A. Purugganan")
    print("Section: IV-BSIT C")
    print("Activity: P6")
    print("=" * 45)

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- FACTORIAL ---")

            number = get_number("Enter a number: ", 100)

            print(f"Factorial of {number}: {factorial(number)}")

        elif choice == "2":
            print("\n--- FIBONACCI ---")

            number = get_number("Enter a number: ", 30)

            sequence = [
                fibonacci(i) for i in range(number)
            ]

            print(f"Fibonacci number F({number}): {fibonacci(number)}")
            print(f"First {number} terms: {sequence}")

        elif choice == "3":
            print("\n--- SUM OF NUMBERS ---")

            number = get_number("Enter a number: ", 100)

            print(f"Sum from 1 to {number}: {sum_numbers(number)}")

        elif choice == "4":
            print("\n--- RECURSIVE SEARCH ---")

            try:
                items = list(map(
                    int,
                    input("Enter numbers separated by spaces: ").split()
                ))

                if len(items) > 100:
                    print("Enter at most 100 numbers.")
                    continue

                target = int(input("Enter number to search: "))

                result = search(items, target)

                print(f"List: {items}")
                print(f"Target: {target}")
                print(f"Search result: {result}")

                if result:
                    print("Number found!")
                else:
                    print("Number not found.")

            except ValueError:
                print("Invalid input. Enter whole numbers only.")

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
