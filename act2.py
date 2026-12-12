import requests

respuesta = requests.get("https://punch-conservation-paris-fill.trycloudflare.com/actividad/ejercicio?documento=1040039537")

lista= respuesta.json()["datos"]
lista_nueva = []
suma=0
for num in lista:
    if num % 7 == 0 and num % 5 != 0:
        lista_nueva.append(num)
# print(datos)

respesta = requests.post(

"https://punch-conservation-paris-fill.trycloudflare.com/actividad/respuesta",

json={

"documento": "1040039537",

"respuesta": lista_nueva

}

)

resultado = respuesta.json()

print(resultado)