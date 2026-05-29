import json

# Complex JSON example
complex_json = '''
{
    "users": [
        {
            "id": 1,
            "name": "John",
            "email": "john@example.com",
            "preferences": {
                "theme": "dark",
                "notifications": true
            }
        },
        {
            "id": 2,
            "name": "Jane",
            "email": "jane@example.com"
        }
    ],
    "metadata": {
        "count": 2,
        "timestamp": "2024-01-01"
    }
}
'''

# Parse and access nested data
data = json.loads(complex_json)

# Access nested values
first_user_name = data["users"][0]["name"]
theme_preference = data["users"][0]["preferences"]["theme"]
user_count = data["metadata"]["count"]

print(f"First user: {first_user_name}")
print(f"Theme: {theme_preference}")
print(f"Total users: {user_count}")