# Operations in Tuple

# Concatenation
student_det1 = (1001, "John")
student_det2 = (56, 67.8, "Marry")

# Repetition
#  +
student_det = student_det1 + student_det2
print(student_det)

# *
print (student_det1 * 2)  # (1001, 'John', 1001, 'John')

print("\n")
print("Membership")
# Membership
# in
print ("John" in student_det1)
print (56 in student_det1)

# not in
print ("John" not in student_det2)
print ("Marry" not in student_det2)

# Count()
print("\n")
print(student_det.count("John"))  # 1

# index(n)
print(student_det.index(56))


nums = (55, 10, 11 , 3, 0, -1)

# min
print(min(nums))  # -1

# max
print(max(nums))    # 55

# sum
print(sum(nums))    # 78








