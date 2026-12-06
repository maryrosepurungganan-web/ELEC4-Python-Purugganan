
# ELEC 4 - Python Programming

## Student Information

- **Full Name:** MARY ROSE A. PURUGGANAN
- **Section:** IV-BSIT C
- **Course:** ELEC 4 - Python Programming
- **Submission:** Set 1

## Overview

This repository contains my self-paced learning activities in Python Programming. The activities focus on functions, modules, lists, sets, input validation, and exception handling.

## Set 1 Activities

| Activity | Description | Folder |
|---|---|---|
| P1 | Student Grade Calculator | [View Activity](set1/p1) |
| P2 | Custom Module: student_utils | [View Activity](set1/p2) |
| P3 | Student Record Manager | [View Activity](set1/p3) |
| P4 | Safe Menu Program | [View Activity](set1/p4) |

---

## P1 - Student Grade Calculator

A menu-driven Python program that accepts student grades, validates inputs, calculates the average, identifies the highest and lowest grades, and determines the student's academic status.

### How to Run

From the repository root:

```powershell
python set1/p1/p1_grade_calculator.py
```

### Screenshots

#### Passing Grade Result

![Passing Grade](set1/p1/screenshots/01_passed_result.png)

#### Failing Grade Result

![Failing Grade](set1/p1/screenshots/02_failed_result.png)

#### Input Validation

![Input Validation](set1/p1/screenshots/03_input_validation.png)

#### Invalid Menu and Exit

![Menu and Exit](set1/p1/screenshots/04_menu_and_exit.png)

---

## P2 - Custom Module: student_utils

This activity demonstrates how reusable functions can be organized into a custom Python module. It also uses two import styles and the built-in datetime module to generate an academic report.

### Source Files

- `student_utils.py` - Contains reusable grade calculation functions.
- `p2_main.py` - Accepts student information and generates an academic report.

### How to Run

From the repository root:

```powershell
python set1/p2/p2_main.py
```

### Screenshots

#### Passing Grade Report

![Grade Report](set1/p2/screenshots/01_grade_report.png)

#### Failing Grade Report

![Failed Report](set1/p2/screenshots/02_failed_report.png)

#### Input Validation

![Input Validation](set1/p2/screenshots/03_input_validation.png)

---

## P3 - Student Record Manager

A menu-driven application that uses lists and sets to manage student records efficiently.

### Features

- Add student records
- Prevent duplicate student names
- Remove student records
- Search students using partial names
- Display records in alphabetical order
- Display total student count

### How to Run

From the repository root:

```powershell
python set1/p3/p3_record_manager.py
```

### Screenshots

#### Adding Students

![Add Students](set1/p3/screenshots/01_add_students.png)

#### Duplicate Prevention

![Duplicate Prevention](set1/p3/screenshots/02_duplicate_prevention.png)

#### Searching Students

![Search Student](set1/p3/screenshots/03_search_student.png)

#### Displaying Students

![Display Students](set1/p3/screenshots/04_display_students.png)

#### Removing Students

![Remove Student](set1/p3/screenshots/05_remove_student.png)

---

## P4 - Safe Menu Program

A Python application that demonstrates exception handling through numerical division, text file reading, and menu input validation.

### Concepts Applied

- try
- except
- else
- finally
- ValueError
- ZeroDivisionError
- FileNotFoundError
- PermissionError

### How to Run

From the repository root:

```powershell
cd set1/p4
python p4_exceptions.py
```

Use `sample.txt` to test successful file reading.

### Screenshots

#### Successful Division

![Successful Division](set1/p4/screenshots/01_successful_division.png)

#### Invalid Number

![Invalid Number](set1/p4/screenshots/02_invalid_number.png)

#### Division by Zero

![Division by Zero](set1/p4/screenshots/03_division_by_zero.png)

#### Successful File Reading

![File Reading](set1/p4/screenshots/04_successful_file_read.png)

#### Missing File

![Missing File](set1/p4/screenshots/05_missing_file.png)

#### Invalid Menu Selection

![Invalid Menu](set1/p4/screenshots/06_invalid_menu.png)

---

## Technologies Used

- Python
- Visual Studio Code
- Git
- GitHub

## Learning References

- [Python Full Course - Bro Code](https://www.youtube.com/watch?v=ix9cRaBkVe0)
- [Python Official Documentation](https://docs.python.org/3/)

## Author

**MARY ROSE A. PURUGGANAN**

IV-BSIT C


---

# Set 2 - Python Programming Activities

**Full Name:** Mary Rose A. Purugganan  
**Section:** IV-BSIT C  
**Course:** ELEC 4 - Python Programming

## Set 2 Activities

| Activity | Description | Folder |
|---|---|---|
| P5 | Student Information File System | [View P5](set2/p5) |
| P6 | Recursion Toolkit | [View P6](set2/p6) |
| P7 | Student Management System with Classes | [View P7](set2/p7) |
| P8 | Inheritance and Polymorphism | [View P8](set2/p8) |

---

## P5 - Student Information File System

This program manages student information using file
reading, writing, appending, and exception handling.
Student records are stored permanently in students.txt.

### How to Run

```bash
python set2/p5/p5_file_system.py
```

### Features

- Add student records
- Display all students
- Search students by ID
- Update student information
- Save and load records
- Handle invalid input

### Screenshots

**Add Students**

![Add Students](set2/p5/screenshots/01_add_students.png)

**Display Students**

![Display Students](set2/p5/screenshots/02_display_students.png)

**Saved Records**

![Saved Records](set2/p5/screenshots/03_saved_records.png)

**Reopened Records**

![Reopened Records](set2/p5/screenshots/04_reopened_records.png)

**Search Student**

![Search Student](set2/p5/screenshots/05_search_student.png)

**Update Student**

![Update Student](set2/p5/screenshots/06_update_student.png)

**Invalid Input**

![Invalid Input](set2/p5/screenshots/07_invalid_input.png)

[View Student Records](set2/p5/students.txt)

---

## P6 - Recursion Toolkit

This program demonstrates recursive functions using
base cases and recursive calls.

### How to Run

```bash
python set2/p6/p6_recursion.py
```

### Features

- Factorial
- Fibonacci sequence
- Sum of numbers
- Recursive search
- Input validation

### Screenshots

**Factorial**

![Factorial](set2/p6/screenshots/01_factorial.png)

**Fibonacci**

![Fibonacci](set2/p6/screenshots/02_fibonacci.png)

**Sum of Numbers**

![Sum of Numbers](set2/p6/screenshots/03_sum_numbers.png)

**Recursive Search - Found**

![Search Found](set2/p6/screenshots/04_search_found.png)

**Recursive Search - Not Found**

![Search Not Found](set2/p6/screenshots/05_search_not_found.png)

**Invalid Input**

![Invalid Input](set2/p6/screenshots/06_invalid_input.png)

---

## P7 - Student Management System with Classes

This program demonstrates object-oriented programming
using Student, Subject, and Section classes. It also
uses private attributes, getter and setter methods,
and grade validation.

### How to Run

```bash
python set2/p7/p7_classes.py
```

### Screenshots

**Original Student Records**

![Original Records](set2/p7/screenshots/01_original_records.png)

**Update and Grade Validation**

![Update and Validation](set2/p7/screenshots/02_update_and_validation.png)

**Updated Student Records**

![Updated Records](set2/p7/screenshots/03_updated_records.png)

---

## P8 - Inheritance and Polymorphism

This program demonstrates inheritance using Person
as the parent class and Student and Teacher as the
child classes. It also demonstrates method overriding,
super(), and polymorphism.

### How to Run

```bash
python set2/p8/p8_inheritance.py
```

### Screenshot

![Inheritance and Polymorphism](set2/p8/screenshots/01_inheritance_polymorphism.png)

---

## Technologies Used

- Python
- Visual Studio Code
- Git
- GitHub

## Learning Reference

[Python Full Course for Free - Bro Code](https://www.youtube.com/watch?v=ix9cRaBkVe0)

## Author

**Mary Rose A. Purugganan**  
IV-BSIT C
