import numpy as np

from pathlib import Path
from mlp import cargar_pesos, predecir
from adaline.reconocimientonúmeros.datos import cargar

CARPETA = Path(__file__).parent
_, _, X_test, y_test = cargar()
red = cargar_pesos(CARPETA / "pesos.npz")
# W, b = cargar_pesos(CARPETA / "pesos.npz")
pred = predecir(red, X_test)

print(f"Precision en test: {np.mean(pred == y_test):.2%}")

# Filas: digito real. Columnas: lo que dijo la red.
matriz = np.zeros((10, 10), dtype=int)
np.add.at(matriz, (y_test, pred), 1)   # suma 1 en cada par (real, predicho)

print("\nreal\\pred" + "".join(f"{i:6d}" for i in range(10)))
for digito, fila in enumerate(matriz):
    print(f"{digito:9d}" + "".join(f"{n:6d}" for n in fila))
