import sys

import numpy as np
from PIL import Image, ImageOps
from adaline.reconocimientonúmeros.adaline import cargar_pesos, predecir, salida
from datos import CARPETA


def preparar(ruta):
    """Convierte una imagen propia al formato de MNIST (784 valores entre 0 y 1)."""
    img = Image.open(ruta)
    img = ImageOps.exif_transpose(img).convert("RGBA")
    fondo = Image.new("RGBA", img.size, "white")      # por si hay transparencia
    img = Image.alpha_composite(fondo, img).convert("L")

    # MNIST es trazo blanco sobre fondo negro
    if np.median(np.array(img)) > 127:
        img = ImageOps.invert(img)
    img = img.point(lambda v: 0 if v < 80 else v)     # borra ruido del fondo

    caja = img.getbbox()
    if caja is None:
        raise ValueError("No se ve ningún trazo en la imagen")
    img = img.crop(caja)
    escala = 20 / max(img.size)                       # el lado mayor pasa a medir 20
    img = img.resize((max(1, round(img.width * escala)),
                      max(1, round(img.height * escala))))

    # Centrar por centro de masa en un lienzo de 28x28, como MNIST
    a = np.array(img, dtype=float)
    filas, cols = np.indices(a.shape)
    x0 = round(14 - (cols * a).sum() / a.sum())
    y0 = round(14 - (filas * a).sum() / a.sum())
    lienzo = Image.new("L", (28, 28), 0)
    lienzo.paste(img, (x0, y0))

    return np.array(lienzo).reshape(784) / 255.0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python predecir.py mi_numero.png")
    x = preparar(sys.argv[1])
    W, b = cargar_pesos(CARPETA / "pesos.npz")
    print("La red dice:", predecir(W, b, x))
    for digito, valor in enumerate(salida(W, b, x)):
        print(f"  neurona {digito}: {valor:+.2f}")
