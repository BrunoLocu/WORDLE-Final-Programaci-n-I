import pygame

from logica.comodines import usar_comodin
from logica.juego import agregar_letra, enviar_intento, nueva_partida
from manejadores.partidas import guardar_partida, ultimas_partidas
from manejadores.usuarios import autenticar_usuario, guardar_daltonismo, registrar_usuario
from vista.controles import clic_en, limpiar_campo, manejar_campo


def limpiar_formulario(controles):
    limpiar_campo(controles["nombre"])
    limpiar_campo(controles["clave"])


def iniciar_sesion(usuario, controles, estado):
    nombre = usuario["username"]
    preferencias = usuario.get("accesibilidad", {})
    estado["usuario"] = nombre
    estado["daltonismo"] = preferencias.get("daltonismo", False)
    estado["historial"] = ultimas_partidas(nombre)
    estado["mensaje"] = ""
    estado["pantalla"] = "menu"
    limpiar_formulario(controles)


def enviar_formulario(controles, estado):
    nombre = controles["nombre"]["texto"].strip()
    clave = controles["clave"]["texto"].strip()

    if estado["pantalla"] == "registro":
        usuario, estado["mensaje"] = registrar_usuario(nombre, clave)
    else:
        usuario = autenticar_usuario(nombre, clave)
        estado["mensaje"] = "Usuario o contrase\u00f1a incorrectos"

    if usuario is not None:
        iniciar_sesion(usuario, controles, estado)


def manejar_formulario(evento, controles, estado):
    confirmar, cambiar, destino = "ingresar", "registro", "registro"
    if estado["pantalla"] == "registro":
        confirmar, cambiar, destino = "registrar", "volver_inicio", "inicio"

    if evento.type == pygame.KEYDOWN and evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
        enviar_formulario(controles, estado)
    elif clic_en(controles[confirmar]["rect"], evento):
        enviar_formulario(controles, estado)
    elif clic_en(controles[cambiar]["rect"], evento):
        limpiar_formulario(controles)
        estado["mensaje"] = ""
        estado["pantalla"] = destino
    else:
        manejar_campo(controles["nombre"], evento)
        manejar_campo(controles["clave"], evento)


def manejar_menu(evento, controles, estado):
    if clic_en(controles["jugar"]["rect"], evento):
        estado["partida"] = nueva_partida(estado["palabras"])
        estado["pantalla"] = "juego"
    elif clic_en(controles["historial"], evento):
        estado["historial"] = ultimas_partidas(estado["usuario"])
        estado["pantalla"] = "historial"
    elif clic_en(controles["daltonismo"][False]["rect"], evento):
        activado = not estado["daltonismo"]
        guardar_daltonismo(estado["usuario"], activado)
        estado["daltonismo"] = activado
    elif clic_en(controles["salir"]["rect"], evento):
        estado["usuario"] = ""
        estado["daltonismo"] = False
        estado["historial"] = []
        estado["partida"] = None
        estado["pantalla"] = "inicio"


def manejar_partida(evento, controles, estado):
    partida = estado["partida"]
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_BACKSPACE:
            partida["ingreso"] = partida["ingreso"][:-1]
        elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            enviar_intento(partida)
            if partida["resultado"]:
                guardar_partida(estado["usuario"], partida)
                estado["historial"] = ultimas_partidas(estado["usuario"])
                estado["pantalla"] = "resultado"
        else:
            agregar_letra(partida, evento.unicode)
    elif evento.type == pygame.MOUSEBUTTONDOWN:
        for tipo, boton in controles["comodines"].items():
            if clic_en(boton["rect"], evento):
                usar_comodin(partida, tipo)
                break


def manejar_evento(evento, controles, estado):
    pantalla = estado["pantalla"]
    if pantalla in ("inicio", "registro"):
        manejar_formulario(evento, controles, estado)
    elif pantalla == "menu":
        manejar_menu(evento, controles, estado)
    elif pantalla == "juego":
        manejar_partida(evento, controles, estado)
    elif pantalla in ("historial", "resultado"):
        if clic_en(controles["volver_" + pantalla]["rect"], evento):
            estado["pantalla"] = "menu"
