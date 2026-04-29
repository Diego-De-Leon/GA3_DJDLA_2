# GA3 Analisis - DJDLA
# Ejercicio13 - DJDLA
# Diego José De León Alvarado

import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Diego De Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.RED + "Texto en color rojo")

print("Hola bienvenido")
Frase = ""
while Frase != "Salir":
    # Damos la instruccion al usuario - DJDLA
    print("Ingresa una frase o ingresa 'salir' para terminar la ejecucion del programa ")
    # Input para que el usuario pueda ingresar texto
    Frase = str(input())
    # Mostrar texto en pantalla
    print(Frase)


