#create lists
my_list = [1, 2, 3, "Python", True, 3.14]
empty_list = []
number = list(range(5))
print(f"my_list : {my_list} & emply_list : {empty_list} & number : {number}")

# Access & modify
print(my_list[0])          # 1
print(my_list[-1])         # 3.14 (last element)
my_list[3] = "Java"        # Change element

# Slicing (same as strings)
print(my_list[1:4])        # [2, 3, 'Java']

