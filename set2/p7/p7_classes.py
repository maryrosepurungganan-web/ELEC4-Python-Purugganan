
# Name: Mary Rose A. Purugganan
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026
# Learning reference: Bro Code Python Full Course
# Implementation guide: ChatGPT


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Subject: {self.code} - {self.title}")


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Getter method
    def get_grade(self):
        return self.__grade

    # Setter method with validation
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    # Update student information
    def update_info(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student information updated successfully.")

    # Display student information
    def display(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.name}")
        print(f"Grade: {self.get_grade():.2f}")
        print("-" * 40)


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.section_name}")
        self.subject.display()
        print("-" * 40)

        for student in self.students:
            student.display()

        print(f"Total students: {len(self.students)}")


def main():
    print("=" * 45)
    print("STUDENT MANAGEMENT SYSTEM")
    print("Name: Mary Rose A. Purugganan")
    print("Section: IV-BSIT C")
    print("Activity: P7")
    print("=" * 45)

    # Create subject and section objects
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT C", subject)

    # Create three student objects
    student1 = Student("1001", "Jasmine Mendoza", 94)
    student2 = Student("1002", "Patrick Ramos", 89)
    student3 = Student("1003", "Nicole Flores", 96)

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n===== ORIGINAL STUDENT RECORDS =====")
    section.display_students()

    # Update one student
    print("\n===== UPDATE STUDENT =====")
    student2.update_info("Patrick James Ramos", 95)
    student2.display()

    # Test invalid grade
    print("\n===== INVALID GRADE TEST =====")
    student2.set_grade(110)

    print(f"Retained grade: {student2.get_grade():.2f}")

    # Display all updated records
    print("\n===== UPDATED STUDENT RECORDS =====")
    section.display_students()


if __name__ == "__main__":
    main()
