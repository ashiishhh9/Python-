class Car:
    def __init__(self, brand, model):
        # self.brand = brand  # It is directly accessible this time
        self.__brand = brand  # It is not directly accessible out of the class
        self.model = model


# Now if we want to access the brand we can access it from this function
    def get_brand(self):
        return self.__brand

    def display(self):
        return f"{self.__brand} {self.model}"


class ElectricCar(Car):
    def __init__(self, brand, model, batterySize):
        self.batterySize = batterySize
        super().__init__(brand, model)  # We use super() for accessing the element of the upper class


myTesla = ElectricCar('tesla', 'model s', "85kwh")

# print(myTesla.__brand)  # it will not run because it have not direct access now because it is private


print(myTesla.get_brand())  # It will run now

# If we want to access the private one __brand so we have to make a function for that to access it outside
# Basically it is encapsulation in which the __private member cannot accessible outsid the class but with the help of the functions
# We can access them outside


