import json

json_string = '{"name": "John", "age": 30}'

try:
    data = json.loads(json_string)
    print("Parsed successfully:", data)
except json.JSONDecodeError as e:
    print(f"Invalid JSON: {e}")
    print(f"Error at line {e.lineno}, column {e.colno}")
except KeyError as e:
    print(f"Missing key: {e}")