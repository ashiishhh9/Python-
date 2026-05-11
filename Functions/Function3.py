# In Python we can pass a functon as a argument of another function

def add(num):
    return num + 1

def square(num):
    return num ** 2

num = int(input("Enter a number: "))
res = square(add(num))

print("Outpt is ", res)