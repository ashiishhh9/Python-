# For Loop with List

l = ["Mike", 12, 34.5]
for i in l:
    print (i)

# Strings
s = "Hello World"
for i in s:
    print (i)

# Tuples
t = ("apple", "banana", "cherry")
for fruit in t:
    print(fruit)

# Dictionary
employee = {'empid': 1001, 'name' : "Ashish", "Course" : "MCA"}

# For Printing keys only
for i in employee:
    print (i)

# For Printing values only
for i in employee:
    print(employee[i])

# For Printing the both values
for i in employee:
    print (i, employee[i])

for i in employee.items():
    print (i[0], i[1])