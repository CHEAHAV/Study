my_tuple = (1, 2, 3, "Python")
single_element = (5,)
parent = 1, 2, 3

print(my_tuple)
print(my_tuple[1:3])
print(single_element)
print(parent)

def get_stasts(numbers): 
    return min(numbers), max(numbers), sum(numbers)/len(numbers)
min_val, max_val, avg = get_stasts([1, 2, 3, 4, 5])
print(f"Min : {min_val}, Max : {max_val}, avg : {avg}")

# Multiple ways to create tuples
t1 = (1, 2, 3)           # Parentheses (most common)
t2 = 1, 2, 3             # Without parentheses (tuple packing)
t3 = tuple([1, 2, 3])    # From a list
t4 = ()                  # Empty tuple
t5 = (42,)               # Single-element tuple (comma required!)

print(f"t1 : {t1}, t2 : {t2}, t3 : {t3}, t4 : {t4}, t5 : {t5}")