import csv
import json
import os

from logica.juego import LARGO_PALABRA


ARCHIVO_USUARIOS = "usuarios.json"
ARCHIVO_PARTIDAS = "partidas.json"
ARCHIVO_PALABRAS = "palabras.csv"


def preparar_archivos():
    for ruta in (ARCHIVO_USUARIOS, ARCHIVO_PARTIDAS):
        if not os.path.exists(ruta):
            guardar_json(ruta, [])

    if not os.path.exists(ARCHIVO_PALABRAS):
        with open(ARCHIVO_PALABRAS, "w", encoding="utf-8") as archivo:
            archivo.write("perro\ncable\nplaza\nnieve\nbarco\n")


def cargar_json(ruta):
    if not os.path.exists(ruta):
        return []

    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_json(ruta, datos):
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def cargar_palabras():
    palabras = []
    with open(ARCHIVO_PALABRAS, "r", newline="", encoding="utf-8") as archivo:
        for fila in csv.reader(archivo):
            if fila:
                palabra = fila[0].strip().lower()
                if len(palabra) == LARGO_PALABRA and palabra.isalpha():
                    palabras.append(palabra)
    return palabras
