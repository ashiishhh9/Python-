# Types of arguments

# Positional Arguments
def add (a, b):
    return a + b

result = add(10, 20)
print(result)


# Default Arguments
def sub (a, b = 20):
    result = a - b
    return result

val = sub(40, 30)
print(val)

print(sub(40))

# Key word Argument
def mul(a, b = 10, c = 30):
    result = a * b + c
    return result

print(mul(40, 30))
print(mul(40, c = 1))  # We have changed the value for c in this case



def mul(a, b = 10, c = 30):
    return a * b + c

result = mul(40, 30)
print(result)

resutl = mul(40, b = 0)
print(resutl)


# Variable length positional arguments
def add(*args):
    print(args)
add(2, 3, 4, 56, 6)


def add(*args):
    return sum(args)
result = add(2, 3, 4, 56, 6)
print(result)


def student_details(sid, sname, *marks):
    percentage = sum(marks) / len(marks)
    print(f"{sname} with id {sid} secured {percentage}%")

student_details(101, "Ashish",87, 45, 6, 7, 8 )

