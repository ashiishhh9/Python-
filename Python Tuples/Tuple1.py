t1 = ("Python", 10, 1.5, True, [1, 2, 4], (10, 20))
print(t1)

# Accessing the items of the tuple
print(t1[0])    # Python
print(t1[-1])   # (10, 20)

print("\n")

print("Converting List to Tuple")
# Converting list to Tuple
l1 = [1, 2, 3]
print(l1)
print(type(l1))
t2 = tuple(l1)
print(t2)
print(type(t2))

print("\n")

print("Converting Tuple to List")
# Converting Tuple to List
tuple1 = (1, 2, 3)
print(tuple1)          # (1, 2, 3)
print(type(tuple1))    # Tuple

list1 = list(tuple1)   # Converting
print(list1)
print(type(list1))