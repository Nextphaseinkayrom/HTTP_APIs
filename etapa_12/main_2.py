import requests


url = 'https://httpbin.org/bearer'

token_valido = "abc123"

token_recebido = input("A/s: ")
if token_recebido == token_valido:
 headers = {"Authorization": f"Bearer {token_valido}" }
 response = requests.get(
    url,
    headers=headers)   
 print(response.status_code)
 print(response.json())  
    
else:
     print("Senha incorreta")




#Aqui são Headers enviado pelo servidor, onde o meu Python envia as informações
#print(f"""---- Headers Enviado ----\n{response.request.headers["Connection"]}""")
#Aqui são os Headers recebidos pelo Servidor onde o meu Python recebe
#print(f""" ---- Headers Recebidos ----\n{response.headers}""")



#Todos esses são metodos que irei usar e aprimorar 