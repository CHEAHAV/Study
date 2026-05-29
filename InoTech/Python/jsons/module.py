import json

# Example json string
json_string = '{"name" : "Snoopy", "age" : 21, "city" : "Phnom Penh"}'

# Pare json string to python dictionary
data = json.loads(json_string)
print(data["name"])
print(data["age"])

# Convert Python dictionary to JSON
python_dict = {"name" : "Snoopy", "age" : 21, "city" : "Phnom Penh"}
json_output = json.dumps(python_dict)
print(json_output)

