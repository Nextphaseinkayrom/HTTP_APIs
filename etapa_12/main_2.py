import requests

url = "https://httpbin.org/headers"

headers = {
    "Authorization": "Bearer abc123",
     "User-Agent": "meu_estudo",
     "Accept": "Application/json",
     }

response = requests.get(url, headers=headers, timeout=10)

print(response.json())