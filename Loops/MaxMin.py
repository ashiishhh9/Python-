score = [1, 2, 3, 4, 5, 5, 6, 7, 99, 1008]

max = score[0]
min = score[0]

# Maximum of the array
for i in score:
    if i > max:
        max = i
print(f"Highest is : {max}")
# print(max(score))

# Minimum of the array
for i in score:
    if i < min:
        min = i
print(f"Highest is : {min}")
# print(min(score))