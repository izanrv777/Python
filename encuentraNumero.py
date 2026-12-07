import random

def comprovar(numOriginal, numUsuario):
    resultado = int
    if(numOriginal > numUsuario):
        resultado = 1
    elif(numOriginal < numUsuario):
        resultado = -1
    else:
        resultado = 0

    return resultado

numeroAleatorio = random.randint(1,100)
numeroUsuario = 0
respuesta = 0

for i in range(10):
    print("Adivina el numero: ", end="")
    numeroUsuario = int(input())

    respuesta = comprovar(numeroAleatorio, numeroUsuario)

    if(respuesta == 1): 
        print("Es mayor")

    elif(respuesta == -1): 
        print("Es menor")
    else: 
        print(f"Si! El numero correcte era el {numeroAleatorio}")
        break
    print(f"Te quedan {9 - i} oportunidades, suerte!")

if(numeroAleatorio == numeroUsuario): print("¡Has ganado!")
else: print("Oh... ¡Has perdido!")