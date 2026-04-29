# GA3 Analisis - DJDLA
# Ejercicio4 - DJDLA
# Diego José De León Alvarado

# Solicitamos un numero entero al usuario - DJDLA
Numero = int(input("Ingresa un numero entero positivo: "))
Resta = Numero
# Bucle for para repetir hasta que llegue a cero - DJDLA
for i in range(Numero):
    print(Resta , end = ", ")
    Resta = Resta - 1
print(Resta)
