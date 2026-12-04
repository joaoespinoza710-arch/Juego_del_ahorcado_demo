"""Juego del Ahorcado - Paso 1: primera versión del juego.

Una partida en la consola: el programa elige una palabra al azar y el jugador
escribe letras hasta descubrirla o hasta equivocarse 6 veces.

Para jugar:  python main.py
"""

import random

# Palabras del juego, en mayúsculas y sin tildes para que esta versión sea simple.
PALABRAS = ["GATO", "PERRO", "CASA", "LIBRO", "ESCUELA", "MANZANA", "ECUADOR", "COMPUTADORA"]

# Errores permitidos antes de perder.
MAX_ERRORES = 6


def mostrar_palabra(descubierta):
    """Separa las letras con espacios para que se lean mejor: G_T_ -> G _ T _"""
    texto = ""
    for letra in descubierta:
        texto = texto + letra + " "
    return texto


def validar_letra(letra, letras_usadas):
    """Revisa lo que escribió el jugador.

    Devuelve "" (texto vacío) si la letra sirve, o el mensaje de error si no sirve.
    """
    mensaje = "Entrada no válida: escribe una sola letra de la A a la Z."
    if len(letra) == 1 and letra >= "A" and letra <= "Z":
        if letra in letras_usadas:
            mensaje = "Ya usaste la letra " + letra + ". Prueba con otra."
        else:
            mensaje = ""
    return mensaje


def descubrir_letra(palabra, descubierta, letra):
    """Devuelve la palabra descubierta con la letra puesta en todas sus posiciones."""
    nueva = ""
    for i in range(len(palabra)):
        if palabra[i] == letra:
            nueva = nueva + letra
        else:
            nueva = nueva + descubierta[i]
    return nueva


def jugar():
    """Juega una partida completa del ahorcado."""
    palabra = random.choice(PALABRAS)
    descubierta = "_" * len(palabra)    # un guion bajo por cada letra
    letras_usadas = ""
    errores = 0

    print("=== JUEGO DEL AHORCADO ===")
    print("Adivina la palabra secreta. Tiene", len(palabra), "letras y puedes fallar",
          MAX_ERRORES, "veces.")

    # Se juega mientras queden intentos y falten letras por descubrir.
    while errores < MAX_ERRORES and descubierta != palabra:
        print()
        print("Palabra:", mostrar_palabra(descubierta))
        print("Letras usadas:", letras_usadas)
        print("Intentos restantes:", MAX_ERRORES - errores)
        letra = input("Escribe una letra: ").upper()

        mensaje = validar_letra(letra, letras_usadas)
        if mensaje != "":
            print(mensaje)    # entrada no válida o repetida: no cuenta como error
        else:
            letras_usadas = letras_usadas + letra + " "
            if letra in palabra:
                descubierta = descubrir_letra(palabra, descubierta, letra)
                print("¡Bien! La letra", letra, "está en la palabra.")
            else:
                errores = errores + 1
                print("La letra", letra, "no está. Errores:", errores, "de", MAX_ERRORES)

    # Fin de la partida
    print()
    if descubierta == palabra:
        print("¡GANASTE! La palabra era", palabra)
    else:
        print("PERDISTE. La palabra era", palabra)


# El juego empieza cuando se ejecuta este archivo.
if __name__ == "__main__":
    jugar()
