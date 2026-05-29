import json

# Write JSON data
data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
with open('data.json', 'w') as file:
    json.dump(data, file, indent=4)

# Read JSON data
with open('data.json', 'r') as file:
    loaded_data = json.load(file)
    print(loaded_data)