# 1 basic def
def person():
    print("My name's Snoopy")
person()

# 2 def with paramater
def person(name, age):
    print(f"Hello my name's {name}, I'm {age} years old.")

person("Snoopy",21)

# 3 def with return value
def add(a, b):
    return a + b
result = add(5,2)

print(f"The result of sum is : {result}")

# 4 def with default 
def person(name= "Snoopy", greeting = "Hello"):
    print(f"{greeting}, {name}")
    
person("Bob")
person(greeting="Hi")

# 5 def with multiple return value
def get_min_max(number):
    return min(number), max(number)
min, max = get_min_max([1,2, 3, 4, 5, 6,7,8,9])
print(f"The min of number is : {min}")
print(f"The max of number is : {max}")

# 6 def with *args (variable argument)
def sum_all(*args):
    return sum(args)
print(f"The sum of number 1 : {sum_all(1, 2, 3)}")
print(f"The sum of number 2 : {sum_all(1, 2, 3, 4, 5)}")

# 7 def with kwargs (keywords argument)
def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
info(name = "Snoopy", age = 21, city = "Phnom Penh", country = "Cambodia")

# 8 def type hints
def multiple(x : float, y : float) -> float:
    return x * y
result = multiple(5.5, 5.6)
print(f"{result:.2f}")

# 9 lambda vs Def function

    #using def
def square(x):
    return x ** 2

    # using lambda 
square_lambda = lambda x: x ** 2

    # The same result
print(square(5))
print(square_lambda(5))

# 10 Nested Functions
def outer_function(x):
    def inner_function(y):
        return y * 2
    return inner_function(x) + 5
print(f"The result is : {outer_function(10)}")

# 11 Generator Function (yield)
def count_up_to(max):
    count = 1
    while count <= max:
        yield count
        count += 1
for numbers in count_up_to(5):
    print(numbers)
    
# Example list of function
def calculate_statistics(numbers: list[float]) -> dict:

    if not numbers:
        return {}
    
    stats = {
        'min': min(numbers),
        'max': max(numbers),
        'mean': sum(numbers) / len(numbers),
        'sum': sum(numbers)
    }
    
    return stats

# Usage
data = [10, 20, 30, 40, 50]
result = calculate_statistics(data)
print(result)