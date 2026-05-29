# 1 basic return
def  add(a, b):
    return a + b
result = add(5,3)
print(result)

# 2 Returning defferent type
def process_data(data):
    if not data:
        return None
    if isinstance(data, list):
        return sum(data)
    if isinstance(data, str):
        return data.upper()
    
    return data
print(process_data([]))
print(process_data([1, 2, 3, 4, 5]))
print(process_data("Hello world"))

# 3 early return
def categorize_age(age):
    if age < 0 :
        return "Invalid age"
    if age < 13 :
        return "Child"
    if age < 20 :
        return "Teenager"
    if age < 65 :
        return "Adult"
    return "Sinor"
print(categorize_age(-5))
print(categorize_age(19))
print(categorize_age(77))

# 4 return collection
def create_stats(numbers):
    if not numbers:
        return {}
    
    stats = {
        'sum' : sum(numbers),
        'average' : sum(numbers) / len(numbers),
        'min' : min(numbers),
        'max' : max(numbers),
        'count' : len(numbers)
    }
    return stats
data = [10, 20, 30, 40, 50]
stats = create_stats(data)
print(stats['average'])
print(stats['count'])

# 5 return function closures
def multiple(factor):
    def multiply(x):
        return x * factor
    return multiply
double = multiple(2)
tripble = multiple(3)
print(double(5))
print(tripble(5))

# 6 return in try-Except-Finally Blocks
def divide_with_fanally(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Can not divide by zero"
    finally:
        print("Division operation completed")
print(divide_with_fanally(10, 2))
print(divide_with_fanally(10, 0))

# 7 conditional return with expression

    # one-liner return
def in_even(n):
    return n % 2 == 0
def get_status(score):
    return "Pass" if score >= 50 else "Fail"
print(in_even(4))
print(get_status(75))

    # multiple conditon in one line
def category(value):
    return("Nagative" if value < 0 else
           "Zoro" if value == 0 else
           "Positive")
print(category(5))
print(category(0))
print(category(-5))

# return complex object
def create_person(name, age, **kwargs):
    person = {
        'name': name,
        'age': age,
        'metadata': kwargs
    }
    return person

user = create_person("Alice", 30, city="NYC", occupation="Engineer")
print(user['metadata']['city'])  # "NYC"


