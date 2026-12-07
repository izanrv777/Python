import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
    
compra = []
i = 0

while True:
    opcion = 0

    print("----LISTA DE LA COMPRA----")
    print("1. Añadir")
    print("2. Mostrar")
    print("3. Borrar")
    print("4. Salir")
    opcion = int(input("Porfavor, eliga una opcion: "))

    clear()
    if opcion == 1: 
        producto = input("Que producto quieres añadir? ")
        compra.append(producto)
    if opcion == 2:
        for i in range(len(compra)):
            print(f"{i + 1}- {compra[i]}")
    if opcion == 3:

        for i in range(len(compra)):
            print(f"{i + 1}- {compra[i]}")
        print("-----------------------------")
        producto = input("Que producto quieres borrar? ")
    if opcion == 4:
        break
    print("")
    input("Selecciona ENTER para volver al MENU")
    clear()

