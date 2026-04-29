# GA3 Analisis - DJDLA
# Ejercicio6 - DJDLA
# Diego José De León Alvarado

# Solicitamos un numero entero al usuario - DJDLA
Numero = int(input("Ingresa un numero entero para la altura del triangulo: "))
for i in range(Numero):
    for j in range(i + 1):
        print("*", end = "")
    print("")

