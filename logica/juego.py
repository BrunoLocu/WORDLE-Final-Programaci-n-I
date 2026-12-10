from random import choice


LARGO_PALABRA = 5
MAX_INTENTOS = 6


def nueva_partida(palabras):
    palabra = "perro"
    if palabras:
        palabra = choice(palabras)

    return {
        "palabra": palabra,
        "ingreso": "",
        "intentos": [],
        "comodines": {},
        "mensaje": "",
        "resultado": ""
    }


def comparar_palabras(ingreso, palabra):
    resultado = ["absent"] * LARGO_PALABRA
    disponibles = list(palabra)

    # Primero se reservan los aciertos para no contar dos veces una letra.
    for i in range(LARGO_PALABRA):
        if ingreso[i] == palabra[i]:
            resultado[i] = "correct"
            disponibles[i] = None

    for i in range(LARGO_PALABRA):
        if resultado[i] == "absent" and ingreso[i] in disponibles:
            resultado[i] = "present"
            disponibles.remove(ingreso[i])

    return resultado


def agregar_letra(partida, letra):
    letra = letra.lower()
    if len(letra) == 1 and letra.isalpha() and len(partida["ingreso"]) < LARGO_PALABRA:
        partida["ingreso"] += letra


def enviar_intento(partida):
    ingreso = partida["ingreso"]
    if len(ingreso) != LARGO_PALABRA:
        partida["mensaje"] = "La palabra debe tener 5 letras"
        return

    palabra = partida["palabra"]
    partida["intentos"].append({"word": ingreso, "result": comparar_palabras(ingreso, palabra)})
    partida["ingreso"] = ""
    partida["mensaje"] = ""

    if ingreso == palabra:
        partida["resultado"] = "ganada"
    elif len(partida["intentos"]) == MAX_INTENTOS:
        partida["resultado"] = "perdida"
