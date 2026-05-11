# # Printing Number from 1 to 10
# for i in range(1, 11):
#     print(i)
#
# # Reverse Order
# for i in range(10, 0, -1):
#     print(i)
#
# # Even Numbers 1 to 20
# for i in range(2, 21):
#     if i % 2 == 0:
#         print(i)
#
# for i in range(0, 21, 2):
#     print(i)


# Odd numbers 1 to 20
# for i in range(1, 20 ):
#     if i % 2 != 0:
#         print(i)

# for i in range(1, 20, 3):
#     # if i % 2 != 0:
#         print(i)


# Sum of numbers from 1 to n
# n = int(input("Enter a number: "))
# sum = 0
# for i in range (0, n):
#     sum += i
# print(sum)
#
# # Multiplication Table of the number
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{n} x {i} = {n*i}")


# Count how many numbers are divisible by 3 between 1 - 50
count = 0
for i in range(1, 51):
    if i % 3 == 0:
        count += 1

print(count)

# Each character of string using loop
str1 = "AshishPant"
for char in str1:
    print(char)


# Factorial of the number
num = int(input("Enter a number: "))

fact = 1
# while num > 0:
#     fact *= num
#     num -= 1
# print(fact)
factorial = 1
for i in range(1, num+1):
    factorial = factorial * i
print(factorial)

# Count digits in the number
num = int(input("Enter a number: "))
count = 0
for digit in str(num):
    count += 1

print(count)

count = 0
while num > 0:
    num = num // 10
    count += 1

print(count)