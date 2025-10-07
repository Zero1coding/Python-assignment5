
student_marks = {
    "Ravi": 85,
    "Sneha": 92,
    "Amit": 78,
    "Priya": 88,
    "Kapil": 95
}

name = input("Enter the student's name: ")

if name in student_marks:
    print(f"{name}'s marks: {student_marks[name]}")
else:
    print(f"Student '{name}' not found in the records.")
