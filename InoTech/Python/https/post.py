import requests

# POST with form data
data = {'username': 'john', 'password': 'secret'}
response = requests.post('https://httpbin.org/post', data=data)
print(response.json())

# POST with JSON data
json_data = {'name': 'John', 'age': 30}
response = requests.post('https://httpbin.org/post', json=json_data)
print(response.json())

# POST with files
files = {'file': open('example.txt', 'rb')}
response = requests.post('https://httpbin.org/post', files=files)