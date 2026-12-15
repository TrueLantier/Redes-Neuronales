from mlp import entrenar, guardar
from pathlib import Path
from adaline.reconocimientonúmeros.datos import cargar

X_train, y_train, _, _ = cargar()
CARPETA = Path(__file__).parent
W, b = entrenar(X_train, y_train, epocas=50, alfa=0.001)
guardar(CARPETA / "pesos.npz", W, b)
print("Pesos guardados en pesos.npz")
