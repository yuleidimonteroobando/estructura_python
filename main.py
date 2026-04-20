# FLORERIA

# LISTA
flores = ["Rosas", "Tulipanes", "Girasoles", "Orquideas"]

print("Flor posición 2:", flores[2])

flores.append("Lirios")
print("Agregando flor:", flores)

flores.remove("Tulipanes")
print("Eliminando Tulipanes:", flores)

print("Cuántas veces está Rosas:", flores.count("Rosas"))

# DICCIONARIOS

flor1 = {
    "nombre": "Rosas",
    "precio": 5000,
    "disponible": True
}

flor2 = {
    "nombre": "Tulipanes",
    "precio": 7000,
    "disponible": False
}

flor3 = {
    "nombre": "Girasoles",
    "precio": 6000,
    "disponible": True
}

flor4 = {
    "nombre": "Orquideas",
    "precio": 10000,
    "disponible": True
}

floreria = [flor1, flor2, flor3, flor4]

# contar disponibles con FOR
cantidad = 0

for flor in floreria:
    if flor["disponible"] == True:
        cantidad += 1

print("Flores disponibles:", cantidad)

# modificar precios posiciones 1 y 3
floreria[1]["precio"] = 8000
floreria[3]["precio"] = 12000

# agregar nuevo campo color posiciones 0 y 2
floreria[0]["color"] = "Rojo"
floreria[2]["color"] = "Amarillo"

print(floreria)

# TUPLA

horario = ("8am", "12pm", "2pm", "6pm")

print(type(horario))
print("Último horario:", horario[-1])
print("Segundo horario:", horario[1])
print("Primeros dos:", horario[0:2])
# SET

accesorios = {"moño", "papel regalo", "tarjeta", "cinta", "moño"}

print(accesorios)

accesorios.add("globo")
print(accesorios)

accesorios.discard("globo")
print(accesorios)