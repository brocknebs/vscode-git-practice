"""
Brock Nebeker
IS 303

Inputs:
- Student name
- Grade for 3 classes
- Credits for 3 classes

Processes:
- Calculate the GPA using the grades & credit total.

Outputs:
- GPA
- Report card for student

"""

# INPUT
name = input("Student Name: ")
grade1 = int(input("Course 1 grade point: "))
grade2 = int(input("Course 2 grade point: "))
grade3 = int(input("Course 3 grade point: "))
credit1 = int(input("Course 1 credit: "))
credit2 = int(input("Course 2 credit: "))
credit3 = int(input("Course 3 credit: "))

# PROCESSES
total_credits = credit1 + credit2 + credit3
gpa = (grade1*credit1 + grade2*credit2 + grade3*credit3) / total_credits

# OUTPUTS
print()
print()
print(f"{name}'s Report Card")
print(f"Credits Taken: {total_credits}")
print(f"Course 1: {grade1} Credits: {credit1}")
print(f"Course 2: {grade2} Credits: {credit2}")
print(f"Course 3: {grade3} Credits: {credit3}")
print(f"GPA: {gpa}")