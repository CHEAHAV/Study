import json

# Read JSON from file
with open('data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    print(data)

# Write JSON to file
data_to_save = {"key": "value", "numbers": [1, 2, 3]}
with open('output.json', 'w', encoding='utf-8') as file:
    json.dump(data_to_save, file, indent=4)  # indent for pretty printing