import requests

respuesta = requests.get("https://punch-conservation-paris-fill.trycloudflare.com/actividad/ejercicio?documento=1040039537")

lista= respuesta.json()["datos"]
vocales = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
suma=0
for palabra in lista:
    for letra in palabra:
        if letra in vocales:
            vocales[letra]=vocales[letra]+1
# print(datos)

respesta = requests.post(

"https://punch-conservation-paris-fill.trycloudflare.com/actividad/respuesta",

json={

"documento": "1040039537",

"respuesta": vocales

}

)

resultado = respuesta.json()

print(resultado)