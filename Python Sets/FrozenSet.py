# Creating frozenset

# fs1 = frozenset([1, 2, 3])
# print(fs1)
# print(type(fs1))

fs1 = frozenset([1, 2, 3, 4, 5, 6, 7])
fs2 = frozenset([2, 3, 12, 5, 7, 89, 9])

union1 = fs1.union(fs2)
intersectt1 = fs1.intersection(fs2)
difference1 = fs1.difference(fs2)
print(f"Union is :  {union1}")
print(f"Intersection is :  {intersectt1}")
print(f"Difference is {difference1}")

