import requests

url = "https://jsonplaceholder.typicode.com/posts"

uid = int(input("UserId: "))
id = int(input("Id"))

params = {
    "userId": uid,
    "id":  id
    }


response = requests.get(
    url, params=params
             )

if response.status_code == 200:
    print("Deu certo com o pedido")
    print(response.status_code)
    print(response.json())
elif response.status_code == 404:
    print("N/s")
else:
    print(f'Error: {response.status_code}')
    print("Ops")


    #Este codigo novamente, usa Query Params e um pouco de tratamentos de erros