hora = 0
minuto = 0
segundo = 0
segundosTotal = 0

print("Escriu la hora actual")
print("---------------------")

print("Hora: ", end=" ")
hora = int(input())

print("Minuto", end=" ")
minuto = int(input())

print("Segundo:", end=" ")
segundo = int(input())

hora = hora * 3600
minuto = minuto * 60
segundosTotal = hora + minuto + segundo

print(f"En el dia de hoy, han transcurrido {segundosTotal} segundos")


