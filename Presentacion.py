from datetime import date

#Das tu nombre y fecha de nacimiento y el programa calcula cuantos años tienes.

def calcular_edad(dia, mes, anio):
    hoy = date.today()
    edad = hoy.year - anio

    if(hoy.month, hoy.day) < (mes, dia):
        edad -= 1

    return edad



nombre = ""
diaNacimiento = 0
mesNacimiento = 0
anioNacimiento = 0
edadFinal = 0

print("Indica tu nombre: ")
nombre = input()

print("Indica tu dia de nacimiento: ")
diaNacimiento = int(input())

print("Indica tu mes de nacimiento: ")
mesNacimiento = int(input())

print("Indica tu año de nacimiento: ")
anioNacimiento = int(input())

edadFinal = calcular_edad(diaNacimiento, mesNacimiento, anioNacimiento)

print(f"Hola {nombre}! Como van tus {edadFinal} años?")