# GA3 Analisis - DJDLA
# Ejercicio10 - DJDLA
# Diego José De León Alvarado

# Solicitamos un numero positivo al usuario - DJDLA
Numero = int(input("Ingresa un numero positivo: "))
i = 2
while Numero % i != 0:
    i += 1
    # if para verificar si es primo o no - DJDLA
if i == Numero:
    print(str(Numero) + " el numero ingresado es numero primo ")
else:
    print(str(Numero) + " el numero ingresado no es numero primo")
