# GA3 Analisis - DJDLA
# Ejercicio5 - DJDLA
# Diego José De León Alvarado

# Solicitamos los datos necesarios al usuario - DJDLA
Inversion = float(input("¿Cuanto deseas invertir? "))
Interes = float(input("¿Interes porcentual al anio? "))
Anios = int(input("¿Ingresa la cantidad de anios? "))

# Bucle for para mostrar la capital de cada anio - DJDLA
for i in range(Anios):
    Inversion *= 1 + Interes / 100
    print("Capital tras " + str(i+1) + " anios: " + str(round(Inversion, 2)))