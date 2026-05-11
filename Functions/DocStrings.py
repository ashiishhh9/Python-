# Docstrings
def greet():
    """
    This is the docstring and it is used to describe
    the function internally what it will do, and if we want to print the
    docstring we have to call the help function
    :return: None
    """
print(help(greet))



# Docstring for divide
def divide(num1, num2):
    """
    :param num1: Numerator which will be divided
    :param num2:  Denominator from which we will divide
    :return: result
    """
    if num1 == 0:
        return "Cannot divide by zero"
    else:
        result = num1 / num2
        return result

print(divide(10, 2))