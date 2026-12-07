import random, os

#Convierte la tirada en la posicion del tablero
def convertirPosicion(tirada):
    if tirada < 4: x = 0
    elif tirada < 7: x = 1
    else: x = 2

    tirada = tirada % 3

    if tirada == 0: y = 2
    elif tirada == 1: y = 0
    else: y = 1

    return x, y

#Dibuja el tablero con las posiciones jugadas
def dibujarTablero(tablero):
    print(f" {tablero[0][0]} | {tablero[0][1]} | {tablero[0][2]} ")
    print("-----------")
    print(f" {tablero[1][0]} | {tablero[1][1]} | {tablero[1][2]} ")
    print("-----------")
    print(f" {tablero[2][0]} | {tablero[2][1]} | {tablero[2][2]} ")

#Pinta la ficha del jugador en el tablero
def pintarTablero(tablero, tirada, jugador):
    x = 0
    y = 0
    x, y = convertirPosicion(tirada)

    while tablero[x][y] == "X" or tablero[x][y] == "O":
        clear()
        dibujarTablero(tablero)
        tirada = int(input("Tirada erronea. Porfavor, escoja una celda valida"))
        x, y = convertirPosicion(tirada)
        

    if jugador == 1: tablero[x][y] = "X"
    else: tablero[x][y] = "O"

    return tablero

#
def validarPartida(tablero):
    ganar = False
    
    for i in range(3):
        if tablero[i][0] == tablero[i][1] == tablero[i][2]: ganar = True
        if tablero[0][i] == tablero[1][i] == tablero[2][i]: ganar = True

    if tablero[0][0] == tablero [1][1] == tablero[2][2]: ganar = True
    if tablero[2][0] == tablero [1][1] == tablero[0][2]: ganar = True

    return ganar

def clear():
  if os.name == "nt":
    os.system("cls")
  else:
    os.system("clear")

    
#Programa principal
tablero = [
    ["1","2","3"],
    ["4","5","6"],
    ["7","8","9"]
]
j1 = int
j2 = int
ganar = False

print("3 EN RAYA")
print("---------")
print("Jugador1: X")
print("Jugador2: O")

turno = random.randint(1,2)
if turno == 1: print("Empieza jugador 1")
else: print("Empieza jugador 2")
print()

for _ in range(9):

    
    if turno == 1:
        dibujarTablero(tablero)
        print()
        j1 = int(input("J1: En que posicion juegas?"))
        tablero = pintarTablero(tablero, j1, turno)
        
    else:
        dibujarTablero(tablero)
        print()
        j2 = int(input("J2: En que posicion juegas?"))
        tablero = pintarTablero(tablero, j2, turno)
    
    ganar = validarPartida(tablero)

    if ganar == True:
        print("*******************************")
        print(f"EL GANADOR ÉS EL JUGADOR{turno}")
        print("*******************************")
        dibujarTablero(tablero)
        break

    if turno == 1: turno = 2
    else: turno = 1
    clear()
    print("3 EN RAYA")
    print("---------")
    print("Jugador1: X")
    print("Jugador2: O")
    print()

if not ganar: print("¡EMPATE!")