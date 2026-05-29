fruits = ["apple", "banana", "grape"]
print(fruits)

#Add elements
fruits.append("cherry")
print(fruits)

fruits.insert(1, "Mango")
print(fruits)

fruits.extend(["orange", "papaya"])  # Extend with another list
print(fruits)

# Other operations
fruits.sort()                   # Sort alphabetically
fruits.reverse()                # Reverse order
fruits_copy = fruits.copy()     # Shallow copy
print(fruits.index("apple"))   # Find position
print(fruits.count("apple"))    # Count occurrences
print("apple" in fruits)
print("apple" not in fruits)
fruits.clear()                  # Empty the list
