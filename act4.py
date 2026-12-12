import requests

respuesta = requests.get("https://punch-conservation-paris-fill.trycloudflare.com/actividad/ejercicio?documento=1040039537")

lista= respuesta.json()["datos"]
posiciones= []
suma=0
for posicion, palabra in enumerate(lista):
    if palabra==palabra[::-1]:
        posiciones.append(posicion)
# print(datos)

respuesta = requests.post(

"https://punch-conservation-paris-fill.trycloudflare.com/actividad/respuesta",

json={

"documento": "1040039537",

"respuesta": posiciones

}

)

resultado = respuesta.json()

print(resultado)