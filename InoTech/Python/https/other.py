import requests

# PUT request
response = requests.put('https://httpbin.org/put', data={'key': 'value'})

# DELETE request
response = requests.delete('https://httpbin.org/delete')

# PATCH request
response = requests.patch('https://httpbin.org/patch', data={'update': 'data'})

# HEAD request (headers only)
response = requests.head('https://httpbin.org/get')
print(response.headers)