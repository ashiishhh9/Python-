my_list = [1, 2, 3, 5, 6, 7, 8, 9]
print(len(my_list))

# Slicing in the list
print(my_list[0 : 6 : 2])   # 1, 3, 6
print(my_list[1 : 7 : 3])   # 2, 6

# Concatination and Repetition of the list

l1 = [1, 2, 3]
l2 = [4, 5]

print("Concatinated List : ")
print(l1 + l2)

print("Repeated List : ")
print(l2 * 3)

# Methods in List
# append()
fruits = ["apple", "banana", "cherry"]
fruits.append("Orange")
print(fruits)   # ['apple', 'banana', 'cherry', 'Orange']

# insert() -> Whenever you want to insert the value at any position
fruits.insert(1, "Pineapple")
print(fruits)  # ['apple', 'Pineapple', 'banana', 'cherry', 'Orange']

# remove()  -> Removes specific element which we want to delete and if there are multiple values of the same name first occuring element will be deleted
fruits.remove("Pineapple")
print(fruits)  # ['apple', 'banana', 'cherry', 'Orange']

# extend()  --> Extends list and we can add multiple values
fruits.extend(["Strawberry", "Kiwi"])
print(fruits)  # ['apple', 'banana', 'cherry', 'Orange', 'Strawberry', 'Kiwi']

# pop()   --> Last element will deleted & we can delete it by index also like pop(index)
fruits.pop()
print(fruits)  # ['apple', 'banana', 'cherry', 'Orange', 'Strawberry']

# reverse() --> Reverse the list
fruits.reverse()
print(fruits)  # ['Strawberry', 'Orange', 'cherry', 'banana', 'apple']

#sort()  --> Arranges to  the ascending order
nums = [1, 0, 3, 99, 2, 88]
nums.sort()
print(nums)  # [0, 1, 2, 3, 88, 99]

nums.sort(reverse=True)  # will sort in descending order
print(nums)   # [99, 88, 3, 2, 1, 0]

# count()  --> Used to count how many times it is there in list
numbs = [0, 1, 2, 2, 3, 3, 0, 3, 4, 5]
print(f"The list of number is {numbs}")
item_to_count = int(input("Enter item to count: "))
c = numbs.count(item_to_count)
print(f"The count of {item_to_count} is {c}")


# Membership functions
# in, not in
language = ["Python", "Java", "C++"]
print("Python" in language)   # True
print("JavaScript" in language)  # False
print("JavaScript" not in language) # True