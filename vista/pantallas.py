import pygame

from logica.juego import LARGO_PALABRA, MAX_INTENTOS
from vista.configuracion import AMARILLO, BLANCO, FONDO, GRIS, GRIS_OSCURO, ROJO, TEXTO_CLARO, VERDE
from vista.controles import dibujar_boton, dibujar_campo, dibujar_texto


COLORES_INTENTO = {"correct": VERDE, "present": AMARILLO, "absent": GRIS}
COLORES_DALTONISMO = {"correct": (0, 96, 155), "present": (143, 83, 0), "absent": GRIS}
SIMBOLOS_INTENTO = {"correct": "=", "present": "~", "absent": "X"}


def dibujar_formulario(ventana, controles, estado):
    if estado["pantalla"] == "registro":
        titulo, tamano = "REGISTRO", 60
        confirmar, cambiar = "registrar", "volver_inicio"
    else:
        titulo, tamano = "WORDLE", 66
        confirmar, cambiar = "ingresar", "registro"

    dibujar_texto(ventana, titulo, (400, 67), tamano)
    dibujar_texto(ventana, "Nombre de usuario", (400, 151), 28)
    dibujar_texto(ventana, "Contrase\u00f1a", (400, 270), 28)
    dibujar_campo(ventana, controles["nombre"])
    dibujar_campo(ventana, controles["clave"])
    if estado["mensaje"]:
        dibujar_texto(ventana, estado["mensaje"], (400, 371), 28, ROJO)
    dibujar_boton(ventana, controles[confirmar])
    dibujar_boton(ventana, controles[cambiar])


def dibujar_menu(ventana, controles, estado):
    saludo = f"\u00a1Hola {estado['usuario']}!"
    dibujar_texto(ventana, saludo, (20, 48), 50, TEXTO_CLARO, centrado=False)
    dibujar_boton(ventana, controles["jugar"])
    dibujar_boton(ventana, controles["daltonismo"][estado["daltonismo"]])
    dibujar_boton(ventana, controles["salir"])
    dibujar_texto(ventana, "\u00daltimas partidas", (585, 96), 36, TEXTO_CLARO)

    partidas = estado["historial"][-4:]
    if not partidas:
        dibujar_texto(ventana, "Todav\u00eda no hay partidas", (585, 236), 28, TEXTO_CLARO)

    y = 175
    for partida in reversed(partidas):
        texto = f"{partida['word'].upper()} - {partida['result']} - {partida['attempts_used']} intentos"
        dibujar_texto(ventana, texto, (585, y), 24, TEXTO_CLARO)
        y += 42


def dibujar_leyenda(ventana):
    pygame.draw.rect(ventana, FONDO, (20, 147, 190, 126), border_radius=6)
    etiquetas = (("correct", "Bien ubicada"), ("present", "Otra posici\u00f3n"), ("absent", "No est\u00e1"))
    y = 173
    for resultado, etiqueta in etiquetas:
        rect = pygame.Rect(32, y - 13, 26, 26)
        pygame.draw.rect(ventana, COLORES_DALTONISMO[resultado], rect, border_radius=4)
        dibujar_texto(ventana, SIMBOLOS_INTENTO[resultado], rect.center, 20)
        dibujar_texto(ventana, etiqueta, (67, y - 11), 17, centrado=False)
        y += 37


def dibujar_casilla(ventana, rect, letra, resultado, daltonismo):
    colores = COLORES_INTENTO
    if daltonismo:
        colores = COLORES_DALTONISMO
    pygame.draw.rect(ventana, colores.get(resultado, GRIS_OSCURO), rect)
    pygame.draw.rect(ventana, BLANCO, rect, 2)

    if daltonismo and resultado in SIMBOLOS_INTENTO:
        dibujar_texto(ventana, SIMBOLOS_INTENTO[resultado], (rect.right - 10, rect.top + 10), 14)
        dibujar_texto(ventana, letra, (rect.centerx, rect.centery + 5), 36, fuente=None)
    elif letra:
        dibujar_texto(ventana, letra, rect.center, 42, fuente=None)


def dibujar_tablero(ventana, partida, daltonismo):
    x, y = 256, 100
    lado, paso = 52, 59
    intentos = partida["intentos"]
    if daltonismo:
        dibujar_leyenda(ventana)

    for fila in range(MAX_INTENTOS):
        palabra = ""
        resultado = [""] * LARGO_PALABRA
        if fila < len(intentos):
            intento = intentos[fila]
            palabra = intento["word"]
            resultado = intento["result"]
        elif fila == len(intentos):
            palabra = partida["ingreso"]

        for columna in range(LARGO_PALABRA):
            rect = pygame.Rect(x + columna * paso, y + fila * paso, lado, lado)
            letra = palabra[columna:columna + 1].upper()
            dibujar_casilla(ventana, rect, letra, resultado[columna], daltonismo)

    if "letra" in partida["comodines"]:
        columna, letra = partida["comodines"]["letra"]
        rect = pygame.Rect(x + columna * paso, 65, lado, 28)
        color = VERDE
        if daltonismo:
            color = COLORES_DALTONISMO["correct"]
        pygame.draw.rect(ventana, color, rect, border_radius=4)
        dibujar_texto(ventana, letra.upper(), rect.center, 28)


def dibujar_comodines(ventana, botones, partida):
    comodines = partida["comodines"]
    for tipo, boton in botones.items():
        dibujar_boton(ventana, boton, disponible=tipo not in comodines)

    pistas = []
    if "tema" in comodines:
        pistas.append("Tem\u00e1tica: " + comodines["tema"])
    if "vocales" in comodines:
        pistas.append(f"Vocales: {comodines['vocales']}")

    if pistas or partida["mensaje"]:
        pygame.draw.rect(ventana, FONDO, (135, 519, 530, 64), border_radius=6)
    if pistas:
        dibujar_texto(ventana, "   |   ".join(pistas), (400, 535), 20)
    if partida["mensaje"]:
        dibujar_texto(ventana, partida["mensaje"], (400, 565), 22, ROJO)


def dibujar_resultado(ventana, controles, partida):
    dibujar_texto(ventana, "RESULTADO", (400, 120), 70)
    if partida["resultado"] == "ganada":
        dibujar_texto(ventana, "Ganaste", (400, 220), 52, VERDE)
    else:
        dibujar_texto(ventana, "Perdiste", (400, 220), 52, ROJO)

    dibujar_texto(ventana, f"Palabra: {partida['palabra'].upper()}", (400, 290), 38)
    dibujar_texto(ventana, f"Intentos usados: {len(partida['intentos'])}", (400, 340), 34)
    dibujar_boton(ventana, controles["volver_resultado"])


def dibujar_historial(ventana, controles, partidas):
    dibujar_texto(ventana, "\u00daLTIMAS 10 PARTIDAS", (400, 60), 48)
    if not partidas:
        dibujar_texto(ventana, "Todav\u00eda no hay partidas", (400, 280), 34, GRIS)

    y = 115
    for partida in reversed(partidas):
        texto = f"{partida['date']} | {partida['word'].upper()} | {partida['result']} | {partida['attempts_used']} intentos"
        dibujar_texto(ventana, texto, (115, y), 25, centrado=False, fuente=None)
        y += 36

    dibujar_boton(ventana, controles["volver_historial"])


def dibujar_pantalla(ventana, controles, estado):
    pantalla = estado["pantalla"]
    if pantalla in ("inicio", "registro"):
        dibujar_formulario(ventana, controles, estado)
    elif pantalla == "menu":
        dibujar_menu(ventana, controles, estado)
    elif pantalla == "juego":
        dibujar_texto(ventana, "WORDLE", (400, 33), 46)
        dibujar_tablero(ventana, estado["partida"], estado["daltonismo"])
        dibujar_comodines(ventana, controles["comodines"], estado["partida"])
    elif pantalla == "historial":
        dibujar_historial(ventana, controles, estado["historial"])
    elif pantalla == "resultado":
        dibujar_resultado(ventana, controles, estado["partida"])
