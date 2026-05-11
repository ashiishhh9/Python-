# # Filter and map function
# # Filter()
#
# # Filter the odd number
# list1 = [1,2, 3, 4, 5]
# odd = filter(lambda x : x % 2 != 0 , list1)
# print(list(odd))
#
# # Filter the even numbers
# list2 = [1,2, 3, 4, 5]  # Iterable(List, TUple..)
# even = lambda x : x % 2 == 0  # Function
# result = filter(even, list2)
# print(list(result))
#
# # Filter the positive and negative numbers
# list3 = [1,-2, 3, 0, -5]
# positive = lambda x : x > 0
# negative = lambda x : x < 0
# resultPos = filter(positive, list3)
# resultNeg = filter(negative, list3)
# print(list(resultPos))
# print(list(resultNeg))



seq = [5, 6, 7,8]
sq = lambda x : x ** 2
result = map(sq, seq)
print(list(result))