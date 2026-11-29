import requests


url = f'https://jsonplaceholder.typicode.com/users/1'
headers = {
    "Authorization": "Bearer meu_token"
}

response = requests.get(
    url,
    headers=headers
)

print(response.status_code)

print(f"\n---- Headers Enviado ----\n{response.request.headers}")

print(f"\n---- Headers Recebidos ----\n{response.headers}")
#Accept	Indica os formatos aceitos
print(f"\n---- Headers Aceitos ----\n {response.request.headers["Accept"]}")



#Todos esses são metodos que irei usar e aprimorar 