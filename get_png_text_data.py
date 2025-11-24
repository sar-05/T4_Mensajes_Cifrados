from json import dump
from pathlib import Path

from PIL import Image

files = [f"lab_copy/pic{i}.png" for i in range(2, 7)]


def get_png_text_data(filename):
    img = Image.open(filename)
    img.load()
    info: dict = img.info
    for key, value in info.items():
        print(f"{key}:{value}")


if __name__ == "__main__":
    for file in files:
        print(f"Analizando {file}")
        get_png_text_data(file)
