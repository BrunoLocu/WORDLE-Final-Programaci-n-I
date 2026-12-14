from datetime import datetime

from manejadores.archivos import ARCHIVO_PARTIDAS, cargar_json, guardar_json


def guardar_partida(nombre, partida):
    partidas = cargar_json(ARCHIVO_PARTIDAS)
    partidas.append({
        "username": nombre,
        "word": partida["palabra"],
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "result": partida["resultado"],
        "attempts_used": len(partida["intentos"]),
        "attempts": partida["intentos"]
    })
    guardar_json(ARCHIVO_PARTIDAS, partidas)


def ultimas_partidas(nombre):
    propias = []
    for partida in cargar_json(ARCHIVO_PARTIDAS):
        if partida["username"] == nombre:
            propias.append(partida)

    while len(propias) > 10:
        propias.pop(0)

    return propias