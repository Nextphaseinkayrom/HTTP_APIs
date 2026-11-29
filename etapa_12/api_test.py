import requests


link = f"https://api.restful-api.dev/objects"

#Create
"""def func_1(link):
 nome = input("N: ")
 cor_de_pele = input("P: ")
 dados = { 
    "name": nome,
                "data": cor_de_pele}
 response = requests.post(link, json=dados)
 print(response.status_code)
 print(response.json())
 d = response.json()
 novo_id = d["id"]
 print(novo_id)"""

#Update
id_loc = input("Digite o id de quem deseja modificar")
response = requests.get(f"{link}/{id_loc}")
print(response.status_code)
print(response.json())
m  = input("Digite o novo nome")
response_2  = requests.patch(f"{link}/{id_loc}", json={"name": m}, timeout=3)
print(response_2.status_code)
print(response_2.json())



print("Mostrando todos os produtos disponiveis no momento")

#Utilizei uma Api de teste real nesse exercicio
