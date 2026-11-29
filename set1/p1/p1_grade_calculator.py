
# Full Name: MARY ROSE A. PURUGGANAN
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P1 - Student Grade Calculator
# Date: November 29, 2026

PASSING_GRADE = 75


# Collect and validate student grades.
def input_grades():
    grades = []

    while True:
        try:
            total = int(input("Enter number of subjects: "))

            if total > 0:
                break

            print("Number of subjects must be positive.")

        except ValueError:
            print("Please enter a whole number.")

    for subject in range(1, total + 1):
        while True:
            try:
                grade = float(input(f"Enter subject {subject} grade: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break

                print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a numeric grade.")

    return grades


# Calculate the average.
def compute_average(grades):
    return sum(grades) / len(grades)


# Get the highest grade.
def highest_grade(grades):
    return max(grades)


# Get the lowest grade.
def lowest_grade(grades):
    return min(grades)


# Determine the academic status.
def get_status(grades):
    average = compute_average(grades)
    return "PASSED" if average >= PASSING_GRADE else "FAILED"


# Display the student's results.
def show_report(grades):
    if not grades:
        print("\nPlease enter your grades first.")
        return

    print("\n==========================================")
    print("           STUDENT GRADE SUMMARY")
    print("==========================================")
    print("Name: MARY ROSE A. PURUGGANAN")
    print("Section: IV-BSIT C")
    print("------------------------------------------")

    for number, grade in enumerate(grades, start=1):
        print(f"Subject {number}: {grade:.2f}")

    print("------------------------------------------")
    print(f"Average Grade: {compute_average(grades):.2f}")
    print(f"Highest Grade: {highest_grade(grades):.2f}")
    print(f"Lowest Grade: {lowest_grade(grades):.2f}")
    print(f"Status: {get_status(grades)}")
    print("==========================================")


# Main program.
def main():
    grades = []

    while True:
        print("\n==========================================")
        print("         STUDENT GRADE CALCULATOR")
        print("==========================================")
        print("Name: MARY ROSE A. PURUGGANAN")
        print("Section: IV-BSIT C")
        print("Course: ELEC 4 - Python Programming")
        print("Activity: P1")
        print("------------------------------------------")
        print("1. Enter Grades")
        print("2. Display Grade Summary")
        print("3. Exit")
        print("------------------------------------------")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            grades = input_grades()
            print("Grades successfully recorded.")

        elif choice == "2":
            show_report(grades)

        elif choice == "3":
            print("Thank you for using the Grade Calculator!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


# Local and Global Variables:
# A local variable is declared inside a function and is only
# accessible within that function.
# The grades variable inside main() is an example of a local variable.
# A global variable is declared outside functions and can be accessed
# throughout the program.
# PASSING_GRADE is a global constant used to determine student status.
