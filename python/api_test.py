import requests
import time

url = "https://rickandmortyapi.com/api/character"

start = time.time()
response = requests.get(url)
end = time.time()

data = response.json()

#Imprimir el estado del codigo
print("Status code:", response.status_code)

#Imprimir el tiempo de respuesta de la Api
print("Tiempo de respuesta:", end - start)

#Solo se realiza validacion de los vivos y muertos, los unknown no se incluyen.
for character in data["results"]:
    if character["status"] in ["Alive", "Dead"]:
       print(character["name"], "-", character["status"])
    
    #Se realiaza validación de tipos de datos
    assert isinstance(character["name"], str)
    assert isinstance(character["status"], str)

    # Validación vivos/muertos
    assert character["status"] in ["Alive", "Dead", "unknown"]