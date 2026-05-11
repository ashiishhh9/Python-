# Nested List

l1 = [4, 4.5, "Python", True, None , [1, 2, 3], 10]

print(l1)

print(l1[-1])

print(l1[1 : 4])

print(l1[-2][0])  # 1
print(l1[5][2])   # 3

l2 = [[1,2],[3,4],[5,6, [0, 1]]]
print(l2)
print(l2[0][1])  # 2
print(l2[2])   # [5, 6, [0, 1]]
print(l2[2][1])  # 6
print(l2[2][2][0]) # 0