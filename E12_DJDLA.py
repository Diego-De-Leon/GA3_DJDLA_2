# GA3 Analisis - DJDLA
# Ejercicio12 - DJDLA
# Diego José De León Alvarado

import pyfiglet
titulo = pyfiglet.figlet_format("Diego De Leon")
print(titulo)
# Solicitamos al usuario que ingrese alguna frase - DJDLA
Frase = input("Introduce una frase: ")
# Solicitamos al usuario que ingrese alguna letra para buscar - DJDLA
Letra = input("Introduce una letra ")
Contador = 0
# Bucle for para buscar la letra dentro de la frase - DJDLA
for i in Frase:
    if i == Letra:
        Contador += 1
# Imprimimos en pantalla el resultado final - DJDLA
print("La letra '%s' aparece %2i veces en la frase '%s'." % (Letra, Contador, Frase))