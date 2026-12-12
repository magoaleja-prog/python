import requests

respuesta = requests.get("https://punch-conservation-paris-fill.trycloudflare.com/actividad/ejercicio?documento=1040039537")

lista= respuesta.json()["datos"]

suma=0
for num in lista:
    if num % 2 == 0:
        suma=suma + num
# print(datos)

respesta = requests.post(

"https://punch-conservation-paris-fill.trycloudflare.com/actividad/respuesta",

json={

"documento": "1040039537",

"respuesta": suma

}

)

resultado = respesta.json()

print(resultado)