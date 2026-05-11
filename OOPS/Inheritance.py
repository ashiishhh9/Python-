class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        return f"{self.brand} {self.model}"

class ElectricCar(Car):
    def __init__(self, brand, model, batterySize) :
        self.batterySize = batterySize
        super().__init__(brand, model)  # We use super() for accessing the element of the upper class

myTesla = ElectricCar('tesla', 'model s', "85kwh")

print(myTesla.brand)  # It have access of the main class
print(myTesla.model)
print(myTesla.batterySize)

  
# Let's check fo the display() function
print(myTesla.display())  # Yes it hav the access

my_car = Car("tesla", "model s")
print(my_car.brand)
print(my_car.model)

print(my_car.display())


