name = 'Ashish'
name1 = "Ankur"
name2 = '''AshishPant'''

print (name)
print (name1)
print (name2)


# Indexing
print (name1[3])
print (name1[-1])
print (name1[-5])


# Slicing
s = "Hello World"
print (s[0 : 6 : 2])
print (s[2 : 7 : 1])
print (s[0 : 8 : 3])

s2 = "Ashish"
s2_Slice = s2[2 : -1]
print(s2_Slice)


# f-Strings in Python
name = input("Enter your name ; ")
age = int(input("Enter your age : "))

print(f"Your name is {name} and your age is {age}")

