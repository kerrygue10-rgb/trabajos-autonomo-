# inicio del juego
print("=== JUEGO DEL AHORCADO ===")
nombre = input("Ingresa tu nombre: ")
print("Hola " + nombre + ", empieza la partida")

palabra_secreta = "python"   # solo sera con una sola palabra
letras_adivinadas = ""
intentos = 6
gano = False

# El juego se repite mientras queden intentos y no haya ganado
while intentos > 0 and gano == False:

    oculta = ""
    gano = True
    for caracter in palabra_secreta:
        if caracter in letras_adivinadas:
            oculta = oculta + caracter + " "
        else:
            oculta = oculta + "_ "
            gano = False   # si falta una letra, todavia no gana

    print("Palabra: " + oculta)

  
    if gano == False:
        letra = input("Ingresa una letra: ")

        if letra in palabra_secreta:
            letras_adivinadas = letras_adivinadas + letra
            print("Bien, esa letra esta")
        else:
            intentos = intentos - 1
            print("Esa letra no esta. Intentos: " + str(intentos))

# Resultado final
if gano:
    print("Felicidades " + nombre + ", ganaste!")
else:
    print("Perdiste " + nombre + ". La palabra era: " + palabra_secreta)