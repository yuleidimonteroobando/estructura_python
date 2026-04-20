lISTA
Se usa una lista para guardar varias flores
flores = ["Rosas", "Tulipanes", "Girasoles", "Orquideas"]

Muestra la flor en la posición 2
print("Flor posición 2:", flores[2])
Agrega una nueva flor al final
flores.append("Lirios")
print("Agregando flor:", flores)
Elimina Tulipanes de la lista
flores.remove("Tulipanes")
print("Eliminando Tulipanes:", flores)
Cuenta cuántas veces aparece Rosas
print("Cuántas veces está Rosas:", flores.count("Rosas"))

DICCIONARIOS
Cada diccionario guarda datos de una flor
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
Lista que guarda todos los diccionarios
floreria = [flor1, flor2, flor3, flor4]

variable para contar flores disponibles
cantidad = 0
 Recorre cada flor de la lista
for flor in floreria:

    Si la flor está disponible suma 1
    if flor["disponible"] == True:
        cantidad += 1
print("Flores disponibles:", cantidad)
Modifica precios posiciones 1 y 3
floreria[1]["precio"] = 8000
floreria[3]["precio"] = 12000
Agrega nuevo campo color posiciones 0 y 2
floreria[0]["color"] = "Rojo"
floreria[2]["color"] = "Amarillo"
print(floreria)
TUPLA
Guarda horarios de atencion
horario = ("8am", "12pm", "2pm", "6pm")
Muestra tipo de dato
print(type(horario))
#Último horario
print("Último horario:", horario[-1])
Segundo horario
print("Segundo horario:", horario[1])
Primeros dos horarios
print("Primeros dos:", horario[0:2])
SET
No guarda repetidos
accesorios = {"moño", "papel regalo", "tarjeta", "cinta", "moño"}
print(accesorios)
Agrega globo
accesorios.add("globo")
print(accesorios)
Elimina globo
accesorios.discard("globo")
print(accesorios)