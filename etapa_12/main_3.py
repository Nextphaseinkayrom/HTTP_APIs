import requests

url = 'https://dummyjson.com'

dados = {
    "nome": "Kayrom", "Idade": 20}

response = requests.post(url, params=dados)

print(response.status_code)
print(response.headers["status"])

