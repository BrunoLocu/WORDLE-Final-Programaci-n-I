from manejadores.archivos import ARCHIVO_USUARIOS, cargar_json, guardar_json


def autenticar_usuario(nombre, clave):
    for usuario in cargar_json(ARCHIVO_USUARIOS):
        if usuario["username"] == nombre and usuario["password"] == clave:
            return usuario
    return None


def registrar_usuario(nombre, clave):
    if not nombre or not clave:
        return None, "Completa usuario y contrase\u00f1a"

    usuarios = cargar_json(ARCHIVO_USUARIOS)
    for usuario in usuarios:
        if usuario["username"].lower() == nombre.lower():
            return None, "El usuario ya existe"

    usuario = {
        "username": nombre,
        "password": clave,
        "accesibilidad": {"daltonismo": False}
    }
    usuarios.append(usuario)
    guardar_json(ARCHIVO_USUARIOS, usuarios)
    return usuario, ""


def guardar_daltonismo(nombre, activado):
    usuarios = cargar_json(ARCHIVO_USUARIOS)
    for usuario in usuarios:
        if usuario["username"] == nombre:
            preferencias = usuario.setdefault("accesibilidad", {})
            preferencias["daltonismo"] = activado
            guardar_json(ARCHIVO_USUARIOS, usuarios)
            break
