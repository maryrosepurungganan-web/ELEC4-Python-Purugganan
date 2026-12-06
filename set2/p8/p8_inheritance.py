
# Name: Mary Rose A. Purugganan
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026
# Learning reference: Bro Code Python Full Course
# Implementation guide: ChatGPT


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


# Child class - Student
class Student(Person):
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    # Method overriding
    def introduce(self):
        print("Role: Student")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Section: {self.section}")


# Child class - Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    # Method overriding
    def introduce(self):
        print("Role: Teacher")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print(f"Department: {self.department}")


def main():
    print("=" * 45)
    print("INHERITANCE AND POLYMORPHISM")
    print("Name: Mary Rose A. Purugganan")
    print("Section: IV-BSIT C")
    print("Activity: P8")
    print("=" * 45)

    # Create student and teacher objects
    student1 = Student(
        "Jasmine Mendoza", 21, "BSIT", "IV-BSIT C"
    )

    student2 = Student(
        "Nicole Flores", 22, "BSIT", "IV-BSIT C"
    )

    teacher1 = Teacher(
        "Daniel Reyes", 35,
        "Python Programming",
        "IT Department"
    )

    # Different objects stored in one list
    people = [student1, student2, teacher1]

    print("\n===== SCHOOL MEMBERS =====")

    # Demonstration of polymorphism
    for person in people:
        person.introduce()
        print("-" * 45)

    print(f"Total school members: {len(people)}")


if __name__ == "__main__":
    main()


# Inheritance allows the Student and Teacher classes
# to reuse the name and age attributes of Person.
# The super() function calls the parent constructor.
# Both child classes override the introduce() method
# to display their own specific information.
# Polymorphism is demonstrated by calling introduce()
# on different objects stored in the same list.
