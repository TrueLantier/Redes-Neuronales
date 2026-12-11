from pathlib import Path
from adaline import cargar_pesos, predecir, salida
from datos import CARPETA
from predecir import preparar

# 1. Configura la carpeta donde pondrás tus fotos
carpeta_fotos = CARPETA / "mis_numeros"
extensiones = {".png", ".jpg", ".jpeg", ".bmp", ".webp"}

W, b = cargar_pesos(CARPETA / "pesos.npz")

fotos = [f for f in sorted(carpeta_fotos.iterdir()) if f.suffix.lower() in extensiones]

if not fotos:
    print(f"No se encontraron imágenes en {carpeta_fotos}")
else:
    aciertos = 0
    evaluadas_con_etiqueta = 0

    for ruta in fotos:
        try:
            x = preparar(ruta)
            pred = predecir(W, b, x)
            puntajes = salida(W, b, x)

            # Si el archivo empieza con un dígito (ej: "5_mi_foto.png"), verifica si acertó
            nombre = ruta.name
            estado = ""
            if nombre[0].isdigit():
                real = int(nombre[0])
                evaluadas_con_etiqueta += 1
                if pred == real:
                    aciertos += 1
                    estado = "✅"
                else:
                    estado = f"❌ (era {real})"

            print(f"{nombre:20s} -> Predicción: {pred} {estado} | Confianza (neurona {pred}): {puntajes[pred]:+.2f}")

        except Exception as e:
            print(f"{ruta.name:20s} -> Error al procesar: {e}")

    if evaluadas_con_etiqueta > 0:
        print(
            f"\nPrecisión en tus fotos: {aciertos}/{evaluadas_con_etiqueta} ({aciertos / evaluadas_con_etiqueta:.1%})")
