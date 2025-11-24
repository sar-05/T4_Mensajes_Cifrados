#!/usr/bin/env python3

from multiprocessing import Process

from PIL import Image


def get_pixel(img, pair=(0, 0), channel_num=4):
    """Get the pixel value given it's coordenates."""
    pixel = img.getpixel(pair)

    if isinstance(pixel, tuple) and len(pixel) == channel_num:
        return pixel
    msg = f"Pixel nesperado: {pixel}"
    raise TypeError(msg)


def extract_lsb_rgba(path):
    """Return possible messages found in an image pixels."""
    img = Image.open(path).convert("RGBA")

    bits = []
    message_bytes = bytearray()

    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = get_pixel(img, (x, y))

            # Tomar el bit menos significativo de cada componente
            bits.append(r & 1)
            bits.append(g & 1)
            bits.append(b & 1)
            bits.append(a & 1)

            # Cada 8 bits formamos un byte
            byte_len = 8
            while len(bits) >= byte_len:
                byte = 0
                for _ in range(byte_len):
                    byte = (byte << 1) | bits.pop(0)

                # Agregar byte reconstruido
                message_bytes.append(byte)

                # Si los dos últimos bytes son 0x00, posible terminador
                term_len = 2
                if len(message_bytes) >= term_len and message_bytes[-2:] == b"\x00\x00":
                    # Decodificar todo menos el terminador
                    word = message_bytes[:-2].decode(errors="replace")
                    print(f"Posible mensaje en el pixel ({x},{y}) de {path}: {word}\n")
                    return word
    print(f"No se encontró posible mensaje en {path}\n")
    return None


if __name__ == "__main__":
    files = [f"lab_copy/pic{i}.png" for i in range(2, 7)]
    threads = []
    for file in files:
        p = Process(target=extract_lsb_rgba, args=(file,))
        p.start()
