# Processing Items Manually
data = [1, 2, 3, 4, 5]
iterator = iter(data)
first = next(iterator)
print(f"First data is {first}")

for item in iterator:
    print(f"Proccesing is : {item}")
    
# getting first matching item
numbers = [1, 3, 5, 8, 9, 11]
iterator = iter(numbers)

try:
    first_even = next(x for x in iterator if x % 2 == 0)
    print(f"First even is : {first_even}")
except StopIteration:
    print("No even numbers found")

numbers2 = [1, 3, 5, 7, 9]
first_even = next((x for x in numbers2 if x % 2 == 9), None)
print(f"First even or None : {first_even}")