
# Full Name: MARY ROSE A. PURUGGANAN
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P3 - Student Record Manager
# Date: November 29, 2026


# Add a student to the records.
def add_student(records, registered_names):
    name = input("Enter full name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    if name.casefold() in registered_names:
        print("Duplicate student. Name already registered.")
        return

    records.append(name)
    registered_names.add(name.casefold())
    print(f"{name} successfully added.")


# Remove a student from the records.
def remove_student(records, registered_names):
    name = input("Enter student name to remove: ").strip()

    for student in records:
        if student.casefold() == name.casefold():
            records.remove(student)
            registered_names.remove(student.casefold())
            print(f"{student} successfully removed.")
            return

    print("Student record not found.")


# Search for students using a partial name.
def search_student(records):
    keyword = input("Enter search keyword: ").strip().casefold()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = []

    for student in records:
        if keyword in student.casefold():
            results.append(student)

    if results:
        print("\n---------- SEARCH RESULTS ----------")

        for number, student in enumerate(
            sorted(results, key=str.casefold), start=1
        ):
            print(f"{number}. {student}")

        print(f"Total matches: {len(results)}")

    else:
        print("No matching student found.")


# Display all students in alphabetical order.
def display_students(records):
    print("\n==========================================")
    print("          REGISTERED STUDENTS")
    print("==========================================")
    print("Prepared by: MARY ROSE A. PURUGGANAN")
    print("------------------------------------------")

    if not records:
        print("No student records available.")

    else:
        for number, student in enumerate(
            sorted(records, key=str.casefold), start=1
        ):
            print(f"{number}. {student}")

    print("------------------------------------------")
    print(f"Total Students: {len(records)}")
    print("==========================================")


# Main program.
def main():
    records = []
    registered_names = set()

    while True:
        print("\n==========================================")
        print("          STUDENT RECORD MANAGER")
        print("==========================================")
        print("Name: MARY ROSE A. PURUGGANAN")
        print("Section: IV-BSIT C")
        print("Course: ELEC 4 - Python Programming")
        print("Activity: P3")
        print("------------------------------------------")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")
        print("------------------------------------------")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(records, registered_names)

        elif choice == "2":
            remove_student(records, registered_names)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            display_students(records)

        elif choice == "5":
            print("Thank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


# Difference Between List and Set:
# A list is an ordered collection that allows duplicate elements.
# A set contains unique elements without a guaranteed order.
# The records list stores the original names of the students.
# The registered_names set prevents duplicate names even when
# different uppercase or lowercase letters are used.
# Both collections work together to manage student records.
