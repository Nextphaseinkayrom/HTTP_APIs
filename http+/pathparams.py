import requests


url = "https://jsonplaceholder.typicode.com"

pg = int(input("Quem você deseja buscar \n 1 / Body\n 2 / Tittle\n 3 / UserId\n A/s: "))

if pg == 3: 
    pg = "id"


    id = input("DIgite um id")
    response = requests.get(f"{url}/comments?{pg}={id}")
    
    if response.status_code == 200:
        print(response.status_code)
        print("Pesquisa feita aqui estão informações")
        
        print(response.json())
    else:
        print(response.status_code)
        print("Ops")












#Neste exercicio usarei novamente http com Path Params desta vez

