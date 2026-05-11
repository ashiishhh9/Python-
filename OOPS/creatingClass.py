# Creating a class
# Basics of classes and object

class Car:
    def __init__(self):
        self.brand = "Toyota"
        self.model = "Fortuner"

my_car = Car()
print(my_car.brand)
print(my_car.model)




class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

my_car = Car()
print(my_car.brand)
print(my_car.model)

# Second Object
my_new_car = Car("Tata", "Safari")
print(my_new_car.brand)
print(my_new_car.model)



# Adding Functionalities
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        return f"{self.brand} {self.model}"

my_car = Car("Tata", "Safari")
print(my_car.brand)
print(my_car.model)
# Using the function
print(my_car.display())


