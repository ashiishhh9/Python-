# # String
# text = "Ashish"
# for i in text:
#     print(i)
# print("End of the string Loop")\
#
# print("Beginning of the List LOOP")
#
# # List
# nums = [1, "Mike", 6.55, True]
# for n in nums:
#     print(n)
# print("End of the List LOOP")
#
# print("Beginning of the Tuple LOOP")
# # Tuple
# t = (10, 20, 30)
# for value in t:
#     print(value)
# print("End of the Tuple LOOP")

# print("Beginning of the Dictionary LOOP")
# # DIctionary
# employee = {'empid': 100, 'name': 'Ashish', 'salary': 200}
# print(employee)
# for key in employee:
#     print(key)
# for value in employee:
#     print(employee[value])
# for both in employee:
#     print(key, employee[both])
#
# for i in employee.items():
#     print(i)   # It will give in the form of the tuple

# If we want keys
d = {"a": 1, "b": 2, "c": 3}

for key in d.items():
    print(key[0])  # keys

for i in d.items():
    print(i[0])
for i in d.items():
    print(i[1])
for i in d.items():
    print(i[0], i[1])
