my_set = {1, 2, 3, 3, 4, 4} #duplicates removed
print(my_set)

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))  # [1, 2, 3, 4, 5]
print(unique_numbers)

# Methods
my_set.add(5)          # Add element
print(my_set)
my_set.remove(2)       # Remove element (error if not exists)
print(my_set)
my_set.discard(10)     # Remove if exists (no error)
print(my_set)
popped = my_set.pop()  # Remove & return arbitrary element
print(my_set)

# Set Operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)   # Union: {1, 2, 3, 4, 5, 6}
print(A & B)   # Intersection: {3, 4}
print(A - B)   # Difference: {1, 2}
print(A ^ B)   # Symmetric difference: {1, 2, 5, 6}
print(2 in A)  # Membership test: Tru

student_math = {"snoopy", "dara", "nisa"}
studnt_english = {"reaksa", "dara", "snoopy"}
both_class = student_math & studnt_english
only_math = both_class - studnt_english
print(f"Math : {student_math}, English : {studnt_english}, Both : {both_class}, Only_math : {only_math}")