# GA3 Analisis - DJDLA
# Ejercicio11 - DJDLA
# Diego José De León Alvarado

import pyfiglet
titulo = pyfiglet.figlet_format("Diego De Leon")
print(titulo)

# Solicitamos una palabra al usuario - DJDLA
Palabra = input("Introduce una palabra: ")

for i in range(len(Palabra)-1, -1, -1):
    print(Palabra[i])

