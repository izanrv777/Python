tablaDel = int

print("De que numero quieres la tabla?", end=" ")
tablaDel = int(input())

for i in range(10):
    n = i + 1
    resultado = tablaDel * n
    print(f"{tablaDel} x {n} = {resultado}")
