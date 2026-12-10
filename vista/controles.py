import pygame

from vista.configuracion import BLANCO, GRIS


FUENTES = {}


def obtener_fuente(tamano, nombre="georgia"):
    clave = (tamano, nombre)
    if clave not in FUENTES:
        FUENTES[clave] = pygame.font.SysFont(nombre, tamano)
    return FUENTES[clave]


def dibujar_texto(ventana, texto, posicion, tamano, color=BLANCO, centrado=True, fuente="georgia"):
    superficie = obtener_fuente(tamano, fuente).render(texto, True, color)
    if centrado:
        posicion = superficie.get_rect(center=posicion)
    ventana.blit(superficie, posicion)


def crear_boton(texto, rect, color, tamano):
    rect = pygame.Rect(rect)
    etiqueta = obtener_fuente(tamano).render(texto, True, BLANCO)
    return {"rect": rect, "color": color, "etiqueta": etiqueta}


def dibujar_boton(ventana, boton, disponible=True):
    color = boton["color"]
    if not disponible:
        color = (80, 80, 80)
    pygame.draw.rect(ventana, color, boton["rect"])
    etiqueta = boton["etiqueta"]
    ventana.blit(etiqueta, etiqueta.get_rect(center=boton["rect"].center))


def clic_en(rect, evento):
    return evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1 and rect.collidepoint(evento.pos)


def limpiar_campo(campo):
    campo["texto"] = ""
    campo["activo"] = False
    campo["cursor"] = 0
    campo["ancla"] = 0
    campo["arrastrando"] = False


def crear_campo(rect, secreto=False):
    campo = {"rect": pygame.Rect(rect), "secreto": secreto}
    limpiar_campo(campo)
    return campo


def texto_visible(campo):
    if campo["secreto"]:
        return "*" * len(campo["texto"])
    return campo["texto"]


def dibujar_campo(ventana, campo):
    rect = campo["rect"]
    texto = texto_visible(campo)
    fuente = obtener_fuente(26)
    x = rect.x + 5
    pygame.draw.rect(ventana, (0, 0, 0), rect, border_radius=10)
    pygame.draw.rect(ventana, GRIS, rect, 2, border_radius=10)

    cursor = x + fuente.size(texto[:campo["cursor"]])[0]
    ancla = x + fuente.size(texto[:campo["ancla"]])[0]
    if cursor != ancla:
        seleccion = (min(cursor, ancla), rect.y + 4, abs(cursor - ancla), rect.height - 8)
        pygame.draw.rect(ventana, (45, 90, 170), seleccion)

    ventana.blit(fuente.render(texto, True, BLANCO), (x, rect.y + 5))
    if campo["activo"]:
        pygame.draw.line(ventana, BLANCO, (cursor, rect.y + 7), (cursor, rect.bottom - 7), 2)


def cursor_del_mouse(campo, x):
    texto = texto_visible(campo)
    fuente = obtener_fuente(26)
    distancia = x - campo["rect"].x - 5
    if distancia <= 0:
        return 0
    for i in range(1, len(texto) + 1):
        if distancia < fuente.size(texto[:i])[0]:
            return i
    return len(texto)


def reemplazar_seleccion(campo, evento):
    texto = campo["texto"]
    cursor = campo["cursor"]
    inicio = min(cursor, campo["ancla"])
    fin = max(cursor, campo["ancla"])
    reemplazo = ""

    if evento.key == pygame.K_BACKSPACE:
        if inicio == fin:
            inicio = max(0, inicio - 1)
    elif evento.key == pygame.K_DELETE:
        if inicio == fin:
            fin = min(len(texto), fin + 1)
    elif evento.unicode.isprintable():
        reemplazo = evento.unicode
    else:
        return

    campo["texto"] = texto[:inicio] + reemplazo + texto[fin:]
    campo["cursor"] = inicio + len(reemplazo)
    campo["ancla"] = campo["cursor"]


def editar_campo(campo, evento):
    cursor = campo["cursor"]
    largo = len(campo["texto"])
    if evento.key == pygame.K_LEFT:
        cursor = max(0, cursor - 1)
    elif evento.key == pygame.K_RIGHT:
        cursor = min(largo, cursor + 1)
    elif evento.key == pygame.K_a and evento.mod & pygame.KMOD_CTRL:
        campo["ancla"] = 0
        campo["cursor"] = largo
        return
    else:
        reemplazar_seleccion(campo, evento)
        return

    campo["cursor"] = cursor
    campo["ancla"] = cursor


def manejar_campo(campo, evento):
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        campo["activo"] = campo["rect"].collidepoint(evento.pos)
        campo["arrastrando"] = campo["activo"]
        if campo["activo"]:
            campo["cursor"] = cursor_del_mouse(campo, evento.pos[0])
            campo["ancla"] = campo["cursor"]
    elif evento.type == pygame.MOUSEMOTION and campo["arrastrando"]:
        campo["cursor"] = cursor_del_mouse(campo, evento.pos[0])
    elif evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:
        campo["arrastrando"] = False
    elif evento.type == pygame.KEYDOWN and campo["activo"]:
        editar_campo(campo, evento)
