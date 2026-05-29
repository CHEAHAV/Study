#Handling Responses

import requests

response = requests.get('https://api.github.com')

# Check status code
if response.status_code == 200:
    print("Success!")
elif response.status_code == 404:
    print("Not Found!")

# Raise exception for bad status codes
response.raise_for_status()

# Access response content in different formats
print(response.text)        # String content
print(response.content)     # Bytes content
print(response.json())      # Parse JSON (raises error if not JSON)

# Response headers
print(response.headers)
print(response.headers['Content-Type'])

# Response URL (after redirects)
print(response.url)

# Response encoding
print(response.encoding)
response.encoding = 'utf-8'  # Set encoding