import re

students = {
    "Alice": 85,
    "Bob": 78,
    "Charlie": 92,
    "David": 88
}

name = input("Enter the student's name: ")

pattern = re.compile(rf"^{name}$", re.IGNORECASE)

for student in students:
    if pattern.match(student):
        print(f"{student}'s marks: {students[student]}")
        break
else:
    print("Student not found.")