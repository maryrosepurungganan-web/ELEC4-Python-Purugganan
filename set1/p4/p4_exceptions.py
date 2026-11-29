
# Full Name: MARY ROSE A. PURUGGANAN
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P4 - Safe Menu Program
# Date: November 29, 2026


# Perform division safely.
def divide_numbers():
    print("\n---------- DIVISION ----------")

    try:
        first_number = float(input("Enter dividend: "))
        second_number = float(input("Enter divisor: "))

        answer = first_number / second_number

    except ValueError:
        print("Error: Invalid number. Please enter numeric values.")

    except ZeroDivisionError:
        print("Error: Cannot divide a number by zero.")

    else:
        print(f"Division Result: {answer:.2f}")

    finally:
        print("Division process finished.")


# Read a text file safely.
def read_file():
    print("\n---------- FILE READER ----------")

    filename = input("Enter file name: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            contents = file.read()

    except FileNotFoundError:
        print("Error: The requested file does not exist.")

    except PermissionError:
        print("Error: You do not have permission to open this file.")

    except UnicodeError:
        print("Error: Unable to decode file contents.")

    except (OSError, ValueError):
        print("Error: Unable to read the file.")

    else:
        print("\nFile successfully opened.")
        print("File Contents:")
        print(contents)

    finally:
        print("File reading process finished.")


# Display the available operations.
def show_menu():
    print("\n==========================================")
    print("             SAFE MENU PROGRAM")
    print("==========================================")
    print("Name: MARY ROSE A. PURUGGANAN")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P4")
    print("------------------------------------------")
    print("1. Divide Numbers")
    print("2. Read a Text File")
    print("3. Exit")
    print("------------------------------------------")


# Main program.
def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            divide_numbers()

        elif choice == "2":
            read_file()

        elif choice == "3":
            print("Thank you for using the Safe Menu Program!")
            break

        else:
            print("Error: Invalid menu choice. Please try again.")


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram safely terminated.")
