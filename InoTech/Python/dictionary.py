# key-values

person = {
    "name" : "Alice",
    "age" : 20,
    "city" : "phnom penh"
}

#access
print(person["name"])
print(person.get("name"))
print(person.get("age"))
print(person["age"])

# Add/Modify
person["email"] = "alice@email.com"  # Add new key
person["age"] = 26                   # Modify existing
print(person)

# Methods
keys = person.keys()      # dict_keys(['name', 'age', 'city', 'email'])
values = person.values()  # dict_values(['Alice', 26, 'New York', 'alice@email.com'])
items = person.items()    # dict_items([('name', 'Alice'), ('age', 26), ...])

# Remove
email = person.pop("email")       # Remove key & return value
person.popitem()                   # Remove & return last item (Python 3.7+)
del person["city"]                # Delete key
person.clear()                    # Empty dictionary

keys = ["a", "b", "c"]
values = [1, 2, 3]
mydict = {k : v for k, v in zip(keys, values)}
print(mydict)

# With condition
squares = {x: x**2 for x in range(5) if x % 2 == 0}  # {0: 0, 2: 4, 4: 16}
print(squares)