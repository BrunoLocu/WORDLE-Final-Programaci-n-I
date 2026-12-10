import pygame

from manejadores.archivos import cargar_palabras
from vista.configuracion import ALTO, ANCHO, GRIS, ROJO, VERDE
from vista.controles import FUENTES, crear_boton, crear_campo
from vista.eventos import manejar_evento
from vista.pantallas import dibujar_pantalla


def crear_controles():
    rect_daltonismo = (20, 407, 315, 47)
    return {
        "nombre": crear_campo((244, 173, 312, 40)),
        "clave": crear_campo((244, 292, 312, 40), secreto=True),
        "ingresar": crear_boton("Ingresar", (244, 422, 312, 68), ROJO, 30),
        "registro": crear_boton("Registrarse", (244, 506, 312, 68), GRIS, 30),
        "registrar": crear_boton("Crear cuenta", (244, 422, 312, 68), ROJO, 30),
        "volver_inicio": crear_boton("Volver", (244, 506, 312, 68), GRIS, 30),
        "jugar": crear_boton("Jugar", (20, 198, 315, 176), VERDE, 38),
        "historial": pygame.Rect(410, 70, 320, 70),
        "daltonismo": {
            False: crear_boton("Daltonismo: desactivado", rect_daltonismo, GRIS, 21),
            True: crear_boton("Daltonismo: activado", rect_daltonismo, VERDE, 21)
        },
        "salir": crear_boton("Cerrar sesi\u00f3n", (20, 488, 315, 88), VERDE, 34),
        "volver_historial": crear_boton("Volver al men\u00fa", (290, 510, 220, 50), GRIS, 28),
        "volver_resultado": crear_boton("Volver al men\u00fa", (290, 430, 220, 50), VERDE, 28),
        "comodines": {
            "letra": crear_boton("Revelar letra", (165, 465, 150, 44), VERDE, 19),
            "tema": crear_boton("Tem\u00e1tica", (325, 465, 150, 44), VERDE, 19),
            "vocales": crear_boton("Contar vocales", (485, 465, 150, 44), VERDE, 19)
        }
    }


def ejecutar_interfaz():
    pygame.init()
    ventana = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("WORDLE")
    pygame.display.set_icon(pygame.image.load("assets/icon.png"))
    fondo = pygame.image.load("assets/background.jpg")
    fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

    controles = crear_controles()
    estado = {
        "pantalla": "inicio",
        "usuario": "",
        "daltonismo": False,
        "mensaje": "",
        "partida": None,
        "historial": [],
        "palabras": cargar_palabras()
    }

    activo = True
    while activo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                activo = False
                break
            manejar_evento(evento, controles, estado)

        ventana.blit(fondo, (0, 0))
        dibujar_pantalla(ventana, controles, estado)
        pygame.display.flip()

    FUENTES.clear()
    pygame.quit()
