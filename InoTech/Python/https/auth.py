import requests

# Custom headers
headers = {
    'User-Agent': 'MyApp/1.0',
    'Authorization': 'Bearer YOUR_TOKEN',
    'Content-Type': 'application/json'
}
response = requests.get('https://api.github.com/user', headers=headers)

# Basic Authentication
response = requests.get(
    'https://api.github.com/user',
    auth=('username', 'password')
)

# OAuth 2.0 Bearer Token
headers = {'Authorization': 'Bearer YOUR_ACCESS_TOKEN'}
response = requests.get('https://api.github.com/user', headers=headers)