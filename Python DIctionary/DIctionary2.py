student = {"maths": 80, "english": 90, "physics": 25, "chemistry": 75}

print(student.keys())    # dict_keys(['name', 'age', 'grade', 'city'])
print(student.values())  # dict_values(['Alice', 22, 'A', 'New York'])
print(student.items())   # dict_items([('name', 'Alice'), ('age', 22), ...])

# get()
print(student.get("maths"))

print(student.get("sst", 50))

# Membership Operators
print("maths" in student)

# update()
sem1_marks = {'maths': 78.5, 'eng': 71.0, 'phy': 86.5}
sem2_marks = {'chem': 81.5, 'bio': 90.5}

sem1_marks.update(sem2_marks)
print(sem1_marks)  # {'maths': 78.5, 'eng': 71.0, 'phy': 86.5, 'chem': 81.5, 'bio': 90.5}

# pop()
sem1_marks.pop("chem")
print(sem1_marks)

# clear()
