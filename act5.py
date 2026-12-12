import requests

respuesta = requests.get("https://punch-conservation-paris-fill.trycloudflare.com/actividad/ejercicio?documento=1040039537")

lista= respuesta.json()["datos"]
racha = [lista[0]]
racha_mayor = [lista[0]]
for i in range(1, len(lista)):
    if lista[i] > lista[i-1]:
        racha.append(lista[i])
    else:

        racha = [lista[i]]

    if len(racha) > len(racha_mayor):
                    racha_mayor = racha.copy()
# print(datos)

respuesta = requests.post(

"https://punch-conservation-paris-fill.trycloudflare.com/actividad/respuesta",

json={

"documento": "1040039537",

"respuesta": racha_mayor

}

)

resultado = respuesta.json()

print(resultado)