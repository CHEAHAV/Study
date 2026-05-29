# Timeouts and Error Handling
import requests
from requests.exceptions import Timeout, HTTPError, RequestException

try:
    # Set timeout (connect timeout, read timeout)
    response = requests.get('https://api.github.com', timeout=(3.05, 27))
    
    # Raise exception for 4xx/5xx responses
    response.raise_for_status()
    
except Timeout:
    print("The request timed out")
except HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")
except RequestException as req_err:
    print(f"Request error occurred: {req_err}")
except Exception as err:
    print(f"Other error occurred: {err}")