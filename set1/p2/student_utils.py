
# Full Name: MARY ROSE A. PURUGGANAN
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 29, 2026

PASSING_GRADE = 75


# Calculate the average of all grades.
def compute_average(grades):
    return sum(grades) / len(grades)


# Determine the student's academic status.
def check_status(grades):
    return "PASSED" if compute_average(grades) >= PASSING_GRADE else "FAILED"


# Find the highest grade.
def highest_grade(grades):
    return max(grades)


# Find the lowest grade.
def lowest_grade(grades):
    return min(grades)
