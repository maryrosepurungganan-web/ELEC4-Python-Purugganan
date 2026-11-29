
# Full Name: MARY ROSE A. PURUGGANAN
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 29, 2026

import student_utils
from student_utils import highest_grade, lowest_grade
from datetime import datetime


# Accept and validate student grades.
def collect_grades():
    grades = []

    while True:
        try:
            total = int(input("Enter number of subjects: "))

            if total > 0:
                break

            print("Enter a positive number of subjects.")

        except ValueError:
            print("Please enter a valid whole number.")

    for number in range(1, total + 1):
        while True:
            try:
                grade = float(input(f"Enter subject {number} grade: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break

                print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a numeric grade.")

    return grades


# Display the academic report.
def display_report(name, grades):
    average = student_utils.compute_average(grades)
    status = student_utils.check_status(grades)
    highest = highest_grade(grades)
    lowest = lowest_grade(grades)

    current_date = datetime.now().strftime("%B %d, %Y - %I:%M %p")

    print("\n==========================================")
    print("           STUDENT ACADEMIC REPORT")
    print("==========================================")
    print("Prepared by: MARY ROSE A. PURUGGANAN")
    print("Section: IV-BSIT C")
    print(f"Student Name: {name}")
    print(f"Date Generated: {current_date}")
    print("------------------------------------------")

    for number, grade in enumerate(grades, start=1):
        print(f"Subject {number}: {grade:.2f}")

    print("------------------------------------------")
    print(f"Total Subjects: {len(grades)}")
    print(f"Average Grade: {average:.2f}")
    print(f"Highest Grade: {highest:.2f}")
    print(f"Lowest Grade: {lowest:.2f}")
    print(f"Status: {status}")
    print("==========================================")


def main():
    print("==========================================")
    print("          STUDENT GRADE ANALYZER")
    print("==========================================")
    print("Name: MARY ROSE A. PURUGGANAN")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P2")
    print("------------------------------------------")

    name = input("Enter student name: ").strip()
    grades = collect_grades()
    display_report(name, grades)


if __name__ == "__main__":
    main()
