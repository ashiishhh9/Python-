# Creating the functions \
# User defined Functons

# Defining a function
def greet():
    print("Hello World")
    print("I am learning Python for the datascience")
# calling a function
greet()


# Function with parameters
def greeting(name):
    print("Hello " + name)
greeting("Ashish")

# Even Odd
def even_odd(number):
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")


print(even_odd(5))
print(even_odd(10))
print(even_odd(54))


