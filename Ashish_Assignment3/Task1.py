# Using Recursion
n = int(input("Enter a number: "))
def fact(n):
    if (n == 0):   # Base case
        return 1
    else:
        factorial = n * fact(n-1)
        return factorial
print(f"Factorial of {n} is: {fact(n)}")


# Using Function
num = int(input("Enter a number: "))
def fact(num):
    factor = 1  # It is 1 because if we do multiply and here is 0 whole factorial of the number will be 0

    while num > 1:
        factor *= num
        num -= 1
    return factor

print(f"Factorial of {num} is: {fact(num)}")