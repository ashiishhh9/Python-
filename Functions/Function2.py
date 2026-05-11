# Function with return values
def sum(x, y):
    return x + y
print(sum(10, 20))

def sum(x, y):
    result = x + y
    return result
print(sum(10, 20))


# Return values with multiple values
def arithmetic(x, y):
    addition = x + y
    subtraction = x - y
    multiplication = x * y
    division = x / y

    return addition, subtraction, multiplication, division

res1, res2, res3, res4 = arithmetic(100, 200)
print(res1, res2, res3, res4)
