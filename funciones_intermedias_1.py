matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]
ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}
coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# Cambios
matriz[1][0] = 6
cantantes[0]["nombre"] = "Enrique Martin Morales"
ciudades["México"][2] = "Monterrey"
coordenadas[0]["latitud"] = 9.9355431

print("Matriz:", matriz)
print("Cantantes:", cantantes)
print("Ciudades:", ciudades)
print("Coordenadas:", coordenadas)
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

def iterarDiccionario(lista):
    for diccionario in lista:
        linea = ""
        for llave, valor in diccionario.items():
            linea += llave + " - " + valor + ", "
        print(linea[:-2])

print("\n--- iterarDiccionario ---")
iterarDiccionario(cantantes)
def iterarDiccionario2(llave, lista):
    for diccionario in lista:
        print(diccionario[llave])

print("\n--- iterarDiccionario2 por nombre ---")
iterarDiccionario2("nombre", cantantes)

print("\n--- iterarDiccionario2 por pais ---")
iterarDiccionario2("pais", cantantes)
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def imprimirInformacion(diccionario):
    for llave, valores in diccionario.items():
        print(str(len(valores)) + " " + llave.upper())
        for item in valores:
            print(item)
        print()

print("--- imprimirInformacion ---")
imprimirInformacion(costa_rica)