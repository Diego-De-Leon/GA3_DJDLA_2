# GA3 Analisis - DJDLA
# Ejercicio8 - DJDLA
# Diego José De León Alvarado

# Solicitamos un numero entero al usuario - DJDLA
Numero = int(input("Ingresa un numero entero para la altura del triangulo: "))
for i in range(1, Numero + 1, 2):
    for j in range(i, 0, -2):
        print(j, end= " ")
    print("")