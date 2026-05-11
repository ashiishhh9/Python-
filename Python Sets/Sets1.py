# Creating sets and printing sets
my_set = {1, 2, 3, 4}
print(my_set)
print(len(my_set))

subject1 = {"English", "Maths", "History", "CS", "Physics"}
subject2 = {"English", "Maths", "Biology", "Chemistry", "Physics"}

# INTERSECTION
common_subjects = subject1 & subject2
common_subjects1 = subject1.intersection(subject2)
print(common_subjects)



# UNION
all_subjects = subject1 | subject2
all_subjects1 = subject1.union(subject2)
print(all_subjects)
print(all_subjects1)


# # DIFFERENCE
days = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}
weekends = {"Saturday", "Sunday"}

weekdays = days - weekends
weekdays1 = days.difference(weekends)
print(weekdays)
print(weekdays1)

