height = float(input("Enter height of the triangle:"))
base = float(input("Enter the base of the triangle "))

area = 1/2 * (base * height)

print(f"Area of the triangle is {area}")


# using three sides


import math

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

print(f"Area of the triangle is {round(area)}")