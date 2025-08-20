from preguntas import (
    preguntas_geografia,
    preguntas_historia,
    preguntas_deporte,
    preguntas_ciencia,
    preguntas_entretenimiento
)


# Menú principal que se repite hasta que el usuario decide salir
def menu():
    while True:
        print("\n### MENÚ ###")
        print("1 - Empezar cuestionario")
        print("2 - Ranking")
        print("3 - Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            empezar_cuestionario()
        elif opcion == "2":
            mostrar_ranking()  # Muestra el ranking guardado de jugadores y sus resultados
        elif opcion == "3":
            print("👋 Gracias por participar. ¡Hasta pronto!")
            break
        else:
            print("⚠️ Opción no válida. Intenta de nuevo.")


# Muestra el enunciado y las opciones de una pregunta

def mostrar_pregunta(pregunta):
    print("\n" + pregunta["pregunta"])  # Salto de línea para mejor legibilidad
    for opcion in pregunta["opciones"]:
        print(opcion)


# Solicita una respuesta válida al usuario (A, B, C o D)

def obtener_respuesta():
    while True:
        respuesta = input("Tu respuesta (A, B, C, D): ").upper()  # Pasa a mayúsculas para facilitar comparación
        if respuesta in ["A", "B", "C", "D"]:
            return respuesta  # Respuesta válida
        else:  # Mensaje de error para opción inválida
            print("⚠️ Opción no válida. Por favor elige entre A, B, C o D.")


# Compara la respuesta del usuario con la correcta y devuelve True/False

def corregir_respuesta(respuesta, correcta):
    return respuesta == correcta


# Muestra un resumen de resultados al final del cuestionario
def mostrar_resultados(aciertos, total):
    print("\n### RESULTADOS ###")
    print(f"Preguntas totales: {total}")
    print(f"Aciertos: {aciertos}")
    porcentaje = (aciertos / total) * 100
    print(f"Porcentaje: {porcentaje:.2f}%")

    if porcentaje == 100:
        print("🏆 ¡Excelente!")
    elif porcentaje >= 75:
        print("💪 ¡Muy bien!")
    elif porcentaje >= 50:
        print("🙂 Necesitas practicar un poco más.")
    else:
        print("👀 ¡Ánimo, sigue estudiando!")

    # Pide el nombre y guarda en ranking
    nombre = input("Tu nombre para guardar el resultado: ")
    guardar_ranking(nombre, porcentaje)
    print("Resultado guardado en ranking.\n")


# Submenu: Muestra las categorías disponibles y permite al usuario escoger una.
def elegir_categoria():
    while True:
        print("\n### CATEGORÍAS ###")
        print("1 - Geografía")
        print("2 - Historia")
        print("3 - Deporte")
        print("4 - Ciencia")
        print("5 - Entretenimiento")

        opcion = input("Elige una categoría: ")

        if opcion == "1":
            return preguntas_geografia()
        elif opcion == "2":
            return preguntas_historia()
        elif opcion == "3":
            return preguntas_deporte()
        elif opcion == "4":
            return preguntas_ciencia()
        elif opcion == "5":
            return preguntas_entretenimiento()
        else:
            print("⚠️ Categoría no válida, por favor elige una opción válida.")


# Función principal que ejecuta el cuestionario completo
def empezar_cuestionario():
    preguntas = elegir_categoria()  # Elegir temática y obtener preguntas
    aciertos = 0  # Contador de respuestas correctas

    # Para cada pregunta:
    for pregunta in preguntas:
        mostrar_pregunta(pregunta)  # Mostrar la pregunta y opciones
        respuesta = obtener_respuesta()  # Obtener la respuesta del usuario
        if corregir_respuesta(respuesta, pregunta["respuesta_correcta"]):
            print("✔️ ¡Correcto!")
            aciertos += 1  # Incrementar contador
        else:
            print(f"❌ Incorrecto. La respuesta correcta era {pregunta['respuesta_correcta']}.")

    mostrar_resultados(aciertos, len(preguntas))  # Mostrar resumen final con porcentaje y valoración

# Abre (o crea si no existe) el archivo ranking.txt.

def guardar_ranking(nombre, porcentaje):
    with open("ranking.txt", "a") as archivo:
        archivo.write(f"{nombre},{porcentaje:.2f}\n") # Escribe el nombre y porcentaje separados por coma y en una línea nueva

# Abre y lee el archivo ranking.txt
def mostrar_ranking():
    print("\nRanking de jugadores:")
    try:
        with open("ranking.txt", "r") as archivo:
            for linea in archivo: # Separa cada línea en nombre y puntos (porcentaje) usando la coma.
                nombre, puntos = linea.strip().split(",")
                print(f"{nombre}: {puntos}%")  # Muestra cada entrada del ranking en formato: Nombre: porcentaje%
    except FileNotFoundError:
        print("No hay resultados guardados aún.")

# Punto de entrada principal, para no tener que definir las funciones al principio y que quede más limpio.
if __name__ == "__main__":
    menu()
