# shallow copy and deep copy

l1 = [1,2, 3, [5, 6, 7], 'Python']

import copy

# shallow copy
l2 = copy.copy(l1)
# print(l2)   #[1, 2, 3, [5, 6, 7], 'Python']


l1[0] = 5
l1[3][0] = 50
print(f"l1 --> {l1}")  # only l1 will change  --> [100, 2, 3, [5, 6, 7], 'Python']
print(f"l2 --> {l2}")  # l2 will not change

# IF WE CHANGE IN THE MAIN LIST L1 SO L2 WILL ALSO CHANGE