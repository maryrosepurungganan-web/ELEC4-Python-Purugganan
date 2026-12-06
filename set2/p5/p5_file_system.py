
# Name: Mary Rose A. Purugganan
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: December 6, 2026
# Learning reference: Bro Code Python Full Course
# Implementation guide: ChatGPT

from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")


# Load existing student records
def load_records():
    records = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    records.append(parts)

    except FileNotFoundError:
        print("No existing records. Starting a new file.")

    return records


# Save a new record using append mode
def append_record(record):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write("|".join(record) + "\n")


# Save updated records using write mode
def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for record in records:
            file.write("|".join(record) + "\n")


# Validate text fields
def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value and "|" not in value:
            return value

        print("Please enter valid text.")


# Validate general average
def get_average():
    while True:
        try:
            average = float(input("General average: "))

            if 0 <= average <= 100:
                return f"{average:.2f}"

            print("Average must be from 0 to 100.")

        except ValueError:
            print("Invalid input. Enter a number.")


# Find a student using ID
def find_student(records, student_id):
    for record in records:
        if record[0] == student_id:
            return record

    return None


# Add student information
def add_student(records):
    print("\n--- ADD STUDENT ---")

    student_id = get_text("Student ID: ")

    if find_student(records, student_id):
        print("Student ID already exists.")
        return

    name = get_text("Full name: ")
    section = get_text("Course/Section: ")
    average = get_average()

    record = [student_id, name, section, average]

    append_record(record)
    records.append(record)

    print("Student record saved successfully.")


# Display one student
def display_student(record):
    print(f"Student ID: {record[0]}")
    print(f"Full Name: {record[1]}")
    print(f"Course/Section: {record[2]}")
    print(f"General Average: {record[3]}")
    print("-" * 40)


# Display all records
def display_all(records):
    print("\n--- ALL STUDENT RECORDS ---")

    if not records:
        print("No student records found.")
        return

    for record in records:
        display_student(record)

    print(f"Total students: {len(records)}")


# Search student by ID
def search_student(records):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter student ID: ").strip()

    record = find_student(records, student_id)

    if record:
        display_student(record)
    else:
        print("Student not found.")


# Update existing information
def update_student(records):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter student ID: ").strip()

    record = find_student(records, student_id)

    if record is None:
        print("Student not found.")
        return

    print("\nCurrent information:")
    display_student(record)

    record[1] = get_text("New full name: ")
    record[2] = get_text("New course/section: ")
    record[3] = get_average()

    save_records(records)

    print("Student record updated successfully.")


# Main menu
def main():
    print("=" * 45)
    print("STUDENT INFORMATION FILE SYSTEM")
    print("Name: Mary Rose A. Purugganan")
    print("Section: IV-BSIT C")
    print("Activity: P5")
    print("=" * 45)

    records = load_records()

    print(f"Loaded records: {len(records)}")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_student(records)

            elif choice == "2":
                display_all(records)

            elif choice == "3":
                search_student(records)

            elif choice == "4":
                update_student(records)

            elif choice == "5":
                print("Thank you for using the program!")
                break

            else:
                print("Invalid choice. Try again.")

        except OSError as error:
            print(f"File operation failed: {error}")


if __name__ == "__main__":
    main()
