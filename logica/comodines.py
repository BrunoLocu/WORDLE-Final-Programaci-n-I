from random import choice


TEMAS = {
    "perro": "Animales dom\u00e9sticos",
    "cable": "Electricidad",
    "plaza": "Espacios p\u00fablicos",
    "nieve": "Fen\u00f3menos meteorol\u00f3gicos",
    "barco": "Transporte acu\u00e1tico",
    "libro": "Lectura",
    "campo": "Entorno rural",
    "verde": "Colores",
    "limon": "Frutas",
    "silla": "Muebles"
}


def revelar_letra(palabra, intentos):
    posiciones = list(range(len(palabra)))
    for intento in intentos:
        for i in range(len(palabra)):
            if intento["result"][i] == "correct" and i in posiciones:
                posiciones.remove(i)

    if not posiciones:
        posiciones = list(range(len(palabra)))

    posicion = choice(posiciones)
    return posicion, palabra[posicion]


def obtener_tema(palabra):
    if palabra in TEMAS:
        return TEMAS[palabra]
    if len(set(palabra)) < len(palabra):
        return "Palabras con letras repetidas"
    return "Palabras sin letras repetidas"


def contar_vocales(palabra):
    cantidad = 0
    for letra in palabra:
        if letra in "aeiou\u00e1\u00e9\u00ed\u00f3\u00fa\u00fc":
            cantidad += 1
    return cantidad


def usar_comodin(partida, tipo):
    comodines = partida["comodines"]
    if tipo in comodines or partida["resultado"]:
        return

    palabra = partida["palabra"]
    if tipo == "letra":
        comodines[tipo] = revelar_letra(palabra, partida["intentos"])
    elif tipo == "tema":
        comodines[tipo] = obtener_tema(palabra)
    elif tipo == "vocales":
        comodines[tipo] = contar_vocales(palabra)

    partida["mensaje"] = ""
