#!/usr/bin/env python3
# exif_mostrar_todo.py
# Requiere: pip install pillow piexif

import piexif
from PIL import Image

# import pprint


def rational_to_float(r):
    """Convierte un rational (num, den) a float; acepta tuples o int/float."""
    try:
        return r[0] / r[1]
    except Exception:
        return float(r)


def dms_to_decimal(dms):
    """Convierte DMS en formato EXIF (tupla de rationals) a decimal."""
    deg = rational_to_float(dms[0])
    minu = rational_to_float(dms[1])
    sec = rational_to_float(dms[2])
    return deg + (minu / 60.0) + (sec / 3600.0)


def decode_if_byte(value):
    """Intenta decodificar bytes a str, si aplica."""
    if isinstance(value, (bytes, bytearray)):
        try:
            return value.decode("utf-8", errors="replace")
        except Exception:
            return repr(value)
    return value


def show_all_exif(path):
    """Muestra todos los tags EXIF y, si hay GPS, imprime coordenadas."""
    img = Image.open(path)
    exif_bytes = img.info.get("exif")
    if not exif_bytes:
        print("No se encontró EXIF en la imagen.")
        return

    exif_dict = piexif.load(exif_bytes)

    for ifd_name in exif_dict:
        if ifd_name == "thumbnail":
            continue
        entries = exif_dict[ifd_name]
        if not entries:
            continue
        print(f"\n--- IFD: {ifd_name} ---")
        for tag, val in entries.items():
            # Obtener nombre humano del tag si existe
            try:
                tag_name = piexif.TAGS[ifd_name][tag]["name"]
            except KeyError:
                tag_name = str(tag)
            display_val = val
            # Decodificar bytes cuando corresponda
            if isinstance(val, (bytes, bytearray)):
                display_val = decode_if_byte(val)
            # Para listas/tuplas de rationals no convertir (se muestra crudo)
            print(f"{tag_name} ({tag}): {display_val}")


if __name__ == "__main__":
    files = [f"lab_copy/pic{i}.jpeg" for i in [1, 7, 8]]
    for file in files:
        print(f"\n=== Leyendo metadatos de: {file} ===")
        try:
            show_all_exif(file)
        except FileNotFoundError:
            print("Archivo no encontrado. Verifica el nombre y la ruta.")
        except Exception as e:
            print("Error al leer EXIF:", e)
